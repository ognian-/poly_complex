# Work 947 — Catalan convolution is an integral automorphism of a completed tower

Status: complete. Date: 2026-09-03.

The executable construction is
[apoly/integral_catalan_tower.py](apoly/integral_catalan_tower.py), with
evidence in [evidence/integral-Catalan-tower-v1.json](evidence/integral-Catalan-tower-v1.json).

## Result

At level `n`, let

\[
M_n=\mathbf Z[z]/(z^{n+1})
\]

and let `L_C` be multiplication by the Catalan series.  In coefficient
coordinates it is a lower-triangular integral matrix with diagonal one.
Across levels zero through twelve, every matrix is unimodular, its integral
inverse is multiplication by

\[
C(z)^{-1}=1-zC(z),
\]

and both directions commute with coordinate truncation.  The associated
graded map for the z-adic filtration is the identity.

The compatible operator powers satisfy

\[
L_C^m A_x=A_{x+m}
\]

in all 416 tested coefficients.  Thus the harmonic-Catalan transport is not
only a finite identity: it is an integral filtered automorphism candidate
on the completed object `Z[[z]]`.

Each finite fold forgets a nonzero tail, while the inverse system retains
all finite observations.  Exactness of inverse limits is intentionally
deferred to the derived-limit work; compatibility alone does not prove it.

> **Freeze evidence, not ontology.**
