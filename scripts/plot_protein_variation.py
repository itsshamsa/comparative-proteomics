import argparse
import csv
import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

parser = argparse.ArgumentParser(
    description="Visualize amino acid variation along a protein"
)

parser.add_argument("input", help="Amino acid differences TSV")
parser.add_argument("protein", help="Protein or gene name")
parser.add_argument("length", type=int, help="Alignment length")
parser.add_argument("output", help="Output figure filename")

args = parser.parse_args()

fig, ax = plt.subplots(figsize=(12, 3.5))

with open(args.input) as file:

    reader = csv.reader(file, delimiter="\t")
    header = next(reader)

    for row in reader:

        position = int(row[0])
        reference, primary, alternate = row[1:4]

        if primary != alternate:
            color = "#D97706"
            level = 0.65
        else:
            color = "#2563EB"
            level = 0.4

        ax.vlines(
            position, 0, level,
            color=color, linewidth=2
        )

        ax.scatter(
            position, level,
            color=color, s=60, zorder=3
        )

        ax.annotate(
            f"{position}: {reference}/{primary}/{alternate}",
            (position, level),
            xytext=(0, 8),
            textcoords="offset points",
            rotation=45,
            ha="left",
            fontsize=9
        )

ax.hlines(
    0, 1, args.length,
    color="#64748B", linewidth=5
)

ax.set_xlim(0, args.length * 1.15)
ax.set_ylim(-0.15, 1.2)

ax.set_xlabel("Amino acid alignment position")
ax.set_title(
    f"{args.protein} — Comparative protein variation",
    fontweight="bold"
)

ax.set_yticks([])

for spine in ["top", "right", "left"]:
    ax.spines[spine].set_visible(False)

legend = [
    Line2D(
        [0], [0], color="#2563EB",
        marker="o",
        label="Shared difference from reference"
    ),
    Line2D(
        [0], [0], color="#D97706",
        marker="o",
        label="Difference between haplotypes"
    )
]

ax.legend(handles=legend, loc="upper left", frameon=False)

plt.tight_layout()
plt.savefig(args.output, dpi=300, bbox_inches="tight")
plt.close()
