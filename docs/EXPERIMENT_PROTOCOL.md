# Final Controlled Comparison Protocol

## Study design

The controlled comparison contains:

- 3 independent conflict scenarios:
  1. family financial conflict (Sara),
  2. workplace criticism and idea appropriation (Emily),
  3. friendship betrayal (Maya);
- 3 architecture variants:
  - `full`,
  - `semantic_affective`,
  - `single_memory_rag`;
- 3 generation seeds: `101`, `202`, `303`.

This yields 27 generated outputs. Each architecture receives exactly 20 retrieved
memories per run.

## Architecture variants

### Full PsychoAgent

- top-10 factual/conscious memories by semantic similarity;
- top-30 affective memories by semantic relevance;
- within that top-30 pool, select the top-10 by affective salience.

### Semantic-affective ablation

- top-10 factual/conscious memories by semantic similarity;
- top-10 affective memories by semantic similarity;
- no salience re-ranking.

### Single-memory RAG baseline

- merge factual and affective banks;
- retrieve the top-20 items by semantic similarity.

## Models and generation settings

The archived successful run used the configuration stored in
`data/raw/experiment_manifest.json`:

- generator: `gemini-2.5-flash`;
- diagnostic automatic judge: `gemini-2.5-flash-lite`;
- embeddings: `gemini-embedding-2`, 768 dimensions;
- generation temperature: 0.70;
- judge temperature: 0.0;
- thinking budget: 0;
- seeds: 101, 202, 303.

Hosted model behavior can change over time. For this reason, all successful raw
outputs and retrieval traces used in the manuscript are included in this package.

## Retrieval outcomes

- critical-memory retrieval rate;
- mean retrieved affective salience;
- mean semantic similarity.

Critical memories were labeled before generation and hidden from the generator,
automatic judge, and human raters.

### Statistical unit for retrieval

Retrieval is deterministic for a fixed scenario and variant. Therefore the three
generation seeds are *not* treated as independent retrieval observations. The
three scenarios are the independent paired blocks.

The paper reports:

- an exact Friedman permutation test over the 3 scenarios and 3 variants;
- all `6^3 = 216` within-scenario label permutations;
- exact two-sided paired Wilcoxon signed-rank tests;
- Holm correction across the three pairwise comparisons for each retrieval metric.

## Human evaluation

Five independent raters scored all 27 outputs on five 1-5 criteria:

- persona consistency;
- memory grounding;
- conflict sensitivity;
- response naturalness;
- action appropriateness.

Each rater received a separately randomized order with rater-specific identifiers.
Architecture labels were hidden during scoring. Category labels visible in later
archived spreadsheets were added only after scoring and were removed before
analysis. Optional comments were also added after scoring and are excluded from
all analyses.

The de-identified merged rating table contains 135 rows
(5 raters x 27 outputs).

### Standardized human analysis

Because scores were concentrated near the top of the 1-5 scale, each criterion
was standardized within each rater across that rater's full set of 27 ratings.
The five standardized ratings were then averaged per output.

Architecture comparisons use 9 paired scenario-seed blocks:

- Friedman test across the three architectures;
- paired two-sided Wilcoxon signed-rank tests;
- Holm correction across the three pairwise comparisons.

## Reliability

The package also reproduces ordinal Krippendorff alpha and descriptive pairwise
agreement for the raw 1-5 human scores.

## Longitudinal trace

The three-day family trace and dream-like images are illustrative rather than an
independent inferential experiment. The corresponding images and Supplementary
Material S1 are included, but no statistical claim depends on those images.
