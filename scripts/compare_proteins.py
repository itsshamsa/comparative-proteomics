import sys

# Read aligned FASTA sequences
sequences = {}

with open(sys.argv[1]) as file:
    for line in file:
        line = line.strip()

        if not line:
            continue

        if line.startswith(">"):
            name = line[1:].split()[0]
            sequences[name] = ""
        else:
            sequences[name] += line.upper()

# Check that all sequences have equal alignment lengths
lengths = {len(seq) for seq in sequences.values()}

if len(lengths) != 1:
    sys.exit("Error: sequences are not aligned.")

names = list(sequences.keys())
alignment_length = len(sequences[names[0]])

print("Alignment_position\t" + "\t".join(names))

# Compare every alignment position
for i in range(alignment_length):

    residues = [sequences[name][i] for name in names]

    if len(set(residues)) > 1:
        print(str(i + 1) + "\t" + "\t".join(residues))
