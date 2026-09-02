# Work 823 — Presentation covariance is witness transport

Status: complete. Date: 2026-09-02.

[apoly/presentation_move_transport.py](apoly/presentation_move_transport.py)
checks product, inverse, and conjugation moves in the exact free-group ring
and under a noncommuting representation. Canonical evidence is in
[evidence/presentation-move-transport-v1.json](evidence/presentation-move-transport-v1.json).

## Equivalent moves do not make witnesses literally equal

Relator residuals transform by

\[
R(rs)=R(r)+\rho(r)R(s),\qquad
R(uru^{-1})=\rho(u)R(r)\rho(u)^{-1},
\]

with a corresponding inverse law. Fox columns obey their product,
conjugation, and inverse transport formulas. Conjugating a relator changes
its literal Fox column; what remains invariant is the transported zero locus
and the associated admitted semantics.

Replacing the second relator by its product with the first, or by a
conjugate, preserves twisted homology on all 207 fresh scalar panels. This
provides a first presentation-covariance layer without claiming a complete
Tietze calculus or silently quotienting away provenance.

The reflective implication is precise: presentation witnesses should pack
modulo certified transport morphisms, not by hashes of literal matrices and
not by deleting the presentation coordinate.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -m presentation_move_transport
```

All 13 checks pass across 85 bounded words, 7,225 word pairs, and 207
scalar presentation panels. Archive SHA-256:
`9d9f6e5af8f680eb8e6010812438405f6ade3bc508e456b38b18422a936c0877`.
Report digest:
`c53aefe910b30bf2aa58960d43e547984319dc79c5577bec0bbf75f0f4184f11`.

No historical Work was replayed.

> **Freeze evidence, not ontology.**
