# Linking the Public Repository from the Paper and arXiv

Replace the placeholder below after the repository is public:

`https://github.com/MohammadAmanlou/PsychoAgent`

## Recommended manuscript wording

```latex
\subsubsection{Data and Code Availability}
Code, scenarios, raw outputs, retrieval traces, de-identified ratings, and analysis scripts are publicly available at \url{https://github.com/MohammadAmanlou/PsychoAgent}. Credentials and rater identities are excluded.
```

This is the preferred location for the repository link. Do not put the URL in the abstract.

## BICA / EasyChair

If the proceedings submission is still editable and has not been editor-locked, update both the LaTeX source and regenerated PDF so the Data and Code Availability statement is identical in both. The existing Supplement upload can remain as an archival snapshot; it does not need to be replaced solely because a GitHub URL was added, unless the conference explicitly asks for a refreshed supplement.

## arXiv

Update the arXiv source so the same Data and Code Availability statement appears in the paper. A short repository URL may also be added to the arXiv Comments field, but the manuscript section is the canonical location.

## After Springer publication

Once a final Springer DOI and volume citation exist, update:

- `README.md`;
- `CITATION.cff`;
- arXiv Journal reference / DOI metadata;
- the GitHub release metadata.
