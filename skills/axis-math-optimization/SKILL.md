---
name: axis-math-optimization
description: "Mathematical optimization for AXIS OCR control plane and flywheel: 0-1 discrete budget knapsack for refinement spend, Pareto Accuracy-Speed-Performance frontier analysis, and convex calibration minimization."
license: MIT
---

# AXIS Optimization (Budget Knapsack & Pareto Triangle)

Evolved from `mathematics-skills/optimization` for AXIS OCR (`libs/adaptive-intelligence/src/allocation/budget-knapsack.ts`, `advisors/cognitive-router.planner.ts`, `core/online-logistic.ts`).

## When to Activate

- Allocating limited wall-clock or token budget across competing refinement candidates (`allocateBudget`, `planCognitiveSpend`, `COGNITIVE_SPEND_CEILING = 95`, `MIN_GRANTED_GAIN = 1.5`).
- Evaluating trade-offs across the AXIS **Accuracy · Speed · Performance** triangle or fitting convex calibration objectives.

## Core AXIS Rules

1. **0-1 Discrete Budget Knapsack (`libs/adaptive-intelligence/src/allocation/budget-knapsack.ts`):** Quantize candidate latency into `BUDGET_BUCKET_MS = 100` ms buckets and solve:
   $$\max_{x \in \{0,1\}^m} \sum_{j=1}^m g_j x_j \quad \text{s.t.} \quad \sum_{j=1}^m c_j x_j \le B_{\text{rem}}, \quad g_j \ge g_{\min}$$
   using expected accuracy gain $g_j$ (`expectedGain`) and nominal/observed cost $c_j$ (`NOMINAL_COST_MS`) `[proved]`. Reject candidates with $g_j < \text{MIN\_GRANTED\_GAIN}$ (`1.5`).
2. **Hard constraints before scalarized trade-offs:** Never relax a hard AXIS invariant (zero previously correct reads lost, `MAX_OCR_FRAME_PIXELS = 4_000_000`, 240 s fuse, PDPL zero-egress) to buy marginal throughput. State every Pareto trade numerically across Accuracy, Speed, and Memory.
3. **Convex calibration loss:** Logistic/Platt calibration (`PlattCalibrator`, `online-logistic.ts`) minimizes regularized binary cross-entropy (strictly convex with $L_2$ weight decay); isotonic PAV (`fitIsotonicCalibration`) solves exact monotone least-squares in $O(n \log n)$ `[proved]`.
4. **Algorithm before knob:** Exhaust algorithmic complexity reductions (bounded edit distance, trie lookup, Rust/WASM kernels, memoized per-run state) before running hyperparameter sweeps on heuristic thresholds.
