# Theory328 — an actual codimension-two graph and a degree-changing fold

Use the marked principally polarized abelian surface
A_s=C²/(Z²+i Pi_s Z²), Pi_s=[[2+s,1],[1,2+s]], s>0, from Theory327.
The symmetric positive period matrix supplies an algebraic projective
abelian surface. M=[[1,2],[2,1]] commutes with Pi_s and acts integrally
on both period copies, so defines an actual holomorphic algebraic isogeny.
Its complex degree is det(M)²=9; the tropical degree is |det M|=3.

The graph Gamma_M in A_s×A_s is a smooth algebraic surface, not an entered
class matrix. With the complex-orientation interleaved lattice marking
(r1,gamma1,r2,gamma2), its H1 embedding is [I4;M tensor I2]. Its FULL
fundamental H4 class has the 70 signed four-row minors of that 8×4 matrix.
This follows from naturality of the exterior-algebra homology of tori;
it is a complete marked homology class, not only two observer intersections.
The first and last minors give projection degrees1 and9. The script
checks all minors by exact rational elimination.

The imaginary-period tropical quotient forgets the real two-torus fibre.
On the graph it is the actual torus bundle
Gamma_M→graph(M:T_s→T_s), with fibre R²/Z². Its degree-PRESERVING
ordinary H4 pushforward is zero, since the image is a two-dimensional
real torus. Its tropical graph nevertheless has a nonzero H2 fundamental
class: the six two-row minors of [I2;M]. Thus a bare ordinary chain map
cannot be the claimed graph-class comparison. This is an actual degree
separator, not a bounded-search failure.

With base orientation gamma1 wedge gamma2, choose fibre orientation
minus r1 wedge r2: base-then-fibre has the source complex orientation
r1,gamma1,r2,gamma2. The marking supplies the actual vertical cohomology
class nu_f=−dr1 wedge dr2, normalized to have fibre integral1. Define the
HOMOLOGY operator F(c)=p_*(nu_f cap c). It sends [Gamma_M] to the tropical
graph class and shifts degree by−2. This is cap-plus-push using an extra
global marking, not a generic canonical homology Gysin. Ordinary fibre
integration is instead a COHOMOLOGY degree−2 map. In product charts the
cap-plus-push assertion is the fundamental-class identity; translation
transitions preserve the chosen form so it glues. Orientation, marking
and the vertical cohomology class are genuine fold residual data.
Forgetting them erases the sign and the degree conversion.

This provides an explicit higher-codimension algebraic constructor and
an exact marked phase-fibre cap-plus-push comparison. It does NOT prove its class lies
outside the full divisor ring of A_s×A_s, or that arbitrary tropical
Hodge classes lift, or that this comparison equals an unconstructed
general nearby-cycle functor. Object-per-dimension carries complex2,
ordinary4, tropical2 and fibre2 separately, with an actual operator rather
than relabelling. `automatic_promotions=0`.
