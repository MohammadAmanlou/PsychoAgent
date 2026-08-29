from pathlib import Path
import json
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]


def test_archived_design_shape():
    runs = pd.read_csv(ROOT / "data" / "raw" / "run_summary.csv")
    assert len(runs) == 27
    assert runs["run_id"].nunique() == 27
    assert set(runs["scenario_id"]) == {
        "family_conflict",
        "workplace_criticism",
        "friendship_betrayal",
    }
    assert set(runs["variant"]) == {
        "full",
        "semantic_affective",
        "single_memory_rag",
    }
    assert set(runs["repetition_seed"]) == {101, 202, 303}


def test_human_rating_shape_and_anonymity():
    ratings = pd.read_csv(ROOT / "data" / "human" / "human_evaluation_merged_clean.csv")
    assert len(ratings) == 135
    assert set(ratings["rater_id"]) == {"R1", "R2", "R3", "R4", "R5"}
    assert not any("comment" in c.lower() or "category" in c.lower() for c in ratings.columns)


def test_manifest_matches_paper_run():
    manifest = json.loads((ROOT / "data" / "raw" / "experiment_manifest.json").read_text())
    cfg = manifest["config"]
    assert cfg["generator_model"] == "gemini-2.5-flash"
    assert cfg["embedding_model"] == "gemini-embedding-2"
    assert cfg["repetitions"] == [101, 202, 303]
    assert cfg["single_memory_top_k"] == 20
