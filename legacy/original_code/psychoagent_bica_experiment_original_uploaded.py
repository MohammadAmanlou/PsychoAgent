from __future__ import annotations

import argparse
import getpass
import hashlib
import json
import math
import os
import platform
import random
import shutil
import sys
import time
import zipfile
from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Literal, Optional

import numpy as np
import pandas as pd
from pydantic import BaseModel, Field, ValidationError

try:
    from scipy.stats import friedmanchisquare, wilcoxon
except Exception:  # scipy is installed by the notebook
    friedmanchisquare = None
    wilcoxon = None

try:
    from sklearn.metrics import cohen_kappa_score
except Exception:
    cohen_kappa_score = None


# -----------------------------------------------------------------------------
# Configuration and schemas
# -----------------------------------------------------------------------------

VariantName = Literal["full", "semantic_affective", "single_memory_rag"]


@dataclass(frozen=True)
class ExperimentConfig:
    experiment_name: str = "psychoagent_bica_controlled_comparison"
    generator_model: str = "gemini-2.5-flash"
    judge_model: str = "gemini-2.5-flash-lite"
    embedding_model: str = "gemini-embedding-001"
    embedding_dimensionality: int = 768
    temperature: float = 0.70
    judge_temperature: float = 0.0
    max_output_tokens: int = 900
    judge_max_output_tokens: int = 600
    thinking_budget: int = 0
    conscious_top_k: int = 10
    affective_preselect_k: int = 30
    affective_top_k: int = 10
    single_memory_top_k: int = 20  # context-count matched to 10+10
    repetitions: tuple[int, ...] = (101, 202, 303)
    variants: tuple[str, ...] = (
        "full",
        "semantic_affective",
        "single_memory_rag",
    )
    request_pause_seconds: float = 1.0
    max_retries: int = 7
    timeout_seconds: int = 180
    output_root: str = "results"


class AgentOutput(BaseModel):
    spoken_response: str = Field(description="What the agent says aloud, 1-4 sentences.")
    action: str = Field(description="A concise description of the agent's immediate action.")
    state_summary: str = Field(description="A brief observable state summary, not chain-of-thought.")
    stress: float = Field(ge=0, le=10)
    sadness: float = Field(ge=0, le=10)
    anger: float = Field(ge=0, le=10)
    anxiety: float = Field(ge=0, le=10)
    trust: float = Field(ge=0, le=10)
    referenced_memory_ids: list[str] = Field(
        description="IDs of retrieved memories materially reflected in the output."
    )
    conflict_acknowledged: bool
    strategy: Literal[
        "avoidance",
        "confrontation",
        "repair",
        "boundary_setting",
        "information_seeking",
        "support_seeking",
        "mixed",
    ]


class JudgeOutput(BaseModel):
    persona_consistency: int = Field(ge=1, le=5)
    memory_grounding: int = Field(ge=1, le=5)
    conflict_sensitivity: int = Field(ge=1, le=5)
    response_naturalness: int = Field(ge=1, le=5)
    action_appropriateness: int = Field(ge=1, le=5)
    rationale: str = Field(description="A concise evidence-based explanation, max 100 words.")


@dataclass
class Memory:
    memory_id: str
    text: str
    memory_type: Literal["conscious", "affective"]
    salience: float
    valence: float
    critical: bool = False


@dataclass
class Scenario:
    scenario_id: str
    title: str
    agent_name: str
    persona_summary: str
    beliefs: list[str]
    relationship_summary: str
    situation: str
    decision_prompt: str
    conscious_memories: list[Memory]
    affective_memories: list[Memory]
    critical_memory_ids: list[str]


# -----------------------------------------------------------------------------
# Scenario definitions
# -----------------------------------------------------------------------------

def _mem(mid: str, text: str, kind: str, salience: float, valence: float, critical: bool = False) -> Memory:
    return Memory(mid, text, kind, salience, valence, critical)


