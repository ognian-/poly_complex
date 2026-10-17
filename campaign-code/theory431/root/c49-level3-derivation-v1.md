# A geometric quaternion cover in the actual C49 function field

This is a receiver-local derivation for review. Constants are C, characteristic
zero. All curves mean their smooth compact normalizations. The retained
Theory430 map has degree24 to E: z²=p³−1, with t=1/(p³−2), and

    w²=(v²+1)(v²+9), 16vt=(v²+1)w−8v,
    h²=(t+1)/v, s³=1/t, z=(v⁴+6v²−3)/(16vt).

These identities give q(v)=v⁴+6v²−16tzv−3=0. Conversely w is recovered
from v and z, so C(C49)=K(v,s,h), K=C(p,z). The inherited degree4
extension K(v)/K is the actual D7→E map, not a degree guessed from an
affine polynomial. It follows independently from degrees24 and6 of the
two maps to the t-line. The inherited total extension has degree24.

Consider over K the nonsingular elliptic family

    E_t: Y²=X³+3t²X−4t⁴z.

Its discriminant is −1728t⁶(1+4t²z²), which is nonzero in K; here
1+4t²z²=(2t+1)². The point

    P=(tv, sqrt(3)*t*(v²+1)*h/(2z))

satisfies E_t and psi3(tv)=3t⁴q(v)=0, hence is nonzero3torsion. These
are exact polynomial reductions in `c49-level3-output-v2.json`. V1 failed
only at the Sage matrix-group Sylow API, after its algebraic identities;
V2 uses the permutation representation for the finite group check.

The discriminant of q is −110592(1+4t²z²)², a square in K since
the constants are algebraically closed. The cubic resolvent for the
pair-products of its roots is

    u³−6u²+12u−72−256t²z²=(u−2)³−64(2t+1)².

It has the root u=2+4p²/s², and conversely s=(u−2)/(4tp²).
K(s)/K has degree3: p³−2 has six simple zeros on E, so cannot be a
cube. This also shows the resolvent irreducible. Thus the quartic splitting
group is A4: it is transitive, lies in A4 by the discriminant, and has an
irreducible cubic resolvent. Its splitting field is K(v,s), of degree12.

Let F=K(E_t[3]). Galois invariance and nondegeneracy of the Weil pairing
place Gal(F/K) in SL2(F3), because K contains mu3. The x-coordinate
splitting field lies in F, as does the y-coordinate of P. Since h is recovered
from that y-coordinate, F contains K(v,s,h), already of degree24. But
|SL2(F3)|=24. Consequently

    C(C49)=K(E_t[3]), Gal(C49/E)=SL2(F3).

The standard Weil-pairing mechanism is not new; Milne's *Elliptic Curves*,
second edition, printed221/PDF226, recalls the exterior-square/determinant
identification. We apply it to this explicit complex function field. This is
not a claim about the arithmetic Galois group over Q.

The unique normal Sylow2 subgroup is Q8. Its fixed field is the cyclic
cubic resolvent field K(s), whose curve B has equations

    p³=s³+2, z²=s³+1.

The degree3 map B→E branches fully at the six simple zeros of p³−2;
its pole has order6 and adds no ramification. Riemann–Hurwitz gives g(B)=7.
The degree8 map C49→B therefore has ramification defect
96−8*12=0. It is an actual unramified Q8 cover of compact curves.

This gives a concrete group-theoretic route to the old Work2/quaternion
questions. It does not identify the old rank4 representation with a chosen
submodule of the geometric98 lattice. Constructing the deck generator
matrices, marking their invariant rank2 quotient, and its original-to-C49
transfer remains open. An abstract representation match cannot substitute
for those integral, polarized and period comparisons. The old phi-plus
observer envelope and this phi-minus elliptic quotient remain distinct.

Next: construct a second3torsion basis vector and its Q8 generators as
literal rational functions, transport them through the retained ribbon
cellulation, and form the full24-graph elliptic projector. This can supply
the missing98-coordinate push/transfer without inferring it from rank.

automatic_promotions=0. No native or formal claim. Independent review pending.

Historical comparison: Theory421 `ns-order-three-derivation-v1.md` already
constructs the same tower over p³−s³=2 using r²=s³+1, three radicals t_j,
y=t0+t1+t2 and h²=r/y. Thus B here is that retained intermediate curve
with r=z, and C25→B was already a V4 cover. What the3torsion argument
adds is identification of the top central extension as Q8 and of the full
degree24 group as SL2(F3). It does not count the old curves or V4⋊C3
quotients as new discoveries. A useful explicit next calculation is to lift
the sign changes of two t_j to h, then transport those actual maps through
the existing geometric98 ribbon basis.
