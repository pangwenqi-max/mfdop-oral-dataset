"""Preprocessing pipeline for the synthetic OMCD dataset."""
import csv, json, os, random
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent

def load_manifest():
    with open(ROOT/"data"/"manifest.csv", encoding="utf-8") as f:
        return list(csv.DictReader(f))

def load_splits():
    out = {}
    for split in ("train","val","test"):
        with open(ROOT/"splits"/f"{split}.txt", encoding="utf-8") as f:
            out[split] = [x.strip() for x in f if x.strip()]
    return out

def normalise_text(t):
    return " ".join(t.lower().replace("."," .").split())

def produce_records():
    random.seed(20261212)
    rows = load_manifest(); splits = load_splits()
    notes = {r["sample_id"]: r["clinical_text"] for r in csv.DictReader(open(ROOT/"data"/"clinical_notes.csv", encoding="utf-8"))}
    recs = []
    for r in rows:
        recs.append({
            "id": r["sample_id"], "split": r["split"],
            "diagnosis_id": int(r["diagnosis_id"]),
            "risk": float(r["prognosis_risk"]),
            "text": normalise_text(notes.get(r["sample_id"],"")),
            "image": r["image_path"],
        })
    return recs

if __name__ == "__main__":
    recs = produce_records()
    print("records:", len(recs))
    print("split sizes:", {s: sum(1 for r in recs if r["split"]==s) for s in ("train","val","test")})
