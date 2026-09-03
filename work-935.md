# Work 935 — harmonic-Catalan transport realizes an associahedral ComparisonNerve

Status: complete. Date: 2026-09-03.

The fresh construction is
[apoly/harmonic_catalan_comparison_nerve.py](apoly/harmonic_catalan_comparison_nerve.py),
with evidence in
[evidence/harmonic-catalan-comparison-nerve-v1.json](evidence/harmonic-catalan-comparison-nerve-v1.json).

## Result

For

\[
A_x(n)=\binom{2n+x}{n},
\qquad A_x*C=A_{x+1},
\]

every binary parenthesization of `A_x` followed by `m-1` Catalan series
evaluates to `A_(x+m-1)`.  Fresh rotation graphs through six leaves have the
exact Catalan vertex counts and are connected.  Hence their vertices form
witnesses over one value, while rotations are actual comparison arrows.

For four leaves, the five rotations form one pentagon.  For five leaves the
freshly reconstructed `(14,21,9)` boundary has three square and six pentagon
faces.  Over `F_2`, `F_3`, `F_5`, and `F_7`, the face boundaries kill all
graph `H_1`; the three-dimensional boundary retains the expected single
`H_2` class until its volume cell is supplied.

Every individual square or pentagon boundary has rank one.  It is therefore
an exact instance of Theory 61's rule: a degree-one comparison loop is
repaired by a relative degree-two semantic cell.  Catalan evaluation alone
does not create that filler; the associahedral face does.

No historical Work was replayed.

> **Freeze evidence, not ontology.**

