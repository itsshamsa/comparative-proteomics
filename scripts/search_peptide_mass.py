import csv
import argparse

parser = argparse.ArgumentParser(
    description="Search theoretical peptide masses"
)

parser.add_argument("database")
parser.add_argument("mass", type=float)
parser.add_argument("--ppm", type=float, default=20)

args = parser.parse_args()

print(
    "Protein\tPeptide\tHydroxylations\t"
    "Matched_mz\tError_ppm"
)

with open(args.database) as file:

    reader = csv.DictReader(file, delimiter="\t")

    for row in reader:

        mz = float(row["Modified_mz"])

        error = (mz - args.mass) / args.mass * 1e6

        if abs(error) <= args.ppm:

            print(
                f"{row['Protein']}\t"
                f"{row['Peptide']}\t"
                f"{row['Hydroxylations']}\t"
                f"{mz:.4f}\t"
                f"{error:.2f}"
            )
