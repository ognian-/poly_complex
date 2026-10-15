# Actual equations and marked quotients for the NS Prym tower

These are receiver-local results submitted for independent review. They use
the selected degree144 ordered-conic cover already identified in418, its
certified initial labels, and its compact subgroup tower retained in419.
They do not change the original K3, Work2 or octic markings.

Write s=s_minus, p=s_plus. The actual elliptic quotient has projective
equation p³−s³=2z³. On z=1 put a=s³+1 and L=s⁶/a. Over C(E), fix ζ³=1,
ζ≠1, and set

    u_j = (s⁴/a)(ζ^j p²−s²),  j=0,1,2.
    t_j²=u_j,  t0 t1 t2=−2L,  y=t0+t1+t2.

Exact reduction in C(ζ)(s)[p]/(p³−s³−2) gives

    sum u_j=−3L,  sum_(i<j) u_i u_j=3L²,  product u_j=4L².

Consequently y⁴+6Ly²+16Ly−3L²=0, the actual quartic from the conic
coefficients. Conversely, in that field,

    t_j = (2u_j y−4L)/(y²+3L+2u_j).

Multiplying out verifies each inverse identity without selecting numerical
roots. The denominators are nonzero field elements. Their zeroes at special
points require normalization of the curve models; the formulas are not
claimed to be everywhere regular affine coordinates. The four sign choices
with fixed product give distinct y, so C(E)(y)=C(E)(t0,t1), once independence
of the two Kummer classes is established below.

## Compact valuations and actual degrees

The source33491 mechanism detects multiplicative relations modulo squares
using divisorial valuations. Its generic symmetric-monodromy hypotheses are
not transferred. Here the valuations can be computed on the actual elliptic
curve, including its three points at infinity.

At a=0 the nine points are (s,p)=(-ζ^k,ζ^l). The function
F_j=ζ^j p²−s² vanishes precisely when l−k=j mod3. Its derivative along E
is −4s at each such point, so these three zeroes are simple. At infinity
I_k=[1:ζ^k:0], use t=z/s. Then

    p/s=ζ^k(1+2t³)^(1/3).

For k=j, F_j=(4/3)t+O(t⁴); otherwise F_j has a pole of order2.
Thus the odd divisor of F_j consists of exactly four points B_j: its three
finite zeroes and I_j. The three B_j are disjoint. The odd divisor of a is
their union: a has order1 at the nine finite points and order−3 at infinity.
The s⁴ factor has even order everywhere. The parity vectors of u0,u1,a,
in the ordered blocks B0,B1,B2, are therefore

    (0,1,1), (1,0,1), (1,1,1).

They have rank3 over F2. This proves independence in C(E)^*/C(E)^{*2};
we never use the invalid converse that every function with even divisor
must be a square. It follows that adjoining t0,t1,r with r²=a has degree8.
The local residue field is C, so a multiquadratic extension has ramification
index at most2 at each point: a local unit is a square. The first extension
branches at eight points, while the rank-two and rank-three extensions
branch at all twelve. Riemann–Hurwitz gives genera5,13,25. In particular
the step from genus13 to25 is étale. The inherited final connected étale
double cover h²=r/y has genus49.

This yields the actual normalizations and finite maps

    E ← {t0²=u0} ← {t0²=u0,t1²=u1}
      ← {t0²=u0,t1²=u1,r²=a} ← {previous, h²=r/y}.

The rational expressions c=s²h², g=(a−1)h³ recover the retained conic
coefficient field on its original chart. Smooth projective normalization
extends the function-field maps uniquely. No ambient rationality follows.

## The retained choices, not just another tower with the same genera

The companion ns_radical_marking_v1.py uses the inherited outward interval
enclosures at a=2 to select distinct exact algebraic roots. Every actual
ordered-conic label gives s,p,y,r, and the displayed inverse formula gives
t0,t1. Root separation is certified; exact algebraic identities then check
the quartic and product sign. The fibers of (s,p), (s,p,t0), (s,p,y), and
(s,p,y,r) agree, label for label on all144 points, with the retained blocks
of H16,H8,H4,H2. Connected regular-cover monodromy identifies the function
subfields from these fiber partitions. This is the required compatibility
with the prior subgroup choices, rather than a comparison of genus alone.

In particular, the four Prym receivers previously constructed on integral
compact H1 now have explicit curve equations and quotient functions.
Their existing induced polarization types remain (1,1,1,2),
(1,1,1,2,2,2,2,2), twelve2s, and twenty-four2s. The equations do not by
themselves compute a projective embedding of those Pryms or their periods.

Hostile checks change the sign of t0t1t2 (giving quartic residual32Ly),
omit infinity (giving the wrong genus), and refuse both the even-divisor
converse and the inference from equal genera to equal marked subfields.
Remaining obligations include projective Prym ideals and addition kernels,
period matrices, original geometric marking comparisons, and divisor/Chow
descent through the full cover.
