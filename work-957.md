# Work 957 — the associahedral carrier becomes all-arity and operadic

Status: complete. Date: 2026-09-03.

The construction is
[apoly/operadic_associahedral_carrier.py](apoly/operadic_associahedral_carrier.py),
with frozen evidence in
[evidence/operadic-associahedral-carrier-v1.json](evidence/operadic-associahedral-carrier-v1.json).

## Theorem

For every `n >= 1`, planar full binary trees with `n` ordered leaves are in
canonical bijection with triangulations of the convex `(n+1)`-gon.  The map
is recursively defined by sending the root split after leaf `k` to the unique
triangle incident to the distinguished base edge with third vertex `k`.

The inverse finds that unique base triangle and recursively reconstructs the
two subtrees.  Structural induction on `n` proves the two recursions are
mutual inverses.  The same local picture proves that an associativity rotation
replaces exactly one quadrilateral diagonal, and every diagonal flip recovers
one rotation.  Thus the bijection is an incidence isomorphism in every arity,
not merely the arities reconstructed in Theory 62.

## Operadic compatibility

Grafting a tree `S` into leaf `i` of `T` corresponds literally to inserting
the polygon of `S` into boundary edge `(i,i+1)` of the polygon of `T`:
reindex the outer vertices, take the transformed outer triangles, and union
the shifted inner triangles.  The recursive tree map sends the graft to this
union.  This makes the carrier compatible with nonsymmetric operadic
composition.

The executable panel checks both inverse equations and exact rotation/flip
incidence through eight leaves: 626 objects and 1,728 incidence edges.  It
also checks 891 graft instances in twenty arity panels.

Equal Catalan counts remain insufficient.  A constant map has the right
source and target cardinalities but is not injective; an arbitrary object
bijection breaks incidence; and omitting the inserted inner triangulation
breaks grafting.

This theorem upgrades the strongest finite bridge of Theory 62 without
identifying any semantic realization carried over it.

> **Freeze evidence, not ontology.**
