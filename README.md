# The prefix-reversal triple-count conjecture of Blanco et al.: four coefficients from the method of Lei et al.

**Authors:** Haobo Ma, Wenlin Zhang

Conjecture 1 of Blanco et al. (arXiv:2511.16959v3, Section 4.1, p. 17) predicts four leading coefficients for the number of generating triples of prefix reversals; extending the interior argument of Lei, Zhao, Zhu and Wu, we obtain different coefficients in all four classes modulo four. They are 3/(4*pi^2), 9/(8*pi^2), 1/pi^2 and 3/(2*pi^2), with error O(n log n). Away from a strip of bounded width, generation is equivalent to coprimality of the two gaps from the longest reversal together with parity and sign conditions. Counting the admissible pairs gives the coefficients. We also give a finite sieve bound and proofs of the two shift conjectures.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.24588780](https://doi.org/10.5281/zenodo.24588780)
- Concept DOI: [https://doi.org/10.5281/zenodo.24588779](https://doi.org/10.5281/zenodo.24588779)
- License: CC-BY-4.0
- Version: 2
- Mathesis record: [prefix-reversal-triple-count](https://mathesis-omega-research.apps.chrono-ai.fun/papers/prefix-reversal-triple-count?version=2)

## How to cite

Haobo Ma, Wenlin Zhang (2026). The prefix-reversal triple-count conjecture of Blanco et al.: four coefficients from the method of Lei et al.. Mathesis, version 2. https://doi.org/10.5281/zenodo.24588780

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/0aacdc2f6f60bee6af4900526992a3611b700d32/D5/S0/CayleyGrowth/PrefixReversalTripleCountRefutation.lean) | No public receipt |
| Corollary (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/0aacdc2f6f60bee6af4900526992a3611b700d32/D5/S0/CayleyGrowth/PrefixReversalTripleCountRefutation.lean) | No public receipt |
| Theorem (s3) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/0aacdc2f6f60bee6af4900526992a3611b700d32/D5/S0/CayleyGrowth/PrefixReversalTripleCountRefutation.lean) | No public receipt |
| Corollary (s4) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/0aacdc2f6f60bee6af4900526992a3611b700d32/D5/S0/CayleyGrowth/PrefixReversalTripleCountRefutation.lean) | No public receipt |
| Lemma (s5) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/0aacdc2f6f60bee6af4900526992a3611b700d32/D5/S0/CayleyGrowth/PrefixReversalTripleCountRefutation.lean) | No public receipt |
| Lemma (s6) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/0aacdc2f6f60bee6af4900526992a3611b700d32/D5/S0/CayleyGrowth/PrefixReversalTripleCountRefutation.lean) | No public receipt |
| Lemma (s7) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/0aacdc2f6f60bee6af4900526992a3611b700d32/D5/S0/CayleyGrowth/PrefixReversalTripleCountRefutation.lean) | No public receipt |
| Lemma (s8) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/0aacdc2f6f60bee6af4900526992a3611b700d32/D5/S0/CayleyGrowth/PrefixReversalTripleCountRefutation.lean) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
