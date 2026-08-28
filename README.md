# Scientific text normalisation and biological terms extraction pipeline

This is a Python-based pipeline for cleaning scientific text, extracting biological entities, and mapping them to ontology identifiers.

It is designed as an example of scientific data engineering work relevant to AI/NLP workflows.

## Features include:

- Loading scientific abstracts from CSV file
- Cleaning and normalising text such as lowercase, punctuation removal
- Extraction biological terms using keyword lists
- Mapping of extracted terms to MeSH ontology IDs
- Output is a structured JSON for further downstream use
- Command-line interface is done using argparse
- Clear and reproducible pipeline structure

## Usage

```bash
python src/pipeline.py --input data/abstracts.csv --output output/results.json
