# Work 886 — Tree ramification and Fitting strata refine the metric observer

Status: complete. Date: 2026-09-03.

The executable algebraic census is
[apoly/tree_fitting_ramification.py](apoly/tree_fitting_ramification.py),
with evidence in
[evidence/tree-Fitting-ramification-v1.json](evidence/tree-Fitting-ramification-v1.json).

## Characteristic-dependent ramification

The weighted-triangle tree map is

\[
\tau(a,b,c)=ab+bc+ca,
\qquad d\tau=(b+c,a+c,a+b).
\]

Over every tested odd prime field its critical locus is only the origin.
Over `F2` it is the diagonal line `(t,t,t)`, including the nonzero critical
point `(1,1,1)` over the value one.  Thus the observer's ramification locus
itself changes under base change even though its polynomial transports
exactly.

## Fitting refinement

Censuses of all 1,552 two-by-two matrices over `Z/4` and `Z/6` show that
lower-plus-top Fitting ideals strictly split determinant fibres.  In
particular, determinant zero contains multiple lower Fitting strata.  Some
equal Fitting profiles still have different kernel sizes, so the refinement
does not become a module classifier.

The resulting information order is

\[
\text{presentation matrix}
\longrightarrow\text{Fitting profile}
\longrightarrow\text{determinant/tree value},
\]

with strict fibres at both steps.  The poly complex can compile `tau`; it
does not thereby acquire its gradient ideal or arithmetic strata.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -m tree_fitting_ramification
```

All 17 checks pass across 1,834 tree-map points and 1,552 presentation
matrices. Archive SHA-256:
`68e62d5ed8fde8afb0612fa35aee4f90a26601250ab1647f4c4986d1b7991e0d`.
Report digest:
`c5e12316c75f6e4b0e02cea3381449d926a4d4b2ebf4d1c80d9c6a74697c6a88`.
No historical Work is replayed.

> **Freeze evidence, not ontology.**
