# Theory286 — the two classes return to an ACTUAL octic endpoint kernel

ADVISORY receiver-local proof for independent reconstruction and main
admission. Baseline `602b9d734`; design frozen before finite experiments;
`automatic_promotions=0`. Work over C with rational Chow and cohomology.

The Theory285 projective receiver is not merely similar to an old endpoint:
it is isomorphic to a specified first endpoint component of the Theory269
semistable ORIGINAL split-octic model. The two projected algebraic classes
embed in its central Chow group and central homology, and both are killed
by the actual contraction to the original central octic. Thus this is an
explicit rank-two exceptional kernel, not a smooth-octic cycle lift.

## 1. Identify the models, including every modification

Use Theory267's original family, now distinguishing its parameter T from
the projective homogenizing coordinate r:

    F_T=x0^8+x1^8+T*x0^4*x1^4-x2^8
           +x3^8+x4^8-T*x3^4*x4^4-x5^8,
    R^8=1-T^2/4,                  T near 2.

Let pi:mathcal X'->mathcal X be the EXACT Theory269 modification, and
Y'=mathcal X'_0, Y0=mathcal X_0. Fix a first-block endpoint
p=[beta:1:0:0:0:0], beta^4=-1. In x1=1 put
A=x0^4+T/2, b=x3, d=x4, q=x2, h=x5. The equation is

    A^2+b^8+d^8-T*b^4*d^4-q^8-h^8+R^8=0.

The first weights are (4,1,1,1,1,1) on (A,b,d,q,h,R).
On the exceptional divisor T=2 its weighted initial equation is exactly

    E_p^0={a^2+(b^4-d^4)^2-q^8-h^8+r^8=0}
             in P(4,1,1,1,1,1).                    (1)

This identifies E_p^0 with Theory283/285 Y, by its coordinates, not by
Betti numbers. The r=1 open is literally the inherited X, with the same
K and rho_q K, where rho_q multiplies q by zeta8.

The later modifications also agree. At each of the four singular points
of (1), use d=1 and z=b^4-1. On the ambient first-blowup d-chart of
Theory269 the extra parameter s cuts out E_p^0, and the strict equation is

    a^2+(b^4-T/2)^2-q^8-h^8+r^8(1+s^8)=0,
    R_original=s*r.

The second center has weights (4,4,1,1,1) on
(U,V,q,h,r), U=a+i(b^4-T/2), V=a-i(b^4-T/2), with s unchanged.
On s=0 this is the precise Theory285 weighted center on (a,z,q,h,r):
(U,V) and (a,z) differ by an invertible constant linear map inside the
weight-four block. In each weight-one chart the equations restrict at
s=0 to the stated Theory285 chart, and in a U/V weight-four chart they
restrict to A4/mu4(1,3,3,3). This chart check avoids assuming that an
arbitrary normalized blowup commutes with a nonflat base change.

The quotient repair in Theory268/269 inserts, in order,

    v3=(3,1,1,1)/4, v2=(2,2,2,2)/4, v1=(1,3,3,3)/4

in N=Z4+Z(1,3,3,3)/4. It leaves s unchanged. These are exactly the
Theory285 rays, order, lattices, ten maximal cones and monomial
modifications. Changing from its A,Z chart to U or V is an etale unit
change near the respective quotient point; its unit is invariant under
the residual mu4, so the same monomial modifications descend. The other
twelve original lines do not meet this E_p. The four incident lines and
their eight quotient sections account for every modification on E_p.
The overlap changes are the same restrictions of the diagonal unit
changes in Theory269. Thus the local identifications glue to an ACTUAL
projective isomorphism over (1)

    phi:Ydagger_(285) -> E_p subset Y'.               (2)

It preserves X and its strict surface closures. There are no additional
centers concealed in (2); further arbitrary blowups are not included.

## 2. The two classes and the correct character

Let delta be the global deck action R->iR on mathcal X' and Y'. On the
r=1 chart of E_p it is

    (a,b,d,q,h) -> (a,-i*b,-i*d,-i*q,-i*h).           (3)

Let G,tau,e be exactly the local Theory285 actions and projector, and
let epsilon_delta=(1-delta+delta^2-delta^3)/4. All commute on E_p.
In its exponent convention delta=(6,6,6,6), tau=(0,0,2,0), and

    delta-tau=(6,6,4,6) in G,
    2(4+6)-6-6=8=0 mod8.                            (4)

Hence delta acts as -1 on eH4(E_p) (or, by Poincare duality, eH^4).
This comparison does NOT require extending every member of G to Y'.
Only delta is used globally, and its lift is already part of Theory269.

Write Kbar_0,Kbar_1 for the strict closures of K,rho_q K. Define ACTUAL
rational Chow classes

    z_i=epsilon_delta e[Kbar_i] in CH_2(E_p)_Q, i=0,1.  (5)

The extra order-four projector in (5) makes the Chow anti-character
literal. No assertion e[K]=[K] or delta[K]=-[K] in Chow is needed.
Its cycle class is alpha_i=cl(e[Kbar_i]), since (4) acts as identity
after epsilon_delta on that class. Theory285 restriction gives

    span_Q(alpha_0,alpha_1)=eH^4(E_p,Q)=Q(-2)^2,
    eH^4(E_p) -> eH^4(X) is an isomorphism.           (6)

