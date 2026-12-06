---
name: axis-math-discrete-mathematics
description: "Discrete mathematics and graph/DP algorithms for AXIS OCR: agentic task DAGs, cycle-free library graphs, bounded beam and lattice search, trie/DAWG lexicons, grapheme edit distance, and monotone table DP."
license: MIT
---

# AXIS Discrete Mathematics (DAGs, Tries, Beam & DP)

Evolved from `mathematics-skills/discrete-mathematics` for AXIS OCR (`libs/native-lm`, `libs/native-vision`, `libs/confidence-estimator`, in-process agentic task DAGs).

## When to Activate

- Designing agentic task DAGs (`IAgentTask`, `dependsOn[]`), enforcing cycle-free module/DI graphs, or bounding worker fan-out.
- Implementing bounded beam/lattice search (`beam.rs`, `lattice.rs`, `numeric_beam.rs`), compact lexicon tries/DAWGs (`lm_trie.rs`), grapheme edit distance (`graphemeEditDistance`, `levenshtein_distance`), or table-column DP.

## Core AXIS Rules

1. **Acyclic task & dependency graphs:** Enforce DAG acyclicity via Kahn's $O(V + E)$ topological sort with bounded fan-out per document mission. Verify repo-level architectural acyclicity using `npm run check:lib-graph` (`--max-cycle=0`), `npm run check:di-class-cycles`, and `npm run check:di-token-alias-cycles`.
2. **Bounded beam & lattice combinatorics:** Cap beam width and lattice candidate permutations strictly (`<= 32` candidates on validator-triggered recovery) so exponential character-confusion branching cannot blow memory or deadline budgets.
3. **Sub-quadratic string & lexicon algorithms:** Replace $O(n\cdot m)$ full-lexicon scans with length-bucketed indices, trie/DAWG prefix pruning (`lm_trie.rs`), or banded Ukkonen/Myers edit distance ($O(k\cdot n)$ for edit cap $k$). Always measure edit distance over Unicode grapheme clusters (`graphemeEditDistance`), never UTF-16 code units.
4. **Table & sequence dynamic programming:** Pair $O(W \log C)$ monotone DP column attribution and Viterbi seam carving (`banking-ocr-table-grid-viterbi-pro`) to preserve column ordering and eliminate cross-column Commercial Register bleed.
5. **Parity check:** Verify Levenshtein and beam parity between Rust/WASM and TS via `npm run check:native-vision-parity` and `npm run check:numeric-beam-parity`.
