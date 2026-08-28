# Work 287 — The Nonregular Resolution Gap

Status: complete.

Date: 2026-08-28.

For `I=(x^2,xy)` in `Q[x,y]`, three objects are now kept distinct.

1. The absolute conormal truncation has Jacobian
   `[[2x,y],[0,x]]`; at the origin its two-term fiber is zero and has
   dimensions `(H1,H0)=(2,2)`.
2. The Koszul complex has the primitive cycle `(-y,x)`, while its boundary is
   only `x(-y,x)`.  Hence `H1` survives as `Q[x,y]/(x)`; the regular `(x,y)`
   control has no such class.
3. The exact ideal-module resolution begins `R -> R^2 -> I` with syzygy
   `(-y,x)`.  After base change to `B=R/I`, that map composes with the
   conormal Jacobian to zero, but `x` kills the syzygy.  Adding `d3=x` still
   leaves both `x` and `y` in its kernel.

The last calculation is valuable precisely because it does not close.  A
simplicial/cofibrant polynomial-algebra resolution is the exact missing
constructor needed for genuinely higher cotangent claims.  The module
resolution, Koszul homology, and naive conormal complex are not renamed as
that constructor.

```text
report identifier  Coh_poly/work287-nonregular-conormal-resolution-gap/v1
report digest      419b2c11297a5c2f80f759e8af4ec9b248bda3e4a233e730b0373122fd81ce78
source             08d9a367c9c35b87d50548cdd44a02aef9d015c9311bb51e6954921ac92bb9c4
```

This is a frozen reopening path, not a frozen dead end.
