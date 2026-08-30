# Work 402 — Metric and Ramification Transport

Status: complete. Date: 2026-08-30.

Two distinct metrics now travel through the Moser–fold route.

Before folding, the coordinate germ pulls back the flat complex-bilinear
metric:

```text
g_Psi=(D Psi)^T(D Psi).
```

Its coefficients are nonconstant and its off-diagonal angle term is nonzero,
but

```text
det(g_Psi)=det(D Psi)^2
```

exactly.  The inverse metric exists on the guarded chart, and all sixteen
formal Riemann-curvature components vanish through order seven.  Variable
lengths and angles therefore record coordinate distortion, not intrinsic
curvature: the metric is a pullback of a flat one.

After folding, the six-dimensional carrier has the higher-residue metric.  Its
connection satisfies

```text
partial_t K=A(u)^T K+K A(-u),
G(u)^T K_t G(-u)=K_0.
```

Because Work 400 identifies `G` with coordinate pullback, this is now a
coordinate-induced residue isometry.  It is not the rank-two Euclidean metric,
and metric compatibility alone does not create a Frobenius manifold.

The intrinsic divisors are separated:

```text
J_Psi=U*S^(-3/4),
R_Psi=div(U)       on the selected analytic branch domain,
B_Psi=div(S)       for the fourth-root cover.
```

Neither meets the guarded local chart; neither is declared globally empty.
The ramified control `(x,y)->(x^2,y)` has Jacobian `2x`, ramification `[x=0]`,
and pullback-metric determinant `4x^2`, correctly blocking isomorphic fold
transport at the origin.

```text
report  Coh_poly/work402-moser-metric-ramification/v1
digest  0e3980886e35a8b69e029430f67a3a5538031420d49f5a5cd29c930b1220f824
source  d0f6e78e2d39a2ad6197da62569b4450e0bdf87fa5017a9dde7cb5da0bf5bdd3
```

> **Freeze evidence, not ontology.**
