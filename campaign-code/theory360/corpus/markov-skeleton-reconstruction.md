# Source-local reconstruction of the finite-triangulation obstruction

Source: 2609.22737v1, KV-affineCY.tex, Theorem
`thm:markov-not-locally-closed`, its proof, and
`lem:vertex-accumulation` (lines3068–3146). The geometric description of
exceptional rays and the special skeleton remains an imported source premise;
the topological contradiction and the explicit accumulation formula are
reconstructed here. This is not independent verification of every valuation,
finite-generation, tropical, or hyperbolic-geometry input.

The named receiver is U=A^3 minus the Markov cubic
`xyz+x^2+y^2+z^2=0`, in characteristic zero, with log-CY-Fano compactification
`(P^3, overline(S)+H;0)`. Its Vieta-involution subgroup G acts on the dual
complex. Source premises say each orbit vertex v in G.VPi lies in the special
skeleton and has a neighborhood where the nonspecial set is exactly one
*open* exceptional ray emanating from v. Locally the special set is therefore
`R^2 minus {(t,0):t>0}`. Its closure includes that ray, and v has no relative
neighborhood in the closure consisting of special points.

The orbit vertices in the i-th normalized chart are
`(p/(p+q), q/(p+q), 3-2/(p+q))`, with p,q>=0 coprime. The equatorial edge
is `(t,1-t,3)`, 0<=t<=1. Coprime rational fractions p/(p+q) are dense; a
sequence approaching any prescribed t can have p+q tending to infinity.
It follows that every equatorial point is an orbit-vertex accumulation point.
Conversely a sequence of distinct vertices has unbounded p+q, after a
subsequence has fixed i, and every limit has third coordinate3. Thus the
accumulation set is exactly the equator C0; no orbit vertex itself lies there.

Suppose a finite triangulation made the special set locally closed in every
open simplex. An orbit vertex cannot lie in an open2-simplex, by the removed
open-ray local model; hence all orbit vertices must lie in the1-skeleton.
That skeleton is closed, so it also contains their complete accumulation
equator C0. Choose an equatorial point inside an edge and away from the
finitely many vertices. A small neighborhood meets no other triangulation
edges, and since the embedded equatorial arc is contained in the1-skeleton,
the local edge and local equator coincide. But infinitely close orbit vertices
must lie in this edge while none lies on the equator, a contradiction.

The conclusion quantifies over finite triangulations of this named dual
complex. It does not establish failure of all infinite encodings, all
definable sets, or any particular native compiler valuation. It reopens a
compiler guard whenever a finite locally closed simplex partition was assumed
to encode all special valuations. The actual multi-Rees family remains a
separate construction obligation with normality, flatness, properness, lc/qdlt
and finite-generation hypotheses, plus all central components retained.
