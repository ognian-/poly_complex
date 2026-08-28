# Work 274 — Regularity, Ramification, Singularity, and Domain Loss

Status: complete.

Date: 2026-08-28.

## 1. Three different failure modes

The root constraint `y^2=x` is not singular at `(0,0)`: its full Jacobian is
`(-1,0)` and has rank one.  What fails is the projection to `x`, because the
vertical derivative `2y` vanishes.  Thus the implicit formula `dy/dx=1/(2y)`
cannot pass through the branch point, although the reverse parametrization
`x=y^2` remains valid.

The cusp `y^2=x^3` supplies the genuine singular control.  Its full Jacobian
vanishes at the origin and its Zariski tangent space has dimension two.
The inverse relation `xy=1` is smooth and projection-regular everywhere on its
guarded solution locus.

## 2. Nonregular factor control

For `(f1,f2)=(x^2,xy)`, the primitive relation

\[
yf_1-xf_2=0
\]

is not generated polynomially by the ordinary Koszul relation
`(f2,-f1)=x(y,-x)` without dividing by `x`.  The Koszul complex will still be
a chain complex, but it cannot be declared a resolution.  Work 275 must retain
this positive-homology witness.

## 3. Coefficient and domain sensitivity

Over `F5`, the root projection has a one-point branch fiber over zero and
observed two-point fibers over nonzero squares.  In characteristic two the
vertical derivative vanishes identically, showing that a set-level fiber
picture is insufficient.  Separately, elimination closure still erases the
puncture of `xy=1`.

```text
report identifier  Coh_poly/work274-constraint-singularity-controls/v1
report digest      bb569931ee5cbb1d192b728f8237fa24775f32d84cbdac66062f3957a07d04db
source sha256      6532b1472c92f2c1c696eea53947e0792c59b0db15c2dfe3a7723b31c703aa71
```

> **Freeze evidence, not ontology.**
