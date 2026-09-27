# Theory288 — a pole-two period obstructs the ACTUAL nearby two-plane

ADVISORY receiver-local proof for independent reconstruction and main
adjudication. Baseline `d1f3f9f7a3e9fc6a0ce5845c44e198d4af49c250`;
design frozen in `theory288-hodge-design.md`; `automatic_promotions=0`.
Field C, rational cohomology, and precisely the Theory269/286 model and
Theory287 specified compact-support/nearby map. The finite companion does
not execute the geometry below.

Proposed conclusion: for all sufficiently small nonzero R, the REAL span
of the flat transports of Theory287's two named nearby classes has zero
intersection with the smooth-octic F^2. In particular no nonzero rational
combination of that actual pair is a smooth-fibre Hodge class or the class
of an algebraic surface. This is a filtered-period obstruction for one
specified two-plane, not a claim about all Hodge classes of the octic.

## 1. Exact receiver and the compact cycles that specify the marking

Use the inherited equation

    F_T=x0^8+x1^8+T*x0^4*x1^4-x2^8
             +x3^8+x4^8-T*x3^4*x4^4-x5^8,
    R^8=1-T^2/4,                  T(0)=2.

Let `f:mathcal X' -> Delta_R` be the fixed semistable modification,
`E=E_p`, `p=[beta:1:0:0:0:0]`, `beta^4=-1`, and let

    X=E\D={a^2+(b^4-d^4)^2-q^8-h^8+1=0}.

Retain literally Theory287's classes

    alpha_i=cl_E(z_i),  a_i=r_e^{-1}(alpha_i) in A_c=e H_c^4(X,Q),
    lambda_i=j_! a_i,  v_i=sp(lambda_i),
    z_i=epsilon_delta e[Kbar_i],  Kbar_1=rho_q Kbar_0.

Here `rho_q:q->zeta8*q`. The symbols `v_i(R)` below mean the underlying
rational classes under the nearby marking; no identification of limit and
smooth Hodge filtrations is made.

Theory281 gives compact rational four-cycles `Gamma_0,Gamma_1` in THIS X,
with

    Gamma_1=rho_q* Gamma_0,  rho_q*^2 Gamma_0=-Gamma_0,
    eta_j=PD_X(Gamma_j) a basis of A_c.                  (1)

These are the finite chamber combinations, not invented dual cycles. The
needed inherited period is independently given there by direct integration:

    omega_+=b^2*d^2*q*h Res(da db dd dq dh/F),
    integral_Gamma0 omega_+=P_+ != 0,
    integral_Gamma1 omega_+=i P_+,                      (2)
    F=a^2+(b^4-d^4)^2-q^8-h^8+1.

For reference its nonzero value is

    P_+=8 Beta(3/4,3/4) Gamma(3/4) Gamma(1/4)^2 Gamma(1/2)
                     / [4096 i Gamma(7/4)].            (3)

All Gamma arguments are positive. The phase and orientation in (2)-(3) are
the ones fixed in Theory281; reversing the common residue sign changes no
nonvanishing assertion here.

There are UNIQUE rational x,y such that

    a_0=x eta_0+y eta_1,   (x,y)!=(0,0).

This defines x,y by the actual cycle and actual compact-support inverse.
It does not choose a new rank-matched class. Since every map defining a_i
commutes with rho_q, with proper pushforward corresponding to inverse
pullback on cohomology, we have

    a_1=-y eta_0+x eta_1.                              (4)

Thus the specified pair and the explicit compact-cycle pair have the
invertible rational change of basis `[[x,-y],[y,x]]`, determinant x^2+y^2.
Their numerical x,y are unnecessary for testing the WHOLE specified real
two-plane and are not asserted to have been computed. Their nonzeroness
uses the inherited actual-pair independence, not only equality of ranks.

### Why these compact cycles compute the actual nearby map

The R-chart at p, including the original coordinate map, is

    X_R^loc: a^2+b^8+d^8-T(R)b^4 d^4-q^8-h^8+1=0,
    x1=1, x0^4=R^4 a-T(R)/2,
    (x3,x4,x2,x5)=R(b,d,q,h).                          (5)

Choose the root x0 tending to beta. The implicit inverse exists uniformly
on a neighborhood of every fixed compact subset of X for sufficiently
small R. This is exactly the first weighted blowup chart. None of the
later centers meets its central r=1 open. The total family is smooth over
R near each point of X: at R=0 the affine equation has no critical point,
since its gradient zero would force a=q=h=0 and b^4=d^4, contrary to F=0.

Take a compact neighborhood of the finite union supporting the chamber
cycles and smooth compact-support representatives of their duals. A smooth
horizontal transport over a sufficiently small disk gives compact cycles
`Gamma_j(R)` inside (5). It can be chosen rho_q-equivariant by averaging
over this finite group. Alternatively uniqueness of homology transport
gives the same relation `Gamma_1(R)=rho_q* Gamma_0(R)`. No properness of
the entire affine family is asserted or needed: compact neighborhoods and
finite-time transport suffice.

