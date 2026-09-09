# EML, factorization, ETP, and object-degree receivers

Status: exact typed adapter at Work 2386. Date: 2026-09-09.

At `(x,y)=(0,1)`, the EML primitive has first jet

```text
d(exp(x)-log(y)) = dx-dy,
```

which supplies the signed seed `(1,-1)` of the connection packet.  On a
chosen two-triangle fill, vertex gauges, edge-plus-diagonal cochains, and face
curvatures form an object-per-dimension complex `C^0 -> C^1 -> C^2` with
`d^2=0`; over `Q` its degree-one cohomology vanishes.  The hostile seed has
curvature matrix `-2Q`, with

```text
det(-2Q)=-4,  SNF=(-2Q)=(2,2),
lambda^2-4=(lambda-2)(lambda+2).
```

Factorization and Smith theory therefore receive the same defect.  An ETP
two-cell can accept the zero-curvature packet as a declared filler, while the
nonzero packet remains its addressed obstruction.  Each arrow has a visible
kernel: EML lacks the cycle, factorization lacks gauge isotropy, and ETP needs
the boundary declaration.

Evidence: [certificate](evidence/EML-factor-object-receiver-v1.json).
