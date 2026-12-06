---
name: axis-math-linear-algebra
description: "Applied linear algebra for AXIS Agentic Computer Vision (L1–L5): normalized DLT homography SVD, affine/projective warps, NCHW tensor layout algebra, color-subspace stamp separation, and regularized matrix inversion in LinUCB."
license: MIT
---

# AXIS Linear Algebra (CV & Routing)

Evolved from `mathematics-skills/linear-algebra` for AXIS OCR (`libs/native-vision`, `libs/lens-cv`, `libs/adaptive-intelligence`).

## When to Activate

- Implementing or debugging document quad-warp homography (`flatten_document`), affine deskew, or perspective rectification.
- Converting RGBA image buffers to ONNX NCHW tensors (`rgba_to_nchw_wasm`, `rgba_to_ppocr_tensor_wasm`) and inverting detector box coordinates (`ppocr_v5_det_boxes_wasm`).
- Separating colored stamps/guilloché via color-channel projection or tuning regularized matrix inversions in `LinUcbBandit`.

## Core AXIS Rules

1. **Hartley normalization before SVD (`flatten_document` in `libs/native-vision/crate/src/lib.rs`):** Always translate source/destination corners to zero mean and scale to mean distance $\sqrt{2}$ before solving $Ah = 0$ for the 8-DOF homography $H \in \mathbb{R}^{3\times 3}$. Denormalize $H = T_{\text{dst}}^{-1} \tilde{H} T_{\text{src}}$ so condition number $\kappa(A)$ stays bounded `[proved]`.
2. **Degenerate-quad rejection:** Reject any 4-point quad whose signed triangle areas change sign (non-convex/self-intersecting) or whose determinant/singular-value ratio indicates near-collinear corners before allocating warp buffers.
3. **Exact inverse tensor coordinates:** Document the exact affine mapping $(x_{\text{tensor}}, y_{\text{tensor}}) \leftrightarrow (x_{\text{page}}, y_{\text{page}})$ including scale factor, letterbox padding, and stride so `ppocr_v5_det_boxes_wasm` maps back without sub-pixel drift.
4. **Positive-definite bandit systems (`libs/adaptive-intelligence/src/core/linucb.bandit.ts`):** Keep $A_a = \lambda I + \sum x x^\top$ strictly positive definite via ridge loading $\lambda > 0$ and bounded feature norms before solving $A_a \hat{\theta}_a = b_a$.
5. **Polyglot boundary:** Implement pixel/matrix inner loops in Rust/WASM (`libs/native-vision`), never in UI-thread TypeScript. Verify parity via `npm run check:native-vision-parity` and `npm run check:ppocr-v5-parity`.
