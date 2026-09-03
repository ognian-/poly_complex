# Work 923 — ComparisonNerve is the codiscrete envelope

Status: complete. Date: 2026-09-03.

The executable construction is
[apoly/codiscrete_comparison_nerve.py](apoly/codiscrete_comparison_nerve.py),
with evidence in
[evidence/codiscrete-comparison-nerve-v1.json](evidence/codiscrete-comparison-nerve-v1.json).

## Theorem

For a finite map `w:W->T`, let `K_T(W)` be the category with objects `W` and
exactly one arrow `a->b` when `w(a)=w(b)`.  A composable string of `n` arrows
is precisely an `(n+1)`-tuple in one fibre.  Its nerve is therefore
degreewise and simplicially equal to the augmented Cech nerve:

\[
N_nK_T(W)=W^{\times_T(n+1)}.
\]

Nerve faces delete a vertex—interior deletion composes the unique formal
arrows—and degeneracies repeat a vertex.  The alternating boundary squares
to zero.  Exhaustive finite enumeration checked the identification through
degree four, including empty and non-surjective witness maps.

This theorem explains exactly what Theory 60 supplied: the **codiscrete
formal envelope** of each witness fibre.  It does not assert that the unique
formal arrow has a proof, analytic, geometric, or topological realization.

No historical Work was replayed.

> **Freeze evidence, not ontology.**
