# Scientific text normalisation and biological terms extraction pipeline

This is a Python-based pipeline for cleaning scientific text, extracting biological entities, and mapping them to ontology identifiers.

It is designed as an example of scientific data engineering work relevant to AI/NLP workflows.

## Project Overview
This project implements a reproducible scientific text‑processing pipeline designed for lightweight ontology‑linked entity extraction. The workflow loads raw scientific abstracts, performs text normalisation, identifies biological terms using curated keyword lists, and maps these entities to MeSH ontology identifiers. The pipeline outputs structured JSON suitable for downstream AI/NLP workflows, data engineering tasks, or integration into larger scientific information‑retrieval systems.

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

## Sample Output
[
  {
    "abstract_id": "PMID12345",
    "cleaned_text": "alzheimer disease is associated with amyloid beta accumulation",
    "entities": [
      "alzheimer disease",
      "amyloid beta"
    ],
    "ontology_mappings": {
      "alzheimer disease": "MESH:D000544",
      "amyloid beta": "MESH:D000073"
    }
  },
  {
    "abstract_id": "PMID12346",
    "cleaned_text": "parkinson disease involves degeneration of dopaminergic neurons",
    "entities": [
      "parkinson disease"
    ],
    "ontology_mappings": {
      "parkinson disease": "MESH:D010300"
    }
  },
  {
    "abstract_id": "PMID12347",
    "cleaned_text": "apoe and tau proteins are studied in dementia research",
    "entities": [
      "tau",
      "apoe"
    ],
    "ontology_mappings": {
      "tau": "MESH:D013695",
      "apoe": "MESH:D000695"
    }
  }
]

Future Improvements
This pipeline is intentionally lightweight, but several extensions could enhance its robustness, scalability, and applicability to real scientific text‑processing workflows:

Integrate spaCy or SciSpaCy NER - Replace keyword‑based entity extraction with biomedical NER models to improve recall and precision for gene, disease, and protein mentions.

Add support for GO and UMLS ontologies - Extend ontology mapping beyond MeSH to include Gene Ontology (GO) terms and UMLS Concept Unique Identifiers (CUIs), enabling richer semantic annotation.

Implement unit tests (pytest) - Add tests for text cleaning, entity extraction, and ontology mapping to ensure reproducibility and maintainability as the pipeline evolves.

Add structured logging - Introduce Python’s logging module to track pipeline execution, flag unexpected input formats, and support debugging in production environments.

Containerise the pipeline with Docker - Provide a Dockerfile to allow users to run the pipeline in a consistent environment, improving portability and simplifying deployment.

Add command‑line argument validation - Improve robustness by validating file paths, checking input formats, and providing clearer error messages.

Support batch processing and parallelisation - Extend the pipeline to handle large corpora efficiently using multiprocessing or job‑queue logic.
