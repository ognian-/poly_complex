# Work 245 — Oriented cellular descent carrier

Status: complete.

Date: 2026-08-28.

## 1. A third carrier now realizes the full degree pattern

The carrier is the integral cellular chain complex of one oriented triangle,
with ranks `(3,3,1)`. A point complex maps to each vertex presentation. The
three edge generators are literal degree-one homotopies filling the defects
between those presentation maps, and all three corrected cone comparisons are
chain maps.

Pasting edge squares `01` and `12` gives correction `(1,1,0)`. The direct
`02` square gives `(0,0,1)`. Their difference `(-1,-1,1)` is exactly the
boundary of `H=-f012`. The induced corrected cone maps are related by the
forced nonzero cone homotopy. Keeping the opposite face sign leaves residual
`(-2,-2,2)`.

This carrier is independent of both previous mechanisms: no contractible
coherence summand was added and no rank was skipped to make room for `H`.

## 2. Geometry and meaning remain typed

The face is a supplied oriented cell, not inferred from the edge cycle. With
edge cochain `(2,-1,4)`, both evaluation on its boundary and the cellular
coboundary on the face equal `-3`, giving literal discrete Stokes.

That admits a cellular/Stokes reading. It does not infer an ETP proof, HDAG
history, or branch witness. Removing the face removes the admission as well as
the available degree-two generator.

## 3. Object-per-dimension gains bounded traction

On this carrier, the slogan becomes exact:

```text
vertices = presentations
edges    = corrections
faces    = comparisons between corrections.
```

This is real support for object-per-dimension, but it remains a local theorem
of an admitted oriented cellular sector, not a global ontology.

> **Freeze evidence, not ontology.**
