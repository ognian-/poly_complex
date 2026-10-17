# Explicit genus-seven and genus-nine quotients behind the rank-thirty envelope

Candidate for independent review. Work over C with the actual connected
smooth compact C49 normalization and its retained functions

    w²=(v²+1)(v²+9), 16vt=(v²+1)w−8v,
    h²=(t+1)/v, s³=1/t, p³=(2t+1)/t.

The involution h and the two cubic deck generators act on the corresponding
radicals. Quotient by <h,s> has function field C(v,w,p), and quotient by
<h,s p²> has function field C(v,w,q), where q=sp. Their degree-six quotient
maps are actual function-field inclusions. Here a deck word and a function
have intentionally distinguished roles: the automorphism s p² multiplies
the functions s,p by ζ,ζ², and fixes their product q.

These quotient curves D7 and D9 are the smooth projective normalizations of
the following explicit affine equations (on vt≠0):

    D7: w²−(v²+1)(v²+9)=0,
        16vt−(v²+1)w+8v=0, t p³−(2t+1)=0;
    D9: w²−(v²+1)(v²+9)=0,
        16vt−(v²+1)w+8v=0, t² q³−(2t+1)=0.

Closure and normalization are part of the definition: denominators must not
introduce extra affine components or erase points at infinity.

Their genera can be proved directly, independently of the homology rank
calculation. On E0 let Q(v)=v⁴+6v²−3. The identity

    ((v²+1)w−8v)((v²+1)w+8v)=Q(v)²

shows that t has four zeros of order2, one over each simple root of Q, on the
sheet with (v²+1)w=8v. At the two points over v=0 it has poles of order1;
at each of the two infinities it has a pole of order3. These account for
all eight zero and pole orders. The identity 2t+1=(v²+1)w/(8v) gives zeros
of order3 at v=±i and of order1 at v=±3i, and the same poles as t.

Consequently the cubic radicand (2t+1)/t has six places with valuation not
divisible by3: four t-zeros and the two points v=±3i. The radicand
(2t+1)/t² has those six plus the two points over v=0. Each ramifies fully;
all remaining valuations are divisible by3. A valuation coprime to3 also
proves each cubic extension is connected. Riemann–Hurwitz over the elliptic
E0 gives genus1+r for r such ramification points, hence genera7 and9.

For each quotient, pullback of its Jacobian into J(C49) has rational image
the invariants of its degree-six deck subgroup. The corresponding homology
projectors are

    a7=(1+h)/2 · average_<s>,
    a9=(1+h)/2 · average_<s p²>.

They commute and a7 a9=e0, the average of all eighteen deck transformations.
Their image dimensions are14 and18, with common image of dimension2 from
E0. Therefore a7+a9−e0 is exactly the rank30 projector already computed on
the geometric98 basis. Its image is algebraic, and up to isogeny is

    E0 × Prym(D7/E0) × Prym(D9/E0),

of dimensions1+6+8=15. Prym means the connected kernel of the norm map;
this decomposition is an isogeny statement. The previously calculated
nonprincipal polarization and finite gluing must be retained. We do not
assert an integral product decomposition or that the observed rank8 cycles
span all these factors. The original Work2/poly/object and de Rham marking
maps remain separate obligations.

The construction supplies actual equations and quotient maps explaining
the group-algebra projector. Standard norm/pullback and Riemann–Hurwitz
mechanisms underlie it; no new general Prym theorem or global minimal Hodge
closure is claimed.
