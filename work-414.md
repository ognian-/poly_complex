# Work 414 — The Pairing Gap Is a Monodromy Polarization

Status: complete. Date: 2026-08-30.

The residue and vanishing-cycle pairings now meet on the same six literal
rectangle cycles, but they do **not** become the same form.  The edge-dot Gram
matrix is `Cartan(A2) tensor Cartan(A3)`, with determinant `432`; the
symmetrized tensor-Seifert/E6 intersection matrix has determinant `3`.

Their difference is nevertheless exact and unexpectedly economical.  If
`M` is the Work-413 Coxeter monodromy, then

```text
D = G_dot^(-1) C_E6
  = ((M+M^-1)^2 - 2(M+M^-1) + 3I)/12,

C_E6 = G_dot D.
```

The operator `D` is invertible, `G_dot`-self-adjoint, commutes with monodromy,
and has determinant `1/144`.  In the exact `Q(zeta_12)` Fourier chart it is
diagonal, with weights

```text
1/2-sqrt(3)/6, 1/2, 1/2+sqrt(3)/6,
1/2+sqrt(3)/6, 1/2, 1/2-sqrt(3)/6.
```

Thus the residue/edge metric and integral E6 polarization share their
reciprocal-character support but differ by a non-scalar spectral reweighting.
This is stronger than a rank or spectrum match and more precise than calling
the forms identical.  The asymmetric Seifert lift is recovered exactly by

```text
L = C_E6 (I-M)^(-1).
```

There is also an all-order special-fibre result.  In the Work-386
local-cohomology recursion for `f_0=x^3+y^4`, a positive x-recursion would
require `i+p >= 4` although the basis permits at most `2`; a positive
y-recursion would require `j+q >= 6` although the basis permits at most `4`.
Consequently every positive-`u` coefficient vanishes, not merely those
materialized through `u^8`.  The complete special-fibre higher-residue form
is exactly the residue form, and `D` transports it to the E6 intersection
polarization.

This does not construct the lambda-family higher-pairing transport, a
chain-level analytic thimble comparison, or the MF negative-cyclic pairing.
Those remain typed ports rather than being inferred from the closed
special-fibre loop.

```text
report  Coh_poly/work414-e6-pairing-polarization/v1
digest  ef61f4bbb00e47b591740a7c872912b7074c2d1ce13cc7a9fa2100b1c8712365
```

> **Freeze evidence, not ontology.**
