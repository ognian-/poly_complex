# Work 539 — Typed resolution-complex format v4

Status: complete. Date: 2026-08-31.

The additive v4 format records a based rank-two identity-module basis and a
Laurent-polynomial attachment vector for every (3)-cell.  Matrix columns
are therefore topology only when the corresponding cell record exists.

Four states are deliberately noninterchangeable:

~~~text
no 3-cell                 no cell exists
explicit null 3-cell      a cell exists with zero attaching vector
coefficient syzygy        a kernel vector among recorded 3-cell columns
attached 4-cell           a cell realizes that syzygy topologically
~~~

Laurent polynomials are combined, stripped of zero coefficients, and sorted
by exponent before serialization.  Coordinates occur in the declared basis
order; neither row/column convention nor basis change is implicit.  A
syzygy archive is accepted only after its matrix product is recomputed as
zero.

The sample archive contains the three contraction routes `f,g`, `g,f`, and
direct collapse, while preserving the path order inside every transported
word.  A directed nonunit control is explicitly excluded from inversion.

Thirty hostile mutations probe state drift, bad bases, wrong coordinate
order, noncanonical Laurent terms, false syzygies, nonexistent fillers,
illegal folds, and nonunit inversion.  All are rejected.  The v1–v3 formats
and evidence remain untouched.

> **Freeze evidence, not ontology.**
