# Work 763 — Plot sheaves and descent

Status: complete. Date: 2026-09-02.

[apoly/plot_sheaf_descent.py](apoly/plot_sheaf_descent.py) builds finite
function, branch, and jet sheaves on the generated plot family.  Evidence is
frozen in
[evidence/plot-sheaf-descent-v1.json](evidence/plot-sheaf-descent-v1.json).

## Local-to-global checks

Thirteen plot schemas range over source dimensions zero through three.  All
156 compatible restriction families glue uniquely.  Branch-sheet conflicts
on overlaps and conflicts between two occurrences of the same quotient point
are rejected.

In the ordinary function-sheaf sector, twenty finite comparison panels satisfy
both unit/counit-style round trips:

\[
\widetilde D\widetilde C\theta=\theta,
\qquad
\widetilde C\widetilde D F=F.
\]

Twelve quotient panels independently recover the kernel-pair descent law.

## A useful non-equivalence

Two plot sheaves with the same values but different first and second jets have
the same topological value shadow.  Therefore the value-shadow adapter is not
faithful:

\[
F_{j^2}\ne G_{j^2},
\qquad
\widetilde D_{\mathrm{value}}F
=\widetilde D_{\mathrm{value}}G.
\]

This is the first explicit residual of the smooth/topological bridge.  It
supports using the sheaf adjunction as a typed comparison, not an identity.
The construction remains a finite function-sector model and does not claim
the general theorem of arXiv:2609.00770.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -c \
  'import plot_sheaf_descent as m; print(m.self_check())'
```

All 17 checks pass.  Archive SHA-256:
`f6e8043ff7ccd464e7154a4c7970da1473f239f9752b186cf1bdf00743ff7ba0`.
Report digest:
`36212397578bfe98ebec6091d05379006b5f85ea2d56c3442f43ff876e9fabed`.

> **Freeze evidence, not ontology.**
