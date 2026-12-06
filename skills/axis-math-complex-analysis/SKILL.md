---
name: axis-math-complex-analysis
description: "Frequency-domain and complex-exponential signal analysis for AXIS OCR (L2): 2D DFT/FFT spectral analysis, periodic guilloche and security-background suppression without attenuating digit strokes."
license: MIT
---

# AXIS Complex & Frequency-Domain Analysis (Guilloché Suppression)

Evolved from `mathematics-skills/complex-analysis` for AXIS OCR (`libs/native-vision/crate/src/pattern_subtract.rs`, `eval:guilloche-captured-gate`).

## When to Activate

- Removing periodic security backgrounds, guilloché waves, halftone screens, or scanner banding on Egyptian National IDs, Commercial Registers, and banking instruments (`sphinx_pattern_subtract_wasm`).
- Analyzing spectral peaks, phase-locked textures, or notch/band-stop filter design in L2 Lens preprocessing.

## Core AXIS Rules

1. **Narrow-band carrier vs. broadband ink separation:** Security guilloché and halftone patterns concentrate energy at discrete spatial frequency peaks $(u_0, v_0)$ in the 2D Fourier plane $\hat{I}(u, v) = \sum_{x,y} I(x,y) e^{-2\pi i (ux/M + vy/N)}$, whereas glyph edges and Arabic dots spread energy broadly across frequencies `[proved]`.
2. **Smooth notch roll-off (no brick-wall ringing):** Apply smooth Gaussian or Butterworth band-stop notches (symmetric conjugate pairs $\pm(u_0, v_0)$ so the inverse DFT remains strictly real-valued) rather than sharp binary masks that inject Gibbs ringing around character edges `[proved]`.
3. **Protect repetitive digits and table rulings:** Verify that periodic suppression never attenuates narrow vertical/horizontal table borders or repeated strokes (`111`, `٠٠٠`, `١١١`) by running `npm run eval:guilloche-captured-gate`.
4. **Memory & frame bounds:** Enforce the `MAX_OCR_FRAME_PIXELS = 4_000_000` ceiling and pad dimensions prudently (power-of-two or mixed-radix FFT) inside Web Workers / Rust WASM (`libs/native-vision`), releasing scratch buffers deterministically after the pass.
