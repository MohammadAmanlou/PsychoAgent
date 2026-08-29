"""Check that archived data reproduce the key manuscript-facing numbers."""
from __future__ import annotations
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RUNS = pd.read_csv(ROOT / "data" / "raw" / "run_summary.csv")
ZSUM = pd.read_csv(ROOT / "data" / "derived" / "human_evaluation_zscore_summary.csv")
ZTEST = pd.read_csv(ROOT / "data" / "derived" / "human_evaluation_zscore_tests.csv")
RTEST = pd.read_csv(ROOT / "data" / "derived" / "retrieval_scenario_level_tests.csv")

def close(actual: float, expected: float, tol: float = 5e-4) -> None:
    if not np.isclose(actual, expected, atol=tol, rtol=0):
        raise AssertionError(f"{actual} != expected {expected} within {tol}")

def main() -> None:
    # Retrieval means use the three independent scenario-variant combinations.
    unique = RUNS.drop_duplicates(["scenario_id", "variant"])
    means = unique.groupby("variant")[[
        "critical_retrieval_rate",
        "mean_retrieved_affective_salience",
        "mean_retrieved_similarity",
    ]].mean()

    close(means.loc["full", "critical_retrieval_rate"], 0.9333333333)
    close(means.loc["semantic_affective", "critical_retrieval_rate"], 0.5000000000)
    close(means.loc["single_memory_rag", "critical_retrieval_rate"], 0.6666666667)

    close(means.loc["full", "mean_retrieved_affective_salience"], 0.9016666667)
    close(means.loc["semantic_affective", "mean_retrieved_affective_salience"], 0.7886666667)
    close(means.loc["single_memory_rag", "mean_retrieved_affective_salience"], 0.7923107443)

    close(means.loc["full", "mean_retrieved_similarity"], 0.7179496877)
    close(means.loc["semantic_affective", "mean_retrieved_similarity"], 0.7294017645)
    close(means.loc["single_memory_rag", "mean_retrieved_similarity"], 0.7337079381)

    # Exact scenario-level retrieval tests.
    for metric, expected_p in [
        ("critical_retrieval_rate", 0.0277777778),
        ("mean_retrieved_affective_salience", 0.1944444444),
        ("mean_retrieved_similarity", 0.0277777778),
    ]:
        row = RTEST[RTEST["metric"].eq(metric)].iloc[0]
        close(float(row["omnibus_exact_p"]), expected_p, 1e-8)

    # Human standardized overall means.
    overall = ZSUM[ZSUM["metric"].eq("overall_z")].set_index("variant")
    close(float(overall.loc["full", "mean"]), 0.2209643668)
    close(float(overall.loc["semantic_affective", "mean"]), -0.0893621910)
    close(float(overall.loc["single_memory_rag", "mean"]), -0.1316021758)

    overall_test = ZTEST[
        ZTEST["metric"].eq("overall_z")
        & ZTEST["test"].eq("Friedman chi-square approximation")
    ].iloc[0]
    close(float(overall_test["p_raw"]), 0.1211033324, 1e-8)

    print("All manuscript-facing numerical checks passed.")

if __name__ == "__main__":
    main()
