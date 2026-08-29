# Code Audit and Recovery Summary

This repository was assembled from the project artifacts available during the BICA 2026 submission workflow and from the historical Kaggle `agent-info` notebook copy shared during development.

## Included as authoritative final code

- `code/psychoagent_bica_experiment.py` — cleaned controlled-experiment implementation matching `data/raw/experiment_manifest.json`.
- `code/test_experiment.py` — offline structural retrieval test.
- `analysis/retrieval_analysis_scenario_level.py` — scenario-level retrieval inference.
- `analysis/human_eval_analysis.py` — raw-score five-rater summaries/agreement.
- `analysis/human_eval_zscore_analysis.py` — primary within-rater standardized behavioral analysis.
- `analysis/validate_reported_results.py` — manuscript-facing numerical checks.
- `analysis/run_all_analysis.py` — orchestration wrapper.

## Historical code retained for completeness

- sanitized Kaggle `agent-info` notebook + Python export;
- initial/fixed controlled-experiment notebook versions v0–v4;
- original uploaded experiment/test scripts.

Historical files are under `legacy/` and are explicitly separated because they include older terminology, model identifiers, and/or pilot analysis helpers.

## Security cleanup

The recovered `agent-info` notebook contained hard-coded credential-like strings. These were removed and replaced with environment-based configuration in the public archive. All notebook outputs were cleared. `scripts/secret_scan.py` passes on the prepared repository.

## Data/privacy cleanup

Public human-evaluation data contains only anonymous rater IDs. Private rater identity/mapping files and post-scoring category/comment fields are not included.

## Known unrecovered artifact

A complete authoritative step-level raw log for the illustrative 72-hour longitudinal trace was not present among the recovered files. The repository includes the published trace figures and historical simulation code, and documents this limitation rather than manufacturing missing raw observations.

## Validation status

The prepared repository passes:

- design validation: 3 scenarios × 3 variants × 3 seeds = 27 runs;
- offline retrieval-structure tests;
- repository data-integrity tests;
- all paper-level analysis scripts;
- manuscript-facing numerical validation;
- lightweight credential-pattern scan.