The inherited pairings with Gamma_0,Gamma_1 are the matrix

    M=[[-1,1],[-1,-1]], det(M)=2.                    (7)

Therefore z_0,z_1 are independent in CH_2(E_p)_Q. Their span W_p maps
isomorphically to (6) by cycle class. This assertion is only on W_p,
not injectivity of cycle class on all of CH_2(E_p).

## 3. Actual central inclusion, image and contraction kernel

Let i_p:E_p->Y' be the closed inclusion. The Theory273 closed-union
presentation and invariant overlap Chow groups supply the actual
retraction

    r_p:CH_2(Y')_Q^- -> CH_2(E_p)_Q^-,
    r_p i_p*=identity.                              (8)

All the guards of that theorem hold for (2)-(5): the specified model is
the same, delta is the same, and z_i are genuinely delta-anti in Chow.
Consequently i_p*:W_p->CH_2(Y')_Q is injective, with rank-two image and
zero kernel. For y=i_p*(lambda_0 z_0+lambda_1 z_1), apply r_p, restrict
its cycle class to X, and pair with Gamma_0,Gamma_1. If the resulting
pair is (x,ycoord), the coefficients are

    lambda_0=-(x+ycoord)/2, lambda_1=(x-ycoord)/2.     (9)

This is an explicit detector on the image, not a count of two supports.

The original contraction pi_0:Y'->Y0 sends the ENTIRE E_p to p. Each
surface in the finite projector sums (5) is still inside E_p. Proper
dimension-two cycle pushforward therefore vanishes term by term:

    pi_0* i_p* z_0=pi_0* i_p* z_1=0.                (10)

On i_p*W_p the actual contraction has image zero and kernel all of this
rank-two space. This is a concrete subspace of the Theory269 exact kernel
im[CH_2(pi_0^-1(S))->CH_2(Y')], with S the sixteen-line singular locus.
It does not claim to compute that entire generally much larger kernel.
The companion records the coefficient matrix (7), its inverse, and the
zero contraction matrix separately; it does not compute Chow groups.

## 4. The same rank-two kernel is detectable in central homology

This separate argument is not inferred from Chow injectivity. For the
proper SNC fourfold Y', its alternating intersection resolution gives

    E1_(p,q)=H_q(Y'^[p],Q) => H_(p+q)(Y',Q).

Every stratum is smooth projective, so H_q is pure of weight -q. For
r>=2, d_r changes q to q+r-1, hence vanishes by strictness and distinct
weights. The (0,4) piece is therefore

    coker[H_4(Y'^[1])->directsum_i H_4(Y_i')]
           = W_-4 H_4(Y',Q),                        (11)

and is an actual subspace of H_4(Y'), because no smaller weight occurs
in total degree four. All maps retain the alternating incidence signs.

For every pair intersection involving E_p, delta acts trivially on H4.
For the strict original component this is pointwise identity. For an
incident repaired line threefold, Theory285's exact identification gives
H^2=Q H+Q B_plus+Q B_minus, with all three divisor classes delta-stable;
duality gives the H4 assertion. For each toric repair fibre the action
belongs to the connected torus and is cohomologically trivial. These are
all overlaps, as exhaustively listed in Theory273; disconnected overlaps
are taken componentwise. Thus projection to H4(E_p)^- annihilates every
relation entering (11) and gives a retraction on that lowest-weight piece.
The two classes alpha_i therefore have independent images in H4(Y').
Their composite proper pushforward to H4(Y0) is zero: it factors through
H4({p})=0. This proves the claimed central homological kernel too.

## 5. What the return does and does not settle

The former unnamed endpoint debt is now replaced by the coordinate- and
modification-preserving map (2), the exact two-class inclusion (8), and
the computed rank-two kernel (10). The original two-class mathematical
object has returned to the actual original-octic CENTRAL model; it has
not been discarded because the coarse observer kills it.

A smooth nearby octic is a different receiver. Proper pushforward through
pi_0 cannot supply a nonzero nearby class. Ordinary specialization of
algebraic cycles goes from a generic family class to the central fibre,
not canonically in reverse. Nor can one apply a cohomological invariant-
cycle map directly to a homology class using Poincare duality on the
singular Y': that duality is unavailable. A successor must provide a
cycle-compatible nearby/weight comparison or a relative cycle family for
the SPECIFIED z_i, and check its support kernel and image. Rank agreement,
the abstract Hodge type Q(-2)^2, and a nonzero central class do not supply
that missing map. No nonsplit/general-octic Hodge conclusion follows.

The full derivation uses necessary inherited proofs in Theories268,269,
273,282,285. After blind release, read-only pinned Virk
`2509.03700v2/source/clemens-schmid.tex:291-314` and Dimca--Saito
`0810.4896v3/source/main.tex:503-519` verify the purity/strictness scope
used in (11); they do not compute this receiver. The finite companion
checks coordinate identities, weighted-coordinate change, group coset,
common fan and coefficient maps. Algebraic gluing, Chow localization and
mixed-Hodge descent remain separate written mathematics, not executable
or Lean-verified geometry. Main alone adjudicates promotion.
