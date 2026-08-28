# Work 236 — Factor ETP adapter and the conormal proof hole

Status: complete.

Date: 2026-08-28.

Seventh work of the Coherent Fibered Descent campaign.

## 1. The missing factor proof adapter now exists

Work 224 left the actual factor correction unfilled because it lacked a
factor-to-proof signature adapter and declared constructor. Work 236 supplies
both. The adapter names the coarse three-occurrence pending star, the refined
pending–midpoint–release path, both composite routes, the three corrected
occurrence addresses, orientation `(-1,1)`, and the exact `Q` boundary.

The resulting `rewrite:2` cell is proof-relevant by declaration, not because a
homotopy happened to exist. It is factor-specific and is not advertised as the
native magma-term ETP signature.

## 2. Proof transport follows the conormal diagonal

Transport along

```text
j = [1,1]^T : Z → Z²
```

sends both route matrices and `Q` to their literal tensor products with `j`.
The refined proof cell retains the base cell digest as child provenance, and
its cone and homotopy-fiber maps are exact. The formerly missing factor entry
in the bounded Work-224 inventory is therefore closed; the unrelated native
non-Boolean triangle remains open.

## 3. The anti-diagonal sharpens the result

The refined proof boundary module is `Z²`, while the transported proof filler
has boundary `(1,1)`. Its relative proof cokernel is one free copy of `Z`.
The covector `[1,-1]` annihilates the transported defect and correction, so
the supplied proof is completely blind to the internal normal direction.

There is an integral subtlety. The diagonal and anti-diagonal vectors form a
matrix of determinant `-2`; together they span an index-two sublattice. Thus
`(1,-1)` represents twice a primitive quotient generator, not the primitive
class itself. Segment swap negates it. This recovers the old absence of a
swap-invariant integral collapse in a proof-relevant form.

The relative hole may be reopened by choosing a left or right oriented
primitive proof, retaining two swapped generators, or inverting two. None is
selected here. The result strengthens both ETP and factorization without
pretending that conormal geometry alone manufactures every proof cell.
