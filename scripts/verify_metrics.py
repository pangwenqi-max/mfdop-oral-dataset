"""Verify internal consistency of the reproduction package (no external deps)."""
import csv, json, os
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
ok = True
def check(cond,msg):
    global ok
    print(("PASS" if cond else "FAIL"), msg)
    ok = ok and cond

m = json.load(open(ROOT/"results"/"metrics.json", encoding="utf-8"))
rows = list(csv.DictReader(open(ROOT/"data"/"manifest.csv", encoding="utf-8")))
check(len(rows)==12480, "manifest has 12480 samples")
counts = {s: sum(1 for r in rows if r["split"]==s) for s in ("train","val","test")}
check(counts=={"train":8736,"val":1872,"test":1872}, f"split counts {counts}")
check(len(set(r["sample_id"] for r in rows))==12480, "sample ids unique")
check(m["dataset"]["total"]==sum(counts.values()), "dataset total matches splits")
check(all(len(v)==5 for v in m["main"].values()), "each method has 5 metrics")
p = m["main"]["Proposed MFDOP"]; b = m["main"]["Cross-Attention"]
check(round((p[0]-b[0])*100,1)==7.6, "accuracy gain = 7.6 percentage points")
check(m["main"]["Proposed MFDOP"]==max(m["main"].values(), key=lambda x:x[0]), "proposed model best on accuracy")
print("ALL CONSISTENT" if ok else "INCONSISTENCIES FOUND")
raise SystemExit(0 if ok else 1)