The cohomological identification with Theory287 is the following naturality
statement, not singular-central Poincare duality. Restrict the natural
specialization `Q_Y' -> psi_f Q_mathcalX'` to the smooth open X. Smoothness
identifies the restriction with the identity `Q_X -> Q_X`. By the
`j_!`/`j^*` adjunction, its composite

    j_! Q_X -> Q_Y' -> psi_f Q_mathcalX'

is precisely the extension of that identity on X. On a compact-support
cocycle its marked nearby realization is extension by zero of its local
parallel transport. Hence, for inclusion of the local compact neighborhood
into the proper smooth fibre X_R,

    sp(j_! eta_j)(R)=PD_X_R(Gamma_j(R)).                 (6)

Both sides are defined by the same locally transported compact cocycle.
Equation (6) can equally be checked with integration currents followed by
regularization inside the compact neighborhood. It uses duality ONLY on
smooth X and smooth X_R, never on Y'. Applying (4) to (6) identifies the
Poincare duals of the SPECIFIED v_i(R). Thus there is no missing marking
adapter between the pair being tested and the pair defined in Theory287.

## 2. A global F^3 form, not a local Hodge guess

Let Omega be minus the standard homogeneous projective five-form; on x1=1,
ordered as `(x0,x3,x4,x2,x5)`, it is `dx0 dx3 dx4 dx2 dx5`. Define

    Theta_R = x1^4 x3^2 x4^2 x2 x5 Omega/F_T^2,
    w_R=Res_X_R[Theta_R] in F^3 H^4_prim(X_R,C).         (7)

The numerator has ordinary homogeneous degree 10=2*8-6. Thus Theta is a
genuine projective rational five-form. Every sufficiently small nonzero
fibre is smooth (the original only nearby singular parameter is T=2), so
the smooth-projective Griffiths pole-order theorem applies: a pole-two
residue for a fourfold lies in F^3. It is NOT applied to the singular
central weighted hypersurface or to its nonproper affine open.

The rotation rho_q is the literal global automorphism x2->zeta8*x2. It
preserves F_T and fixes x0,x1, so

    rho_q^* w_R=i w_R.                                 (8)

The factor i includes both the numerator x2 and the differential dx2.
Consequently the following relation is exact, not asymptotic:

    integral_Gamma1(R) w_R=i integral_Gamma0(R) w_R.     (9)

For completeness, even the inherited local G extends to the original
family by fixing x0,x1 and scaling `(x3,x4,x2,x5)` with `(B,D,Q,H)`.
Its equation `2(Q+H)-B-D=0 mod8` implies B+D even, preserving the mixed
monomial. First endpoint centers and their weights are preserved; other
endpoints are permuted. The second center `(U,V)+(q,h,R)^4` is preserved:
when B,D are odd the global U,V are interchanged, otherwise fixed. The two
quotient vertices use the same repair fan, so the action lifts through the
named modifications. Thus the residue in (7) is G-invariant and tau-odd.
This global extension is checked; it is not inferred from the local action.
Only rho_q is needed for (6)-(9).

## 3. Exact leading period and the weighted Euler reduction

Write `V=da db dd dq dh`, `P=b^2 d^2 q h`, and `F_R` for the local equation
in (5). Direct substitution into (7), treating R as constant along a fibre,
gives the exact identity of rational five-forms near the compact cycles:

    Theta_R = R^(-2) P V/[4 x0(R,a)^3 F_R^2].           (10)

Here numerator, volume, and denominator have respective R-weights
6, 8, and 16. The `dx0=dA/(4x0^3)` Jacobian is essential. Since

    x0=beta (T(R)/2-R^4 a)^(1/4),  T(R)=2+O(R^8),

we have, uniformly on a fixed compact tube about the cycles,

    x0^(-3)=beta^(-3)+O(R^4),  F_R=F+O(R^8).           (11)

Tube periods of the rescaled forms therefore tend to those of
`P V/(4 beta^3 F^2)`; more precisely their difference is O(R^4).
One may transport a small Leray tube in the complement in the compact
neighborhood. Smoothness of the local divisor makes the tube vary smoothly,
and the holomorphic de Rham period is analytic in the parameter. The
normalization `Res` is `(2 pi i)^(-1)` times tube integration on BOTH sides.

There is no need for a full Picard--Fuchs computation. With

    H=F-1,  Eul=4a partial_a+b partial_b+d partial_d+q partial_q+h partial_h,

the weights are `Eul(H)=8H`, `Eul(P)=6P`, and `div(Eul)=8`. On the actual
complement of F=0, Cartan's formula gives the EXACT identity

    d(i_Eul(P V/F))=(6P/F+8P/F^2) V.                  (12)

