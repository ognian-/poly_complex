# Work 826 — The Fox presentation sits between words and cellular boundary

Status: complete. Date: 2026-09-02.

[apoly/presentation_module_factorization.py](apoly/presentation_module_factorization.py)
constructs exact two-variable Laurent Fox matrices and their determinantal
strata. Canonical evidence is in
[evidence/presentation-module-factorization-v1.json](evidence/presentation-module-factorization-v1.json).

## A strict algebraic tower

Augmenting every Laurent monomial to one sends the Fox matrix to the ordinary
exponent-sum cellular boundary on all 170 word/generator panels:

\[
\text{attaching words}\longrightarrow
\text{Laurent Fox matrix}\longrightarrow
\text{integer cellular boundary}.
\]

For the commutator seed the Fox matrix is

\[
\begin{pmatrix}
1+a&1-b\\
0&a-1
\end{pmatrix},
\]

whereas the empty seed has zero second column. Their augmentations coincide.
The commutator determinant is `a^2-1`, but it vanishes on the exact square
character locus, where lower minors still distinguish the presentations.

For diagonal degree pairs, 144 exact panels factor both relator residuals and
their determinant product. Factorization has therefore grown from one
cyclotomic polynomial into a hierarchy of presentation-module minors. These
are qualified Fitting witnesses, not complete group invariants.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -m presentation_module_factorization
```

All 13 checks pass across 170 augmentation panels and 144 two-relator
factorizations. Archive SHA-256:
`56fdc469602ace7f33f4e07cf28644ccbe8cd28bb17233e2ceecf496a75a82f0`.
Report digest:
`9f72d3c07e9226a194d44c21d48f597ba5fcb25308c88c26e50628f9aff75ff1`.

No historical Work was replayed.

> **Freeze evidence, not ontology.**
