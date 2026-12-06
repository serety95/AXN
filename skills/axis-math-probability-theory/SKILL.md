---
name: axis-math-probability-theory
description: "Probability theory for AXIS OCR (L5–L7): log-space softmax and CTC path probabilities, Markov/n-gram LM transitions, hierarchical word/field floor and geometric-mean confidence composition, and finite-sample tail bounds."
license: MIT
---

# AXIS Probability Theory (Decoding & Confidence Composition)

Evolved from `mathematics-skills/probability-theory` for AXIS OCR (`libs/native-lm`, `libs/confidence-estimator`, `libs/adaptive-intelligence`).

## When to Activate

- Working on CTC/beam decoding (`libs/native-lm/crate/src/beam.rs`, `numeric_beam.rs`, `api.rs`), softmax margin gating (`is_decisive`, `decisive`), or Markov/n-gram LM scoring.
- Composing character/sub-glyph probabilities into word and field confidence (`composeWordConfidence`, `hierarchicalConfidence`, `estimateConfidence`, `libs/confidence-estimator`).

## Core AXIS Rules

1. **Log-space arithmetic everywhere in decoding:** Compute CTC path sums and LM transition scores strictly in log-space using $\text{logsumexp}(a,b) = m + \ln(e^{a-m} + e^{b-m})$ where $m = \max(a,b)$ to prevent float32 underflow across long Arabic text lines `[proved]`.
2. **Distinguish raw scores from probabilities:** Engine outputs (Tesseract confidences, uncalibrated ONNX logits) are **ordering heuristics**, not calibrated probabilities $P(\text{correct} \mid x)$. Never multiply or threshold raw scores across different engines as if they were independent true probabilities.
3. **Conservative hierarchical composition (`hierarchicalConfidence` in `libs/confidence-estimator/src/roi-metrics-evaluator.util.ts`):** For banking identifiers (14-digit NID, IBAN, TRN, monetary amounts), one wrong character invalidates the entire field. Report both the **floor** ($\min_i p_i$) and **geometric mean** ($\prod_i p_i^{1/k}$) rather than an arithmetic mean that hides one low-confidence digit.
4. **Explicit decisiveness margin:** Use explicit runner-up margins (`beam::is_decisive`, `api::decisive(best, runner_up, margin)`) when deciding whether a beam hypothesis settles a token or must escalate to zonal fusion / review.
5. **Parity gate:** Verify Rust/WASM numeric beam decoding against TypeScript via `npm run check:numeric-beam-parity`.
