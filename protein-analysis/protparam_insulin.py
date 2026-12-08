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
import matplotlib.pyplot as plt

names = ["Preproinsulin\n(1-110)", "B chain\n(25-54)", "A chain\n(90-110)"]
values = [40.33, 9.85, 22.54]

plt.figure(figsize=(6, 4))
plt.bar(names, values, color=["#c0504d", "#4f81bd", "#4f81bd"])
plt.axhline(40, color="black", linestyle="--", label="ProtParam threshold (40)")
plt.ylabel("Instability index")
plt.title("Instability index of human insulin sequences")
plt.legend()
plt.tight_layout()
plt.savefig("protein-analysis/instability_index.png", dpi=200)
