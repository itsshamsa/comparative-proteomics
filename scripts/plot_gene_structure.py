import argparse
import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

parser = argparse.ArgumentParser(
    description="Plot predicted gene structures from Miniprot GFF"
)

parser.add_argument("gff")
parser.add_argument("gene")
parser.add_argument("output")

args = parser.parse_args()

genes = {}

with open(args.gff) as file:

    for line in file:

        if line.startswith("#"):
            continue

        fields = line.rstrip().split("\t")

        if len(fields) != 9:
            continue

        feature = fields[2]
        start = int(fields[3])
        end = int(fields[4])
        strand = fields[6]

        attributes = dict(
            item.split("=", 1)
            for item in fields[8].split(";")
            if "=" in item
        )

        if feature == "mRNA":

            gene_id = attributes["ID"]

            genes[gene_id] = {
                "contig": fields[0],
                "start": start,
                "end": end,
                "strand": strand,
                "cds": []
            }

        elif feature == "CDS":

            parent = attributes["Parent"]

            if parent in genes:
                genes[parent]["cds"].append((start, end))

if not genes:
    raise SystemExit("No gene predictions found")

fig, ax = plt.subplots(figsize=(13, 4))

for i, (gene_id, gene) in enumerate(genes.items()):

    y = len(genes) - i
    length = gene["end"] - gene["start"] + 1

    ax.hlines(
        y, 0, length,
        color="#64748B",
        linewidth=1.5
    )

    for start, end in gene["cds"]:

        relative_start = start - gene["start"]
        width = end - start + 1

        ax.add_patch(
            Rectangle(
                (relative_start, y - 0.13),
                width,
                0.26,
                facecolor="#2563EB"
            )
        )

    if gene["strand"] == "+":
        arrow_start, arrow_end = 0, length
    else:
        arrow_start, arrow_end = length, 0

    ax.annotate(
        "",
        xy=(arrow_end, y + 0.25),
        xytext=(arrow_start, y + 0.25),
        arrowprops=dict(
            arrowstyle="->",
            color="#475569"
        )
    )

    ax.text(
        0, y + 0.40,
        f"{gene['contig']} | {len(gene['cds'])} CDS segments"
        f" | {length:,} bp | Strand {gene['strand']}",
        fontsize=10
    )

ax.set_xlim(
    0,
    max(g["end"] - g["start"] + 1
        for g in genes.values()) * 1.03
)

ax.set_ylim(0.5, len(genes) + 0.8)
ax.set_yticks([])
ax.set_xlabel("Relative genomic position (bp)")
ax.set_title(
    f"{args.gene} — Predicted gene architecture",
    fontweight="bold"
)

for spine in ["top", "right", "left"]:
    ax.spines[spine].set_visible(False)

plt.tight_layout()
plt.savefig(args.output, dpi=300, bbox_inches="tight")
plt.close()
