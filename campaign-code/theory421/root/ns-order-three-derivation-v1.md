# Actual cyclic quotients of the NS tower

This is a source-adapted, nonblind follow-up to the frozen question. The source is
the already pinned Gale paper, lines660–719, specifically its Hodge-preserving
character idempotents and faithful cyclic rank formula. No CM-supply or Hodge
conjecture conclusion from that paper is used. The exact script checks the
identities below; compact curve assertions also require this argument and the
previously reviewed connected NS tower.

Write a=s³+1, E:p³−s³=2, u_j=s⁴(ζʲp²−s²)/a, t_j²=u_j,
t₀t₁t₂=−2s⁶/a, r²=a, y=t₀+t₁+t₂, h²=r/y. The inherited connected
fields are C13=E(t₀,t₁), C25=C13(r), C49=C25(h), of genera13,25,49.
The last double cover is étale. Here Cg denotes the smooth projective curve
of that genus, not an affine equation scheme.

The automorphism κ sends p to ζp, t_j to t_(j+2), and fixes s,r,y,h. It
preserves all squares and the retained product. Its cube is the identity and
its restriction to E has order3. Thus it acts on each function field and
extends uniquely to its smooth projective normalization. In particular its
top lift is an actual automorphism, not an inference from a cohomology matrix.

For ω=ds/(3p²), κ*ω=ζω. On the twelve known forms
f_j H_j ω/t_j, with f_j=s²(p+ζʲs)/a and
H_j=(1,p−ζʲs,s(p−ζʲs),p(p−ζʲs)), the four weights are
(ζ²,1,1,ζ) and the index moves to j+2. The six r-sector weights are
(ζ,ζ,ζ²,ζ,ζ²,1). The two v_j=r t_j/s² sector weights are (ζ,ζ²).
The exact25 by25 direct-pullback matrix therefore has eigenspace dimensions
(7,10,8). For a three-cycle of basis elements e_j with weight α, the invariant
is e₀+α²e₁+αe₂. These give six invariant forms; p²ω/r is the seventh.
The exact projectors (I+ζ^(−e)T+ζ^(−2e)T²)/3 are orthogonal and have these
ranks. Their denominators do not establish integral lattice splittings.
The source uses inverse pullbacks: its corresponding H10 labels are (7,8,10).
On H1 either convention gives (14,18,18), since complex conjugation exchanges
the two nontrivial characters.

For fixed points, κ on E fixes precisely p=0, s³=−2. At infinity it permutes
the three points. Above each fixed base point a=−1 and each u_j=4. The
product is8, so cyclic invariance forces t₀=t₁=t₂=2; the all-minus triple
violates the retained product. There are consequently3 fixed points on C13,
6 on C25 (r=±i), and12 on C49 (the two nonzero square roots of r/6).
These are unramified points of the inherited quadratic towers; thus the sign
enumeration counts distinct points. There are no other fixed points, since
their images on E would have to be fixed. In characteristic zero every fixed
point has inertia3 for the cyclic quotient. Riemann–Hurwitz gives quotient
genera4,7,13, respectively. The source's faithful cyclic H1 rank formula
2g_base+branch_count−2 gives9,18,36 for each nontrivial character. Together
with invariant ranks8,14,26 these reproduce26,50,98.

These quotients have equations. Put b=s⁶/a. The identities
Σu_j=−3b, Σ_(i<j)u_i u_j=3b² and t₀t₁t₂=−2b imply

    y⁴+6b y²+16b y−3b²=0.

This is the actual fixed field, not merely an annihilating equation. Over
E the four V4 sign conjugates of y are distinct: equality would force some
t_i+t_j=0, hence u_i=u_j, a false generic identity. Thus y has degree4 over
E and also degree4 over C(s), since the displayed quartic is defined there.
C13 has degree12 over C(s); its order3 fixed field has degree4. It is
therefore C(s,y). Adding r gives degree8 and precisely C25^κ: otherwise r
would lie in C(s,y), contradicting the inherited degree2 C25/C13. Adding h
similarly gives degree16 and precisely C49^κ, because h cannot lie in C25.
All equations mean the smooth projective normalizations of these function
fields. The quartic description is not a smoothness claim for the raw plane
model, particularly at a=0 or infinity.

The h involution commutes with κ. The κ-invariant holomorphic space of C49
has dimension13; its h-even part is the dimension7 invariant space from
C25. Its h-odd part therefore has dimension6. This supplies a concrete
quotient and six-dimensional target toward the missing24 top forms, but no
explicit basis for those24 or even the six is claimed here. The actual
geometric periods, tethers, cup-product lattice and original Work2/K3/octics
comparisons remain open. The geometric V4⋊C3 structure is not an identified
map from the original arithmetic Q8 receiver.
