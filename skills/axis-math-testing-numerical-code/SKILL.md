---
name: axis-math-testing-numerical-code
description: "Numerical and scientific software verification for AXIS OCR: analytical oracle fixtures, conservation and idempotence invariants, degenerate input testing, and Rust/WASM vs TypeScript parity gates."
license: MIT
---

# AXIS Testing Numerical & Polyglot Code

Evolved from `mathematics-skills/testing-numerical-code` for AXIS OCR (`libs/native-vision/.parity/`, `libs/native-lm/crate/src/bin/lm_parity.rs`, `libs/native-brain/scripts/`, `package.json`).

## When to Activate

- Designing parity gates or regression suites for Rust/WASM, C++, WebGPU, ONNX, or TypeScript numerical/CV kernels.
- Choosing justified floating-point or pixel tolerances and verifying cross-runtime equivalence.

## Core AXIS Rules

Never pick an arbitrary tolerance (like `1e-2`) without deriving it from machine epsilon, bit-depth (`u8` vs `f32`), or condition number. Build every numerical test around four pillars:

1. **Analytical oracle fixtures:** Test against closed-form mathematical ground truth before real scans—constant image $\Rightarrow \nabla^2 I = 0$; exact $90^\circ$ rotation $\Rightarrow$ exact pixel permutation; unit step edge $\Rightarrow$ exact Sobel peak; synthetic homography $H \Rightarrow \|H^{-1}H - I\|_\infty \le \epsilon$.
2. **Invariants & conservation laws:** Assert monotonicity of Platt/PAV calibration, probability simplex bounds ($p_i \in [0,1], \sum p_i = 1$), idempotence (`canonicalizeForEval(canonicalizeForEval(x)) === canonicalizeForEval(x)`), and character-count conservation (`word.chars.length === Array.from(word).length`).
3. **Degenerate & adversarial edges:** Include $0 \times 0$ and $1 \times 1$ crops, all-zero/all-255 planes, `NaN`/`Infinity`, empty token arrays, and extreme aspect ratios (`npm run check:native-vision-input-guard`, `npm run check:native-input-guard`).
4. **AXIS cross-runtime parity gates:**
   - Vision & glyph kernels: `npm run check:native-vision-parity`, `npm run check:ppocr-v5-parity`, `npm run eval:flash-burn-parity`, `npm run eval:zonal-fit-parity`, `npm run eval:zonal-crop-worker-parity`, `npm run check:digit-glyph-segmentation-parity`.
   - LM beam & Brain: `npm run check:numeric-beam-parity`, `npm run check:brain-parity`, `npm run check:re-parity`, `npm run check:digit-substitution-parity`, `npm run check:native-drift`.
