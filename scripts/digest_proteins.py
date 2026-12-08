import sys
import re

# Monoisotopic amino acid residue masses
masses = {
    "A": 71.037114,
    "R": 156.101111,
    "N": 114.042927,
    "D": 115.026943,
    "C": 103.009185,
    "E": 129.042593,
    "Q": 128.058578,
    "G": 57.021464,
    "H": 137.058912,
    "I": 113.084064,
    "L": 113.084064,
    "K": 128.094963,
    "M": 131.040485,
    "F": 147.068414,
    "P": 97.052764,
    "S": 87.032028,
    "T": 101.047679,
    "W": 186.079313,
    "Y": 163.063329,
    "V": 99.068414
}

WATER = 18.010565
PROTON = 1.007276


# Read protein FASTA
def read_fasta(filename):

    sequences = {}

    with open(filename) as file:
        for line in file:
            line = line.strip()

            if not line:
                continue

            if line.startswith(">"):
                name = line[1:].split()[0]
                sequences[name] = ""
            else:
                sequences[name] += line.upper()

    return sequences


# Simulate trypsin digestion
def digest(sequence):

    return re.split(r"(?<=[KR])(?!P)", sequence)


# Calculate neutral peptide mass
def peptide_mass(peptide):

    return sum(masses[aa] for aa in peptide) + WATER


# Main analysis
sequences = read_fasta(sys.argv[1])

print(
    "Protein\tStart\tEnd\tPeptide\t"
    "Length\tNeutral_mass\tMH_plus"
)

for name, sequence in sequences.items():

    start = 1

    for peptide in digest(sequence):

        if not peptide:
            continue

        end = start + len(peptide) - 1

        mass = peptide_mass(peptide)

        mz = mass + PROTON

        print(
            f"{name}\t{start}\t{end}\t"
            f"{peptide}\t{len(peptide)}\t"
            f"{mass:.4f}\t{mz:.4f}"
        )

        start = end + 1
