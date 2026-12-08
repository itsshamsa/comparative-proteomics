#!/usr/bin/env bash

set -euo pipefail

usage() {
    echo "Usage:"
    echo "  bash run_pipeline.sh REFERENCE GENOME OUTPUT [THREADS] [MODIFICATION]"
    echo ""
    echo "Arguments:"
    echo "  REFERENCE     Reference protein FASTA"
    echo "  GENOME        Genome FASTA"
    echo "  OUTPUT        Output directory"
    echo "  THREADS       Number of threads (default: 4)"
    echo "  MODIFICATION  none, hydroxylation or carbamidomethylation"
}

if [[ "${1:-}" == "--help" ]]; then
    usage
    exit 0
fi

if [[ $# -lt 3 || $# -gt 5 ]]; then
    usage
    exit 1
fi

REFERENCE="$1"
GENOME="$2"
OUTPUT="$3"
THREADS="${4:-4}"
MODIFICATION="${5:-none}"

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# Validate input files
for FILE in "$REFERENCE" "$GENOME"; do
    if [[ ! -s "$FILE" ]]; then
        echo "Error: Missing or empty input: $FILE" >&2
        exit 1
    fi
done

if [[ ! "$THREADS" =~ ^[1-9][0-9]*$ ]]; then
    echo "Error: THREADS must be a positive integer" >&2
    exit 1
fi

case "$MODIFICATION" in
    none|hydroxylation|carbamidomethylation) ;;
    *)
        echo "Error: Unknown modification model" >&2
        exit 1
        ;;
esac

# Check dependencies
for TOOL in miniprot gffread mafft seqkit python3; do
    if ! command -v "$TOOL" >/dev/null 2>&1; then
        echo "Error: $TOOL is not installed" >&2
        exit 1
    fi
done

# Protect existing results
if [[ -e "$OUTPUT" ]]; then
    echo "Error: Output directory already exists" >&2
    exit 1
fi

mkdir -p "$OUTPUT"/{alignments,proteins,results,logs}

exec > >(tee "$OUTPUT/logs/pipeline.log") 2>&1

echo "Analysis started: $(date)"
echo "Reference: $REFERENCE"
echo "Genome: $GENOME"
echo "Threads: $THREADS"
echo "Modification: $MODIFICATION"

# Step 1: Protein-to-genome alignment
echo "[1/7] Miniprot alignment"

miniprot -t "$THREADS" --gff \
    "$GENOME" "$REFERENCE" \
    > "$OUTPUT/alignments/predictions.gff"

# Step 2: Clean GFF
echo "[2/7] GFF preprocessing"

grep -v '^##PAF' \
    "$OUTPUT/alignments/predictions.gff" \
    > "$OUTPUT/alignments/predictions_clean.gff"

# Step 3: Extract CDS and proteins
echo "[3/7] Protein reconstruction"

gffread "$OUTPUT/alignments/predictions_clean.gff" \
    -g "$GENOME" \
    -x "$OUTPUT/proteins/predicted_CDS.fna" \
    -y "$OUTPUT/proteins/predicted_proteins.faa"

if [[ ! -s "$OUTPUT/proteins/predicted_proteins.faa" ]]; then
    echo "Error: No predicted proteins" >&2
    exit 1
fi

# Step 4: Basic quality control
echo "[4/7] Quality control"

seqkit stats \
    "$OUTPUT/proteins/predicted_CDS.fna" \
    "$OUTPUT/proteins/predicted_proteins.faa" \
    > "$OUTPUT/results/sequence_stats.tsv"

seqkit grep -s -r -p '[^ACDEFGHIKLMNPQRSTVWYacdefghiklmnpqrstvwy]' \
    "$OUTPUT/proteins/predicted_proteins.faa" \
    > "$OUTPUT/results/flagged_proteins.faa"

if [[ -s "$OUTPUT/results/flagged_proteins.faa" ]]; then
    echo "Error: Nonstandard residues detected. Review flagged proteins." >&2
    exit 1
fi

# Step 5: Multiple sequence alignment
echo "[5/7] Multiple sequence alignment"

cat "$REFERENCE" \
    "$OUTPUT/proteins/predicted_proteins.faa" \
    > "$OUTPUT/proteins/combined.faa"

mafft --auto --thread "$THREADS" \
    "$OUTPUT/proteins/combined.faa" \
    > "$OUTPUT/alignments/protein_MSA.faa"

python3 "$SCRIPT_DIR/scripts/compare_proteins.py" \
    "$OUTPUT/alignments/protein_MSA.faa" \
    > "$OUTPUT/results/amino_acid_differences.tsv"

# Step 6: Digestion and mass calculation
echo "[6/7] In silico digestion"

python3 "$SCRIPT_DIR/scripts/digest_proteins.py" \
    "$OUTPUT/proteins/combined.faa" \
    > "$OUTPUT/results/peptides.tsv"

# Step 7: Optional modification modelling
echo "[7/7] Modification modelling"

case "$MODIFICATION" in
    hydroxylation)
        python3 "$SCRIPT_DIR/scripts/hydroxyproline_masses.py" \
            "$OUTPUT/results/peptides.tsv" \
            > "$OUTPUT/results/modified_peptides.tsv"
        ;;

    carbamidomethylation)
        python3 "$SCRIPT_DIR/scripts/carbamidomethylation.py" \
            "$OUTPUT/results/peptides.tsv" \
            > "$OUTPUT/results/modified_peptides.tsv"
        ;;

    none)
        echo "No modification model selected"
        ;;
esac

echo "Analysis completed: $(date)"
echo "Results saved in: $OUTPUT"
