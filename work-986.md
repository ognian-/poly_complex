# Work 986 — Green and path folds are exact under refinement, denominators are not invisible

Status: complete. Date: 2026-09-03.

The exact network experiment is
[apoly/refinement_green_fold.py](apoly/refinement_green_fold.py), with frozen
evidence in
[evidence/refinement-Green-fold-v1.json](evidence/refinement-Green-fold-v1.json).

## Result

Subdivide an edge of conductance \(c\) into \(s\) serial edges of conductance
\(sc\). Eliminating the new vertices recovers the original weighted
Laplacian exactly. It follows that boundary Dirichlet response, harmonic
extension restricted to old vertices, and the old-interior block of the
killed Green operator are all refinement-natural.

The fold is nested: eliminating new vertices and then old interior vertices
equals direct elimination to the boundary. The killed-walk path resolvent
\((I-Q)^{-1}D^{-1}\) remains exactly the Green operator at both resolutions.
Thus path sums, harmonic minimization, and residual-Gram/Schur elimination
now share an exact refinement adapter.

The integral story is subtler. New materialized coordinates can introduce
denominator primes even when the restricted old-coordinate Green operator
retains its previous \(p\)-integrality. Sixteen exact refinements exhibit the
effect. A Witt or \(p\)-adic lift should therefore follow the folded operator
when possible; if it needs every refined coordinate, it must require unit
denominators or retain the denominator cofiber. This is a concrete bridge—and
a concrete obstruction—between harmonic refinement and integral descent.
