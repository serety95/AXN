---
name: axis-math-real-analysis
description: "Real-analysis convergence, monotonicity, and Lipschitz stability proofs for AXIS OCR iterative loops (MAX_RETRY_PASSES 3, HRO 82/3 rounds, K_max 3), calibration maps, and hysteresis control bands."
license: MIT
---

# AXIS Real Analysis (Convergence, Monotonicity & Stability)

Evolved from `mathematics-skills/real-analysis` for AXIS OCR (`libs/resource-profile`, `libs/confidence-estimator`, `libs/adaptive-intelligence`, L1/L5/L6 retry loops).

## When to Activate

- Proving finite-step termination of retry, HRO super-resolution, disagreement reread, or self-evolving refinement loops.
- Verifying monotonicity of confidence calibration functions or Lipschitz stability of quality/routing thresholds.

## Core AXIS Rules

1. **Finite-step Lyapunov termination proof:** Every iterative loop in AXIS must declare a strictly bounded iteration cap plus a monotone progress metric `[proved]`:
   - L1 acquisition loop: `MAX_RETRY_PASSES = 3` (`ocr-thresholds.constants.ts`), bounded by wall-clock fuse.
   - L5 HRO loop: confidence threshold `82`, max `3` rounds, early exit when gain `< 2` points, 8 MP pixel cap.
   - Closed-loop confidence re-OCR: `K_max = 3`, strictly decreasing remaining wall budget.
2. **Monotonicity of calibration & risk maps:** Any score-to-probability map $f: [0,1] \to [0,1]$ (`PlattCalibrator` with positive slope, `fitIsotonicCalibration` via PAV) must satisfy $s_1 \le s_2 \Rightarrow f(s_1) \le f(s_2)$ so ordering never inverts `[proved]`.
3. **Lipschitz sensitivity & hysteresis against pixel jitter:** Avoid single-point discontinuous thresholds on noisy image metrics where $\pm 1$ LSB pixel perturbation flips pipeline stages; enforce asymmetric hysteresis bands (`FEASIBLE_RATIO = 1.3` up vs. `RETAIN_RATIO = 1.0` hold in `resource-governor.util.ts`) so state transitions remain stable under bounded input perturbations.
4. **Metric-space properties of edit distance:** `graphemeEditDistance` satisfies non-negativity, identity of indiscernibles, symmetry, and the triangle inequality when substitution costs are symmetric—verify these properties whenever introducing custom Arabic glyph confusion weights.
