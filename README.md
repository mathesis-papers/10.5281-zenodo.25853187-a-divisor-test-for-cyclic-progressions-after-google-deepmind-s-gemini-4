# A divisor test for cyclic progressions after Google DeepMind's Gemini 4 refutation of Liber's Conjecture 5.1

**Authors:** Haobo Ma, Wenlin Zhang

A Gemini 4 formalization in Google DeepMind's Formal Papers project (5 December 2026, item 2) refuted Liber's Conjecture 5.1 (arXiv:2509.07926v2, §5, p. 12) at (3,2,2). We give another example at (3,2,4). From Amiot's generator classification (2009, Theorems 1–3 and the reduction on p. 11) we derive a divisor test for the gcd of the least positive step with the length and determine when allowing all steps 0 < d < N changes the answer. We also characterize the pairs of distinct residues meeting every L-term progression modulo N for 3 ≤ L ≤ N.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.25853188](https://doi.org/10.5281/zenodo.25853188)
- Concept DOI: [https://doi.org/10.5281/zenodo.25853187](https://doi.org/10.5281/zenodo.25853187)
- License: CC-BY-4.0
- Version: 1
- Mathesis record: [liber-cyclic-progression-gcd](https://mathesis-omega-research.apps.chrono-ai.fun/papers/liber-cyclic-progression-gcd?version=1)

## How to cite

Haobo Ma, Wenlin Zhang (2026). A divisor test for cyclic progressions after Google DeepMind's Gemini 4 refutation of Liber's Conjecture 5.1. Mathesis, version 1. https://doi.org/10.5281/zenodo.25853188

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/10faae66ff52d6bccc1261e8edfd1c0fe129fbb2/D5/S0/Certificates/Combinatorics/LiberCyclicProgressionRefutation.lean) | No public receipt |
| Corollary (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/10faae66ff52d6bccc1261e8edfd1c0fe129fbb2/D5/S0/Certificates/Combinatorics/LiberCyclicProgressionRefutation.lean) | No public receipt |
| Proposition (s3) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/10faae66ff52d6bccc1261e8edfd1c0fe129fbb2/D5/S0/Certificates/Combinatorics/LiberCyclicProgressionRefutation.lean) | No public receipt |
| Corollary (s4) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/10faae66ff52d6bccc1261e8edfd1c0fe129fbb2/D5/S0/Certificates/Combinatorics/LiberCyclicProgressionRefutation.lean) | No public receipt |
| Theorem (s5) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/10faae66ff52d6bccc1261e8edfd1c0fe129fbb2/D5/S0/Certificates/Combinatorics/LiberCyclicProgressionRefutation.lean) | No public receipt |
| Corollary (s6) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/10faae66ff52d6bccc1261e8edfd1c0fe129fbb2/D5/S0/Certificates/Combinatorics/LiberCyclicProgressionRefutation.lean) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
