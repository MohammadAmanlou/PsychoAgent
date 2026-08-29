# Artifact Provenance

The public artifact distinguishes between the final archived study and earlier development snapshots.

## Authoritative final configuration

`data/raw/experiment_manifest.json` records the successful controlled run:

- generator: `gemini-2.5-flash`;
- automatic diagnostic judge: `gemini-2.5-flash-lite`;
- embeddings: `gemini-embedding-2`, 768 dimensions;
- 3 scenarios × 3 variants × 3 seeds = 27 runs;
- 20 retrieved memories per architecture.

The cleaned implementation in `code/psychoagent_bica_experiment.py` matches this archived manifest.

## Older snapshots

Earlier uploaded scripts and notebooks are preserved under `legacy/`. Some contain earlier model identifiers or pilot-era human-evaluation helpers. They are included for provenance only and must not be mixed with the final analysis pipeline.
