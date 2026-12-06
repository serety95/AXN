---
name: axis-stats-survey-sampling
description: "Survey and dataset sampling for AXIS OCR: document-unit leak-free train/val/test splits, channel and script stratification, intra-document cluster variance inflation (N_eff), and ground-truth vs teacher provenance."
license: MIT
---

# AXIS Survey Sampling (Document Splits & Cluster Variance)

Evolved from `statistics-probability-skills/survey-sampling` for AXIS OCR (`scripts/ml/ground-truth/`, `scripts/ml/eval/`, `banking-ocr-cv-ml-pro`).

## When to Activate

- Splitting OCR corpora into train/validation/test sets for TrOCR/ONNX fine-tuning or distillation.
- Estimating effective sample size when many cells come from a small number of documents, or auditing fixture provenance (`check:cr-gt`, `check:cr-fixture-provenance`).

## Core AXIS Rules

1. **Split by document/entity, never by crop:** Putting two cells from the same PDF or camera capture into train and test leaks scanner MTF, paper background, lighting, and font rendering, inflating accuracy `[proved]`. Keep all crops from one document strictly inside a single split.
2. **Cluster variance inflation ($N_{\text{eff}}$):** 67 cells extracted from 2 Commercial Register scans are **not** 67 independent Bernoulli trials. Account for intra-document correlation $\rho > 0$ via effective sample size $N_{\text{eff}} = N / [1 + (\bar{m}-1)\rho]$ and report document count alongside cell count `[proved]`.
3. **Stratified evaluation coverage:** Stratify benchmarks across document schema (`EGY_NID_V26`, `EGY_CORP_V26`, bank statements, credit cards), capture channel (camera, flatbed scan, digital PDF), and script mix (Arabic-only, Arabic-Indic digits, bilingual BiDi).
4. **Separate human GT from teacher labels:** Track provenance explicitly (`check:cr-gt`, `check:cr-fixture-provenance`); never measure a student model solely against unverified teacher outputs, and keep real customer PII out of bundled repo fixtures (PDPL Law 151/2020).
