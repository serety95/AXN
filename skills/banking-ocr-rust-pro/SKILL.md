---
name: banking-ocr-rust-pro
description: Rust/WASM SIMD128 and zero-copy SharedArrayBuffer kernel specialist for local-first banking OCR (`#![no_std]`). Use for 3-symbol opaque C-ABIs, Van Herk morphology, Viterbi seams, and volatile wiping.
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
  - rust
  - wasm
  - simd128
  - sharedarraybuffer
---

# Banking OCR Rust Pro

Rust/WASM SIMD128 and zero-copy SharedArrayBuffer kernel specialist for local-first banking OCR (`#![no_std]`). Use for 3-symbol opaque C-ABIs, Van Herk morphology, Viterbi seams, and volatile wiping.

## Core Execution Protocol

1. Build `#![no_std]` static-arena kernels with zero-copy `SharedArrayBuffer` luma slots and explicit `bitmap.close()` / `offscreen.width = 0` teardown.
2. Expose opaque 3-symbol C-ABIs (`ax_0` arena pointer, `ax_1` opcode router, `ax_2` volatile memory wipe) with `lto = 'fat'`, `panic = 'abort'`, and `strip = 'symbols'`.
3. Vectorize luma conversion with `core::arch::wasm32` SIMD128, `O(1)` Van Herk morphology, Viterbi seam tracing, `xxh3` hashing, and `#[repr(C)]` SoA micro-ASTs.

## Zero-Tolerance Guardrails & Runtime Hooks

- **Egyptian Law 151/2020 (PDPL):** Enforced by `pdpl-law151-pii-egress-guard` and `session-memory-zeroize-teardown`. Never transmit raw customer PII (14-digit NIDs, IBANs, balances, CR extracts) to unauthorized external cloud endpoints.
- **14-Digit Egyptian NID:** Enforced by `egyptian-nid-luhn-prohibition-guard`. Validate structurally (`^[23][0-9]{13}$`, valid calendar `YYMMDD`, governorate `01-35, 88`, matched to printed DOB). Never apply Luhn Mod-10 checksums.
- **Evidence & Gate Integrity:** Enforced by `tafqeet-numeric-reconciliation-gate`, `gate-sequence-blocker-enforcer`, and `immutable-audit-ledger-logger`. Never fabricate missing figures (`Not Provided`).
