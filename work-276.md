# Work 276 — Constraint-to-Cellular Q/H/K Adapter

Status: complete.

Date: 2026-08-28.

## 1. A four-constraint extension

Adding the monic fresh-output constraint `t-w-s=0` to Work 275 gives a regular
four-constraint Koszul carrier.  Degrees one through four have ranks
`4,6,4,1`.  They admit the typed shift

```text
K1 constraint generators       -> cellular vertices
K2 pair syzygies                -> correction edges Q
K3 triple coherences            -> comparison faces H
K4 quadruple coherence          -> tertiary volume K.
```

At the explicit coefficient-evaluation point
`(x,z,s,u,v,w,t)=(1,0,0,2,3,-2,-1)`, all four constraint polynomials equal
one.  The specialized Koszul matrices in degrees 2, 3, and 4 are exactly the
oriented tetrahedral boundary matrices `d1`, `d2`, and `d3`.  All three
boundary squares commute without basis permutation or sign repair.

## 2. What the adapter forgets

The polynomial `f1-f2` is nonzero but specializes to zero, so the map is not
reflective.  At an actual solution all four coefficients instead vanish and
the Koszul differentials specialize to zero—not to cellular incidence.
Therefore the adapter compares boundary shape; it does not identify equation,
factor, and cellular semantics.

This sharpens object-per-dimension into object-per-coherence-degree with a
literal degree shift.  The same simplex incidence is a reusable interface,
while coefficient data records why the cells exist.

```text
report identifier  Coh_poly/work276-constraint-cellular-qhk-adapter/v1
report digest      804ed88089aa5589831d640787638e08e2709e17fc721cfd937c5c90c2483d7e
source sha256      058a5faa2f264541d3039f4e91679625a109e389dfbd3f89ca307a3f2201adbd
```

> **Freeze evidence, not ontology.**
