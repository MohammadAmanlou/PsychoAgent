# Data Dictionary

## `data/raw/run_summary.csv`

One row per successful generation (`27` rows).

Key columns:

- `run_id`: unique scenario-variant-seed identifier.
- `scenario_id`, `scenario_title`: controlled scenario.
- `variant`: `full`, `semantic_affective`, or `single_memory_rag`.
- `repetition_seed`: generation seed (101, 202, 303).
- `spoken_response`, `action`, `state_summary`: structured model output.
- `stress`, `sadness`, `anger`, `anxiety`, `trust`: generated state fields.
- `referenced_memory_ids`: memory IDs reported as materially reflected in output.
- `persona_consistency`, `memory_grounding`, `conflict_sensitivity`,
  `response_naturalness`, `action_appropriateness`, `rationale`:
  **diagnostic automatic-judge outputs, not the final human evaluation**.
- `mean_retrieved_affective_salience`, `mean_retrieved_similarity`,
  `critical_retrieval_rate`: retrieval diagnostics used in the controlled analysis.

## `data/raw/retrieval_trace.csv`

One row per retrieved memory in each successful run. Each run contains 20 rows.

- `rank_in_prompt`: memory position in the final prompt context.
- `memory_id`, `text`, `memory_type`: memory identity/content.
- `salience`, `valence`: fixed affective annotations.
- `critical`: pre-registered conflict-critical flag.
- `similarity`: semantic similarity used during retrieval.

## `data/raw/scenario_snapshot.json`

Exact personas, situations, beliefs, relationship context, factual memory banks,
affective memory banks, and critical-memory identifiers for the three controlled
scenarios.

## `data/raw/raw_runs_successful.jsonl`

The 27 successful structured raw experiment records, including retrieved context,
agent output, diagnostic automatic judgment, objective metrics, and prompt hashes.
Historical failed API attempts are intentionally excluded because they are not
part of the analyzed dataset.

## `data/raw/experiment_manifest.json`

Software/environment and model configuration recorded for the final successful run.

## `data/human/human_evaluation_merged_clean.csv`

De-identified five-rater data (`135` rows).

- `rater_id`: anonymous identifiers `R1`-`R5`.
- five 1-5 rating columns.
- no free-text comments;
- no architecture labels shown to raters at scoring time beyond the `variant`
  field restored after unblinding for analysis.

## `data/derived/`

Paper-facing derived results, including:

- scenario-level retrieval summaries/tests;
- raw human descriptive/reliability outputs;
- within-rater z-score summaries/tests;
- output-level standardized human means.
