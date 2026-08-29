# Work 390 — Independent D4 Thimble–Period Adapter

Status: complete. Date: 2026-08-29.

An independent non-diagonal control now reaches geometry without using the
primary HPL construction.  Over

```text
Q(c,s)/(c^3-2,s^2-3),
U=(x+y/s)/c,  V=(x-y/s)/c,
```

one has the literal identity

```text
x^3+x y^2 = U^3+V^3.
```

The induced four-by-four top-form matrix sends the `D4` Jacobian basis
`{1,x,y,y^2} dx dy` to `{1,V,U,UV} dU dV`.  Its determinant is
`-27s/4`, so composing it with the Work-376 `K_(3,3)` Fourier map gives a
literal chain quasi-isomorphism.  The algebraic coefficient extension and the
`C3 x C3` phase torsor are retained.

Residue transport is exact.  In the original `D4` frame it gives, among other
entries,

```text
Res(y^2) = -1/2,
Res(x^2) = 1/6,
Res(det Hess f) = Res(-8 y^2) = 4 = mu(D4).
```

Nine oriented rapid-decay product thimbles are now explicit rays.  Their 36
period entries factor as

```text
(1/9) Gamma((i+1)/3) Gamma((j+1)/3)
      t^((i+j+2)/3) zeta_3^(r(i+1)+s(j+1)).
```

Nonzero Gamma factors and exact character orthogonality give an invertible
symbolic period matrix without numerical integration.  The branch of
`t^(1/3)` and every ray are recorded.

This is an orthogonal validation of the adapter architecture, not a general
non-diagonal theorem: `D4` becomes diagonal after an algebraic linear change.
The comparison between rapid-decay thimbles and finite-Milnor join cycles is
still a named Laplace/vanishing-cycle theorem, not a locally built map.

```text
report  Coh_poly/work390-d4-thimble-period-adapter/v1
digest  5d42ddba30f7bd1fbd269e6f4cba9fb08e9b3b7cf9d9606021d2bb6303001d4f
source  2ef03e5d656005a057c072226762cf64ffe41a71b7a203b12691c11a81087d23
```

> **Freeze evidence, not ontology.**
