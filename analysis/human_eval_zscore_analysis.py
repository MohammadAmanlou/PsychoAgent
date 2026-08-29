"""Reproduce the within-rater standardized human-evaluation analysis.

Each of five raters scored all 27 outputs on five 1--5 criteria.  To reduce
rater-specific endpoint and scale-use effects, each criterion is standardized
within each rater across all 27 outputs (all three architectures pooled).
The script then averages the five standardized ratings for each output and
compares architectures across nine paired scenario--seed blocks.
"""
from __future__ import annotations

import itertools
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "human" / "human_evaluation_merged_clean.csv"
OUT = ROOT / "data" / "derived"
CRITERIA = [
    "persona_consistency",
    "memory_grounding",
    "conflict_sensitivity",
    "response_naturalness",
    "action_appropriateness",
]
VARIANTS = ["full", "semantic_affective", "single_memory_rag"]


def holm_adjust(p_values: list[float]) -> np.ndarray:
    """Holm step-down family-wise-error correction."""
    values = np.asarray(p_values, dtype=float)
    order = np.argsort(values)
    adjusted = np.empty(len(values), dtype=float)
    running = 0.0
    for rank, index in enumerate(order):
        running = max(running, (len(values) - rank) * values[index])
        adjusted[index] = min(1.0, running)
    return adjusted


def main() -> None:
    df = pd.read_csv(DATA)

    # Population SD is used here because each transformation covers the full
    # set of 27 items rated by that rater, rather than a sample of those items.
    for rater in df["rater_id"].unique():
        mask = df["rater_id"].eq(rater)
        for criterion in CRITERIA:
            values = df.loc[mask, criterion].astype(float)
            sd = values.std(ddof=0)
            df.loc[mask, criterion + "_z"] = (
                (values - values.mean()) / sd if sd > 0 else 0.0
            )

    z_columns = [criterion + "_z" for criterion in CRITERIA]
    df["overall_z"] = df[z_columns].mean(axis=1)
    metrics = z_columns + ["overall_z"]

    output = (
        df.groupby(
            ["run_id", "scenario_id", "variant", "repetition_seed"],
            as_index=False,
        )[metrics]
        .mean()
    )

    summaries: list[dict[str, object]] = []
    for variant in VARIANTS:
        selected = output[output["variant"].eq(variant)]
        for metric in metrics:
            summaries.append(
                {
                    "variant": variant,
                    "metric": metric,
                    "n_outputs": len(selected),
                    "mean": selected[metric].mean(),
                    "sd": selected[metric].std(ddof=1),
                }
            )

    lookup = output.set_index(["scenario_id", "repetition_seed", "variant"])
    blocks = sorted(set(zip(output["scenario_id"], output["repetition_seed"])))
    tests: list[dict[str, object]] = []

    for metric in metrics:
        arrays = {
            variant: [lookup.loc[(scenario, seed, variant), metric]
                      for scenario, seed in blocks]
            for variant in VARIANTS
        }
        friedman = stats.friedmanchisquare(*(arrays[v] for v in VARIANTS))
        tests.append(
            {
                "metric": metric,
                "test": "Friedman chi-square approximation",
                "comparison": "all",
                "statistic": friedman.statistic,
                "p_raw": friedman.pvalue,
                "p_holm": np.nan,
            }
        )

        comparisons = []
        raw_p = []
        for left, right in itertools.combinations(VARIANTS, 2):
            try:
                test = stats.wilcoxon(
                    arrays[left], arrays[right],
                    zero_method="wilcox", alternative="two-sided", method="auto"
                )
                statistic, p_value = test.statistic, test.pvalue
            except ValueError:
                statistic, p_value = 0.0, 1.0
            comparisons.append((left, right, statistic, p_value))
            raw_p.append(float(p_value))

        for (left, right, statistic, p_value), corrected in zip(
            comparisons, holm_adjust(raw_p)
        ):
            tests.append(
                {
                    "metric": metric,
                    "test": "paired Wilcoxon signed-rank",
                    "comparison": f"{left} vs {right}",
                    "statistic": statistic,
                    "p_raw": p_value,
                    "p_holm": corrected,
                }
            )

    pd.DataFrame(summaries).to_csv(
        OUT / "human_evaluation_zscore_summary.csv", index=False
    )
    pd.DataFrame(tests).to_csv(
        OUT / "human_evaluation_zscore_tests.csv", index=False
    )
    df.to_csv(OUT / "human_evaluation_zscored_ratings.csv", index=False)
    output.to_csv(
        OUT / "human_evaluation_zscored_output_means.csv", index=False
    )

    print(pd.DataFrame(summaries).pivot(index="variant", columns="metric", values="mean"))
    print(pd.DataFrame(tests).query("test == 'Friedman chi-square approximation'")[[
        "metric", "statistic", "p_raw"
    ]])


if __name__ == "__main__":
    main()
