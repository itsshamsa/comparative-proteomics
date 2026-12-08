import csv
import sys

CAM = 57.021464

print(
    "Protein\tStart\tEnd\tPeptide\t"
    "Cysteine_count\tOriginal_mz\tModified_mz"
)

with open(sys.argv[1]) as file:

    reader = csv.DictReader(file, delimiter="\t")

    for row in reader:

        peptide = row["Peptide"]

        cysteines = peptide.count("C")

        original_mz = float(row["MH_plus"])

        modified_mz = original_mz + cysteines * CAM

        print(
            f"{row['Protein']}\t"
            f"{row['Start']}\t"
            f"{row['End']}\t"
            f"{peptide}\t"
            f"{cysteines}\t"
            f"{original_mz:.4f}\t"
            f"{modified_mz:.4f}"
        )
