import argparse
import csv
import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt

parser = argparse.ArgumentParser(
    description="Compare theoretical peptide masses"
)

parser.add_argument("input")
parser.add_argument("gene")
parser.add_argument("output")

args = parser.parse_args()

peptides = {}

with open(args.input) as file:
    reader = csv.DictReader(file, delimiter="\t")

    for row in reader:
        key = (int(row["Start"]), int(row["End"]))

        peptides.setdefault(key, []).append(
            (row["Protein"], float(row["MH_plus"]))
        )

positions = []
primary_shifts = []
alternate_shifts = []

for (start, end), records in sorted(peptides.items()):

    if len(records) != 3:
        continue

    reference, primary, alternate = [
        record[1] for record in records
    ]

    if len({reference, primary, alternate}) == 1:
        continue

    positions.append(f"{start}-{end}")
    primary_shifts.append(primary - reference)
    alternate_shifts.append(alternate - reference)

fig, ax = plt.subplots(figsize=(10, 5))

x = list(range(len(positions)))
width = 0.32

bars1 = ax.bar(
    [i - width/2 for i in x],
    primary_shifts,
    width,
    label="Primary haplotype",
    color="#2563EB"
)

bars2 = ax.bar(
    [i + width/2 for i in x],
    alternate_shifts,
    width,
    label="Alternate haplotype",
    color="#D97706"
)

ax.bar_label(bars1, fmt="%.2f", padding=4)
ax.bar_label(bars2, fmt="%.2f", padding=4)

ax.axhline(0, color="#64748B", linewidth=1)

ax.set_xticks(x, positions)
ax.set_xlabel("Peptide coordinates (amino acids)")
ax.set_ylabel("Mass difference from reference (Da)")

ax.set_title(
    f"{args.gene} — Theoretical peptide mass variation",
    fontweight="bold"
)

ax.legend(frameon=False)
ax.margins(y=0.25)

ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)

plt.tight_layout()
plt.savefig(args.output, dpi=300, bbox_inches="tight")
plt.close()
