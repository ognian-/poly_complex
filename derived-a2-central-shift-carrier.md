# The shifted `A2` routes share a minimal reversal complex

Status: general finite-dimensional chain theorem established at Work 2105.

For a linear map `f:A->B`, let `rev(f)` denote the same map on the reversed
quiver, from vertex `2` carrying `A` to vertex `1` carrying `B`.  Iterating
the explicit cone and fibre reflection formulas produces a canonical zigzag

\[
 \boxed{
 \mathbb L_{121}(f)
 \xrightarrow{\ q_f\ }_{\sim}
 \operatorname{rev}(f)[1]
 \xrightarrow{\ s_f\ }_{\sim}
 \mathbb R_{212}(f)[2].}                                 \tag{CS.1}
\]

In the natural block coordinates of the iterated cones,

\[
 q_{2}(a,b)=a,
 \qquad q_{1}(a,b,c)=f(a)+c,                             \tag{CS.2}
\]

and in the shifted iterated fibres,

\[
 s_{1}(b)=(b,0),
 \qquad s_{2}(a)=(f(a),0,a).                             \tag{CS.3}
\]

The formulas commute with the reversed-quiver arrow exactly.  Each vertex
map is a quasi-isomorphism: the other block coordinates form contractible
cone/fibre pairs.  The audit checks every binary matrix through size `3x3`,
including zero, intermediate, and full rank.

This proves more than equality of cohomology profiles.  Both routes are
connected to the same chain carrier, and the carrier retains the
contractible summands as proof witnesses.  It also explains why forcing
literal equality of the expanded complexes would be the wrong goal: the
comparison is a canonical quasi-isomorphism zigzag.

Work 2106 tests whether (CS.2)--(CS.3) commute with arbitrary morphism
squares.  Until that succeeds, (CS.1) is an objectwise derived comparison,
not yet a natural transformation.

Evidence: [central-shift carrier](evidence/Derived-A2-central-shift-carrier-v1.json).

