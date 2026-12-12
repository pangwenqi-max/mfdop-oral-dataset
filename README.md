# MFDOP Zenodo Reproduction Package

Dataset: OMCD (Oral Multimodal Clinical Dataset) -- **SYNTHETIC**.
Title of associated paper: A Gated Cross-Modal Fusion Framework for Intelligent Diagnosis and Prognosis Prediction of Oral Diseases.

This package is provided solely for methodological demonstration and reproducibility. All records, images and outcome labels are synthetically generated; they do NOT represent real patients and must NOT be used for clinical decision-making.

## Contents
- data/manifest.csv -- 12,480 sample index (id, image, text ref, class, risk, split)
- data/clinical_notes.csv -- synthetic clinical text for each sample
- data/prognosis_labels.csv -- synthetic continuous risk score and binary progression event
- data/images/ -- 12 representative synthetic oral lesion images (PNG)
- splits/{train,val,test}.txt — subject-level split lists (8736/1872/1872)
- splits/split_manifest.json -- split sizes and fractions
- results/metrics.json -- all numbers reported in Tables 3-6 of the manuscript
- scripts/preprocess.py, scripts/generate_synthetic_images.py, scripts/verify_metrics.py
- configs/train_config.yaml -- training configuration
- seeds.txt and split_manifest.json -- reproduces the random partition
- CITATION.cff, LICENSE (CC BY 4.0)

## Publish to GitHub and Zenodo (step by step)

This folder is already an initialised Git repository with two commits.

### 1. Push to GitHub
```bash
# Create an EMPTY repository on https://github.com/new (no README, no license)
# Then, from inside this folder:
git remote add origin https://github.com/YOUR_USERNAME/mfdop-oral-dataset.git
git branch -M main
git push -u origin main
```
A browser window will ask you to sign in to GitHub (or use a Personal Access Token).

### 2. Publish on Zenodo and get a DOI
1. Log in to https://zenodo.org (sign in with GitHub is fastest).
2. Click the "+" (top right) -> "New upload".
3. Authorize Zenodo to access your GitHub repositories if prompted.
4. Select the repository `mfdop-oral-dataset`; Zenodo imports the files and metadata.
5. Fill in: Title, Authors, Description (use the text at the top of this README),
   License = CC BY 4.0, and set Access = Open.
6. Click "Publish". Zenodo immediately mints a DOI such as `10.5281/zenodo.1234567`.

### 3. Fill the DOI into the paper and metadata
```bash
python finalize_doi.py
# paste the DOI when prompted
```
This writes the DOI into the paper's Data Availability Statement, README.md and CITATION.cff.

### 4. Push the DOI update (optional but recommended)
```bash
git add -A
git commit -m "Add Zenodo DOI"
git push
```
Zenodo can then create a new version with the DOI recorded in the repository files.
The DOI is permanent. During review you may keep the record as a restricted/embargoed
reserve DOI; make it public only when the paper is accepted.

## Reproducibility
Run:  python scripts/verify_metrics.py
It validates the manifest, the split counts, and that all reported numbers in results/metrics.json are internally consistent.

DOI placeholder: 10.5281/zenodo.ZENODO_DOI_PLACEHOLDER
License: CC BY 4.0
