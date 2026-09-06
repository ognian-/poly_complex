# The \(U_{2,4}\) marked-grove exclusion theorem

Status: proved by universal finite reduction and exact exhaustive
reconstruction. Date: 2026-09-06.

## Theorem

No generalized fixed-partition marked network has support matroid
\(U_{2,4}\).

Suppose otherwise.  Its four ground elements are graph edges and every one of
their six pairs is a grove inducing the same boundary-label partition.

1. No edge can be a graph loop, because a pair containing it would not be a
   forest.  No two can be parallel, because their pair would be cyclic.
   Thus the four elements form a simple four-edge graph.
2. The four edges touch at most eight vertices.
3. An isolated vertex in a valid grove must carry boundary labels.  All such
   labels form one entire singleton component of the target partition;
   deleting that vertex and block changes no edge support.  Repeating removes
   all isolated vertices.
4. If several labels occupy one vertex, they must lie in one target block or
   the grove family is empty.  They can be merged for the support question.
   Hence the remaining datum is a nonempty subset of boundary vertices and a
   partition that is determined by any one of the six forests.

It therefore suffices to enumerate, for \(3\le n\le8\), every labelled simple
four-edge graph and every nonempty boundary subset.  For each datum compute
the six two-edge forests.  A realization would require every component of
every forest to meet the boundary and all six induced boundary partitions to
coincide.

There are exactly

\[
 \sum_{n=3}^8 {\binom n2\choose4}(2^n-1)=6{,}073{,}950
\tag{U.1}
\]

graph--boundary panels.  Exact bitset enumeration finds zero realizations.
The reduction above is universal; this is not extrapolation from a random
corpus.

## Why this is a structural boundary

The generalized marked-grove matroid class is minor-closed by Work 1536.  A
matroid is binary exactly when it has no \(U_{2,4}\) minor.  Consequently

\[
 \boxed{\text{every matroidal generalized marked-grove support is binary}.}
\tag{U.2}
\]

The classical binary-minor characterization is used only at this final
matroid statement; the nonrealizability of \(U_{2,4}\) is proved natively.

Nonregularity and instability must still not be identified.  The
\(U_{2,4}\) basis polynomial is the elementary symmetric polynomial
\(e_2(x_1,x_2,x_3,x_4)\), which is real stable, even though \(U_{2,4}\) is
not regular.  At the all-one field its Rayleigh difference is \(3>0\) for
every pair.  The next frontier is therefore the remaining binary excluded
minors, not the false implication ``nonregular means unstable.''

> **Freeze evidence, not ontology.**
