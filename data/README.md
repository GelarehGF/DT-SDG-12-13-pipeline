# Data

## Corpus (not included)

The analytical corpus consists of **297 peer-reviewed journal articles** (Q1/Q2),
which are copyrighted and therefore **cannot be redistributed** in this repository.

To reconstruct the corpus:

1. Obtain the source documents listed in `corpus_dois.csv`.
2. Convert each to `.docx`.
3. Place all files in a single folder and point `CORPUS_DIR` (in the master
   notebook) to it.

The PRISMA selection protocol is described in the manuscript (Methods §2.1).

## Derived outputs (included)

Non-copyrighted analytical outputs are shared in `../tables/`:

- `T_sdg_distribution.csv` — SDG12/SDG13 document counts
- `T_metrics.csv` — structural metrics by domain
- `T_communities.csv` — Louvain community composition
- `T_group_x_sdg.csv` — theory-group × SDG cross-tabulation
- `T_counterfactual.csv` — label-permutation counterfactual result

Embeddings (`doc_embeddings.npy`) are regenerated deterministically by the
master notebook from the corpus text and are not committed (see `.gitignore`).
