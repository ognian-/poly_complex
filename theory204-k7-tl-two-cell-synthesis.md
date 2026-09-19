# Theory 204: the K7/TL6 two-cell lift

The graph comparison from Theories 201--203 now extends one dimension upward
on the registered finite receiver.

## Exact carriers

The (K_7) rotation graph has 132 vertices and 330 addressed edges.  Its
induced chordless 2-faces are exactly

\[
180\ \text{squares}+120\ \text{pentagons}=300,
\]

the expected associahedral two-face count.  Every oriented boundary has zero
vertex boundary.  Deleting one boundary edge or replacing signed incidence by
unsigned incidence makes this fail.

The TL6 relation graph has 132 vertices and 476 addressed edges, hence cycle
rank (476-132+1=345).  It contains 864 induced squares.  Reconstructing the
left/right TL operations on every edge identifies 780 of these as genuine
commuting diamonds: opposite sides carry the same operation, and the two
operations either act on opposite sides or are distant same-side generators.
Their oriented boundaries already have rank 345.  Thus native commuting
diamonds span the entire graph cycle space; the 4,436 induced six-cycles add
no boundary rank.

## Lift result

The common-spine transport fixes each common edge and replaces each
rotation-only edge (u\to v) by

\[
p(v)-p(u),
\]

where (p(-)) is the kernel-checked common rooted path.  Every one of the 300
oriented (K_7) two-face boundaries then has an integral lift through the 780
native TL commuting diamonds.  The coefficients used are only

\[
-2,-1,1.
\]

Across the 300 faces the solver uses 1,275 addressed diamond occurrences in
total (mean (17/4), maximum 23).  This is stronger than mere rational span
membership and stronger than filling by freely adjoined anonymous cells.

The conclusion is receiver-local: it proves a two-chain lift into the
registered finite TL6 commuting-diamond complex.  It does not identify the
two complexes, prove a planar-algebra completion, or supply higher
coherences among the lifts.

## Conceptual consequence

The former (79/120/266) graph-level comparison is not an isolated rank
coincidence.  Once rotation-only edges are relifted through the common spine,
all elementary associahedral square and pentagon coherences become integral
composites of TL commuting squares.  The pentagon does not have to map to one
pentagon-shaped receiver cell: it is resolved by a two-chain of local
diamonds.  This is precisely the kind of higher relation transport the
global atlas was intended to make visible.

The formal interface in `EnvLean.K7TwoCellLift` separately proves that:

1. chain transport makes a source boundary into a target cycle;
2. a free filler can always be attached to a chosen cycle;
3. a native filler is equivalent to membership in the receiver's existing
   degree-two boundary range.

The exact finite computation establishes item 3 for all 300 registered
faces; the Lean theorem prevents that evidence from being confused with the
weaker items 1 or 2.

> **Freeze evidence, not ontology.**
