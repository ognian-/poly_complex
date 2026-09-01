# Work 712 — Associahedral coherence lifts to simplex boundaries

Status: complete. Date: 2026-09-02.

The cyclic amplituhedron now supplies explicit higher cells for the
associahedral flip calculus.  The executable construction is
[apoly/cyclic_triangulation_higher_coherence.py](apoly/cyclic_triangulation_higher_coherence.py),
with archive
[evidence/cyclic-triangulation-higher-coherence-v1.json](evidence/cyclic-triangulation-higher-coherence-v1.json).

## A flip is the boundary of a source tetrahedron

Let \(T\) be a triangulation of a cyclic polygon and write

\[
\mathsf C(T)=\sum_{\tau\in T}[\tau]
\]

for its oriented triangle chain.  A flip on cyclically ordered vertices
\(a<b<c<d\) replaces diagonal \(ac\) by \(bd\).  The chain difference is

\[
\begin{aligned}
\mathsf C(T_{bd})-\mathsf C(T_{ac})
&=[abd]+[bcd]-[abc]-[acd]\\
&=\partial[abcd].
\end{aligned}
\tag{712.1}
\]

The tetrahedron \([abcd]\) is a genuine face of the positive source
simplex.  It is therefore an exhibited proof cell, not a filler inferred
from equality of image forms.

For every one of the 111 flips in polygons \(n=4,5,6,7\), the executable
checker verifies simultaneously:

- equation (712.1) with its orientation;
- equality of the two local canonical-form sums; and
- cancellation of both alternative diagonals from the resulting form.

Thus 222 spurious diagonal candidates disappear, but each disappearance
retains a source tetrahedron explaining the local relation.

## Squares and pentagons have different higher lifts

The induced two-faces of the flip complex separate into two types.

### Independent flips

Around a commuting square, the two supporting tetrahedra each occur once
with each orientation.  Their signed chain cancels exactly:

\[
H_1+H_2-H_1-H_2=0.
\tag{712.2}
\]

All 31 bounded square shells have this form.  This is strict interchange of
independent local rewrites.

### Overlapping flips

Around a pentagon, the five flip tetrahedra are precisely the five oriented
facets of the source four-simplex on the active vertices
\(a<b<c<d<e\):

\[
\boxed{
\sum_{e\in\partial K_5}\pm H_e
=\pm\partial[abcde].}
\tag{712.3}
\]

All 35 bounded pentagon shells satisfy (712.3).  Applying \(\partial\)
again gives zero, matching the telescoping triangle-chain boundary and the
zero canonical-form holonomy.

This distinction is structural.  A square needs no new simplex because its
two homotopies cancel in pairs.  A pentagon is an overlap coherence and
requires the next source dimension.

## Exact bounded census

| polygon | triangulations | flips | squares | pentagons |
|---:|---:|---:|---:|---:|
| 4 | 2 | 1 | 0 | 0 |
| 5 | 5 | 5 | 0 | 1 |
| 6 | 14 | 21 | 3 | 6 |
| 7 | 42 | 84 | 28 | 28 |
| **total** | **63** | **111** | **31** | **35** |

Every triangulation of a fixed polygon still maps to one canonical form.
The new information is the coherent source lift of those equalities.

## A simplicial lift of the fold

The result gives an explicit ladder:

\[
\boxed{
\begin{array}{rcl}
\text{triangulation state}&\mapsto&\text{oriented triangle chain},\\
\text{flip}&\mapsto&\text{source tetrahedron},\\
\text{commuting square}&\mapsto&\text{paired cancellation},\\
\text{overlap pentagon}&\mapsto&\text{source four-simplex},\\
\text{canonical evaluation}&\mapsto&\text{flat semantic image}.
\end{array}}
\tag{712.4}
\]

This is a concrete meeting point of the poly line, the fold line, Work2
topological coherence, and amplituhedron triangulations.  The associahedron
organizes alternative decompositions; the amplituhedron's positive source
simplex supplies their proof-relevant fillers; the canonical form is their
common semantic image.

It also sharpens “object per dimension.”  The next dimension is not assigned
a new arithmetic operation.  It carries the obstruction to making the
previous relation strict: tetrahedra witness flips, while four-simplices
witness overlapping relations among flips.

## Boundaries retained

- Enumeration is frozen only for \(n\le7\), although the local simplex
  boundary formulas visibly suggest an all-polygon schema.
- A square's zero tetrahedron chain is not identified with a pentagon's
  nonzero boundary-filled shell.
- Canonical flatness is the image of the fillers, not their source of
  existence.
- These source simplex cells do not imply that arbitrary amplituhedron
  triangulation relations have simplex fillers.
- The kinematic associahedron is not identified with the amplituhedron.
- Reflection has still inspected no candidate.

## Reproduction

    PYTHONPATH="$PWD/apoly" sage -c \
      'import cyclic_triangulation_higher_coherence as m; print(m.self_check())'

Frozen report digest:

    78c3831077bee836b668ee811efcd4e27e2f3071278b3e3f0db8806666450c20

> **Freeze evidence, not ontology.**
