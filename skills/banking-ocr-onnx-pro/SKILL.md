---
name: banking-ocr-onnx-pro
description: ONNX Runtime Web (`onnxruntime-web`) and INT8/FP16 quantized model optimization specialist for local-first OCR. Use for WASM/WebGPU sessions, IndexedDB SHA-256 caching, and tensor disposal.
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
  - onnx
  - onnxruntime-web
  - quantization
  - webgpu
---

# Banking OCR ONNX Pro

ONNX Runtime Web (`onnxruntime-web`) and INT8/FP16 quantized model optimization specialist for local-first OCR. Use for WASM/WebGPU sessions, IndexedDB SHA-256 caching, and tensor disposal.

## Core Execution Protocol

1. Configure WASM SIMD/WebGPU/CPU fallback chains safely for Web Workers, cache buffers in `IndexedDB` keyed by URL + SHA-256, and run dummy-tensor JIT warm-up.
2. Quantize weights (`INT8`/`FP16`) to keep core runtime bundle `<= 4.5 MB` with fast warm boots.
3. Enforce LRU/TTL session eviction and explicit `.dispose()` calls on every `ort.Tensor` after `session.run()`.

## Zero-Tolerance Guardrails & Runtime Hooks

- **Egyptian Law 151/2020 (PDPL):** Enforced by `pdpl-law151-pii-egress-guard` and `session-memory-zeroize-teardown`. Never transmit raw customer PII (14-digit NIDs, IBANs, balances, CR extracts) to unauthorized external cloud endpoints.
- **14-Digit Egyptian NID:** Enforced by `egyptian-nid-luhn-prohibition-guard`. Validate structurally (`^[23][0-9]{13}$`, valid calendar `YYMMDD`, governorate `01-35, 88`, matched to printed DOB). Never apply Luhn Mod-10 checksums.
- **Evidence & Gate Integrity:** Enforced by `tafqeet-numeric-reconciliation-gate`, `gate-sequence-blocker-enforcer`, and `immutable-audit-ledger-logger`. Never fabricate missing figures (`Not Provided`).
