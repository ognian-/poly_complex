# Theory277 — native normalization and product correspondence for the residual

ADVISORY mathematical argument, for independent review and main adjudication.
Baseline `c94227d06f53c51fafcf741b5cd1ff0f49ddc5b5`;
`automatic_promotions=0`. The blind packet was frozen before this work.
Base field C; homological Chow groups have rational coefficients. No endpoint
model, sign, original cycle, or support is replaced.

## 1. Actual residual and an exact normalization model

Retain Theory276's smooth affine fourfold and fixed coefficient:

    X: a^2+(b^4-d^4)^2-q^8-h^8+1=0,       k^4=-4.

The residual K_s, s=+1,-1, was defined with its divisor multiplicities by
the closure from d h!=0 of

    q^2 h^2=s k b d,
    a h^8=i(d^8-b^8),
    h^16-h^8-(b^4+d^4)^2=0.

Put u=b/h and v=d/h, not the different ratio convention used on the old
support. The inverse substitutions give exactly

    N_s: q^2=s k u v,       h^8=1+(u^4+v^4)^2,          (1)
    nu_s: (u,v,q,h) |->
          (a=i(v^8-u^8), b=hu, d=hv, q, h).           (2)

Indeed q^8=-4u^4v^4. Substitution into X reduces to zero; multiplying (1)
by h^8 gives the actual residual equation. On h v!=0 these formulas are
mutually inverse to the residual's displayed equations. No square root of a
or reciprocal-Y sign was changed.

The affine surface N_s is integral. The quadric Q_s:q^2=s k u v is integral
and normal. On u!=0 its coordinate ring is C[u,u^-1,q], with

    u^4+v^4 = u^4-q^8/(4u^4).

The divisor u^4+v^4=i is generically reduced: its equation is
q^8=4u^4(u^4-i), and Eisenstein at any simple root of u^4-i proves
irreducibility over C(u). Its generic point is a smooth point of Q_s.
The function 1+(u^4+v^4)^2 has valuation one there. Eisenstein in that
discrete valuation ring proves h^8-[1+(u^4+v^4)^2] irreducible over C(Q_s).
Thus N_s is integral (monicity injects its coordinate algebra into this
field extension). Its degree over the (u,v)-plane is 16 generically.

The map (2) is finite, including h=0. In its coordinate algebra,

    u^8 = (h^8-1+q^8/2+i a)/2,
    v^8 = (h^8-1+q^8/2-i a)/2.                        (3)

Thus u and v satisfy monic equations over the image algebra, and they,
together with q,h, generate the algebra of N_s. Its finite closed image is
the closure of the actual residual open, hence exactly K_s with reduced
structure. It is birational because u=b/h and v=d/h on h!=0.

For completeness N_s is normal, not merely a finite birational model.
The Jacobian of (1) has rank two except at

    u=v=q=0,       h^8=1.                              (4)

When h!=0 the second row has a nonzero h entry, so a rank drop requires
the first row to vanish. When h=0, C:=u^4+v^4 satisfies C^2=-1; if q!=0
the q entry separates the rows, while q=0 implies exactly one of u,v
is nonzero and the u/v entries separate them. At each of the eight points
(4), h is an analytic function of u,v, and the remaining equation is
q^2=s k u v: an ordinary A1 surface singularity. The integral complete
intersection is Cohen--Macaulay and regular in codimension one, so it is
normal. Consequently nu_s is the normalization of the full actual K_s.

## 2. The inherited residual multiplicities are one

This is a new generic-order check, not an assumption about the old divisor.
On V_s with h!=0 put

    C=u^4+v^4,       D=u^4-v^4,       H=h^8.

Its ambient equation and the regular function of Theory276 become

    a^2+(H-1)(D^2-1)+C^2=0,
    w/H=a+i D C.

Hence, on V_s,

    (a+i D C)(a-i D C)=-(D^2-1)(H-1-C^2).            (5)

At a generic point of K_s, a, C, D, q, h, v and D^2-1 are nonzero.
The conjugate factor is 2a, a unit; H-1-C^2 has a simple zero, since its
h derivative is 8h^7 and the ambient quadratic in a is etale there.
The q double cover is also etale generically. Thus w vanishes to order
one along the single integral residual surface. Theory276's residual
cycle is exactly [K_s], with multiplicity one, and

    (nu_s)_*[N_s]=[K_s].                               (6)

The lower-dimensional deleted boundaries do not add surface components;
the old full divisor argument already checked the h/d boundary. Equation
(5) additionally separates the residual factor from D=+1 and D=-1.

## 3. A literal degree-four product cover of the same residual

Choose c_+^2=k and c_-=i c_+, so c_s^2=s k and c_s^8=-4. Retain this
branch choice as part of the maps. Let

    F: H0^8-W^8=1,       Ccurve: Y^4=1+R^8.

Their smooth projective models have genera 21 and 9. For F this is the
smooth plane-octic formula. For Ccurve, its degree-four map to P1_R is
totally ramified at eight simple finite zeros of 1+R^8 and unramified at
infinity (degree eight is divisible by four); Riemann--Hurwitz gives
2g-2=-8+24=16. These genera alone are not a cycle response.

