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
- Matplotlib (for scientific visualization)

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

## Data Sources

### Reference Proteins

| Species | Gene | UniProt accession |
|---|---|---|
| Homo sapiens | COL1A1 | P02452 |
| Homo sapiens | KRT31 | Q15323 |
| Pan troglodytes | COL1A1 | H2QDE6 |
| Bos taurus | COL1A1 | P02453 |
| Ovis aries | COL1A1 | A0ACI6PMM4 |
| Capra hircus | COL1A1 | A0A452FHU9 |

Reference proteins were retrieved from [UniProt](https://www.uniprot.org/).

### Genome Assemblies

| Species | Assembly | GenBank accession |
|---|---|---|
| Pongo pygmaeus | NHGRI_mPonPyg2-v2.1_pri | GCA_028885625.3 |
| Pongo pygmaeus | NHGRI_mPonPyg2-v2.1_alt | GCA_028885525.2 |

Genome assemblies are available through [NCBI](https://www.ncbi.nlm.nih.gov/datasets/).

## Case Study: Comparative Analysis of Collagen and Keratin

### Protein Reconstruction

| Feature | COL1A1 | KRT31 |
|---|---:|---:|
| Protein length (aa) | 1464 | 416 |
| Predicted CDS segments | 51 | 7 |
| Primary genomic span (bp) | 15999 | 3541 |
| Strand | Forward | Reverse |
| Variable amino acid positions | 3 | 4 |
| Predicted differences between haplotypes | 0 | 1 |
| Theoretical tryptic peptides per protein | 121 | 39 |

### Gene Architecture

![COL1A1 gene architecture](figures/COL1A1_structure.png)

![KRT31 gene architecture](figures/KRT31_structure.png)

Protein-to-genome spliced alignment enabled the reconstruction of multi-exon coding sequences on both forward and reverse genomic strands.

### Comparative Protein Variation

![COL1A1 variation](figures/COL1A1_variation.png)

![KRT31 variation](figures/KRT31_variation.png)

The predicted COL1A1 proteins were identical between the primary and alternate assemblies. KRT31 exhibited a candidate alanine-to-threonine substitution at position 134.

### Theoretical Peptide Mass Variation

![COL1A1 peptide variation](figures/COL1A1_peptide_variation.png)

![KRT31 peptide variation](figures/KRT31_peptide_variation.png)

The candidate KRT31 substitution resulted in a theoretical peptide mass difference of 30.0106 Da.

| Haplotype | Peptide | Theoretical [M+H]+ |
|---|---|---:|
| Primary | LVVQIDNAK | 999.5833 |
| Alternate | LVVQIDNTK | 1029.5939 |

### Modification Modelling

Proline hydroxylation and cysteine carbamidomethylation were modelled to investigate their effects on theoretical peptide masses.

Comparative COL1A1 analysis across six mammalian species identified an example of mass ambiguity between distinct peptide sequences under different hydroxylation states.

These results illustrate the importance of accounting for sequence diversity and peptide modifications in computational reference resources for mass spectrometry-based taxonomic identification.

All results are exploratory computational predictions and require independent biological and experimental validation.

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

