# Work 221 — HDAG/Work2 transition resolution meets the fold

Status: complete.

Date: 2026-08-28.

Fifth work of the Coherent Decorated Base-Change campaign.

## 1. A literal bridge

The bounded HDAG lineage map has 40 words of length at most three and six
semantic permutations. As a discrete chain map it has a raw degree-zero
kernel of rank 34, and its mapping cone has free homology profile

```text
(0,34,0).
```

Work 221 adds exactly 34 transition edges, connecting each same-realization
fiber as a tree. The transition boundary has rank 34 and six connected
components. The same fold now has an acyclic cone:

```text
(0,0,0).
```

Thus the new relation is precise:

\[
\boxed{
\text{same-realization transitions turn the raw fold kernel into boundaries}.}
\tag{221.1}
\]

This is how the Work2 topological line and the poly fold fit: the fold gives
the endpoint quotient, while transition cells resolve its fibers.

## 2. Corrected-base-change reading

The inclusion from the discrete presentation to the transition presentation,
with identity on semantic endpoints, is a strictly commuting square. It is
therefore the (Q=0) sector of the corrected theory.

The induced cone map is a chain map but not a quasi-isomorphism: it sends the
rank-34 loss class to zero homology because the target has acquired the
missing transitions. Equal fold endpoints do not imply equivalent
resolutions.

The tempting reverse map—identity on the 40 objects and deletion of all
edges—is not a chain map. Its residual is the forest boundary of rank 34.
A square correction (Q) cannot repair a vertical map that already fails the
chain-map law; one needs a different collapse or target.

## 3. Noncanonical geometry, invariant resolution

Choosing first versus last roots in each fiber changes the 34-edge boundary
matrix. Both choices nevertheless give the same acyclic cone. The transition
geometry is a chosen resolution, not a canonical ontology.

This echoes the HDAG result that canonical semantic realization can coexist
with noncanonical optimized representatives.

## 4. Pairwise without joint

The three witnessed pair histories form an unfilled triangle. Its augmented
cone carries one free class in degree two:

```text
(0,0,1,0).
```

Adding a formal comparison 2-cell fills the triangle and makes the cone
acyclic. The inclusion is again a strict (Q=0) square. But the fill does not
create a source history containing all three elements. It changes comparison
topology without certifying semantic joint realizability.

Deleting that 2-cell while keeping its boundary is not a chain map; the exact
reverse residual has rank one.

## 5. Object-per-dimension traction

This gives the object-per-dimension idea a concrete, non-ontological role:

- degree 0 stores lineage states or semantic objects;
- degree 1 stores witnessed changes inside fold fibers;
- degree 2 stores relations among changes or formal comparison fillers;
- the fold records semantic release;
- the cone measures what a chosen presentation has not resolved.

Dimension carries chain-level duty here, not a universal assignment of one
mathematical operation to one dimension.

## 6. Boundary

Realization fibers, P4 partition-forest complexes, EML occurrence fibers, and
factor COPY modules remain distinct. Cone homology is presentation-sensitive,
and no all-length Čech or global fold theorem is claimed.

The report identifier is

```text
Coh_poly/work221-hdag-transition-resolution-bridge/v1
```

with digest

```text
40fbaa5272c2992f22bc6f25f2a6993c9b90c1b4eccc2628d745851d2d4649f1
```

Work 222 tests whether branch data behaves as a genuine coefficient system
over corrected squares rather than as an annotation erased by the fold.
