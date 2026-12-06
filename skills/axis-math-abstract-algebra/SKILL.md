---
name: axis-math-abstract-algebra
description: "Applied algebraic structures for AXIS OCR: C4/D4 dihedral page orientation symmetry group, tropical and log semirings for Viterbi/beam/edit-distance decoding, and provenance partial-order lattices."
license: MIT
---

# AXIS Abstract Algebra (Symmetry Groups, Semirings & Lattices)

Evolved from `mathematics-skills/abstract-algebra` for AXIS OCR (`libs/native-vision/crate/src/rotation90.rs`, `libs/native-lm`, `banking-ocr-table-grid-viterbi-pro`).

## When to Activate

- Reasoning about page orientation transforms (`detect_rotation_90_degrees_wasm`) and exact inverse box projections back to original page coordinates.
- Designing or unifying Viterbi seam carving, CTC/beam decoding, and weighted finite-state / edit-distance recursions over algebraic semirings.
- Enforcing provenance partial orders across OCR engines, deterministic rules, and LLM arbitration.

## Core AXIS Rules

1. **Cyclic orientation group $C_4 \subset D_4$:** Model $0^\circ, 90^\circ, 180^\circ, 270^\circ$ rotations (`rotation90.rs`) as exact elements $r^k \in C_4$ ($r^4 = e$). Store the rotation element on page metadata and apply its exact group inverse $r^{-k}$ whenever mapping L3/L4/L5 bounding boxes back to the user's displayed document canvas `[proved]`.
2. **Semiring unification for decoding & DP:**
   - Shortest-path / minimum edit distance / Viterbi seam carving operate over the **tropical semiring** $(\mathbb{R} \cup \{+\infty\}, \min, +)$ `[proved]`.
   - Marginal CTC probability summation operates over the **log semiring** $(\mathbb{R} \cup \{-\infty\}, \oplus_{\text{lse}}, +)$ `[proved]`.
   - Keep operations associative and distributive with exact identity elements ($+\infty$/$0$ for tropical, $-\infty$/$0$ for log) so tiled/segmented reductions produce identical results across workers.
3. **Bounded provenance lattice:** Enforce a strict partial order on field write-authority (`engine < derived < llm_arbitrated`) with explicit join rules that preserve the raw optical `engine` value alongside any derived candidate rather than overwriting it.
