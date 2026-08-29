# Reproducibility Notes

1. **No API keys are included.** Set `GEMINI_API_KEY` in the environment if you
   intentionally rerun hosted-model generation.
2. **Model drift is possible.** The raw successful outputs used in the paper are
   archived, so all statistical analyses can be reproduced without calling any API.
3. **Retrieval seeds are not independent observations.** Use
   `analysis/retrieval_analysis_scenario_level.py` for paper-level retrieval
   inference.
4. **Human evaluation uses five raters.** The final manuscript analysis is in
   `analysis/human_eval_zscore_analysis.py`; the raw-score reliability/descriptives
   are in `analysis/human_eval_analysis.py`.
5. The automatic judge fields in `run_summary.csv` are diagnostic only and are
   not the final human evidence reported as the primary behavioral evaluation.
6. The three-day longitudinal trace is illustrative, not a separate powered
   inferential experiment.
