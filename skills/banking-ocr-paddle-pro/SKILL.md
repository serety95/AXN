---
name: banking-ocr-paddle-pro
description: PaddleOCR v4/v5 and script-split Tesseract-WASM (`ara` vs `eng`) recognition pool specialist for bilingual banking OCR. Use for 8px PSM-6 line stacking, 15% Nuqat expansion, and 4x escalation.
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
  - paddleocr
  - tesseract-wasm
  - arabic-ocr
  - ege
---

# Banking OCR Paddle Pro

PaddleOCR v4/v5 and script-split Tesseract-WASM (`ara` vs `eng`) recognition pool specialist for bilingual banking OCR. Use for 8px PSM-6 line stacking, 15% Nuqat expansion, and 4x escalation.

## Core Execution Protocol

1. Isolate Arabic (`ara`) and English (`eng`) worker pools, reset character whitelists between passes, and expand Arabic boxes upward by ~15% for `Nuqat` safety.
2. Stack lines vertically with `8px` gutters (`--psm 6`) and gate `4x` upscaling and `64x64` `--psm 10` probes behind `<82%` confidence or validation failure (`>=90%` target).
3. Keep recognition 100% local in browser workers or air-gapped sidecars.

## Zero-Tolerance Guardrails & Runtime Hooks

- **Egyptian Law 151/2020 (PDPL):** Enforced by `pdpl-law151-pii-egress-guard` and `session-memory-zeroize-teardown`. Never transmit raw customer PII (14-digit NIDs, IBANs, balances, CR extracts) to unauthorized external cloud endpoints.
- **14-Digit Egyptian NID:** Enforced by `egyptian-nid-luhn-prohibition-guard`. Validate structurally (`^[23][0-9]{13}$`, valid calendar `YYMMDD`, governorate `01-35, 88`, matched to printed DOB). Never apply Luhn Mod-10 checksums.
- **Evidence & Gate Integrity:** Enforced by `tafqeet-numeric-reconciliation-gate`, `gate-sequence-blocker-enforcer`, and `immutable-audit-ledger-logger`. Never fabricate missing figures (`Not Provided`).