Use the exact affine opens

    F°: H0 W!=0,       Ccurve°: Y!=0,
    U = X|_(h d (b^4+d^4)!=0),       P=F° x Ccurve°.

Both affine equations already exclude their projective points at infinity.
Define a map p_s:P->U by

    h=H0,       v=W/Y,       u=R^2 W/Y,
    q=c_s R W/Y,
    b=H0 R^2 W/Y,       d=H0 W/Y,
    a=i W^8(1-R^16)/Y^8.                              (7)

The image is exactly K_s intersection U. In particular,

    u^4+v^4=W^4,       b^4+d^4=H0^4 W^4,

so every excluded divisor has a named reason. Conversely, on K_s in U
one recovers R=q/(c_s v), hence R^2=u/v, and one adjoins

    Y^4=1+R^8=(u^4+v^4)/v^4,       W=vY.             (8)

The right side in (8) is invertible, giving four distinct sheets. The
deck group is the free diagonal action

    (H0,W,R,Y) |-> (H0,zeta W,R,zeta Y),  zeta^4=1.

Equations (7)-(8) identify the invariant coordinate ring, not just its
function field. Thus P->K_s intersection U is a finite etale mu4 torsor,
degree four. Its composition with the closed immersion into U is proper.
The same source P and the same R,Y,H0,W are used for both signs, and

    p_- = tau_q p_+,       tau_q(a,b,d,q,h)=(a,b,d,i q,h). (9)

This is an ambient automorphism because (iq)^8=q^8. It changes q^2 by
-1 and therefore sends the actual K_+ to the actual K_-. It is not being
identified with the full endpoint deck transformation delta, although
both exchange these two cycle classes.

The two embeddings cannot be forgotten: the abstract sources are identical.
Any proposed numerical assignment using only the isomorphism class of the
normalization, its Betti numbers, or the two source genera gives equal values
on K_+ and K_-. Such an assignment cannot be the ambient extension of the
support response, which would have to give -64 on their difference.

## 4. Exact Chow pushforward, on U and on full X

Let c be the actual epsilon-summed half-difference of original support
surfaces, and j its support inclusion. Theory276 proved in full X that

    j_*c=-([K_+]-[K_-])/2.                            (10)

Finite pushforward degree and (7) give the open identity

    (j_*c)|_U = -(p_+* - p_-*)[P]/8 in CH_2(U)_Q.     (11)

The maps p_s need not be proper into X, so (11) is not silently read as
a full-X pushforward. There is, however, an actual proper correspondence
that provides that full statement.

Let Fbar,Cbar be the smooth projective models just specified. Let Gamma be
the reduced closure of the graph of P->N_+ inside

    (Fbar x Cbar) x N_+.

Gamma is integral of dimension two, being the closure of one integral
graph. Projection r:Gamma->N_+ is proper because Fbar x Cbar is proper;
it is dominant and generically degree four by (8). Therefore

    r_*[Gamma]=4[N_+].                                (12)

Define P_+=nu_+ r and P_-=tau_q nu_+ r. Both are proper maps to the
actual full affine X. Combining (6), (10), and (12) gives

    j_*c=-(P_+* - P_-*)[Gamma]/8 in CH_2(X)_Q.         (13)

No projective-endpoint extension is being asserted: only the curve factors
were compactified to make the correspondence proper OVER the affine target.
Gamma is not claimed projective over C. No unseen boundary surface term is
discarded in (12): proper pushforward of an integral two-cycle is the generic
degree times its integral image, and Gamma has no additional irreducible
surface components. Lower-dimensional exceptional loci do not contribute
to this top-dimensional pushforward.

Equation (13) is a native anti-character correspondence presentation of the
same cycle, not a nonzero period or a rational equivalence between K_+ and
K_-. The zero versus nonzero value of (1-tau_q*)P_+*[Gamma] is the exact
remaining ambient question.

## 5. Source challenge and validation boundary

The post-blind source packet reads Saito, arXiv:2605.05782v1, Theorems 2.5
and 5.3 with their shift and twisted-product conventions. For

    f(a,q,h)=a^2-q^8-h^8,
    g(b,d)=(b^4-d^4)^2,

f has its only critical point at the origin; g has critical locus
b^4=d^4, with critical value zero. Thus the source's exclusion of nonzero
vanishing-cycle supports holds for the constant sheaves. Nonisolated g
does not by itself prevent the source-scoped vanishing-cycle factorization.

That theorem is not a map of the actual K cycle to a global join model.
No global/local Milnor-fibre comparison, Hodge-filtered same-cycle image,
ambient period, or Chow vanishing follows from merely applying its vocabulary.
The corpus packet keeps those adapters explicit. Product-cover geometry
(1)-(13) was derived manually, not obtained from this source.

The standard-library exact companion checks the polynomial substitutions,
monic integrality equations, norm factorization, denominator-cleared product
map, and two sign/character conditions. It does not execute normality,
Chow groups, properness, scheme orders, or topological comparison. Those
claims rest on the supplied arguments and await independent review.

Remaining debt: evaluate the actual anti-character pushforward; test the
entire support-pushforward kernel; extend over the specified projective
endpoint boundary; check second-block transport. No all-eight nonvanishing,
global operational pairing, motivic cocycle, smooth-octic lift, or standing
Hodge hard-gate discharge is claimed. All fifteen standing cards remain open.
