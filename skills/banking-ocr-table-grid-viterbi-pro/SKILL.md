---
name: banking-ocr-table-grid-viterbi-pro
description: Warped Commercial Register & bank statement table grid recovery specialist using CAT-LTP Viterbi Seam Tracer and Monotone DP column attribution. Use to eliminate cross-column OCR bleed.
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
  - table-ocr
  - viterbi
  - monotone-dp
  - layout-analysis
---

# Banking OCR Table Grid Viterbi Pro

Warped Commercial Register & bank statement table grid recovery specialist using CAT-LTP Viterbi Seam Tracer and Monotone DP column attribution. Use to eliminate cross-column OCR bleed.

## Core Execution Protocol

1. Trace curved, stamped, or skewed table rulings via content-aware Viterbi seam carving and construct planar cell polygons (`<35ms`).
2. Assign OCR word tokens to columns using `O(W log C)` Monotone Dynamic Programming anchored on header labels and vertical projection valleys to eliminate column bleed.
3. Slice tall multi-line cells (`>120px`) cleanly at horizontal projection valleys.

## Zero-Tolerance Guardrails & Runtime Hooks

- **Egyptian Law 151/2020 (PDPL):** Enforced by `pdpl-law151-pii-egress-guard` and `session-memory-zeroize-teardown`. Never transmit raw customer PII (14-digit NIDs, IBANs, balances, CR extracts) to unauthorized external cloud endpoints.
- **14-Digit Egyptian NID:** Enforced by `egyptian-nid-luhn-prohibition-guard`. Validate structurally (`^[23][0-9]{13}$`, valid calendar `YYMMDD`, governorate `01-35, 88`, matched to printed DOB). Never apply Luhn Mod-10 checksums.
- **Evidence & Gate Integrity:** Enforced by `tafqeet-numeric-reconciliation-gate`, `gate-sequence-blocker-enforcer`, and `immutable-audit-ledger-logger`. Never fabricate missing figures (`Not Provided`).
