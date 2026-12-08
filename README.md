# BioComputing Portfolio: Bioinformatics Practice Projects

Independent projects documenting my transition from wet-lab biotechnology into bioinformatics: sequence analysis, protein characterization, structure visualization, and phylogenetics.

---

## 📄 Related Publication

**Preprint (not peer-reviewed):** *AI/ML Applications in Blood Cancer (Leukemia) Diagnosis*
Zenodo — DOI: [10.5281/zenodo.22299904](https://doi.org/10.5281/zenodo.22299904)

---

## 🧬 Project 1: DNA Sequence Analyzer

A simple Python tool that analyzes a DNA sequence and reports its base composition, GC content, and validity.

**Folder:** [`dna-sequence-analyzer/`](./dna-sequence-analyzer)

- Counts each base (A, T, G, C)
- Calculates GC content (%)
- Validates that the sequence contains only valid DNA bases, flagging unexpected characters

### How to run
```bash
python dna-sequence-analyzer/dna_analyzer.py
```

---

## 🧪 Project 2: Physicochemical Analysis of Human Insulin

**Tool used:** Biopython (`Bio.SeqUtils.ProtParam`), same algorithm as ExPASy ProtParam
**Source:** UniProtKB P01308 (INS_HUMAN, *Homo sapiens*; RefSeq NP_000198.1)

### Key Results

| Sequence | Length (aa) | MW (Da) | Theoretical pI | Instability index | GRAVY |
|---|---|---|---|---|---|
| Preproinsulin (1–110) | 110 | 11,980.79 | 5.22 | 40.33 | 0.193 |
| B chain (25–54) | 30 | 3,429.92 | 6.90 | 9.85 | 0.220 |
| A chain (90–110) | 21 | 2,383.70 | 4.05 | 22.54 | 0.214 |

![Instability index of human insulin sequences](./protein-analysis/instability_index.png)

*Figure: Instability index of preproinsulin and the mature A and B chains (dashed line = ProtParam threshold of 40).*

### Interpretation
Human insulin is synthesized as a 110-aa preproinsulin and processed into a mature hormone made of a 21-aa A chain and a 30-aa B chain linked by disulfide bonds (UniProt P01308). The full-length precursor has a pI of 5.22 and a slightly positive GRAVY value, which is partly influenced by its hydrophobic signal peptide. Its instability index (40.33) lies right at the ProtParam threshold of 40, so it is borderline. The individual A and B chains have low instability indices (22.54 and 9.85). Because insulin is a small, disulfide-stabilised peptide hormone, these in-silico values are only a rough guide and do not predict its in vivo stability.

### Summary Statement
*"Analyzed the physicochemical properties of human preproinsulin (UniProt P01308, 110 aa, 11.98 kDa) and its mature A and B chains using Biopython's ProtParam module, and interpreted the results in the context of insulin's processing and disulfide-bonded structure."*

### How to run
```bash
pip install -r requirements.txt
python protein-analysis/protparam_insulin.py
```

---

## 🧫 Project 3: 3D Structure Visualization of Human Insulin

**Tool used:** RCSB PDB Mol* (WebGL) 3D Viewer | **PDB ID:** 4EYD | **Organism:** *Homo sapiens*

![Human Insulin 3D Structure](./insulin_3d_structure.jpg)

*Figure: Cartoon representation of human insulin (PDB ID: 4EYD; X-ray, 1.47 Å) rendered in Mol\*.*

### Summary Statement
*"Visualized the 3D structure of human insulin (PDB ID: 4EYD) using the RCSB PDB Mol\* viewer, examining its chain organization."*

---

## 🩸 Project 4: Multiple Sequence Alignment & Phylogenetic Analysis of BCR-ABL1 Fusion Variants

**Tool used:** Clustal Omega (EMBL-EBI)

**Sequences analyzed (NCBI Nucleotide):** HQ622706.1 (e8a2), AM886138.1 (e13a3), AM491362.1 (e6a2), AM491361.1 (e1a3) — all *Homo sapiens* BCR-ABL1 fusion transcripts associated with leukemia

### Alignment Findings
The four BCR-ABL1 fusion variants showed substantial sequence divergence in their 5' regions, reflecting different BCR gene breakpoints (e1, e6, e8, e13). However, a conserved region was identified at the ABL1-derived 3' end of the transcripts, consistent with the shared ABL1 exon sequence retained across all fusion types.

![Exploratory phylogenetic tree of four BCR-ABL1 fusion variants](./bcr_abl1_phylogenetic_tree.jpg)

*Figure: Exploratory tree of four BCR-ABL1 fusion transcripts (whole transcripts; see interpretation), generated using Clustal Omega. Branch lengths mainly reflect differences in sequence length and alignment, not clinical relatedness.*

### Interpretation
This analysis is exploratory. The 5' regions of the four transcripts derive from different BCR exons and are not homologous, so the whole-transcript tree mainly reflects differences in sequence length and alignment gaps. No clinical conclusion is drawn. A conserved ABL1-derived 3' region was observed across all variants. A more rigorous analysis would align only this conserved ABL1 region.

### Summary Statement
*"Performed an exploratory multiple sequence alignment and phylogenetic analysis of four BCR-ABL1 fusion transcript variants (e1a3, e6a2, e8a2, e13a3) using Clustal Omega, and identified a conserved ABL1-derived 3' region across all variants."*

---

## 🧬 Project 5: Differential Expression Analysis of CML (Chronic Phase) vs Normal PBMC

**Folder:** [`cml-rnaseq-analysis/`](./cml-rnaseq-analysis)
**Data:** GEO [GSE100026](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE100026), raw counts (4 CML chronic-phase vs 3 Normal PBMC samples available in the downloaded file)
**Tools:** Python (pandas, PyDESeq2, scikit-learn, seaborn, gseapy) in Google Colab

Exploratory RNA-seq analysis: filtering, PCA, differential expression (PyDESeq2), volcano plot, heatmap and pathway enrichment, with a sensitivity check and a discussion of limitations. Lymphocyte-associated genes were lower and granulocyte-associated genes higher in CML-CP, suggesting that cell-type composition accounts for a large part of the signal.
![PCA of CML-CP vs Normal PBMC samples](./cml-rnaseq-analysis/results/pca_normalized.png)

*Figure: PCA of normalized counts, CML chronic-phase vs normal PBMC samples.*

![Volcano plot of differentially expressed genes](./cml-rnaseq-analysis/results/volcano.png)

*Figure: Volcano plot of differential expression (PyDESeq2), CML-CP vs Normal PBMC.*

### Summary Statement
*"Performed an exploratory differential expression analysis of public CML chronic-phase vs healthy PBMC RNA-seq data (GEO GSE100026; 4 vs 3 samples) using PyDESeq2, including QC by PCA, a sensitivity analysis, enrichment analysis, and discussion of cell-composition confounding."*

---

## 🛠 Technical Skills Demonstrated

- **Programming:** Python (sequence validation, base counting, GC content), Biopython (protein property analysis), pandas, PyDESeq2, scikit-learn, seaborn, gseapy
- **Web Tools:** RCSB Mol*, Clustal Omega (EMBL-EBI)
- **Concepts:** Sequence analysis, physicochemical protein profiling, structure visualization, multiple sequence alignment, RNA-seq differential expression, pathway enrichment

---
*Developed independently by Anam Abid — BS Biotechnology, Virtual University of Pakistan.*
