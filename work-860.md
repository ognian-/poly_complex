# Work 860 — Idempotent folds retain a curvature receipt

Status: complete. Date: 2026-09-02.

The executable corner experiment is
[apoly/lozenge_idempotent_compression.py](apoly/lozenge_idempotent_compression.py),
with canonical evidence in
[evidence/lozenge-idempotent-compression-v1.json](evidence/lozenge-idempotent-compression-v1.json).

## Curved corner law

For a degree-zero idempotent `p`, define

\[
d_p(a)=p(da)p,
\qquad r=dp.
\]

All eight diagonal idempotents in the finite graded path algebra fixture
verify

\[
\boxed{F_p=p\bigl(F+r^2\bigr)p,\qquad d_p^2=[F_p,-],}
\]

and the Bianchi obstruction compresses as `d_p F_p=p(dF)p`.  Only a
horizontal idempotent with `dp=0` permits the simpler `F_p=pFp`.

## Sharp fold receipt

Take the graded path algebra of `0 -> 1 -> 2`, let `D=x+y`, `F=D^2=z`, and
compress to the vertices `{0,2}`.  Then

\[
dp=x-y,
\qquad (dp)^2=-z,
\qquad F_p=p(z-z)p=0.
\]

The compressed differential is flat.  Naïve compression retains `pFp=z`;
its adjoint action on `e_0` is nonzero and disagrees with `d_p^2 e_0=0`.
Thus `(dp)^2` is the exact information lost by forgetting how the selected
corner sits in the ambient curved algebra.

This is the promised fold principle in a literal carrier:

\[
\boxed{\text{compression} = \text{restricted curvature}+
\text{attachment receipt}.}
\]

The full Lozenge star, positivity, trace, and Lefschetz structures require
additional self-adjointness and commutation guards; they are not inferred
from this algebraic corner fixture.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -m lozenge_idempotent_compression
```

All 13 checks pass across eight idempotents and eighteen corner-basis
panels. Archive SHA-256:
`b6d71514040b4589907051d1ec0962731e789173c5563f64c4adc2c3debb142a`.
Report digest:
`1a47b83645064e016d5802800bb152ab7deb9ac7a9a38bd7ff4d9aeb5acad033`.

No historical Work was replayed.

> **Freeze evidence, not ontology.**
