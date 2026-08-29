# PsychoAgent

> **Affect-sensitive, conflict-aware memory for LLM agents**  
> Official code, de-identified data, and reproducibility artifacts for **“PsychoAgent: An Affect-Sensitive Cognitive Architecture for Conflict-Aware Memory in LLM Agents.”**

[![arXiv](https://img.shields.io/badge/arXiv-2608.07438-b31b1b.svg)](https://arxiv.org/abs/2608.07438)
![Python](https://img.shields.io/badge/Python-3.12-3776AB.svg)
![BICA 2026](https://img.shields.io/badge/BICA%202026-Accepted-0A7B83.svg)

**Accepted for oral presentation and publication in the BICA 2026 Springer Lecture Notes in Electrical Engineering (LNEE) proceedings.**

<p align="center">
  <img src="figures/architecture_cognitive.png" width="95%" alt="PsychoAgent architecture: factual and affective memory retrieval feeding a conflict-aware executive controller." />
</p>

## Overview

PsychoAgent studies a simple, auditable hypothesis: memory accessibility in an LLM agent should not be driven by semantic similarity alone. The architecture separates factual and affective memory, first filters affective memories by semantic relevance, then re-ranks the relevant candidate set by affective salience before a conflict-aware executive controller generates the response.

The repository contains both the **final controlled experiment used for the BICA 2026 paper** and clearly separated **historical exploratory notebooks**. The historical material is retained for provenance, but it is not the source of the paper's reported quantitative claims.

## Main results

| Metric | Full PsychoAgent | Semantic-only affective | Single-memory RAG |
|---|---:|---:|---:|
| Conflict-critical retrieval rate | **0.933** | 0.500 | 0.667 |
| Mean semantic similarity | 0.718 | 0.729 | 0.734 |
| Human overall score, within-rater standardized | **+0.22 SD** | -0.09 SD | -0.13 SD |

Retrieval inference uses the **three independent scenarios** as the statistical blocks because retrieval occurs before generation and is deterministic for a fixed scenario/variant. Human evaluation uses 27 outputs scored by five blinded raters; the primary paper comparison standardizes each rater within criterion before aggregating. Corrected pairwise human differences are not statistically significant, so the paper does **not** claim behavioral superiority.

## Repository map

```text
PsychoAgent/
├── code/                  # Final controlled experiment and offline structural test
├── analysis/              # Retrieval and five-rater statistical analyses
├── data/
│   ├── raw/               # Successful runs, retrieval traces, scenario snapshot, manifest
│   ├── human/             # De-identified five-rater scores
│   └── derived/           # Reproduced summary tables and tests
├── figures/               # Main and supplementary figures
├── notebooks/             # Clean reproduction and rerun notebooks
├── docs/                  # Protocol, data dictionary, provenance, publication notes
├── supplementary/         # Supplementary Material S1
├── legacy/                # Sanitized historical/exploratory code; not used for final claims
├── scripts/               # Release validation and secret scanning utilities
└── .github/workflows/     # Lightweight CI
```

## Quick reproduction — no API calls

Python 3.12 is recommended.

```bash
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt

python code/psychoagent_bica_experiment.py --validate-only
python code/test_experiment.py
python analysis/run_all_analysis.py
python analysis/validate_reported_results.py
```

The final command should print:

```text
All manuscript-facing numerical checks passed.
```

You can also use `notebooks/01_reproduce_paper.ipynb` for the same no-API reproduction path.

## Fresh hosted-model rerun

A fresh generation run requires Gemini API access:

```bash
export GEMINI_API_KEY="YOUR_KEY"
python code/psychoagent_bica_experiment.py --output-root results
```

PowerShell:

```powershell
$env:GEMINI_API_KEY="YOUR_KEY"
python code/psychoagent_bica_experiment.py --output-root results
```

The archived successful run used the configuration recorded in `data/raw/experiment_manifest.json`, including `gemini-2.5-flash` for generation and `gemini-embedding-2` for embeddings. Hosted-model behavior and service availability can change, so exact future generations are not guaranteed to be byte-identical; the exact analyzed outputs are included under `data/raw/`.

## Experimental design

- **3 scenarios:** family conflict, workplace criticism, friendship betrayal
- **3 variants:** Full PsychoAgent, semantic-only affective ablation, single-memory RAG
- **3 decoding seeds:** 101, 202, 303
- **27 generated outputs** total
- **20-memory context budget** for each architecture
- **5 blinded human raters** × 27 outputs × 5 criteria = 675 ratings

For the Full architecture, factual memories use semantic retrieval; affective memories are semantically preselected to a wider candidate pool and then re-ranked by salience. The matched semantic-affective ablation removes only the salience re-ranking step.

## Human evaluation

The public human-rating file contains anonymous rater IDs only (`R1`–`R5`). Rater identities, private mapping files, and post-hoc category/comment fields are deliberately excluded. See:

- `analysis/human_eval_zscore_analysis.py`
- `docs/HUMAN_EVALUATION_PROVENANCE.txt`
- `data/human/human_evaluation_merged_clean.csv`

## Longitudinal trace

The three-day family trace and dream-like images are **illustrative qualitative artifacts**, not independent controlled evidence. The recovered project artifacts contain the published figures and historical simulation code, but not a complete preserved step-level raw trace sufficient to claim exact regeneration of every longitudinal plotted point. This limitation is documented explicitly in `docs/LONGITUDINAL_TRACE_PROVENANCE.md` rather than reconstructing missing raw data by guesswork.

## Historical Kaggle prototype

The early `agent-info` notebook is retained in sanitized form under `legacy/kaggle/`. It reflects an earlier exploratory architecture and is **not** the final BICA experiment. The public notebook referenced during development is:

- https://www.kaggle.com/code/parhamabedazad/agent-info

The archived copy originally contained hard-coded credentials; all credentials are removed from this repository. Never commit API keys.

## Security

Run before every public release:

```bash
python scripts/secret_scan.py
```

`.env`, local databases, private rater mappings, caches, and API keys are excluded by `.gitignore`.

## Paper and citation

- arXiv: https://arxiv.org/abs/2608.07438
- BICA 2026: accepted for oral presentation and Springer LNEE proceedings publication

A machine-readable citation is provided in `CITATION.cff`.

## License

No software license has been selected on the authors' behalf in this prepared repository. Before making the repository public, choose a software license appropriate for the project (MIT or Apache-2.0 are common choices) and add it as `LICENSE`.

## Reproducibility statement

The goal of this repository is auditability rather than hiding implementation details. It includes the exact successful controlled-run artifacts used in the manuscript, the final analysis pipeline, de-identified human ratings, statistical-unit corrections for deterministic retrieval, and historical code separated from the evidence used for publication.
