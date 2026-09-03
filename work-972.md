# Work 972 — a harmonic fold retains the metric it loses

Status: complete. Date: 2026-09-03.

The exact finite construction is
[apoly/associahedral_harmonic_residual.py](apoly/associahedral_harmonic_residual.py),
with frozen evidence in
[evidence/associahedral-harmonic-residual-v1.json](evidence/associahedral-harmonic-residual-v1.json).

## Harmonic residual theorem

On the 14-vertex, 21-edge cubic rotation graph of `K_5`, fix two boundary
presentations and let `h_b` be the harmonic extension of boundary values `b`.
For every other extension `f`, exact completion of the square gives

\[
 E(f)=b^T\bigl(L_{BB}-L_{BI}L_{II}^{-1}L_{IB}\bigr)b
      +(f_I-h_I)^TL_{II}(f_I-h_I).
\]

The first term is the Schur-effective boundary metric.  The second is a
positive interior residual that restores precisely the energy erased by the
fold.  It is nonzero on the test field.

The graph has two nontrivial distance shells.  Eliminating the far shell and
then the near shell gives exactly the direct boundary response; the two
positive residual energies add to the direct residual.  Harmonic metric loss
therefore obeys the same nested-residual pattern as conditional covariance,
although the two constructions retain different semantics.

## Path relation

For the looped positive transfer `T=I+A` on this cubic graph,

\[
 L=4I-T.
\]

On killed interior paths,

\[
 L_{II}^{-1}=\frac13\sum_{n\ge0}(A_{II}/3)^n.
\]

The nine-term partial sum has the exact remainder `Q^9 G`, and the two-step
survival norm is strictly below one.  Thus the Green operator is literally a
convergent folded path sum, joining metric elimination to the finite path
integral without invoking a continuum measure.

This is a finite graph Dirichlet norm.  It is not yet the harmonic path norm
required by the external Kahler geometry conjectures.

> **Freeze evidence, not ontology.**
