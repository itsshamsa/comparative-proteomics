import csv
import sys

HYDROXYLATION = 15.994915

print(
    "Protein\tStart\tEnd\tPeptide\t"
    "Proline_count\tHydroxylations\tModified_mz"
)

with open(sys.argv[1]) as file:

    reader = csv.DictReader(file, delimiter="\t")

    for row in reader:

        peptide = row["Peptide"]
        original_mz = float(row["MH_plus"])

        proline_count = peptide.count("P")

        for n in range(proline_count + 1):

            modified_mz = original_mz + n * HYDROXYLATION

            print(
                f"{row['Protein']}\t"
                f"{row['Start']}\t"
                f"{row['End']}\t"
                f"{peptide}\t"
                f"{proline_count}\t"
                f"{n}\t"
                f"{modified_mz:.4f}"
            )
