# The type-A3 cluster-word carrier

Status: exact finite carrier established at Work 2054.

For the Coxeter element `c=123`, the lexicographically first `c`-sorting word
for the longest element of `S4` is `123121`.  The cluster word is therefore

\[
Q=c\,w_0(c)=123123121.
\]

The subword complex `Delta(Q,w0)` has nine position vertices and fourteen
three-element facets.  Sending position `i` to the `i`-th diagonal of a
hexagon in lexicographic order is an explicit simplicial isomorphism: every
subword facet maps to a triangulation and every triangulation occurs.  It
preserves all 21 compatible pairs and all 21 flips.  The resulting boundary
has Euler characteristic `9-21+14=2` and each edge lies in two facets.

There are twelve abstract graph isomorphisms, reflecting the hexagon's
dihedral symmetry.  The word/position order selects the lexicographic one;
the finite carrier is not called canonical after forgetting that order.

This realizes the missing nine-vertex associahedral port while preserving
the earlier negative result: the old six-position staircase carrier is not
itself this cluster complex.  Work 2055 must construct a typed relation
between them.

Source boundary: The construction is the finite `A3` instance of Ceballos,
Labbé, and Stump, Theorem 2.2, which identifies
`Delta(c w0(c),w0)` with the `c`-cluster complex.  See
[arXiv:1108.1776v4](https://arxiv.org/abs/1108.1776).  The counts and explicit
diagonal map below are independently enumerated in the repository.

Evidence: [cluster-word certificate](evidence/A3-cluster-word-carrier-v1.json).
