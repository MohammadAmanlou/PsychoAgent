"""Scenario-level retrieval analysis used in the paper.

Retrieval is deterministic before generation; therefore decoding seeds are not
independent retrieval observations. The script collapses duplicate seed-level
values and uses the three scenarios as paired blocks.
"""
from pathlib import Path
import itertools
import numpy as np
import pandas as pd
from scipy import stats

ROOT = Path(__file__).resolve().parents[1]
RUNS = ROOT / "data" / "raw" / "run_summary.csv"
VARIANTS = ["full", "semantic_affective", "single_memory_rag"]
METRICS = ["critical_retrieval_rate", "mean_retrieved_affective_salience", "mean_retrieved_similarity"]

def exact_friedman(data):
    data = np.asarray(data, dtype=float)
    observed = float(stats.friedmanchisquare(*[data[:, j] for j in range(data.shape[1])]).statistic)
    permutations = list(itertools.permutations(range(data.shape[1])))
    null_stats = []
    for choices in itertools.product(permutations, repeat=data.shape[0]):
        permuted = np.array([data[i, list(choices[i])] for i in range(data.shape[0])])
        null_stats.append(float(stats.friedmanchisquare(*[permuted[:, j] for j in range(permuted.shape[1])]).statistic))
    p = sum(value >= observed - 1e-12 for value in null_stats) / len(null_stats)
    return observed, p

def holm(p_values):
    order = np.argsort(p_values)
    adjusted = np.empty(len(p_values), dtype=float)
    running = 0.0
    for rank, idx in enumerate(order):
        running = max(running, (len(p_values) - rank) * p_values[idx])
        adjusted[idx] = min(1.0, running)
    return adjusted

def main():
    runs = pd.read_csv(RUNS)
    scenario = runs.groupby(["scenario_id", "variant"], as_index=False)[METRICS].mean()
    for metric in METRICS:
        pivot = scenario.pivot(index="scenario_id", columns="variant", values=metric)[VARIANTS]
        q, p = exact_friedman(pivot.values)
        print(f"{metric}: Q={q:.6f}, exact p={p:.6f}")
        tests, raw = [], []
        for a, b in itertools.combinations(VARIANTS, 2):
            result = stats.wilcoxon(pivot[a], pivot[b], zero_method="wilcox", method="exact")
            tests.append((a, b, result.statistic, result.pvalue))
            raw.append(result.pvalue)
        for (a, b, w, p_raw), p_adj in zip(tests, holm(raw)):
            print(f"  {a} vs {b}: W={w:.3f}, p={p_raw:.6f}, Holm={p_adj:.6f}")

if __name__ == "__main__":
    main()
