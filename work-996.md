# Work 996 — uniqueness descends minimizers without averaging

Status: complete. Date: 2026-09-03.

The fixed-point and obstruction panels are in
[apoly/kahler_minimizer_descent.py](apoly/kahler_minimizer_descent.py), with
evidence in
[evidence/Kahler-minimizer-descent-v1.json](evidence/Kahler-minimizer-descent-v1.json).

## Fixed-minimizer theorem

If a group preserves a functional with a unique minimizer, that minimizer is
fixed: its translate is another minimizer and hence the same point.  This
argument uses no Reynolds projector and no inverse of the group order.

Seven cyclic rank-one Kähler panels verify potential and Hessian invariance,
including actions of order divisible by `p=3`.  Each minimizer is unique
modulo common rescaling and fixed by the action.  Thus bad characteristic
does not itself obstruct descent of a *unique class*.

When minimizers form a torsor under a gauge group `A`, only the class is
automatically fixed.  The obstruction to a fixed representative lies in

\[
H^1(G,A).
\]

The integral control is sharp: `C2` acts on the sign module by the affine
involution `T(x)=1-x`.  It has no fixed integer, representing the nonzero
class in `H¹(C2,Z_sign)=Z/2`; after inverting two it has the fixed point
`1/2`.  This locates the Work 989 Tate phenomenon on the gauge torsor rather
than on the unique harmonic class.

Combined with Work 992, an actual natural minimizer object with coherent
descent datum descends through the completed-solid `v`-sheaf.  Fixedness
alone does not construct that object or prove naturality.  Nor is a spherical
completion generally a finite Galois cover, so the full Question 6.24 stays
open.

> **Freeze evidence, not ontology.**
