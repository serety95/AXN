---
name: axis-math-numerical-methods
description: "Numerical analysis and floating-point stability for AXIS OCR (Rust/WASM/ONNX/TS): IEEE-754 boundary guards, Welford online variance, log-sum-exp, matrix conditioning, and FP16/INT8 quantization error bounds."
license: MIT
---

# AXIS Numerical Methods (Stability & Quantization Error)

Evolved from `mathematics-skills/numerical-methods` for AXIS OCR (`libs/native-vision`, `libs/native-lm`, `libs/native-brain`, `libs/adaptive-intelligence/src/core/numeric.util.ts`).

## When to Activate

- Porting numeric or image kernels across `f64` (JS/TS), `f32`/`i32`/`u8` (Rust/WASM), and `FP16`/`INT8` (ONNX slimming/quantization).
- Fixing NaN/Infinity propagation, catastrophic cancellation in streaming stats, or ill-conditioned linear solvers.

## Core AXIS Rules

1. **Boundary hygiene (`numeric.util.ts`, `input_guard.rs`):** Sanitize every WASM/JS numeric boundary using `finite(value, fallback)`, `clamp(value, lo, hi)`, and `unit(value)`. Guard divisions, `log`, `sqrt`, and empty reductions explicitly in Rust `input_guard.rs` so degenerate inputs never panic WASM memory.
2. **Avoid catastrophic cancellation:** Compute streaming mean/variance via **Welford's online recurrence** (`RunningStats` in `libs/adaptive-intelligence/src/core/drift-detector.ts`) rather than naive $\frac{1}{n}\sum x_i^2 - \bar{x}^2$ `[proved]`.
3. **Stable exponentials & conditioning:** Always apply max-shift stabilization before `exp`/softmax/log-sum-exp. Condition homography DLT matrices via Hartley normalization and LinUCB covariance matrices via ridge diagonal loading $\lambda I$.
4. **Quantization & precision error budgets:** When slimming or quantizing ONNX models (`FP32 -> FP16 -> INT8`), state the expected rounding bound (e.g., $\pm 1$ LSB on `u8` pixel ops, $\le 10^{-5}$ relative tolerance on normalized `f32` tensors) and verify on ambiguous Arabic-Indic digit crops that quantization noise never flips argmax decisions.
5. **Input-guard gates:** Run `npm run check:native-vision-input-guard` and `npm run check:native-input-guard` after any native numeric change.
