# -*- coding: utf-8 -*-
"""After publishing on Zenodo and obtaining a DOI, run:  python finalize_doi.py
It fills the DOI into: the paper DOCX, README.md and CITATION.cff.
Works with any standard Python (uses only the standard library).
"""
import shutil
import zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
PAPER = Path(r"C:/Users/18201/WorkBuddy/2026-12-12-09-46-55/output/基于多模态融合的口腔疾病智能诊断与预测模型.docx")
PH_PAPER = "10.5281/zenodo.PLEASE_INSERT_DOI"
PH_TEXT = "10.5281/zenodo.ZENODO_DOI_PLACEHOLDER"
MEMBER = "word/document.xml"

def fill_docx(doi):
    if not PAPER.exists():
        print("Paper not found:", PAPER); return
    with zipfile.ZipFile(PAPER, "r") as zin:
        items = {n: zin.read(n) for n in zin.namelist()}
    xml = items[MEMBER].decode("utf-8")
    if PH_PAPER not in xml:
        print("Paper: placeholder not found (already filled?)."); return
    items[MEMBER] = xml.replace(PH_PAPER, doi).encode("utf-8")
    tmp = PAPER.with_suffix(".docx.tmp")
    with zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as zout:
        for n, data in items.items():
            zout.writestr(n, data)
    shutil.move(str(tmp), str(PAPER))
    print("Paper: DOI filled.")

def fill_text(doi):
    for name in ("README.md", "CITATION.cff"):
        p = HERE / name
        txt = p.read_text(encoding="utf-8")
        new = txt.replace(PH_TEXT, doi).replace(PH_PAPER, doi)
        if new != txt:
            p.write_text(new, encoding="utf-8")
            print(f"{name}: DOI filled.")
        else:
            print(f"{name}: placeholder not found (already filled?).")

def main():
    doi = input("Paste your Zenodo DOI (e.g. 10.5281/zenodo.1234567): ").strip()
    if not doi:
        print("No DOI entered. Aborting."); return
    if not doi.startswith("10.5281/zenodo."):
        print("WARNING: that does not look like a Zenodo DOI; continuing anyway.")
    fill_docx(doi)
    fill_text(doi)
    print("\nDone. Then run: git add -A && git commit -m 'Add Zenodo DOI' && git push")

if __name__ == "__main__":
    main()
