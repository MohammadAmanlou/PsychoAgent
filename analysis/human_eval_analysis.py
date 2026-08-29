"""Reproduce the five-rater human-evaluation statistics in the manuscript."""
from __future__ import annotations
import csv
import itertools
from collections import Counter, defaultdict
from pathlib import Path
import numpy as np
from scipy import stats

DATA = Path(__file__).resolve().parents[1] / "data" / "human" / "human_evaluation_merged_clean.csv"
CRITERIA = [
    "persona_consistency", "memory_grounding", "conflict_sensitivity",
    "response_naturalness", "action_appropriateness",
]
VARIANTS = ["full", "semantic_affective", "single_memory_rag"]

def load_rows():
    with DATA.open("r", encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    for row in rows:
        row["repetition_seed"] = int(row["repetition_seed"])
        for c in CRITERIA:
            row[c] = int(row[c])
    return rows

def ordinal_alpha(matrix):
    x = np.asarray(matrix, dtype=int)
    categories = sorted(set(x.ravel().tolist()))
    index = {c: i for i, c in enumerate(categories)}
    coincidence = np.zeros((len(categories), len(categories)), dtype=float)
    for row in x:
        m = len(row)
        counts = Counter(row.tolist())
        for c, nc in counts.items():
            i = index[c]
            for k, nk in counts.items():
                j = index[k]
                coincidence[i, j] += (
                    nc * (nc - 1) / (m - 1) if i == j else nc * nk / (m - 1)
                )
    total = coincidence.sum()
    marg = coincidence.sum(axis=1)
    delta = np.zeros_like(coincidence)
    for i in range(len(categories)):
        for j in range(len(categories)):
            lo, hi = sorted((i, j))
            interval = marg[lo:hi + 1].sum() - (marg[lo] + marg[hi]) / 2
            delta[i, j] = interval ** 2
    observed = (coincidence * delta).sum() / total
    expected = np.zeros_like(coincidence)
    for i in range(len(categories)):
        for j in range(len(categories)):
            expected[i, j] = (
                marg[i] * (marg[i] - 1) / (total - 1)
                if i == j else marg[i] * marg[j] / (total - 1)
            )
    expected_disagreement = (expected * delta).sum() / total
    return 1 - observed / expected_disagreement

def holm(p_values):
    order = np.argsort(p_values)
    adjusted = np.zeros(len(p_values), dtype=float)
    running = 0.0
    for rank, idx in enumerate(order):
        running = max(running, (len(p_values) - rank) * p_values[idx])
        adjusted[idx] = min(1.0, running)
    return adjusted

def main():
    rows = load_rows()
    by_run, meta = defaultdict(list), {}
    for row in rows:
        by_run[row["run_id"]].append(row)
        meta[row["run_id"]] = row

    outputs = []
    for run_id, ratings in by_run.items():
        item = {
            "run_id": run_id,
            "scenario_id": meta[run_id]["scenario_id"],
            "variant": meta[run_id]["variant"],
            "seed": meta[run_id]["repetition_seed"],
        }
        for c in CRITERIA:
            item[c] = float(np.mean([r[c] for r in ratings]))
        item["overall"] = float(np.mean([item[c] for c in CRITERIA]))
        outputs.append(item)

    print("Architecture summaries")
    for v in VARIANTS:
        selected = [r for r in outputs if r["variant"] == v]
        print(v)
        for c in CRITERIA + ["overall"]:
            vals = [r[c] for r in selected]
            print(c, np.mean(vals), np.std(vals, ddof=1))

    print("Agreement")
    run_ids = sorted(by_run)
    for c in CRITERIA:
        matrix = np.array([
            [int(r[c]) for r in sorted(by_run[run_id], key=lambda z: z["rater_id"])]
            for run_id in run_ids
        ])
        exact, within = [], []
        for row in matrix:
            for i, j in itertools.combinations(range(5), 2):
                exact.append(row[i] == row[j])
                within.append(abs(row[i] - row[j]) <= 1)
        print(c, ordinal_alpha(matrix), np.mean(exact), np.mean(within))

    lookup = {(r["scenario_id"], r["seed"], r["variant"]): r for r in outputs}
    blocks = sorted({(r["scenario_id"], r["seed"]) for r in outputs})
    print("Paired tests")
    for c in CRITERIA + ["overall"]:
        arrays = {v: [lookup[(s, seed, v)][c] for s, seed in blocks] for v in VARIANTS}
        fr = stats.friedmanchisquare(*(arrays[v] for v in VARIANTS))
        print(c, "Friedman", fr.statistic, fr.pvalue)
        tests, raw = [], []
        for a, b in itertools.combinations(VARIANTS, 2):
            try:
                p = float(stats.wilcoxon(arrays[a], arrays[b], zero_method="wilcox").pvalue)
            except ValueError:
                p = 1.0
            tests.append((a, b, p))
            raw.append(p)
        for (a, b, p), adj in zip(tests, holm(raw)):
            print(" ", a, b, p, adj)

if __name__ == "__main__":
    main()
