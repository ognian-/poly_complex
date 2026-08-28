# Work 248 — Triple coherence under rectangular coefficients

Status: complete.

Date: 2026-08-28.

## 1. `H` and its boundary change coefficients together

For a free coefficient module `A` and the triangle boundary `d2`, the triple
equation is

```text
Q = (d2 tensor I_A) H.
```

For every integral rectangular map `u:A→B`, the checked mixed-product square
gives

```text
(I_edges tensor u) Q
  = (d2 tensor I_B) (u H).
```

The experiment exercises a split injection `Z^2→Z^3`, a projection
`Z^2→Z`, and injective scaling by two. It also checks sequential versus
composite transport for both `Q` and `H`. The identity is dimension-generic;
the examples attack rectangular order and shape.

## 2. Preservation emphatically does not imply reflection

Under the projection `(a,b)↦a`, the nonzero coefficient vector `(0,1)` and
the corresponding nonzero edge obstruction are both killed. The target sees
zero and remains a valid transported equation, while the source class was not
zero. This is an explicit nonfaithful counterexample to reflection.

A split monomorphism reflects zero by its integral retraction. Scaling by two
also reflects zero although it has no integral retraction. Thus “split” is a
convenient sufficient hypothesis, not the exact boundary; injectivity is the
relevant elementary condition for these free modules.

Coefficient changes into torsion modules and their derived `Tor` effects are
left open rather than forced into the rectangular-free result.

## 3. Consequence

The earlier coefficient law now reaches genuine triple coherence: it moves
not just correction equations but an intrinsic carrier face. What remains
one-way is equally important—base change can erase precisely the obstruction
information an optimizer or descent checker might need.

> **Freeze evidence, not ontology.**
