# Work 881 — Matrix curvature lifts form a central torsor

Status: complete. Date: 2026-09-03.

The executable lift classification is
[apoly/lozenge_curvature_lift_torsor.py](apoly/lozenge_curvature_lift_torsor.py),
with evidence in
[evidence/lozenge-curvature-lift-torsor-v1.json](evidence/lozenge-curvature-lift-torsor-v1.json).

## Exact fibre law

For full matrix curvature candidates,

\[
\boxed{\operatorname{ad}_F=\operatorname{ad}_G
\Longleftrightarrow F-G\in Z(M_n).}
\]

In `M_n` the centre consists of scalar matrices, so every nonempty fibre of
`F -> ad_F` is a torsor under central translation.  Commutation with the
matrix units gives a direct proof: diagonal units force `F-G` diagonal and
off-diagonal units force its diagonal entries equal.

The finite `M2(Z)` census tests all 6,561 pairs of matrices with entries in
`{-1,0,1}`.  Equality of inner derivations agrees exactly with scalar
difference.  The normalized representative `F-F00 I` is constant on and
separates every bounded fibre.

## Transport versus choice

For every tested signed permutation unit,

\[
\operatorname{ad}_{UFU^{-1}}(UXU^{-1})
=U\operatorname{ad}_{F}(X)U^{-1}.
\]

Thus a chosen curvature transports canonically under a chosen conjugating
unit.  A residual operator by itself cannot choose the central coordinate of
that lift.  This supplies the first native Theory 57 fibre with the exact
torsor structure anticipated by the generic calculus.

The result classifies supplied curvature candidates; it does not assert that
an arbitrary residual has a Lozenge square root `F=A^2`.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -m lozenge_curvature_lift_torsor
```

All 16 checks pass, including 2,592 conjugation panels. Archive SHA-256:
`4aa62f0f4003de00bf9c773205a782a7aff5230a35cbabd68f61ff1754ee2dc3`.
Report digest:
`804564322da387c7ac8d85e7f0440d0617f080d91373414da8c822ac9f461811`.
No historical Work is replayed.

> **Freeze evidence, not ontology.**
