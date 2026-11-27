# The prefix-reversal triple-count conjecture of Blanco et al.

Haobo Ma — ChronoAI Pte Ltd, Singapore  
Wenlin Zhang — National University of Singapore; ChronoAI Pte Ltd, Singapore

## Result

For the number `f(n)` of pairs `2 <= k < m < n` generating the symmetric
group with the three prefix reversals of lengths `n,m,k`, the note proves
`f(n) = c_q n^2 + O(n log n)`, with `q = n mod 4` and coefficients
`3/(4*pi^2), 9/(8*pi^2), 1/pi^2, 3/(2*pi^2)` respectively, extending the
interior argument of Lei, Zhao, Zhu and Wu. These coefficients differ
from all four proposed in Conjecture 1, Section 4.1, page 17, of
Blanco, Golubyatnikov, Konstantinova, Maslova and Nikiforov,
[arXiv:2511.16959v3](https://arxiv.org/abs/2511.16959v3),
[doi:10.46298/dmtcs.16975](https://doi.org/10.46298/dmtcs.16975).

## Files and build

- `note.tex` is the complete manuscript, with its bibliography included.
- `metadata.json` records the authors, licence, covered problem and mathematical scope.
- `verify.py` is a Python 3 program using only the standard library.
- `check-results.json` is the deterministic output of the finite checks.
- `manifest.json` records the sizes and SHA-256 digests of the other archive members.

Build the PDF with Tectonic 0.17.0:

```sh
tectonic note.tex
```

Alternatively, use a LaTeX distribution containing Latin Modern, AMS packages,
geometry, hyperref and xurl:

```sh
pdflatex note.tex
pdflatex note.tex
```

The bibliography is in `note.tex`; BibTeX is not needed.

Run the exact finite checks and compare their output:

```sh
python3 verify.py > actual-check-results.json
cmp check-results.json actual-check-results.json
```

The program checks the rational constants, exhaustive subgroup orders for degrees
4 through 8, residue-set invariance for degrees 4 through 64, all lattice residue
fibres for degrees 1 through 64 and moduli 1 through 16, and four finite-prime
sieves at degrees divisible by four through 128. It also checks the four
residue masks and the permutation identities through degree 47. The limiting
coefficients follow from the written proofs.

## Formal statement

The declaration
`D5.S0.CayleyGrowth.PrefixReversalTripleCountRefutation.result` in the
[pinned Lean file](https://github.com/the-omega-institute/trureturing/blob/0aacdc2f6f60bee6af4900526992a3611b700d32/D5/S0/CayleyGrowth/PrefixReversalTripleCountRefutation.lean)
proves the negation of the source's four-clause asymptotic statement, using
the same seven-prime specialization. The finite-prime-set theorem, exact
coefficients and shift results have written proofs in the note.

## Licence

Copyright 2026 Haobo Ma and Wenlin Zhang.
Creative Commons Attribution 4.0 International (CC BY 4.0; `cc-by-4.0`).
