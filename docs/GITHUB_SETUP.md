# GitHub Repository Setup

Recommended repository name: `PsychoAgent`

Suggested description:

> Code, de-identified data, and reproducibility artifacts for PsychoAgent: affect-sensitive, conflict-aware memory in LLM agents (BICA 2026).

Suggested topics:

`llm-agents`, `cognitive-architecture`, `affective-computing`, `rag`, `memory`, `interpretability`, `human-evaluation`, `bica-2026`

## Publish from the GitHub website

1. Create a new empty repository.
2. Do **not** auto-create a README, `.gitignore`, or license if you plan to upload this prepared folder as-is.
3. Upload the contents of this repository folder, preserving directories.
4. Choose a software license before public release if desired.
5. After the repository has its final public URL, replace `https://github.com/OWNER/PsychoAgent` in `CITATION.cff` and `docs/PUBLICATION_LINKING.md`.
6. Run `python scripts/secret_scan.py` before the final push.

## Publish from Git

```bash
git init
git add .
git commit -m "Initial public release: PsychoAgent BICA 2026 artifact"
git branch -M main
git remote add origin https://github.com/OWNER/PsychoAgent.git
git push -u origin main
```

Create a release such as `v1.0.0` after validation. A release can later be archived with a research artifact service such as Zenodo to obtain a persistent DOI.
