---
name: axis-stats-causal-inference
description: "Causal inference and confounding control for AXIS OCR: L1–L7 layer ablation (disentangling preprocessing vs decoder lift), cache/thermal confounding removal, and operator-error bias control (Flywheel G3)."
license: MIT
---

# AXIS Causal Inference (Layer Ablation & Confounding Control)

Evolved from `statistics-probability-skills/causal-inference` for AXIS OCR (L1–L7 attribution, Click-to-Heal flywheel G3, and paired A/B diagnostics).

## When to Activate

- Attributing an accuracy or latency change to a specific pipeline layer (L2 Lens vs. L4 Zonal vs. L5 Reading vs. L6 Cognition).
- Auditing whether a measured speedup came from code vs. warm model cache, or deciding whether operator Click-to-Heal clicks can train calibration/RCPS.

## Core AXIS Rules

1. **Factorial layer ablation:** Never change L2 preprocessing and L5 decoding in the same unablated measurement and credit one layer for the gain. Run a $2 \times 2$ factorial comparison (Baseline, L2-only, L5-only, L2+L5) so interaction effects and true per-layer causal lift are identifiable `[proved]`.
2. **Eliminate runtime confounders:** Control for shared confounders before declaring a speedup: warm vs. cold WASM/ONNX cache, `crossOriginIsolated` single-thread vs. threaded worker mode, GPU shader warm-up, and active sidecar warm state (`:8080` PaddleOCR-VL / `:8081` numeric).
3. **Operator-error confounding (Flywheel G3):** Operator `accepted` decisions in Click-to-Heal suffer from automation bias (operators approve plausible wrong reads). Do **not** treat operator accepts as ground-truth labels for RCPS or weight updates until double-keying (gate G3) estimates the operator error rate.
4. **Counterfactual rollback probe:** For every promoted heuristic or learned artifact, maintain an instant counterfactual toggle (default-off flag / static baseline) so drift or unexpected regressions can be refuted cleanly.