All tubes are closed compact cycles, so an exact form integrates to zero.
Taking residues in de Rham cohomology,

    Res(P V/F^2)=-(3/4) Res(P V/F)=-(3/4) omega_+.     (13)

Combining (2), (10)-(13), if `p(R)=integral_Gamma0(R) w_R`, then

    R^2 p(R) = -3 P_+/(16 beta^3)+O(R^4).             (14)

Its leading constant is nonzero. There is consequently ONE radius epsilon
such that `p(R)!=0` for every `0<|R|<epsilon` on the chosen T and beta
branches. This is an analytic existence radius, not a numerically certified
value; the finite companion checks the exact weights and Euler coefficient.

## 4. The actual real two-plane has no smooth F^2 vector

Put `c(R)=sp(j_! eta_0)(R)` and `d(R)=sp(j_! eta_1)(R)`. Equations (6),
(9), and (14) imply

    integral_X_R (u c(R)+v d(R)) cup w_R = (u+i v) p(R) (15)

for all real u,v. This map from their real span to C is injective: if
`u+i v=0` with u,v real, then u=v=0. It also proves independence of the
transported compact cycles without importing an ambient rank assertion.

For the actual pair (4), the same formula reads

    integral_X_R (s v_0(R)+t v_1(R)) cup w_R
                         =(x+i y)(s+i t) p(R).         (16)

For nonzero `(s,t)` in R^2, this is nonzero. In contrast, on any smooth
projective complex fourfold, cup product is filtered and

    F^2 H^4 cup F^3 H^4 subset F^5 H^8 = 0.

Since w_R belongs to F^3, (16) proves

    span_R{v_0(R),v_1(R)} intersect F^2 H^4(X_R,C)={0}
                       for 0<|R|<epsilon.             (17)

In particular the actual rational nearby injection supplied in Theory287
does NOT persist as a smooth-fibre Hodge two-plane. Every nonzero rational
combination of its named classes fails type (2,2). Such a class cannot be
the cycle class of a rational algebraic surface combination on X_R. This
obstructs a relative algebraic lift realizing these prescribed flat classes;
it does not compute the whole specialization image of Chow or exclude a
cycle family with some different nearby/central correspondence.

The REAL/RATIONAL guard is essential. Over C the single period in (15) has
the nonzero kernel vector `(-i,1)`. We do not claim that the complexified
two-plane has zero intersection with F^2, nor determine its full complex
Hodge-position flag.

## 5. Retained failed paths and exact authority boundary

1. Global symmetry alone does not make this pair Hodge. At the smooth
   Fermat member T=0 the full global e-sector has primitive Hodge dimensions
   `(h31,h22,h13)=(6,12,6)`, rank24. The exact character enumeration is a
   useful hostile control, not an identification of the two classes. Only
   (4)-(6) connects the actual pair to the tested period.
2. The coefficient R^(-2) in a selected period is NOT by itself a
   contradiction to the inherited limiting-Tate assertion. Multiplying
   this one global residue by R^2 has not been shown to put the ENTIRE
   cohomology section in the Deligne canonical extension: other periods
   may have larger poles. This campaign does not compute the full limiting
   filtration, retract Theory287's limiting assertion, or silently replace
   its pair. The result (17) is about the smooth filtration and is proved
   directly without this unresolved normalization question.
3. A local algebraic surface and a central cap-product identity do not give
   a relative algebraic surface. The explicit F^3 period supplies an actual
   obstruction, not merely a missing construction or a bounded no-path.

Post-blind read-only source scope: Kulkarni--Sertoz,
`2007.13786/source/gauss.tex:163-180`, provides the exact smooth-projective
residue-filtration formula used in (7), with n=4, d=8, ell=3. Its learned
path-ranking results are NOT used to certify a Hodge class or a period.
Virk `2509.03700v2/source/clemens-schmid.tex:306-330,442-447` fixes the
nearby-cycle map and distinguishes the marked limit from smooth Hodge
structures. The compact-support smooth-open identification (6), the literal
coordinate substitution, Euler reduction, and period obstruction are the
receiver-local arguments here, not quoted results of either source.
Source digests and inherited input digests are in the companion.

An external bibliographic cross-check found the same residue-filtration
formula in the primary paper [Hypergeometric decomposition of symmetric
K3 quartic pencils](https://doi.org/10.1007/s40687-020-0203-3), section 2.1;
the pinned mirrored formula above is the source actually used for the
adapter. No source or mirror files were downloaded or modified.

The companion checks 512 group elements, all Fermat primitive characters,
literal equation/weight identities, exact Euler reduction, rho_q matrices,
and the real-versus-complex kernel hostile. It does NOT compute the
canonical nearby functor, Hodge filtration, tube transport, positivity of
Gamma integrals, the actual x,y, Chow groups, or a Deligne extension.
These are separate written mathematical obligations; main alone promotes.
