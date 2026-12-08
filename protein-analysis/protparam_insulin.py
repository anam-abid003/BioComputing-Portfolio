"""Physicochemical analysis of human insulin (UniProt P01308) with Biopython."""
from Bio.SeqUtils.ProtParam import ProteinAnalysis

# Human preproinsulin, UniProtKB P01308 (110 aa)
SEQ = ("MALWMRLLPLLALLALWGPDPAAAFVNQHLCGSHLVEALYLVCGERGFFYTPKTRREAEDLQVGQVELGGGP"
       "GAGSLQPLALEGSLQKRGIVEQCCTSICSLYQLENYCN")

# 1-based, inclusive positions from the UniProt feature table
REGIONS = {
    "Preproinsulin (1-110)": (1, 110),
    "B chain (25-54)": (25, 54),
    "A chain (90-110)": (90, 110),
}

print(f"{'Sequence':<24}{'aa':>4}{'MW (Da)':>11}{'pI':>7}{'Instab.':>9}{'GRAVY':>8}")
for name, (start, end) in REGIONS.items():
    sub = SEQ[start - 1:end]
    a = ProteinAnalysis(sub)
    print(f"{name:<24}{len(sub):>4}{a.molecular_weight():>11.2f}"
          f"{a.isoelectric_point():>7.2f}{a.instability_index():>9.2f}{a.gravy():>8.3f}")
