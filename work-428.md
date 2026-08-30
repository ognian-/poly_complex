# Work 428 — The mixed second layer splits, but the series reopens

Status: complete. Date: 2026-08-30.

Work 421 left 450 curvature--Connes terms closed but deliberately unsplit.
They are not obstructions.  Exact multigraded elimination produces six
normalized fillers:

```text
basis   multidegree   residual   filler
y^2       (1,7)          40        90
x         (2,5)          50        38
xy        (2,6)          70        74
xy        (5,2)          50        12
xy^2      (2,7)         100       114
xy^2      (5,3)         140       207
                         ---       ---
                         450       535
```

Every filler is normalized and satisfies, entrywise,

```text
b c_(fu) + b_0 c_u + B c_f = 0.
```

These are six earned semantic 2-cells in the curvature/Connes bicomplex.
Both boundary legs matter: before cancellation, `b_0 c_u` has 140 terms and
`B c_f` has 390, with three classes using both simultaneously.

An orthogonal pure-curvature probe also completes the entire second layer
for the unit class.  Its three multigrades `(1,9)`, `(4,5)`, and `(7,1)`
contain 320 residual terms and receive 726 exact normalized filler terms.
Thus closedness was not disguising a low-order obstruction in either the
mixed sector or this full pure sector.

The result does not make the negative-cyclic series finite.  Applying the
perturbations once more exposes

```text
B c_(fu) across all classes          427 terms,
b_0 c_(fu) across all classes       7337 terms,
b_0 c_(ff) for the unit            10148 terms,
B c_(ff) for the unit                889 terms.
```

The first, third, and fourth displayed tails are verified ordinary
Hochschild cycles.  In particular, the `u` direction reopens after the mixed
filler even though `B c_u=0` at the preceding layer.  The perturbation grid
is recursive rather than triangularly terminating.

The six new 2-cells are distributed across basis classes as
`0,0,1,1,2,2`.  Work 427 therefore warns against immediately tensoring them
with Coxeter transport: an equivariant second-layer attachment first needs
its own explicit stabilization.  No higher product cells or MF source cells
are attached here.

```text
report  Coh_poly/work428-e6-second-bar-coherence/v1
digest  4b6a3ad8ecc4c13831cd8c822ffd99911233d43f10e1f091927251e11a295638
```

> **Freeze evidence, not ontology.**
