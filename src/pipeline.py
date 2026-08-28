import argparse
import csv
import json
import re

# mapping terms for MeSH IDs
MESH_MAP = {
    "alzheimer disease": "MESH:D000544",
    "parkinson disease": "MESH:D010300",
    "amyloid beta": "MESH:D000073",
    "tau": "MESH:D013695",
    "apoe": "MESH:D000695"
}

# keywords
disease_terms = ["alzheimer disease", "parkinson disease"]
protein_terms = ["amyloid beta", "tau", "apoe"]


def clean_text(t):
    t = t.lower()
    t = re.sub(r"[^\w\s]", " ", t)
    t = " ".join(t.split())
    return t


def find_entities(txt):
    found = []
    for term in disease_terms + protein_terms:
        if term in txt:
            found.append(term)
    return found


def map_to_mesh(ents):
    mapped = {}
    for e in ents:
        mapped[e] = MESH_MAP.get(e)
    return mapped


def run_pipeline(infile, outfile):
    results = []

    # Windows-friendly encoding
    with open(infile, "r", encoding="latin1") as f:
        reader = csv.DictReader(f, delimiter=",")
        
        # Fix BOM issues
        reader.fieldnames = [name.replace("\ufeff", "") for name in reader.fieldnames]

        for row in reader:
            # Skip blank lines
            if not row.get("abstract"):
                continue

            raw = row.get("abstract", "")
            cleaned = clean_text(raw)
            ents = find_entities(cleaned)
            mesh_ids = map_to_mesh(ents)

            results.append({
                "abstract_id": row.get("id", ""),
                "cleaned_text": cleaned,
                "entities": ents,
                "ontology_mappings": mesh_ids
            })

    with open(outfile, "w", encoding="utf-8") as out:
        json.dump(results, out, indent=2, ensure_ascii=False)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True)
    parser.add_argument("--output", required=True)
    args = parser.parse_args()

    run_pipeline(args.input, args.output)


if __name__ == "__main__":
    main()