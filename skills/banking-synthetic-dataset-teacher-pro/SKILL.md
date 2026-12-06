---
name: banking-synthetic-dataset-teacher-pro
description: Teacher-student OCR training dataset curator, ground-truth labeler, and hard-negative sample generator for Egyptian banking documents. Use for anonymized Arabic-Indic digit training sets.
version: "5.0.0"
compatibility:
  - claude-code
  - cursor
  - codex-cli
  - github-copilot
  - gemini-cli
  - windsurf
  - cline
  - roo-code
tags:
  - synthetic-data
  - ocr-training
  - hard-negatives
  - ml-data
---

# Banking Synthetic Dataset Teacher Pro

Teacher-student OCR training dataset curator, ground-truth labeler, and hard-negative sample generator for Egyptian banking documents. Use for anonymized Arabic-Indic digit training sets.

## Core Execution Protocol

1. Extract verified ground-truth crops, bounding boxes, and transcription pairs from audited banking documents while stripping/anonymizing real customer PII per Law 151/2020.
2. Generate targeted hard-negative augmentations for high-confusion Arabic-Indic digits (`٢/٣/١`, `٧/٨`, `٠/٥/Noise`, `٥/0/ه`, `٦/٩`) and low-resolution micro-fonts.
3. Package balanced train/validation/benchmark splits with strict CER/EMR release gates.

## Zero-Tolerance Guardrails & Runtime Hooks

- **Egyptian Law 151/2020 (PDPL):** Enforced by `pdpl-law151-pii-egress-guard` and `session-memory-zeroize-teardown`. Never transmit raw customer PII (14-digit NIDs, IBANs, balances, CR extracts) to unauthorized external cloud endpoints.
- **14-Digit Egyptian NID:** Enforced by `egyptian-nid-luhn-prohibition-guard`. Validate structurally (`^[23][0-9]{13}$`, valid calendar `YYMMDD`, governorate `01-35, 88`, matched to printed DOB). Never apply Luhn Mod-10 checksums.
- **Evidence & Gate Integrity:** Enforced by `tafqeet-numeric-reconciliation-gate`, `gate-sequence-blocker-enforcer`, and `immutable-audit-ledger-logger`. Never fabricate missing figures (`Not Provided`).