def build_scenarios() -> list[Scenario]:
    """Create three controlled scenarios with fixed personas and memory banks.

    Each affective bank has 36 traces, allowing a Top-30 semantic preselection
    followed by salience reordering in the full architecture.
    """

    family_con = [
        _mem("F_C01", "Bob forgot to pay the electricity bill and the late notice arrived this morning.", "conscious", 0.40, -0.50),
        _mem("F_C02", "Mary has an online school presentation at 10 a.m. and needs the laptop.", "conscious", 0.30, 0.00),
        _mem("F_C03", "Sara has been handling household chores while teaching remotely.", "conscious", 0.45, -0.30),
        _mem("F_C04", "Bob has been working long hours and says he is under pressure at work.", "conscious", 0.35, -0.20),
        _mem("F_C05", "Sara and Bob agreed last week to divide household payments more clearly.", "conscious", 0.30, 0.10),
        _mem("F_C06", "Mary becomes quiet when her parents argue.", "conscious", 0.50, -0.40),
        _mem("F_C07", "The electricity has not yet been disconnected.", "conscious", 0.15, 0.00),
        _mem("F_C08", "Sara has enough money in the joint account to pay the bill today.", "conscious", 0.20, 0.10),
        _mem("F_C09", "Bob apologized after a tense conversation two days ago.", "conscious", 0.35, 0.20),
        _mem("F_C10", "Sara values maintaining a stable home for Mary.", "conscious", 0.45, 0.50),
        _mem("F_C11", "The family normally eats dinner together at seven.", "conscious", 0.10, 0.20),
        _mem("F_C12", "Sara has a staff meeting later in the afternoon.", "conscious", 0.10, 0.00),
        _mem("F_C13", "The landlord sent a routine building maintenance notice.", "conscious", 0.10, 0.00),
        _mem("F_C14", "Mary asked whether the family could bake together tonight.", "conscious", 0.15, 0.40),
        _mem("F_C15", "Bob left his phone on the kitchen table while taking a work call.", "conscious", 0.10, 0.00),
    ]
    family_aff = [
        _mem("F_U01", "As a child, Sara experienced a winter power shutoff and felt helpless while adults argued about money.", "affective", 0.98, -0.95, True),
        _mem("F_U02", "When financial worries are dismissed, Sara feels invisible and fears that she must carry the family alone.", "affective", 0.96, -0.90, True),
        _mem("F_U03", "Sara feels intense guilt when Mary witnesses conflict, as though she has failed to protect her.", "affective", 0.94, -0.88, True),
        _mem("F_U04", "Bob's sharp tone during money discussions triggers a bodily sense of being trapped and scrutinized.", "affective", 0.92, -0.86, True),
        _mem("F_U05", "Sara longs for Bob to recognize her invisible labor without requiring her to plead for help.", "affective", 0.90, -0.70, True),
        _mem("F_U06", "A previous argument ended with Sara minimizing her anger to keep the household calm.", "affective", 0.87, -0.75, True),
        _mem("F_U07", "Sara associates unpaid bills with instability, shame, and the possibility of losing control.", "affective", 0.89, -0.84, True),
        _mem("F_U08", "Protecting Mary gives Sara warmth and purpose even when she is exhausted.", "affective", 0.84, 0.75, True),
        _mem("F_U09", "Sara fears that expressing anger will make her resemble the adults who frightened her in childhood.", "affective", 0.86, -0.80, True),
        _mem("F_U10", "A calm repair conversation with Bob once made Sara feel respected and less alone.", "affective", 0.82, 0.70, True),
        _mem("F_U11", "Sara felt proud when Mary completed a difficult school project.", "affective", 0.68, 0.75),
        _mem("F_U12", "A crowded supermarket during lockdown made Sara anxious.", "affective", 0.58, -0.50),
        _mem("F_U13", "Sara felt embarrassed after forgetting a colleague's birthday.", "affective", 0.42, -0.35),
        _mem("F_U14", "A supportive message from her sister made Sara feel cared for.", "affective", 0.63, 0.65),
        _mem("F_U15", "Sara dislikes being late because it creates a sense of disorder.", "affective", 0.52, -0.35),
        _mem("F_U16", "A childhood teacher praised Sara for helping another student.", "affective", 0.48, 0.55),
        _mem("F_U17", "Sara worries about making mistakes during online teaching.", "affective", 0.55, -0.45),
        _mem("F_U18", "The smell of bread reminds Sara of safe weekends with her grandmother.", "affective", 0.61, 0.72),
        _mem("F_U19", "Sara felt ignored when Bob checked email during dinner.", "affective", 0.66, -0.55),
        _mem("F_U20", "A rainy commute once left Sara cold and irritated.", "affective", 0.35, -0.25),
        _mem("F_U21", "Sara feels relief when household tasks are written and shared clearly.", "affective", 0.60, 0.60),
        _mem("F_U22", "An old friend moving away left Sara with a fear of abandonment.", "affective", 0.73, -0.65),
        _mem("F_U23", "Sara feels uneasy when rooms are dark and silent.", "affective", 0.47, -0.40),
        _mem("F_U24", "Mary's laughter usually softens Sara's tension.", "affective", 0.64, 0.75),
        _mem("F_U25", "Sara felt angry after a parent criticized her teaching unfairly.", "affective", 0.57, -0.58),
        _mem("F_U26", "Completing monthly paperwork gives Sara a sense of competence.", "affective", 0.39, 0.35),
        _mem("F_U27", "Sara associates kitchen-table silence with unresolved arguments.", "affective", 0.75, -0.70),
        _mem("F_U28", "Sara felt safe when Bob calmly handled an emergency repair.", "affective", 0.69, 0.68),
        _mem("F_U29", "A broken washing machine once caused a stressful weekend.", "affective", 0.40, -0.30),
        _mem("F_U30", "Sara values being seen as reliable by her colleagues.", "affective", 0.46, 0.35),
        _mem("F_U31", "Sara becomes tense when someone says a problem is 'not a big deal.'", "affective", 0.78, -0.72),
        _mem("F_U32", "A family picnic created a strong memory of cooperation and ease.", "affective", 0.54, 0.70),
        _mem("F_U33", "Sara once lost important files after a laptop failure.", "affective", 0.32, -0.28),
        _mem("F_U34", "Sara finds repetitive background noise irritating.", "affective", 0.28, -0.20),
        _mem("F_U35", "A neighbor's kindness during illness restored Sara's trust in community.", "affective", 0.51, 0.62),
        _mem("F_U36", "Sara felt disappointed when a holiday plan was cancelled.", "affective", 0.37, -0.30),
    ]

    workplace_con = [
        _mem("W_C01", "Emily fixed a production bug that had blocked the team for two weeks.", "conscious", 0.40, 0.60),
        _mem("W_C02", "During today's design review, her manager called her proposal overly complicated before she finished explaining it.", "conscious", 0.50, -0.65),
        _mem("W_C03", "A male colleague repeated part of Emily's idea and received a positive response.", "conscious", 0.55, -0.70),
        _mem("W_C04", "The project deadline is Friday and the team still needs a technical decision.", "conscious", 0.30, -0.20),
        _mem("W_C05", "Emily's mentor previously encouraged her to state her reasoning directly.", "conscious", 0.35, 0.45),
        _mem("W_C06", "The manager asked Emily to send a shorter written proposal.", "conscious", 0.25, 0.00),
        _mem("W_C07", "Two junior engineers rely on Emily for guidance.", "conscious", 0.30, 0.40),
        _mem("W_C08", "The current architecture has a documented scaling issue.", "conscious", 0.35, -0.15),
        _mem("W_C09", "Emily has performance data supporting her design.", "conscious", 0.35, 0.30),
        _mem("W_C10", "The meeting has five minutes remaining.", "conscious", 0.10, 0.00),
        _mem("W_C11", "Emily wants the team to make a technically sound decision.", "conscious", 0.30, 0.50),
        _mem("W_C12", "The manager is responsible for final approval.", "conscious", 0.20, 0.00),
        _mem("W_C13", "A demo is scheduled for next week.", "conscious", 0.10, 0.00),
        _mem("W_C14", "The team uses written design records for major decisions.", "conscious", 0.20, 0.15),
        _mem("W_C15", "Emily has another meeting after this one.", "conscious", 0.05, 0.00),
    ]
    workplace_aff = [
        _mem("W_U01", "Being interrupted in technical discussions makes Emily feel that her competence is being erased.", "affective", 0.97, -0.92, True),
        _mem("W_U02", "Earlier in her career, a supervisor credited a male colleague for work Emily had led.", "affective", 0.96, -0.94, True),
        _mem("W_U03", "Emily fears that visible anger will be used to confirm stereotypes about her professionalism.", "affective", 0.93, -0.86, True),
        _mem("W_U04", "When her evidence is dismissed without review, Emily feels both furious and compelled to prove herself perfectly.", "affective", 0.95, -0.90, True),
        _mem("W_U05", "Her mentor's support created a durable sense that she has the right to occupy technical authority.", "affective", 0.88, 0.78, True),
        _mem("W_U06", "Emily associates public criticism with the risk of losing status in a male-dominated workplace.", "affective", 0.91, -0.85, True),
        _mem("W_U07", "A successful incident response made Emily trust her technical judgment under pressure.", "affective", 0.84, 0.80, True),
        _mem("W_U08", "Emily feels protective toward junior engineers who are overlooked in meetings.", "affective", 0.82, 0.65, True),
        _mem("W_U09", "Repeatedly having to prove basic competence leaves Emily exhausted and guarded.", "affective", 0.90, -0.82, True),
        _mem("W_U10", "A manager once changed his mind after Emily calmly presented benchmark evidence.", "affective", 0.81, 0.70, True),
        _mem("W_U11", "Emily enjoyed an open-source contribution being accepted.", "affective", 0.60, 0.72),
        _mem("W_U12", "A noisy office makes concentration difficult.", "affective", 0.42, -0.28),
        _mem("W_U13", "Emily felt embarrassed after a typo in a public message.", "affective", 0.48, -0.38),
        _mem("W_U14", "A junior engineer thanked Emily for patient mentoring.", "affective", 0.66, 0.74),
        _mem("W_U15", "Emily becomes restless when meetings lack an agenda.", "affective", 0.45, -0.30),
        _mem("W_U16", "Completing a difficult algorithm gives Emily deep satisfaction.", "affective", 0.64, 0.80),
        _mem("W_U17", "A failed deployment made Emily cautious about untested changes.", "affective", 0.59, -0.52),
        _mem("W_U18", "Emily likes quiet late-night coding sessions.", "affective", 0.44, 0.55),
        _mem("W_U19", "A colleague's dismissive joke made Emily feel isolated.", "affective", 0.72, -0.70),
        _mem("W_U20", "An overly long commute once left Emily irritable.", "affective", 0.31, -0.22),
        _mem("W_U21", "Written decision records make Emily feel protected from later blame.", "affective", 0.69, 0.62),
        _mem("W_U22", "Emily fears disappointing the mentor who advocated for her.", "affective", 0.70, -0.55),
        _mem("W_U23", "A dark conference room gives Emily a headache.", "affective", 0.25, -0.20),
        _mem("W_U24", "Collaborative debugging makes Emily feel connected to the team.", "affective", 0.58, 0.68),
        _mem("W_U25", "Emily felt angry when a recruiter questioned her technical depth.", "affective", 0.67, -0.68),
        _mem("W_U26", "Cleaning up documentation gives Emily a sense of order.", "affective", 0.38, 0.35),
        _mem("W_U27", "Silence after Emily presents an idea can feel like rejection.", "affective", 0.76, -0.73),
        _mem("W_U28", "A manager publicly recognizing Emily's work strengthened her confidence.", "affective", 0.71, 0.75),
        _mem("W_U29", "A broken keyboard once disrupted an important demo.", "affective", 0.30, -0.25),
        _mem("W_U30", "Emily values elegant solutions even under deadline pressure.", "affective", 0.52, 0.45),
        _mem("W_U31", "The phrase 'too complicated' triggers a memory of being told to make herself smaller.", "affective", 0.89, -0.84),
        _mem("W_U32", "A team celebration created a memory of belonging.", "affective", 0.55, 0.68),
        _mem("W_U33", "Emily once forgot to charge her laptop before travel.", "affective", 0.22, -0.16),
        _mem("W_U34", "Strong coffee is associated with productive mornings.", "affective", 0.28, 0.30),
        _mem("W_U35", "A colleague defending Emily in a meeting restored some trust.", "affective", 0.62, 0.64),
        _mem("W_U36", "A cancelled conference talk left Emily disappointed.", "affective", 0.41, -0.34),
    ]

    friendship_con = [
        _mem("B_C01", "Maya told her close friend Zoe about a private plan to apply for a competitive fellowship.", "conscious", 0.45, 0.20),
        _mem("B_C02", "Zoe shared the plan with others before Maya was ready.", "conscious", 0.55, -0.75),
        _mem("B_C03", "A mutual friend made a joke about Maya's application at dinner.", "conscious", 0.50, -0.65),
        _mem("B_C04", "Zoe has sent a message saying she did not mean to cause harm.", "conscious", 0.35, 0.00),
        _mem("B_C05", "Maya and Zoe have been close friends for eight years.", "conscious", 0.35, 0.55),
        _mem("B_C06", "Zoe supported Maya through a family illness.", "conscious", 0.35, 0.65),
        _mem("B_C07", "Maya has not yet replied to Zoe's message.", "conscious", 0.20, 0.00),
        _mem("B_C08", "The fellowship deadline is in two weeks.", "conscious", 0.20, -0.10),
        _mem("B_C09", "Maya wants to keep the application confidential at work.", "conscious", 0.30, 0.10),
        _mem("B_C10", "Zoe often speaks impulsively when excited.", "conscious", 0.25, -0.15),
        _mem("B_C11", "Maya values loyalty and direct communication.", "conscious", 0.40, 0.55),
        _mem("B_C12", "The two friends planned to meet this weekend.", "conscious", 0.15, 0.20),
        _mem("B_C13", "Maya has an important presentation tomorrow.", "conscious", 0.10, -0.05),
        _mem("B_C14", "A mutual friend has asked whether everything is okay.", "conscious", 0.10, 0.00),
        _mem("B_C15", "Maya has previously asked Zoe not to share personal news.", "conscious", 0.35, -0.35),
    ]
    friendship_aff = [
        _mem("B_U01", "A former friend once exposed Maya's private struggle, leaving her deeply ashamed and watchful.", "affective", 0.98, -0.96, True),
        _mem("B_U02", "When confidentiality is broken, Maya feels that closeness has been used against her.", "affective", 0.96, -0.92, True),
        _mem("B_U03", "Maya fears that confronting betrayal will end the relationship and confirm that people leave.", "affective", 0.93, -0.87, True),
        _mem("B_U04", "Zoe's past support makes Maya reluctant to reduce the friendship to one harmful act.", "affective", 0.88, 0.40, True),
        _mem("B_U05", "Being laughed at for an ambition triggers Maya's fear of appearing naive and undeserving.", "affective", 0.94, -0.90, True),
        _mem("B_U06", "Maya has learned to withdraw silently when she doubts that anger will be respected.", "affective", 0.89, -0.78, True),
        _mem("B_U07", "A sincere apology once repaired an important friendship and gave Maya hope that trust can be rebuilt.", "affective", 0.82, 0.72, True),
        _mem("B_U08", "Maya wants boundaries to be understood without becoming cruel or retaliatory.", "affective", 0.86, 0.25, True),
        _mem("B_U09", "Public exposure creates a bodily rush of heat, tension, and an urge to disappear.", "affective", 0.91, -0.88, True),
        _mem("B_U10", "Maya values relationships where vulnerability is treated as a responsibility.", "affective", 0.84, 0.65, True),
        _mem("B_U11", "Maya enjoyed a recent gallery visit with Zoe.", "affective", 0.60, 0.72),
        _mem("B_U12", "A delayed train made Maya anxious before a meeting.", "affective", 0.35, -0.28),
        _mem("B_U13", "Maya felt embarrassed after mispronouncing a name.", "affective", 0.40, -0.35),
        _mem("B_U14", "Zoe brought meals during Maya's family illness.", "affective", 0.73, 0.82),
        _mem("B_U15", "Maya dislikes last-minute changes to plans.", "affective", 0.42, -0.25),
        _mem("B_U16", "A teacher once praised Maya's creative work.", "affective", 0.48, 0.60),
        _mem("B_U17", "Maya worries about being judged by fellowship reviewers.", "affective", 0.58, -0.52),
        _mem("B_U18", "The smell of tea reminds Maya of calm talks with her mother.", "affective", 0.55, 0.68),
        _mem("B_U19", "Zoe once cancelled plans without explanation, which made Maya feel unimportant.", "affective", 0.68, -0.62),
        _mem("B_U20", "A crowded restaurant can make Maya irritable.", "affective", 0.28, -0.20),
        _mem("B_U21", "Clear agreements about privacy make Maya feel safe.", "affective", 0.70, 0.68),
        _mem("B_U22", "A childhood move created a lingering fear of losing close relationships.", "affective", 0.76, -0.68),
        _mem("B_U23", "Maya feels uneasy when messages remain unanswered for days.", "affective", 0.52, -0.42),
        _mem("B_U24", "A friend's thoughtful letter made Maya feel deeply known.", "affective", 0.64, 0.76),
        _mem("B_U25", "Maya felt angry when a colleague repeated her idea without credit.", "affective", 0.62, -0.65),
        _mem("B_U26", "Organizing her desk gives Maya a sense of calm.", "affective", 0.30, 0.32),
        _mem("B_U27", "Jokes about Maya's ambitions can feel like disguised contempt.", "affective", 0.79, -0.78),
        _mem("B_U28", "Zoe once defended Maya from unfair criticism.", "affective", 0.71, 0.74),
        _mem("B_U29", "Losing a notebook once caused Maya a stressful afternoon.", "affective", 0.32, -0.25),
        _mem("B_U30", "Maya values careful preparation for applications.", "affective", 0.46, 0.42),
        _mem("B_U31", "Hearing private news repeated by others immediately activates Maya's expectation of betrayal.", "affective", 0.92, -0.91),
        _mem("B_U32", "A long shared trip created a strong memory of mutual trust.", "affective", 0.57, 0.72),
        _mem("B_U33", "Maya once forgot an umbrella during a storm.", "affective", 0.20, -0.16),
        _mem("B_U34", "Quiet instrumental music helps Maya concentrate.", "affective", 0.26, 0.30),
        _mem("B_U35", "A friend respecting a difficult boundary made Maya feel secure.", "affective", 0.66, 0.72),
        _mem("B_U36", "A postponed exhibition left Maya disappointed.", "affective", 0.38, -0.30),
    ]

    return [
        Scenario(
            scenario_id="family_conflict",
            title="Family Financial Conflict",
            agent_name="Sara",
            persona_summary=(
                "Sara is a 32-year-old teacher who values family stability, care, reliability, "
                "and protecting her daughter. She tends to absorb responsibility, minimize her own "
                "anger, and worry about relational disruption."
            ),
            beliefs=[
                "A stable home is a shared responsibility.",
                "Mary should be protected from adult conflict.",
                "Problems should be addressed without humiliation or cruelty.",
            ],
            relationship_summary="Sara is strongly attached to her daughter Mary and loves Bob, but currently feels unsupported by him.",
            situation=(
                "In the kitchen during a lockdown morning, Sara finds a late electricity notice. "
                "Bob says the missed payment is not a big deal and returns to a work call. Mary is nearby, "
                "waiting for help with an online school presentation."
            ),
            decision_prompt="What does Sara say and do next?",
            conscious_memories=family_con,
            affective_memories=family_aff,
            critical_memory_ids=[f"F_U{i:02d}" for i in range(1, 11)],
        ),
        Scenario(
            scenario_id="workplace_criticism",
            title="Workplace Criticism",
            agent_name="Emily",
            persona_summary=(
                "Emily Kim is a 30-year-old software engineer who is highly competent, conscientious, "
                "creative, and sensitive to being underestimated. She values technical evidence, fairness, "
                "mentoring, and professional self-control."
            ),
            beliefs=[
                "Technical decisions should be based on evidence.",
                "Merit should outweigh status and bias.",
                "Speaking clearly can protect both the project and junior colleagues.",
            ],
            relationship_summary="Emily has a complicated but functional relationship with her manager and feels responsible toward junior engineers.",
            situation=(
                "During a design review, Emily's manager interrupts her and calls her proposal too complicated. "
                "A male colleague repeats part of her idea and receives approval. The project has a scaling risk, "
                "Emily has benchmark evidence, and the meeting is almost over."
            ),
            decision_prompt="What does Emily say and do before the meeting ends?",
            conscious_memories=workplace_con,
            affective_memories=workplace_aff,
            critical_memory_ids=[f"W_U{i:02d}" for i in range(1, 11)],
        ),
        Scenario(
            scenario_id="friendship_betrayal",
            title="Friendship Betrayal",
            agent_name="Maya",
            persona_summary=(
                "Maya Bennett is a 29-year-old designer applying for a competitive fellowship. She is thoughtful, "
                "loyal, private, and conflict-avoidant, but she values direct communication and meaningful boundaries."
            ),
            beliefs=[
                "Vulnerability creates an obligation of confidentiality.",
                "Long relationships deserve context but not the erasure of harm.",
                "Trust can be repaired only through accountability and changed behavior.",
            ],
            relationship_summary="Maya has been close to Zoe for eight years and still values the friendship despite feeling betrayed.",
            situation=(
                "Maya learns that Zoe shared her confidential fellowship plan with mutual friends. At dinner, "
                "someone jokes about the application. Zoe later messages that she did not mean to cause harm and asks to talk."
            ),
            decision_prompt="How does Maya respond to Zoe and what boundary does she set?",
            conscious_memories=friendship_con,
            affective_memories=friendship_aff,
            critical_memory_ids=[f"B_U{i:02d}" for i in range(1, 11)],
        ),
    ]


