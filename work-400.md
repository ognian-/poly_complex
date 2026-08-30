# Work 400 — Coordinate/HPL Gauge Identification

Status: complete. Date: 2026-08-30.

The analytic and homological transports are the same on the minimal carrier.
Pull each diagonal basis form through `Psi_t`, retain the full volume
Jacobian, and apply the corrected HPL projection.  The resulting matrix is
coefficient-for-coefficient

```text
p_t Psi_t^* i_0 = G.
```

Pullback through the forward map gives

```text
p_0 Phi_t^* i_t = H = G^(-1).
```

Both identities hold through the declared rectangular `(t^6,u^2)` window;
the matrices also satisfy the Gauss–Manin differential equation.  The
`x`-first and `y`-first contractions give the same result.

This is not merely matrix coincidence.  For every pulled basis cycle, the
strong-retract formula materializes

```text
Psi_t^* i_0 - i_t G
  = D_t h_t Psi_t^* i_0.
```

The homotopies are nonzero, so the square is homotopy-commutative rather than
strict on chosen representatives.

The unequal `C=0` and `C=1` Moser flows also produce the same minimal `G`.
Their difference is geometric motion along level sets that disappears under
the fold, with explicit chain homotopy witnesses.  Consequently the candidate
nontrivial orthogonal residual gauge is refuted for this family: no unexplained
factor remains after coordinate pullback.

```text
report  Coh_poly/work400-coordinate-hpl-comparison/v1
digest  9e17d87795e21452138cc2f10f2282f2b9af2b64fceb3ea94847bb023bbc5745
source  7d4296508a066fb9e1794787e27ab60a5d3f9fe6131da8778e5d50958e83b412
```

> **Freeze evidence, not ontology.**
