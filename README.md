# Comparative Proteomics

## Overview

A prototype bioinformatics workflow for genome-based protein reconstruction, comparative protein analysis and theoretical peptide mass prediction.

The workflow is designed to explore protein sequence diversity and its potential applications in mass spectrometry-based taxonomic identification.

## Workflow

```mermaid
flowchart TD
    A[Reference protein FASTA] --> C[Miniprot]
    B[Genome assembly FASTA] --> C
    C --> D[GFF preprocessing]
    D --> E[Gffread: CDS and protein reconstruction]
    E --> F[Sequence quality control]
    F --> G[MAFFT protein alignment]
    G --> H[Amino acid variation analysis]
    F --> I[In silico tryptic digestion]
    I --> J[Monoisotopic peptide masses]
    J --> K[Modification modelling]
    K --> L[Theoretical peptide reference database]
    H --> M[Scientific visualization]
    J --> M
    L --> N[Peptide mass searching]
```

## Dependencies

- Bash
- Python 3
- Miniprot
- Gffread
- MAFFT
- SeqKit

The Python scripts use standard library modules and do not require additional Python packages.

## Usage

```bash
bash run_pipeline.sh REFERENCE GENOME OUTPUT THREADS MODIFICATION
```

Example:

```bash
bash run_pipeline.sh reference.faa genome.fasta output 4 hydroxylation
```

Available modification models:

- `none`
- `hydroxylation`
- `carbamidomethylation`

## Output

The pipeline generates:

- Protein-to-genome alignments in GFF format.
- Predicted coding and protein sequences in FASTA format.
- Sequence quality control statistics.
- Multiple protein sequence alignments.
- Variable amino acid positions.
- Theoretical tryptic peptide sequences and masses.
- Modified peptide masses, when requested.
- Execution logs.

## Peptide mass searching

```bash
python3 scripts/search_peptide_mass.py database.tsv 1576.8078 --ppm 20
```

The mass-search script currently supports the hydroxylation output format.

## Applications

- Comparative genomics and proteomics.
- Protein sequence diversity analysis.
- Exploration of candidate taxonomic peptide markers.
- Development of theoretical peptide reference resources.
- Investigation of interspecific and intraspecific protein variation.

## Testing

The workflow was successfully tested on a genomic region containing KRT31. The automated analysis reproduced the expected protein length and amino acid substitutions obtained through manual analysis.

## Limitations

This workflow is an exploratory prototype, not a validated species identification pipeline.

- Predicted protein orthology requires independent validation.
- Digestion assumes zero missed cleavages.
- Hydroxylation modelling does not predict site-specific modification probabilities.
- Carbamidomethylation assumes complete cysteine alkylation.
- Protein maturation and processing are not explicitly modelled.
- Peptide specificity depends on reference database completeness.
- Experimental mass spectrometry validation is required.
- Large-scale genome processing and parallelization require further development.

