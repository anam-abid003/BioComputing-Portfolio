# CML (chronic phase) vs Normal PBMC: Differential Expression Analysis

Exploratory RNA-seq differential expression analysis of chronic myeloid leukemia (chronic phase, CP) versus healthy peripheral blood mononuclear cells (PBMC), using public data from GEO.

## Dataset
- **GEO accession:** [GSE100026](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE100026) (Li et al., *J Adv Res* 2020; PMID 32405436)
- **Original design:** 5 CML-CP, 5 CML blast crisis (BC) and 5 healthy PBMC samples (Illumina NextSeq 500)
- **Data used here:** NCBI-generated raw counts matrix downloaded from GEO. This file contained **8 of the 15 samples**: 3 Normal (GSM2668066-68), 4 CML-CP (GSM2668071-74) and 1 CML-BC (GSM2668077).
- **Comparison analysed:** CML-CP (n = 4) vs Normal (n = 3). The single BC sample was not analysed.

## Methods
- Python in Google Colab (see `notebook.ipynb`)
- Genes kept if they had at least 10 counts in at least 3 samples (16,491 genes tested)
- Differential expression: PyDESeq2 (`~condition`, Wald test, Benjamini-Hochberg adjusted p-values)
- Significance threshold: adjusted p-value < 0.05 and |log2 fold change| >= 1
- Gene symbols added from the NCBI annotation file
- Enrichment analysis with `gseapy` (Enrichr; GO Biological Process 2023, KEGG 2021 Human), run separately on the top 500 up- and top 500 down-regulated genes (ranked by adjusted p-value), using the default Enrichr background

## Results

**Quality control.** PCA of both log-transformed and normalized counts separated Normal and CML-CP samples along PC1 (about 70% of variance). CML-CP samples were more dispersed than Normal samples, and sample GSM2668074 lay furthest from the others. It was retained because of the small sample size.

**Differential expression.** 6,409 genes were significant (3,438 higher and 2,971 lower in CML-CP). Under a stricter threshold (adjusted p < 0.01, |log2FC| >= 2), 3,114 genes remained (1,639 up, 1,475 down).

**Top genes.** Among the most significant genes, those lower in CML-CP included lymphocyte-associated genes (*IL7R*, *IKZF3*, *CARD11*, *TRAC*, *KCNA3*), while higher genes included granulocyte/eosinophil-associated genes (*MS4A3*, *EPX*, *RNASE3*).

**Enrichment (top 500 up and top 500 down genes).** Genes higher in CML-CP were enriched for cell-cycle and mitosis terms (KEGG Cell cycle; mitotic sister chromatid segregation, mitotic cytokinesis, mitotic spindle organization) and for innate immune/antimicrobial terms (defense response to bacterium, innate immune response in mucosa). Genes lower in CML-CP were enriched for T cell receptor signalling, T cell activation, lymphocyte activation, natural killer cell-mediated cytotoxicity and Th17 differentiation. An earlier run on all significant genes (more than 3,000 per direction) gave less specific terms (translation, ribosome, oxidative phosphorylation) and was not used.

| Figure | File |
|---|---|
| PCA (raw log counts) | `results/pca.png` |
| PCA (normalized counts) | `results/pca_normalized.png` |
| Volcano plot | `results/volcano.png` |
| Heatmap of top 30 genes | `results/heatmap.png` |
| Full DE table | `results/CP_vs_Normal_DE_results.csv` |

## Interpretation
The pattern of top genes (lymphoid genes lower, granulocyte-associated genes higher) and of enriched terms (T/NK cell terms lower; cell-cycle and innate immune terms higher) suggests that a large share of the differences reflects **cell-type composition**: CML peripheral blood contains many more myeloid cells than healthy PBMC. The very large number of significant genes is consistent with this. The results therefore describe differences between these sample types and should not be read as CML-specific expression changes within the same cell type.

## Limitations
- Very small sample size (4 vs 3), so all results are exploratory.
- Only 8 of the 15 samples were available in the downloaded counts file; the BC group could not be analysed.
- PBMC are a mixed cell population, so composition differences are likely to drive many results.
- Enrichment used the default Enrichr background (whole genome) rather than the set of genes expressed in this dataset, so enriched terms should be interpreted cautiously. A run with a custom background could not be completed because the Enrichr server returned an error.
- No independent validation.
- Sensitivity check without sample GSM2668074 (3 vs 3): 5,711 genes were significant, and 5,309 of them (93%) were also significant in the 4 vs 3 analysis (83% of the 6,409 genes from the full analysis were recovered), so the overall result does not depend on this one sample.

## How to run
1. Open `notebook.ipynb` in Google Colab.
2. Run the cells from top to bottom. Upload the GEO raw counts file and the NCBI annotation file when asked (both are available from the GEO page via "Download RNA-seq counts").

## Files
- `notebook.ipynb`: full analysis
- `requirements.txt`: package versions
- `results/`: figures and DE table