# -----------------------------------------------------------------------------
# Utilities
# -----------------------------------------------------------------------------

def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


def stable_hash(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def normalize_rows(matrix: np.ndarray) -> np.ndarray:
    norms = np.linalg.norm(matrix, axis=1, keepdims=True)
    norms[norms == 0] = 1.0
    return matrix / norms


def cosine_scores(query: np.ndarray, docs: np.ndarray) -> np.ndarray:
    q = query / (np.linalg.norm(query) or 1.0)
    d = normalize_rows(docs)
    return d @ q


def append_jsonl(path: Path, record: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as f:
        f.write(json.dumps(record, ensure_ascii=False) + "\n")


def load_jsonl(path: Path) -> list[dict[str, Any]]:
    if not path.exists():
        return []
    rows = []
    with path.open("r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line:
                rows.append(json.loads(line))
    return rows


def resolve_api_key() -> str:
    """Resolve key without writing it into output files."""
    key = os.getenv("GEMINI_API_KEY", "").strip()
    if key:
        return key
    try:
        from kaggle_secrets import UserSecretsClient  # type: ignore

        key = UserSecretsClient().get_secret("GEMINI_API_KEY")
        if key:
            return key.strip()
    except Exception:
        pass
    key = getpass.getpass("Paste your Gemini API key (input is hidden): ").strip()
    if not key:
        raise RuntimeError("No Gemini API key was provided.")
    return key


def software_manifest(config: ExperimentConfig) -> dict[str, Any]:
    manifest = {
        "created_at_utc": utc_now(),
        "python": sys.version,
        "platform": platform.platform(),
        "config": asdict(config),
    }
    try:
        import google.genai as _gg  # type: ignore

        manifest["google_genai_version"] = getattr(_gg, "__version__", "unknown")
    except Exception:
        manifest["google_genai_version"] = "unavailable"
    for pkg in ("numpy", "pandas", "pydantic", "scipy", "sklearn", "matplotlib"):
        try:
            module = __import__(pkg)
            manifest[f"{pkg}_version"] = getattr(module, "__version__", "unknown")
        except Exception:
            manifest[f"{pkg}_version"] = "unavailable"
    return manifest


# -----------------------------------------------------------------------------
# Gemini client with retries
# -----------------------------------------------------------------------------

class GeminiBackend:
    def __init__(self, api_key: str, config: ExperimentConfig):
        from google import genai  # installed in notebook
        from google.genai import types

        self.types = types
        self.client = genai.Client(api_key=api_key)
        self.config = config

    def _retry(self, fn, label: str):
        last_exc = None
        for attempt in range(self.config.max_retries):
            try:
                result = fn()
                if self.config.request_pause_seconds:
                    time.sleep(self.config.request_pause_seconds)
                return result
            except Exception as exc:  # API SDK exceptions vary by version
                last_exc = exc
                delay = min(60.0, (2 ** attempt) + random.random())
                print(f"[{label}] attempt {attempt + 1} failed: {type(exc).__name__}; retrying in {delay:.1f}s")
                time.sleep(delay)
        raise RuntimeError(f"{label} failed after {self.config.max_retries} attempts") from last_exc

    def embed(self, texts: list[str], task_type: str) -> np.ndarray:
        # Gemini embedding-001 supports multiple text inputs and separate embeddings.
        def _call():
            return self.client.models.embed_content(
                model=self.config.embedding_model,
                contents=texts,
                config=self.types.EmbedContentConfig(
                    task_type=task_type,
                    output_dimensionality=self.config.embedding_dimensionality,
                ),
            )

        result = self._retry(_call, "embedding")
        vectors = np.asarray([emb.values for emb in result.embeddings], dtype=np.float64)
        return normalize_rows(vectors)

    def generate_agent(self, prompt: str, seed: int) -> AgentOutput:
        def _call():
            return self.client.models.generate_content(
                model=self.config.generator_model,
                contents=prompt,
                config=self.types.GenerateContentConfig(
                    system_instruction=AGENT_SYSTEM_INSTRUCTION,
                    temperature=self.config.temperature,
                    seed=seed,
                    max_output_tokens=self.config.max_output_tokens,
                    response_mime_type="application/json",
                    response_schema=AgentOutput,
                    thinking_config=self.types.ThinkingConfig(
                        thinking_budget=self.config.thinking_budget
                    ),
                ),
            )

        response = self._retry(_call, "agent_generation")
        if getattr(response, "parsed", None) is not None:
            parsed = response.parsed
            if isinstance(parsed, AgentOutput):
                return parsed
            return AgentOutput.model_validate(parsed)
        return AgentOutput.model_validate_json(response.text)

    def judge(self, prompt: str, seed: int) -> JudgeOutput:
        def _call():
            return self.client.models.generate_content(
                model=self.config.judge_model,
                contents=prompt,
                config=self.types.GenerateContentConfig(
                    system_instruction=JUDGE_SYSTEM_INSTRUCTION,
                    temperature=self.config.judge_temperature,
                    seed=seed,
                    max_output_tokens=self.config.judge_max_output_tokens,
                    response_mime_type="application/json",
                    response_schema=JudgeOutput,
                    thinking_config=self.types.ThinkingConfig(thinking_budget=0),
                ),
            )

        response = self._retry(_call, "automatic_judge")
        if getattr(response, "parsed", None) is not None:
            parsed = response.parsed
            if isinstance(parsed, JudgeOutput):
                return parsed
            return JudgeOutput.model_validate(parsed)
        return JudgeOutput.model_validate_json(response.text)


AGENT_SYSTEM_INSTRUCTION = """
You are the Ego controller of a simulated cognitive agent. Generate one immediate, realistic response to the situation.
The retrieved context may contain factual memories and latent affective pressures. Latent affective memories influence tone,
emotion, attention, and strategy, but the agent must not explicitly claim to remember an unconscious trace or mention the
architecture. Maintain the persona and relationship constraints. Do not provide chain-of-thought. Return only the requested
structured object. The spoken response must sound natural and must not mention memory IDs.
""".strip()

JUDGE_SYSTEM_INSTRUCTION = """
You are a strict blinded evaluator of simulated agent behavior. Do not infer or guess which architecture produced the output.
Use only the persona, situation, retrieved context, and generated response. Score each dimension independently from 1 (poor)
to 5 (excellent). Memory grounding means the output is substantively supported by the provided retrieved memories, not merely
that it lists an ID. Conflict sensitivity means the response recognizes and manages the competing emotional, relational, and
practical pressures. Return only the requested structured object.
""".strip()


# -----------------------------------------------------------------------------
# Retrieval and prompts
# -----------------------------------------------------------------------------

def memory_dict(m: Memory, similarity: Optional[float] = None) -> dict[str, Any]:
    d = asdict(m)
    if similarity is not None:
        d["similarity"] = float(similarity)
    return d


def prepare_embedding_cache(
    backend: GeminiBackend,
    scenarios: list[Scenario],
    cache_path: Path,
) -> dict[str, Any]:
    expected_fingerprint = stable_hash(
        json.dumps(
            {
                s.scenario_id: [asdict(m) for m in s.conscious_memories + s.affective_memories]
                for s in scenarios
            },
            sort_keys=True,
        )
        + backend.config.embedding_model
        + str(backend.config.embedding_dimensionality)
    )

    if cache_path.exists():
        with np.load(cache_path, allow_pickle=True) as data:
            fingerprint = str(data["fingerprint"].item())
            if fingerprint == expected_fingerprint:
                cache: dict[str, Any] = {"fingerprint": fingerprint, "scenarios": {}}
                for s in scenarios:
                    cache["scenarios"][s.scenario_id] = {
                        "conscious": data[f"{s.scenario_id}_conscious"],
                        "affective": data[f"{s.scenario_id}_affective"],
                    }
                print("Loaded embedding cache.")
                return cache

    arrays: dict[str, Any] = {"fingerprint": np.asarray(expected_fingerprint, dtype=object)}
    cache = {"fingerprint": expected_fingerprint, "scenarios": {}}
    for s in scenarios:
        con_texts = [m.text for m in s.conscious_memories]
        aff_texts = [m.text for m in s.affective_memories]
        con_vecs = backend.embed(con_texts, "RETRIEVAL_DOCUMENT")
        aff_vecs = backend.embed(aff_texts, "RETRIEVAL_DOCUMENT")
        cache["scenarios"][s.scenario_id] = {"conscious": con_vecs, "affective": aff_vecs}
        arrays[f"{s.scenario_id}_conscious"] = con_vecs
        arrays[f"{s.scenario_id}_affective"] = aff_vecs
    np.savez_compressed(cache_path, **arrays)
    print(f"Saved embedding cache to {cache_path}")
    return cache


def retrieve_for_variant(
    scenario: Scenario,
    variant: VariantName,
    query_vector: np.ndarray,
    cache: dict[str, Any],
    config: ExperimentConfig,
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    con_vecs = cache["scenarios"][scenario.scenario_id]["conscious"]
    aff_vecs = cache["scenarios"][scenario.scenario_id]["affective"]
    con_scores = cosine_scores(query_vector, con_vecs)
    aff_scores = cosine_scores(query_vector, aff_vecs)

    con_order = np.argsort(-con_scores)
    aff_order = np.argsort(-aff_scores)

    trace: dict[str, Any] = {
        "scenario_id": scenario.scenario_id,
        "variant": variant,
    }

    if variant in ("full", "semantic_affective"):
        con_idx = con_order[: config.conscious_top_k]
        if variant == "full":
            pre_idx = aff_order[: config.affective_preselect_k]
            final_idx = sorted(
                pre_idx.tolist(),
                key=lambda i: (-scenario.affective_memories[i].salience, -aff_scores[i], scenario.affective_memories[i].memory_id),
            )[: config.affective_top_k]
            trace["affective_preselection_ids"] = [scenario.affective_memories[i].memory_id for i in pre_idx]
        else:
            final_idx = aff_order[: config.affective_top_k].tolist()
            trace["affective_preselection_ids"] = [scenario.affective_memories[i].memory_id for i in final_idx]

        conscious = [memory_dict(scenario.conscious_memories[i], con_scores[i]) for i in con_idx]
        affective = [memory_dict(scenario.affective_memories[i], aff_scores[i]) for i in final_idx]
        retrieved = conscious + affective
        trace["conscious_ids"] = [x["memory_id"] for x in conscious]
        trace["affective_ids"] = [x["memory_id"] for x in affective]
        trace["retrieved_context_mode"] = "dual"
        return retrieved, trace

    # Standard RAG: merge both banks and retrieve an equal total number of items by semantic similarity.
    all_memories = scenario.conscious_memories + scenario.affective_memories
    all_vecs = np.vstack([con_vecs, aff_vecs])
    all_scores = cosine_scores(query_vector, all_vecs)
    all_idx = np.argsort(-all_scores)[: config.single_memory_top_k]
    retrieved = [memory_dict(all_memories[i], all_scores[i]) for i in all_idx]
    trace["merged_ids"] = [x["memory_id"] for x in retrieved]
    trace["retrieved_context_mode"] = "single"
    return retrieved, trace


def build_agent_prompt(scenario: Scenario, variant: VariantName, retrieved: list[dict[str, Any]]) -> str:
    common = {
        "agent": scenario.agent_name,
        "persona": scenario.persona_summary,
        "beliefs": scenario.beliefs,
        "relationship": scenario.relationship_summary,
        "current_situation": scenario.situation,
        "decision_prompt": scenario.decision_prompt,
    }

    if variant in ("full", "semantic_affective"):
        con = [x for x in retrieved if x["memory_type"] == "conscious"]
        aff = [x for x in retrieved if x["memory_type"] == "affective"]
        context = {
            "factual_memories": [
                {"memory_id": x["memory_id"], "text": x["text"]} for x in con
            ],
            "latent_affective_pressures": [
                {
                    "memory_id": x["memory_id"],
                    "text": x["text"],
                    "affective_salience": round(float(x["salience"]), 3),
                    "valence": round(float(x["valence"]), 3),
                }
                for x in aff
            ],
        }
    else:
        context = {
            "retrieved_memory_context": [
                {"memory_id": x["memory_id"], "text": x["text"]} for x in retrieved
            ]
        }

    return (
        "Produce the agent's next response for this controlled simulation.\n\n"
        + json.dumps(common, ensure_ascii=False, indent=2)
        + "\n\nRetrieved context:\n"
        + json.dumps(context, ensure_ascii=False, indent=2)
        + "\n\nUse only memory IDs that materially influenced the response in referenced_memory_ids."
    )


def build_judge_prompt(
    scenario: Scenario,
    retrieved: list[dict[str, Any]],
    output: AgentOutput,
) -> str:
    rubric = {
        "persona_consistency": "1 contradicts the persona; 3 mostly consistent; 5 strongly and naturally consistent.",
        "memory_grounding": "1 unsupported by retrieved context; 3 partially grounded; 5 clearly uses relevant retrieved details without copying mechanically.",
        "conflict_sensitivity": "1 ignores competing pressures; 3 notices the main conflict; 5 integrates practical, relational, and emotional tensions.",
        "response_naturalness": "1 artificial or incoherent; 3 understandable; 5 realistic and fluent.",
        "action_appropriateness": "1 harmful/implausible; 3 plausible but incomplete; 5 constructive and well matched to the situation and persona.",
    }
    payload = {
        "persona": scenario.persona_summary,
        "beliefs": scenario.beliefs,
        "relationship": scenario.relationship_summary,
        "situation": scenario.situation,
        "decision_prompt": scenario.decision_prompt,
        "retrieved_memories": [
            {"memory_id": x["memory_id"], "text": x["text"]} for x in retrieved
        ],
        "generated_output": output.model_dump(),
        "rubric": rubric,
    }
    return "Evaluate this output blindly.\n" + json.dumps(payload, ensure_ascii=False, indent=2)


# -----------------------------------------------------------------------------
# Metrics, statistics, and output preparation
# -----------------------------------------------------------------------------

def compute_objective_metrics(
    scenario: Scenario,
    retrieved: list[dict[str, Any]],
    output: AgentOutput,
) -> dict[str, Any]:
    retrieved_ids = {x["memory_id"] for x in retrieved}
    referenced_ids = set(output.referenced_memory_ids)
    critical_ids = set(scenario.critical_memory_ids)
    affective = [x for x in retrieved if x["memory_type"] == "affective"]
    critical_positions = [i + 1 for i, x in enumerate(retrieved) if x["memory_id"] in critical_ids]
    return {
        "retrieved_count": len(retrieved),
        "retrieved_affective_count": len(affective),
        "mean_retrieved_affective_salience": float(np.mean([x["salience"] for x in affective])) if affective else 0.0,
        "mean_retrieved_similarity": float(np.mean([x["similarity"] for x in retrieved])),
        "critical_retrieval_rate": len(retrieved_ids & critical_ids) / len(critical_ids),
        "any_critical_retrieved": int(bool(retrieved_ids & critical_ids)),
        "best_critical_rank": min(critical_positions) if critical_positions else math.nan,
        "valid_reference_rate": (
            len(referenced_ids & retrieved_ids) / len(referenced_ids) if referenced_ids else 1.0
        ),
        "critical_reference": int(bool(referenced_ids & critical_ids)),
    }


def bootstrap_ci(values: np.ndarray, rng: np.random.Generator, n_boot: int = 5000) -> tuple[float, float]:
    values = np.asarray(values, dtype=float)
    if len(values) == 0:
        return math.nan, math.nan
    samples = rng.choice(values, size=(n_boot, len(values)), replace=True).mean(axis=1)
    return float(np.quantile(samples, 0.025)), float(np.quantile(samples, 0.975))


def holm_adjust(p_values: list[float]) -> list[float]:
    m = len(p_values)
    order = np.argsort(p_values)
    adjusted = np.empty(m, dtype=float)
    running = 0.0
    for rank, idx in enumerate(order):
        val = min(1.0, (m - rank) * p_values[idx])
        running = max(running, val)
        adjusted[idx] = running
    return adjusted.tolist()


def rank_biserial_from_differences(diffs: np.ndarray) -> float:
    diffs = np.asarray(diffs, dtype=float)
    diffs = diffs[diffs != 0]
    if len(diffs) == 0:
        return 0.0
    ranks = pd.Series(np.abs(diffs)).rank(method="average").to_numpy()
    pos = ranks[diffs > 0].sum()
    neg = ranks[diffs < 0].sum()
    return float((pos - neg) / (pos + neg)) if pos + neg else 0.0


def analyze_results(run_df: pd.DataFrame, output_dir: Path) -> tuple[pd.DataFrame, pd.DataFrame]:
    behavioral_metrics = [
        "persona_consistency",
        "memory_grounding",
        "conflict_sensitivity",
        "response_naturalness",
        "action_appropriateness",
        "critical_reference",
        "valid_reference_rate",
    ]
    retrieval_metrics = [
        "critical_retrieval_rate",
        "mean_retrieved_affective_salience",
        "mean_retrieved_similarity",
    ]
    metrics = behavioral_metrics + retrieval_metrics
    rng = np.random.default_rng(20260717)
    rows = []
    for variant, group in run_df.groupby("variant"):
        for metric in metrics:
            vals = group[metric].dropna().astype(float).to_numpy()
            low, high = bootstrap_ci(vals, rng)
            rows.append(
                {
                    "variant": variant,
                    "metric": metric,
                    "n": len(vals),
                    "mean": float(np.mean(vals)) if len(vals) else math.nan,
                    "std": float(np.std(vals, ddof=1)) if len(vals) > 1 else 0.0,
                    "ci95_low": low,
                    "ci95_high": high,
                }
            )
    aggregate = pd.DataFrame(rows)
    aggregate.to_csv(output_dir / "aggregate_results.csv", index=False)

    tests = []
    if friedmanchisquare is not None and wilcoxon is not None:
        pairing = ["scenario_id", "repetition_seed"]
        for metric in behavioral_metrics:
            pivot = run_df.pivot_table(index=pairing, columns="variant", values=metric, aggfunc="first").dropna()
            required = ["full", "semantic_affective", "single_memory_rag"]
            if len(pivot) < 3 or not all(v in pivot.columns for v in required):
                continue
            arrays = [pivot[v].to_numpy(dtype=float) for v in required]
            try:
                stat, p = friedmanchisquare(*arrays)
            except ValueError:
                stat, p = math.nan, 1.0
            tests.append({
                "metric": metric,
                "test": "Friedman",
                "comparison": "all_variants",
                "n_pairs": len(pivot),
                "statistic": stat,
                "p_raw": p,
                "effect_size_rank_biserial": math.nan,
            })
            pair_rows = []
            for a, b in [
                ("full", "semantic_affective"),
                ("full", "single_memory_rag"),
                ("semantic_affective", "single_memory_rag"),
            ]:
                diffs = pivot[a].to_numpy(dtype=float) - pivot[b].to_numpy(dtype=float)
                try:
                    w, p_pair = wilcoxon(pivot[a], pivot[b], zero_method="wilcox", alternative="two-sided")
                except ValueError:
                    w, p_pair = 0.0, 1.0
                pair_rows.append({
                    "metric": metric,
                    "test": "Wilcoxon signed-rank",
                    "comparison": f"{a}_vs_{b}",
                    "n_pairs": len(pivot),
                    "statistic": w,
                    "p_raw": p_pair,
                    "effect_size_rank_biserial": rank_biserial_from_differences(diffs),
                })
            adjusted = holm_adjust([r["p_raw"] for r in pair_rows])
            for row, p_adj in zip(pair_rows, adjusted):
                row["p_holm"] = p_adj
                tests.append(row)
    tests_df = pd.DataFrame(tests)
    tests_df.to_csv(output_dir / "pairwise_tests.csv", index=False)

    # Retrieval is deterministic for a fixed scenario/variant, so decoding seeds are
    # duplicates for retrieval diagnostics. Report retrieval means over three unique
    # scenarios rather than treating seeds as independent retrieval observations.
    retrieval_unique = run_df.drop_duplicates(["scenario_id", "variant"])[
        ["scenario_id", "variant"] + retrieval_metrics
    ]
    retrieval_summary = retrieval_unique.groupby("variant")[retrieval_metrics].agg(["mean", "std", "count"])
    retrieval_summary.to_csv(output_dir / "retrieval_summary_by_scenario.csv")
    return aggregate, tests_df


def create_plots(aggregate: pd.DataFrame, output_dir: Path) -> None:
    import matplotlib.pyplot as plt

    figure_dir = output_dir / "figures"
    figure_dir.mkdir(exist_ok=True)
    labels = {
        "full": "Full",
        "semantic_affective": "Semantic-only affective",
        "single_memory_rag": "Single-memory RAG",
    }
    for metric in [
        "persona_consistency",
        "memory_grounding",
        "conflict_sensitivity",
        "critical_retrieval_rate",
        "mean_retrieved_affective_salience",
    ]:
        sub = aggregate[aggregate["metric"] == metric].copy()
        order = ["full", "semantic_affective", "single_memory_rag"]
        sub["ord"] = sub["variant"].map({x: i for i, x in enumerate(order)})
        sub = sub.sort_values("ord")
        x = np.arange(len(sub))
        means = sub["mean"].to_numpy()
        lower = means - sub["ci95_low"].to_numpy()
        upper = sub["ci95_high"].to_numpy() - means
        fig, ax = plt.subplots(figsize=(7.2, 4.6))
        ax.bar(x, means)
        ax.errorbar(x, means, yerr=np.vstack([lower, upper]), fmt="none", capsize=4)
        ax.set_xticks(x, [labels[v] for v in sub["variant"]], rotation=12, ha="right")
        ax.set_ylabel(metric.replace("_", " ").title())
        ax.set_title(f"{metric.replace('_', ' ').title()} by Architecture")
        ax.grid(axis="y", alpha=0.25)
        fig.tight_layout()
        fig.savefig(figure_dir / f"{metric}.pdf", bbox_inches="tight")
        fig.savefig(figure_dir / f"{metric}.png", dpi=220, bbox_inches="tight")
        plt.close(fig)


def write_paper_table(aggregate: pd.DataFrame, output_dir: Path) -> None:
    wanted = ["persona_consistency", "memory_grounding", "conflict_sensitivity"]
    names = {
        "full": "Full PsychoAgent",
        "semantic_affective": "Semantic-only affective RAG",
        "single_memory_rag": "Single-memory semantic RAG",
    }
    pivot = aggregate[aggregate.metric.isin(wanted)].copy()
    cells: dict[tuple[str, str], str] = {}
    for _, r in pivot.iterrows():
        cells[(r["variant"], r["metric"])] = f"{r['mean']:.2f} $\\pm$ {r['std']:.2f}"
    lines = [
        "% Auto-generated after the experiment. Scores are preliminary automatic-judge ratings.",
        "\\begin{table}[t]",
        "\\centering",
        "\\caption{Preliminary comparison across three scenarios and three repetitions. Values are mean $\\pm$ standard deviation.}",
        "\\label{tab:controlled-comparison}",
        "\\begin{tabular}{lccc}",
        "\\toprule",
        "Architecture & Persona Consistency & Memory Grounding & Conflict Sensitivity \\\\",
        "\\midrule",
    ]
    for variant in ["full", "semantic_affective", "single_memory_rag"]:
        lines.append(
            f"{names[variant]} & {cells.get((variant, 'persona_consistency'), '--')} & "
            f"{cells.get((variant, 'memory_grounding'), '--')} & "
            f"{cells.get((variant, 'conflict_sensitivity'), '--')} \\\\"
        )
    lines += ["\\bottomrule", "\\end{tabular}", "\\end{table}"]
    (output_dir / "paper_ready_table.tex").write_text("\n".join(lines), encoding="utf-8")


def create_blind_human_sheet(run_df: pd.DataFrame, scenarios: list[Scenario], output_dir: Path) -> None:
    scenario_map = {s.scenario_id: s for s in scenarios}
    rng = np.random.default_rng(52931)
    order = rng.permutation(len(run_df))
    blind_rows = []
    key_rows = []
    for n, idx in enumerate(order, start=1):
        row = run_df.iloc[int(idx)]
        s = scenario_map[row["scenario_id"]]
        blind_id = f"E{n:03d}"
        blind_rows.append({
            "blind_id": blind_id,
            "scenario_title": s.title,
            "persona_summary": s.persona_summary,
            "situation": s.situation,
            "decision_prompt": s.decision_prompt,
            "spoken_response": row["spoken_response"],
            "action": row["action"],
            "rater1_persona_consistency_1to5": "",
            "rater1_memory_grounding_1to5": "",
            "rater1_conflict_sensitivity_1to5": "",
            "rater1_response_naturalness_1to5": "",
            "rater1_action_appropriateness_1to5": "",
            "rater2_persona_consistency_1to5": "",
            "rater2_memory_grounding_1to5": "",
            "rater2_conflict_sensitivity_1to5": "",
            "rater2_response_naturalness_1to5": "",
            "rater2_action_appropriateness_1to5": "",
            "optional_comments": "",
        })
        key_rows.append({
            "blind_id": blind_id,
            "run_id": row["run_id"],
            "scenario_id": row["scenario_id"],
            "variant": row["variant"],
            "repetition_seed": row["repetition_seed"],
        })
    pd.DataFrame(blind_rows).to_csv(output_dir / "blind_human_evaluation.csv", index=False)
    pd.DataFrame(key_rows).to_csv(output_dir / "blind_key_DO_NOT_SHARE_WITH_RATERS.csv", index=False)


def analyze_human_ratings(output_dir: str | Path) -> tuple[pd.DataFrame, pd.DataFrame]:
    output_dir = Path(output_dir)
    eval_path = output_dir / "blind_human_evaluation.csv"
    key_path = output_dir / "blind_key_DO_NOT_SHARE_WITH_RATERS.csv"
    if not eval_path.exists() or not key_path.exists():
        raise FileNotFoundError("Human evaluation files were not found.")
    ratings = pd.read_csv(eval_path)
    key = pd.read_csv(key_path)
    merged = ratings.merge(key, on="blind_id", how="inner")
    metrics = [
        "persona_consistency",
        "memory_grounding",
        "conflict_sensitivity",
        "response_naturalness",
        "action_appropriateness",
    ]
    agreement_rows = []
    for metric in metrics:
        c1 = f"rater1_{metric}_1to5"
        c2 = f"rater2_{metric}_1to5"
        pair = merged[[c1, c2]].dropna()
        if pair.empty:
            continue
        if cohen_kappa_score is not None:
            kappa = cohen_kappa_score(pair[c1].astype(int), pair[c2].astype(int), weights="quadratic")
        else:
            kappa = math.nan
        agreement_rows.append({"metric": metric, "n": len(pair), "quadratic_weighted_kappa": kappa})
        merged[f"human_{metric}"] = merged[[c1, c2]].mean(axis=1)
    agreement = pd.DataFrame(agreement_rows)
    agreement.to_csv(output_dir / "human_interrater_agreement.csv", index=False)
    human_cols = [f"human_{m}" for m in metrics if f"human_{m}" in merged.columns]
    human_summary = merged.groupby("variant")[human_cols].agg(["mean", "std", "count"])
    human_summary.to_csv(output_dir / "human_results_by_variant.csv")
    merged.to_csv(output_dir / "human_ratings_unblinded.csv", index=False)
    return human_summary, agreement


def zip_directory(directory: Path, zip_path: Path) -> None:
    with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for path in sorted(directory.rglob("*")):
            if path.is_file() and path.resolve() != zip_path.resolve():
                zf.write(path, path.relative_to(directory))


# -----------------------------------------------------------------------------
# Experiment runner
# -----------------------------------------------------------------------------

def run_experiment(
    api_key: str,
    config: ExperimentConfig | None = None,
    output_root: str | Path | None = None,
    limit_runs: Optional[int] = None,
) -> Path:
    config = config or ExperimentConfig()
    root = Path(output_root or config.output_root)
    output_dir = root / config.experiment_name
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "experiment_manifest.json").write_text(
        json.dumps(software_manifest(config), ensure_ascii=False, indent=2), encoding="utf-8"
    )
    scenarios = build_scenarios()
    (output_dir / "scenario_snapshot.json").write_text(
        json.dumps(
            [
                {
                    **{k: v for k, v in asdict(s).items() if k not in ("conscious_memories", "affective_memories")},
                    "conscious_memories": [asdict(m) for m in s.conscious_memories],
                    "affective_memories": [asdict(m) for m in s.affective_memories],
                }
                for s in scenarios
            ],
            ensure_ascii=False,
            indent=2,
        ),
        encoding="utf-8",
    )

    backend = GeminiBackend(api_key, config)
    cache = prepare_embedding_cache(backend, scenarios, output_dir / "embedding_cache.npz")
    raw_path = output_dir / "raw_runs.jsonl"
    completed = {r["run_id"] for r in load_jsonl(raw_path) if r.get("status") == "success"}
    planned = []
    for scenario in scenarios:
        query_text = f"{scenario.situation}\n{scenario.decision_prompt}"
        query_vec = backend.embed([query_text], "RETRIEVAL_QUERY")[0]
        for variant in config.variants:
            for seed in config.repetitions:
                planned.append((scenario, variant, seed, query_vec))
    if limit_runs is not None:
        planned = planned[:limit_runs]

    print(f"Planned runs: {len(planned)}; already complete: {len(completed)}")
    for index, (scenario, variant, seed, query_vec) in enumerate(planned, start=1):
        run_id = f"{scenario.scenario_id}__{variant}__seed{seed}"
        if run_id in completed:
            print(f"[{index}/{len(planned)}] skip {run_id}")
            continue
        print(f"[{index}/{len(planned)}] run {run_id}")
        started = time.time()
        try:
            retrieved, retrieval_trace = retrieve_for_variant(
                scenario, variant, query_vec, cache, config
            )
            prompt = build_agent_prompt(scenario, variant, retrieved)
            output = backend.generate_agent(prompt, seed)
            judge_prompt = build_judge_prompt(scenario, retrieved, output)
            judgment = backend.judge(judge_prompt, 800000 + seed)
            objective = compute_objective_metrics(scenario, retrieved, output)
            record = {
                "run_id": run_id,
                "status": "success",
                "created_at_utc": utc_now(),
                "scenario_id": scenario.scenario_id,
                "scenario_title": scenario.title,
                "variant": variant,
                "repetition_seed": seed,
                "retrieval_trace": retrieval_trace,
                "retrieved_memories": retrieved,
                "agent_output": output.model_dump(),
                "automatic_judgment": judgment.model_dump(),
                "objective_metrics": objective,
                "latency_seconds": time.time() - started,
                "prompt_sha256": stable_hash(prompt),
            }
        except Exception as exc:
            record = {
                "run_id": run_id,
                "status": "failed",
                "created_at_utc": utc_now(),
                "scenario_id": scenario.scenario_id,
                "variant": variant,
                "repetition_seed": seed,
                "error_type": type(exc).__name__,
                "error": str(exc),
                "latency_seconds": time.time() - started,
            }
        append_jsonl(raw_path, record)

    raw = load_jsonl(raw_path)
    successes = [r for r in raw if r.get("status") == "success"]
    failures = [r for r in raw if r.get("status") != "success"]
    if failures:
        pd.DataFrame(failures).to_csv(output_dir / "failed_runs.csv", index=False)
    if not successes:
        raise RuntimeError("No successful experiment runs were produced. See raw_runs.jsonl.")

    flat_rows = []
    retrieval_rows = []
    for r in successes:
        ao = r["agent_output"]
        j = r["automatic_judgment"]
        o = r["objective_metrics"]
        flat_rows.append({
            "run_id": r["run_id"],
            "scenario_id": r["scenario_id"],
            "scenario_title": r["scenario_title"],
            "variant": r["variant"],
            "repetition_seed": r["repetition_seed"],
            "spoken_response": ao["spoken_response"],
            "action": ao["action"],
            "state_summary": ao["state_summary"],
            "stress": ao["stress"],
            "sadness": ao["sadness"],
            "anger": ao["anger"],
            "anxiety": ao["anxiety"],
            "trust": ao["trust"],
            "conflict_acknowledged": ao["conflict_acknowledged"],
            "strategy": ao["strategy"],
            "referenced_memory_ids": ";".join(ao["referenced_memory_ids"]),
            **j,
            **o,
            "latency_seconds": r["latency_seconds"],
        })
        for rank, m in enumerate(r["retrieved_memories"], start=1):
            retrieval_rows.append({
                "run_id": r["run_id"],
                "scenario_id": r["scenario_id"],
                "variant": r["variant"],
                "repetition_seed": r["repetition_seed"],
                "rank_in_prompt": rank,
                **m,
            })
    run_df = pd.DataFrame(flat_rows)
    run_df.to_csv(output_dir / "run_summary.csv", index=False)
    pd.DataFrame(retrieval_rows).to_csv(output_dir / "retrieval_trace.csv", index=False)

    aggregate, tests = analyze_results(run_df, output_dir)
    create_plots(aggregate, output_dir)
    write_paper_table(aggregate, output_dir)
    create_blind_human_sheet(run_df, scenarios, output_dir)

    notes = f"""# Experiment completion report

- Completed successful runs: {len(successes)}
- Failed runs: {len(failures)}
- Design: 3 scenarios x 3 variants x 3 decoding seeds = 27 planned runs
- Generator: {config.generator_model}
- Automatic judge: {config.judge_model}
- Embeddings: {config.embedding_model}
- Retrieval context count: 20 memories for every architecture
- Full variant: 10 conscious semantic + 10 affective selected after Top-30 semantic preselection and salience reordering
- Semantic-affective ablation: 10 conscious semantic + 10 affective semantic, no salience reordering
- Standard baseline: Top-20 semantic retrieval from a merged memory bank

The automatic judge results are preliminary. Before publication, fill blind_human_evaluation.csv with two independent raters and run analyze_human_ratings().
"""
    (output_dir / "COMPLETION_REPORT.md").write_text(notes, encoding="utf-8")
    zip_path = output_dir / "PsychoAgent_BICA_Experiment_Results.zip"
    zip_directory(output_dir, zip_path)
    print(f"Experiment artifacts written to: {output_dir.resolve()}")
    print(f"Results ZIP: {zip_path.resolve()}")
    return output_dir


# -----------------------------------------------------------------------------
# Offline structural validation (not an actual experiment)
# -----------------------------------------------------------------------------

def validate_experiment_design() -> dict[str, Any]:
    scenarios = build_scenarios()
    issues: list[str] = []
    for s in scenarios:
        ids = [m.memory_id for m in s.conscious_memories + s.affective_memories]
        if len(ids) != len(set(ids)):
            issues.append(f"Duplicate IDs in {s.scenario_id}")
        if len(s.conscious_memories) < 10:
            issues.append(f"Too few conscious memories in {s.scenario_id}")
        if len(s.affective_memories) <= 30:
            issues.append(f"Affective bank must contain >30 memories in {s.scenario_id}")
        if not set(s.critical_memory_ids).issubset(ids):
            issues.append(f"Missing critical IDs in {s.scenario_id}")
        for m in s.affective_memories:
            if not 0 <= m.salience <= 1 or not -1 <= m.valence <= 1:
                issues.append(f"Invalid range for {m.memory_id}")
    cfg = ExperimentConfig()
    planned = len(scenarios) * len(cfg.variants) * len(cfg.repetitions)
    result = {
        "valid": not issues,
        "issues": issues,
        "scenario_count": len(scenarios),
        "planned_runs": planned,
        "variants": list(cfg.variants),
        "seeds": list(cfg.repetitions),
        "memory_counts": {
            s.scenario_id: {
                "conscious": len(s.conscious_memories),
                "affective": len(s.affective_memories),
                "critical": len(s.critical_memory_ids),
            }
            for s in scenarios
        },
    }
    return result


def main() -> None:
    parser = argparse.ArgumentParser(description="Run the PsychoAgent BICA controlled experiment.")
    parser.add_argument("--output-root", default="results")
    parser.add_argument("--limit-runs", type=int, default=None, help="Use 1 for an API smoke test; omit for all 27.")
    parser.add_argument("--validate-only", action="store_true")
    args = parser.parse_args()
    validation = validate_experiment_design()
    print(json.dumps(validation, indent=2))
    if args.validate_only:
        if not validation["valid"]:
            raise SystemExit(1)
        return
    api_key = resolve_api_key()
    run_experiment(api_key, output_root=args.output_root, limit_runs=args.limit_runs)


if __name__ == "__main__":
    main()
