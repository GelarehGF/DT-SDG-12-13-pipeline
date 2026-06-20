# Digital Transformation and SDGs 12–13: A Knowledge-Structure Network Analysis

Computational pipeline and reproducible analysis for the study:

> **Two Autonomous Domains: Digital Transformation Research on Sustainable Production (SDG 12) and Climate Action (SDG 13) as a Weakly-Coupled, Content-Differentiated Knowledge System**
> Farhadian & Saeedi (2026)

This repository models the digital-transformation (DT) × sustainability literature as a structured knowledge system, using transformer-based semantic embedding, cosine-similarity classification across multiple analytical layers, and graph-theoretic network analysis. It is part of a multi-paper series applying a shared framework to specific SDG pairings.

---

## Key findings

- The DT–sustainability literature is **modular** (157-node LCC, 624 edges, modularity Q = 0.540, six communities) and partitions cleanly by SDG domain.
- The two domains are **weakly coupled**: cross-domain edge density (0.015) is under one-third of the full-graph density (0.051).
- **Production (SDG 12)** research is more globally central (eigenvector ratio 1.57); **climate (SDG 13)** research is locally denser and more clustered (internal density 0.116 vs 0.072; clustering 0.425 vs 0.289).
- A label-permutation counterfactual (2,000 iterations) places the observed centrality gap beyond the null (p = 0.016): the SDG distinction is **content-driven**, not a topological artefact.
- Outcome analysis (LLM-assisted content analysis of reported findings) confirms divergence: production → operational/circular/supply-chain outcomes; climate → emissions reduction; adoption and governance shared.

---

## Repository structure

```
.
├── README.md
├── LICENSE
├── requirements.txt
├── .gitignore
├── CITATION.cff
├── notebooks/
│   ├── DTSDG12_13_MASTER_PIPELINE.ipynb   # end-to-end: corpus → embedding → classification → network → tables → figures → counterfactual
│   ├── DTSDG12_13_SIX_FIGURES_v2.ipynb    # alternative figure views (coupling/bridge/density, radar, subgraphs)
│   └── DTSDG12_13_OUTCOME_CLUSTERING_v2.ipynb  # finding-sentence extraction (superseded by LLM typology)
├── src/
│   └── outcome_extraction.py              # LLM-assisted outcome-phrase extraction (Anthropic API)
├── figures/                              # all generated figures (PNG, 300 dpi)
├── tables/                               # all generated tables (CSV)
├── data/
│   ├── README.md                         # data-availability statement + DOI list instructions
│   └── corpus_dois.csv                   # included-document identifiers (fill in)
└── manuscript/
    └── (manuscript .docx — optional, not tracked by default)
```

---

## Reproducing the analysis

### 1. Environment

```bash
python -m venv venv && source venv/bin/activate   # Python 3.9+
pip install -r requirements.txt
```

### 2. Corpus

The corpus comprises **copyrighted journal articles** and cannot be redistributed. To reconstruct it:

1. Obtain the documents listed in `data/corpus_dois.csv`.
2. Convert each to `.docx` and place them in a single folder.
3. Set `CORPUS_DIR` in the master notebook to that folder.

### 3. Run the pipeline

Open `notebooks/DTSDG12_13_MASTER_PIPELINE.ipynb`, edit the three config values in Section 0 (`CORPUS_DIR`, `RESULT_PATH`, and the PRISMA screening numbers), and run top to bottom. It produces all embeddings, classifications, network metrics, tables, and figures with fixed random seeds.

### 4. Outcome typology (optional)

The outcome themes were derived via LLM-assisted content analysis. To reproduce:

```bash
export ANTHROPIC_API_KEY=sk-ant-...
python src/outcome_extraction.py --input <df_documents.csv> --output tables/paper_outcomes_final.csv
```

---

## Validation

Classification reliability was assessed against independent manual coding (Cohen's κ):

| Layer | κ | Use |
|-------|-----|-----|
| SDG domain | 0.44–0.58 (moderate) | carries the structural argument |
| Theory (4-group) | ≈ 0.37 (fair) | descriptive only |
| Outcome (fixed anchors) | ≈ 0 | replaced by LLM typology, descriptive |

Structural claims rest only on the validated SDG layer. Theory and outcome layers are reported descriptively.

---

## Citation

If you use this code or data, please cite the paper (see `CITATION.cff`).

## License

Code released under the MIT License (see `LICENSE`). The underlying corpus is not included and remains subject to publishers' copyright.

## Generative AI statement

A large language model was used (1) as an analytical instrument for outcome-phrase extraction and (2) as a drafting aid. It was not used to generate or alter empirical data; all numerical results derive from the computational pipeline. The authors verified all model-assisted content.
