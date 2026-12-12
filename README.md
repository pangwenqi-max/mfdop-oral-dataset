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

## Zenodo / GitHub instructions
1. Create a GitHub repository and push this entire folder.
2. Log in to Zenodo (https://zenodo.org), connect GitHub, and select the repository.
2b. Zenodo mints a DOI on first release; paste that DOI into the paper's Data Availability Statement (currently marked ZENODO_DOI_PLACEHOLDER).
3. The DOI is permanent; each new release may obtain a new version DOI.

## Reproducibility
Run:  python scripts/verify_metrics.py
It validates the manifest, the split counts, and that all reported numbers in results/metrics.json are internally consistent.

DOI placeholder: 10.5281/zenodo.ZENODO_DOI_PLACEHOLDER
License: CC BY 4.0
