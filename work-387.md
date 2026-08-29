# Work 387 — Gauss–Manin and Higher-Pairing Transport

Status: complete. Date: 2026-08-29.

The deformation parameter now carries a literal Gauss–Manin connection.  In
the Work-372 convention,

```text
nabla_lambda = partial_lambda + (x^2 y^2)/u.
```

HPL reduction of multiplication by `x^2 y^2` produces its six-by-six formal
connection matrix.  Although the formula appears to have a `u^-1` pole, the
primary `E6` matrix has none: the tangent monomial satisfies

```text
x^2 y^2 = (y^2/3) partial_x(x^3+y^4).
```

Thus the deformation is infinitesimally tangent to right equivalence, and the
connection is regular on the formal `lambda` disk.  This is stronger than
constant Milnor number, but it is not yet called a global coordinate change.

The contrast is sharp.  For the modal control
`x^4+y^4+lambda*x^2 y^2`, the tangent survives in the leading Jacobian
algebra, the connection has one simple `u^-1` pole, and the discriminant
`lambda^2-4` records the two nonisolated fibers.

The Work-386 higher-residue matrix is horizontal in 1,008 exact coefficient
equations:

```text
partial_lambda K = A(u)^T K + K A(-u).
```

A recursively constructed gauge `G`, with `G(0)=Id`, also satisfies

```text
partial_lambda G = -A G,
G(u)^T K(lambda,u) G(-u) = K(0,u)
```

through the declared `(lambda^7,u^2)` window.  The gauge has no negative
`u` powers.  It is a literal cohomological transport, while a global analytic
right-equivalence remains a separate question.

```text
report  Coh_poly/work387-gauss-manin-higher-transport/v1
digest  273eed907bfc4db39557df44c2116c3118de6371189c7ac084ca398c2a056914
source  c30089f64e972fda601b22ea6076ac286ae5593720c1c95d498c983570a42b72
```

> **Freeze evidence, not ontology.**
