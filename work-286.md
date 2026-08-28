# Work 286 — Relative Cotangent Ramification

Status: complete.

Date: 2026-08-28.

For a one-variable hypersurface `B=A[u]/(f)`, this work realizes the relative
cotangent model in degrees one and zero,

```text
[I/I^2 --d_rel--> B du].
```

For `x -> t^2`, its differential is multiplication by `2t`.  Over
characteristic zero the fiber is acyclic away from `t=0`, while at the branch
fiber both `H1` and `H0` have dimension one.  In characteristic two the map is
zero at every tested fiber.

The absolute gradient of `t^2-x` is `(-1,2t)`, so the total root curve remains
smooth at the branch even though its projection ramifies.  The cusp control
`y^2-x^3` instead has zero absolute gradient at the origin.  The localized
inverse control is acyclic.  Thus etaleness, projection ramification,
total-space singularity, conditioning, and coefficient characteristic are
now separate typed observations.

```text
report identifier  Coh_poly/work286-relative-cotangent-ramification/v1
report digest      8efae342ddda898eb0cc7a15b2706e026e5c95d0d51cbd0cdbdc377efdec1328
source             faf66a56a7b22394960989416ebefcafe3325f4c86aab5c5660dd69347c558cc
```

No conditioning theorem is inferred from these homology dimensions.
