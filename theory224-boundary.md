# Theory224 relative boundary-state geometry

## Exact object

Let \(V_n\) be the rational vector space on the even noncrossing partitions of
\(2n\) boundary points.  For the addressed cup and native cap

\[
 U_{n,s}:V_n\longrightarrow V_{n+1},\qquad
 N_{n,s}:V_{n+1}\longrightarrow V_n,
\]

and the join Gram form \(G_n(x)\), define

\[
 A_{n,s}(x)=G_n(x)^{-1}U_{n,s}^{T}G_{n+1}(x),\qquad
 D_{n,s}(x)=A_{n,s}(x)-N_{n,s}(x),
\]

and the degree-indexed correction object

\[
 B_n(x)=\sum_{s=0}^{2n}\operatorname{im}D_{n,s}(x)\subseteq V_n.
\]

The calculation was reconstructed independently from the partition carrier at
the guarded rational parameters \(x=5/2,4,6\).  In every case all Gram matrices
through \(G_5\) have full rank.

| \(n\) | \(\dim V_n\) | \(\dim B_n\) | slot ranks |
|---:|---:|---:|---|
| 0 | 1 | 0 | 0 |
| 1 | 1 | 0 | 0,0,0 |
| 2 | 3 | 0 | 0,0,0,0,0 |
| 3 | 12 | 6 | seven copies of 1 |
| 4 | 55 | 45 | nine copies of 8 |

At \(x=4\), the complete degree-four pairwise intersection matrix and
cumulative ranks reproduce Theory223 exactly.  The result artifact additionally
retains a canonical rational basis for every slot image and joint image, every
support occurrence, endpoint/root-cut address, slot parity, and both boundary
colours.

## Cyclic and parity structure

Rotation preserves \(B_3(x)\) and \(B_4(x)\).  More strongly, the rotation
orbit of *any single slot image* spans the whole joint correction object:

\[
 \dim\langle R^k\operatorname{im}D_{3,s}\rangle=6,
 \qquad
 \dim\langle R^k\operatorname{im}D_{4,s}\rangle=45.
\]

Rotation advances addressed slots, with the two endpoint cuts representing the
same image.  Erasing those occurrences would therefore erase a real root-cut
identification rather than simplify an unaddressed set.

The even/odd slot families decompose as follows:

| degree | even span | odd span | intersection | joint span |
|---:|---:|---:|---:|---:|
| 3 | 3 | 3 | 0 | 6 |
| 4 | 23 | 23 | 1 | 45 |

Thus parity erasure is an exact hostile failure.  A formal two-shade lift keeps
the distinction but merely doubles these spaces.  Rotation exchanges shades;
cups and caps preserve the root shade.  This typed doubling does not cancel a
nonzero transition residual.

## Relative transition theorem

For an arrow \(f:V_n\to V_m\), its descent obstruction is the image of
\(f(B_n)\) in \(V_m/B_m\).  Its rank is

\[
 r_f=\dim(B_m+f(B_n))-\dim B_m.
\]

All addressed slots have the same ranks in the three tested parameter fibres:

| source edge | number of slots | cup residual | reverse-cap residual |
|---|---:|---:|---:|
| \(0\leftrightarrow1\) | 1 | 0 | 0 |
| \(1\leftrightarrow2\) | 3 | 0 | 0 |
| \(2\leftrightarrow3\) | 5 | 0 | 2 |
| \(3\leftrightarrow4\) | 7 | 1 | 5 |

Every nonzero quotient class has a deterministic ambient representative in the
artifact.  Consequently, \(B_\bullet\) is a cyclic subrepresentation but not a
cup/cap subrepresentation.  Declaring maps on all quotients \(V_n/B_n\) is
false functoriality.

The smallest cup/cap/rotation-stable envelope of \((B_3,B_4)\) grows by

\[
 (6,45)\longrightarrow(12,47)\longrightarrow(12,55),
\]

and hence equals \((V_3,V_4)\).  On the whole bounded quiver the ranks grow as

\[
 (0,0,0,6,45)
 \to(0,0,3,12,47)
 \to(0,1,3,12,55)
 \to(1,1,3,12,55).
\]

Therefore the operation-saturated quotient is zero through degree four.  This
is the strongest exact bounded obstruction: a useful successor receiver must
retain the relative residual arrows or change/enlarge the transition data; it
cannot be obtained merely by quotienting by the correction images.

## Parameter dependence

Although the ranks are constant at all three parameters, the subspaces are
not.  Under the ambient partition-basis identification, every pair of tested
fibres intersects in dimension 4 in degree three and 40 in degree four.  The
common three-parameter cores have the same dimensions, while the spans of the
three fibres have dimensions 8 and 50.  Hence boundary memory is naturally
relative to the loop parameter; the identity map on the ambient basis is not a
parameter-independent identification of \(B_n(x)\).

## Honest receiver and scope

The constructed receiver is the quiver of vertices \((n,\epsilon)\), with
slot, endpoint, parity, and boundary-colour addresses.  Each transition stores

\[
 B_n\xrightarrow{f}V_m\longrightarrow V_m/B_m
\]

together with its exact residual basis.  Matching cup-cap composites still
satisfy \(N_{n,s}U_{n,s}=xI\), and every recorded rotation-period diagram
commutes.  These operational diagrams coexist with the nonzero one-step
descent defects; they do not erase them.

The result is exact only for the displayed nonsingular rational fibres and the
bounded degrees.  It is not an all-degree planar functor, positive Markov
trace, standard invariant, tube algebra, or analytic completion.  The sealed
evidence is in `theory224-boundary.json`, and all 22 reconstruction checks are
recorded in `theory224-boundary-computation-panel.json`.
