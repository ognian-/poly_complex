# Full jets on the actual normalized theta-square overlap

Advisory mathematics; automatic_promotions=0. This applies the new exact
generic full-jet kernel from the integral-history reader to the actual
normalized Weierstrass line map constructed in
`nielsen-square-spin-and-integral-fibre-proof-v2.md`, sections 1–3. It does
not substitute the inherited exponential derivatives for this rational
function. The source-first freeze and the selected DLMF half-period source
precede this adapter. The other reader's generic receipt is pinned in the
companion exact receipt; the following is a new receiver application.

## Actual domain and derivatives

Keep p=(1+tau)/2, b=1/2, e=wp(tau/2), and a retained normalization point
z0 outside {p,b}. Put X=wp(z-b), Y=wp'(z-b),

    c=wp(z0-b)-e != 0,  r=(X-e)/c,
    A=6X^2-g2/2,       B=12XY.

On the declared overlap E minus {p,b}, r is finite and invertible. The
Weierstrass equation Y^2=4X^3-g2 X-g3 and X'=Y give Y'=A and A'=B.
Thus r'=Y/c, r''=A/c, r'''=B/c. The entire sheaf map is globally
invertible when expressed in its appropriate local divisor generators;
these particular meromorphic-coordinate formulas are restricted to the
stated overlap. At p or b they are not charts with a finite invertible
scalar. The elliptic discriminant and c must both remain nonzero.

For a parameterized curve write v_i,a_i,b_i for its first, second and
third derivatives and W=v1 a2-v2 a1. Use the weight-five generators

    F1=v1^2 b2-v1 v2 b1-3v1 a1 a2+3v2 a1^2,
    F2=v1 v2 b2-v2^2 b1-3v1 a2^2+3v2 a1 a2.

Under the actual same-base chart map (z,w)->(z,r(z)w), the highest jet
quotient is det(J)J. The FULL transformation, including all lower terms,
is

    F1' = r F1 + L1,
    F2' = r r' w F1 + r^2 F2 + L2,
    L1 = (3Y v1^2 W + 3A v1^4 v2 + B w v1^5)/c,
    c^2 L2 = [-9(X-e)Y v1 v2
                 +(-6(X-e)A+3Y^2)v1^2 w] W
              +[3(X-e)A-12Y^2]v1^3 v2^2
              +[(X-e)B-9YA]v1^4 v2 w
              +[YB-3A^2]v1^5 w^2.

In particular the lower terms do not vanish just because the line square
is algebraically isomorphic. They are combinations of velocity monomials
and W, so they preserve the declared lower weight-five filtration. This
supplies an actual filtered local jet comparison, not only its top quotient.

## Forward PLUS Nielsen variance

Let lambda=1+tau, tau'=tau/(1+tau), and keep the actual forward source map
f:E_tau'->E_tau, z=lambda zeta. The normalized forward carrier map
J^-1:S_p'->S_p uses the inverse scalar s=1/r in common-base charts. Write
d=X-e. Its target-z derivatives on the overlap are

    s=c/d,
    s_z=-cY/d^2,
    s_zz=c(2Y^2-dA)/d^3,
    s_zzz=c(-6Y^3+6dYA-d^2B)/d^4.

The genuine forward coordinate map is

    (zeta,w')->(lambda zeta,s(lambda zeta)w').

For its full jet transition, first replace
(v1,a1,b1) by (lambda v1,lambda a1,lambda b1), retain
(w',v2,a2,b2), then apply the complete same-base formula with s and its
target-z derivatives. Consequently its highest quotient is exactly

    [[lambda^2 s,                 0],
     [lambda^2 s s_z w', lambda s^2]].

For clarity its lower first component is

    3lambda^3 s_z v1^2 W
       +3lambda^4 s_zz v1^4 v2+lambda^5 s_zzz w' v1^5.

The second lower component follows the displayed L2 formula with
r,r',r'',r''' replaced by s,s_z,s_zz,s_zzz and
v1,a1,b1 replaced by their lambda-scaled values. Its terms have powers
lambda^2,lambda^3,lambda^4,lambda^5, respectively; discarding them or
using the inverse MINUS base shear for this forward map is a different
construction. The companion exact Laurent-polynomial checker validates
both complete substitutions, their inverse composition, the signed top
matrices, and rejects omission of the lower terms.

## Supplied producer and remaining boundaries

This is a full local jet adapter on the named smooth complex ruled
surfaces, their nonzero normalized overlap, their actual line map and
transported period arrow. It is compatible with the actual proper global
bundle isomorphism, using the appropriate local line generators at the
marked points. The canonical theta-section and preferred spin root are
still different, as the earlier divisor and Picard arguments prove.
No invariant fixed Hermitian metric, physical integer period basis,
original native EML object, affine Fermat84 receiver, cubic329 cycle,
Kuga–Satake target, Gamma channel or response functor is constructed by
this local jet transition. Those original supplied-producer tests retain
their exact operands; the family is a new local constructor, not their
closure.
