# Theory320 — the four native channels reduce in rational Chow

Fresh post-blind exact-source/attacker advisory packet. Baseline
`07fb516882d521767740fe84b78531e2f5c42384`. Both320 blind packets were
frozen before this lane. Main integration alone decides promotion;
`automatic_promotions=0`. The mirror was read only.

## 1. Outcome and exact inherited receiver

The three separate Chow residuals in Theory319 vanish for its named,
pointed native construction, already before the common native pushforward:

    Z_-+ = g_A^* Z_++,  Z_+- = g_A^* Z_++,  Z_-- = -Z_++
       in CH^2(C_s x C_s x T)_Q,                         (1)

and consequently

    C_-+ = g^* C_++,  C_+- = g^* C_++,  C_-- = -C_++
       in CH^2(X_s,s)_Q.                                (2)

This is not inferred from cohomology or a Chow inverse to the degree64
correspondence. It follows from literal elliptic deck identities, a
torsion-translation calculation for the pointed Poincare divisor, the
actual finite-group average and the complete surface-character projector.
In particular Theory319's explicit residual

    R=C'_(both)+2g^*C_++=D3-D1-D2

is zero in rational Chow. No additional Hodge class is produced.

Keep precisely

    B=Q(zeta8), i=zeta8^2, h=zeta8-zeta8^3, h^2=2,
    s=t=7ih/4, c^2=9ih/4, gamma^2=(8/3)c,
    L=B(gamma), gamma^4=16ih,
    C_s: x^8+y^8+s x^4y^4=z^8,
    T: A^8+B^8-C^8-D^8=0,
    E: R^2=1+q^4, with O=(0,1).

The Theta_N of Theory318/319 is the actual correspondence constructed
through the degree8 resolved Fermat-surface map and the two degree16
Fermat-to-E maps, with each elliptic slot projected by
`pi1=Delta_E-[O x E]-[E x O]`, and the complete rational surface orbit
`N={(2,2,2,2),(6,6,6,6)}`. Nothing here changes its Chow representative or
origin. Set

    Z_ij=K_average (e_i x e_j x id_T)^*Theta_N,
    C_ij=(1/64) Gamma_Psi,* Z_ij.                        (3)

The order64 K and resolved graph are exactly Theory297's. All equalities
are of rational Chow classes of the specified cycles, not equality of
scheme representatives. The inherited rank10836 source-image theorem and
Gram4096 I remain necessary for the inherited class calibration and class
independence; they are not used to turn the following Chow proof into an
inverse on all Chow groups.

## 2. The native deck action has a two-torsion translation

Let delta:C_s->C_s scale z by zeta8. On the genus-three quotient write

    v=z^2/(xy), W=x^4/y^4-y^4/x^4,
    W^2=v^8-2sv^4+s^2-4,
    q_+=v+c/v, q_-=i(v-c/v), Z=W/v^2,
    f_±=(X_±,Y_±), X_±=2(Z+q_±^2)-4c, Y_±=2q_±X_±.

Both maps land in

    J_c: Y^2=X(X^2+8cX+b), b=8(c^2+s), T_c=(0,0).

Under delta, `(v,W,Z,q_+,q_-)` goes to `(iv,W,-Z,q_-,-q_+)`.
The other root `X_alt=2(-Z+q^2)-4c` satisfies `X X_alt=b`.
Translation by T_c on J_c is

    t_T(X,Y)=(b/X,-bY/X^2).

Therefore the exact rational-map identities, extended over the smooth
projective curves, are

    f_+ delta = T_c-f_-,     f_- delta = T_c+f_+.       (4)

In particular replacing the first sign by plus is false. These are checked
in the actual quadratic function algebra of H_s, not only on differentials.

The old literal degree-one adapter is

    e(X,Y)=(Y/(h gamma (X+8c/3)),
           ((X+8c/3)^2+(8c/3)^2)/(2gamma^2(X+8c/3))).

It sends T_c to O and the cubic origin to the quartic infinity P with
R/q^2 tending to +1. P is nonzero and 2P=0: the quartic involution
`(q,R)->(-q,R)` fixes O, hence is the elliptic inversion (its invariant
differential is negated), and fixes each infinity. Thus e=u+P for an
origin-preserving isomorphism u, and u(T_c)=P. Equation(4) becomes, in
the group law with origin O,

    e_+ delta = -e_- + P,    e_- delta = e_+ + P.       (5)

Both dropped-P formulas fail as literal maps. The translation is removed
only in the next, explicitly rational, divisor-correspondence step.

## 3. Pointed Poincare divisors remove precisely this torsion term

Let `Pcal=O(Delta-[O x E]-[E x O])`. Under the usual identification
`E=Pic^0(E)`, its restriction to `{a} x E` is `O_E(a-O)` and it is
rigidified along both origin axes. Universality and this rigidification
give the biextension identity

    (m,id)^*Pcal = pr13^*Pcal tensor pr23^*Pcal.          (6)

For clarity, this identity does not require faithfulness of a realization:
on every `{a,b} x E` the two sides are the degree-zero line bundle
corresponding to a+b; their quotient is pulled back from E x E, and its
restriction to E x E x {O} is trivial, so that quotient is trivial.
This is the standard rigidified Picard argument behind(6).

For a map f:C->E, a sign epsilon=±1 and a point P of order2, equation(6)
implies

    ((epsilon f+P),id)^*Pcal
       = (f,id)^*Pcal^(epsilon) tensor pr_E^*O_E(P-O).

The last line bundle is 2-torsion, so its first Chern class is zero in
`CH^1(C x E)_Q`. The pointed correspondence `a_f=Gamma_f^t pi1` therefore
satisfies

    a_(epsilon f+P)=epsilon a_f,
    delta^*a_+=-a_-,   delta^*a_-=a_+.                 (7)

The same formula is not asserted integrally. For a non-torsion translation
Q, `O_E(Q-O)` need not vanish in Pic(E)_Q; this is an exact hostile to
dropping an arbitrary translation. Unpointed Theta or a different origin
cannot silently reuse(7). Because Theta_N was actually pi1-projected in
each E factor, composition of(7) with Theta_N is valid in rational Chow
on the entire product, not merely on an H1 cohomology component.

## 4. Exact projector and averaging algebra

Let g_A,g_B scale A,B on T by zeta8. The diagonal group on T is
`H=(Z/8)^4/diagonal`, represented by `(a,b,d,0)`, of order512. Its complete
rational projector is

    p_N=(1/512) sum_(a,b,d)
         (i^(-(a+b+d))+i^(-3(a+b+d))) g_(a,b,d)^*.

Its coefficients are 1/256 if a+b+d is0 modulo4, -1/256 if it is2,
and zero if it is odd. It is an actual rational Chow-correspondence
idempotent (finite group graphs compose exactly), and already in Q[H]

    p_N^2=p_N, (g_A^2+1)p_N=0, (g_B-g_A)p_N=0.        (8)

All512 coefficients, the65536 nonzero convolution terms and both shifted
identities are checked independently in the companion. A single complex
character projector is not substituted for the complete rational orbit.
The inherited Theta is a correspondence with T as its input: its right
composition with p_N acts on the T cycle-factor by the transpose p_N^t.
Here p_N^t=p_N already in the rational group ring, since transposing a
group graph replaces g by g^-1 and the complete orbit N is stable under
character negation. Equivalently its displayed coefficients satisfy
c_g=c_(g^-1), also checked by the companion. Thus the source Theta and
every Z in(3) are in this exact Chow p_N image, not merely its Betti image.

The two generators of K are `k_s=(delta_left,g_A)` and
`k_t=(delta_right,g_B)`. They really are deck transformations of Psi:
for k_s all six coordinates of Psi acquire the same scalar zeta8, and
likewise for k_t. On cycles its average A_K satisfies A_K k_s^*=A_K.
Since all indicated actions commute,

    A_K delta_left^*=A_K g_A^(-1)*,
    A_K delta_right^*=A_K g_B^(-1)*.                   (9)

Apply(7) in the left slot of(3), then(9) and(8):

    Z_-+=-A_K delta_left^* (e_+ x e_+ x id)^*Theta_N
         =-g_A^(-1)*Z_++=g_A^*Z_++.

The right-slot argument gives Z_+-=g_B^*Z_++=g_A^*Z_++.
Applying both slots gives Z_--=g_A^*g_B^*Z_++=-Z_++.
This proves(1) entirely in rational Chow before any native push.

For the native target, g is the automorphism scaling x0,x1 by zeta8.
The actual rational map

    Psi=[A w x:A w y:C z w:B z u:B z v:D z w]

satisfies `Psi g_A=g Psi`. Its graph closure is therefore equivariant.
Equivalently all inherited unlabelled blowup ideals are stable under these
actions, giving equivariance of the resolved graph. Proper pushforward
then commutes with these automorphism pullbacks. Applying Gamma_Psi,*/64
proves(2). This uses neither a reversed one-sided inverse nor exceptional
Chow vanishing; no assumption that a cohomological exceptional exclusion
was already a Chow exclusion has entered.

## 5. Changed isogeny, marked integral arithmetic and remaining debt

Theory319's proved Poincare-additive four-channel changed-isogeny formulas,
with its literal new degree-two adapter and root `(1-i)gamma`, now reduce
in rational Chow to

    C'_left=C'_right=(1-g^*)C,
    C'_both=-2g^*C,       C=C_++.

For the marked Chow basis `(C,g^*C)`, write

    G=[[0,-1],[1,0]], U=I-G, U^2=-2G.

The old two generators are Q-linearly independent in Chow since their
classes have Gram4096 I. Hence they span exactly a two-dimensional
Q-subspace of Chow, and the changed bases span that same subspace with
the displayed invertible rational matrices. This proves no injectivity
of the cycle map on any larger Chow group.

Even the free marked Z-span of these rational cycles has precise finite
index changes: Smith(U)=(1,2), Smith(U^2)=(2,2), giving quotient Z/2 for
one changed side and (Z/2)^2 for both. This is a lattice inside a named
Q-vector space of rational Chow classes. Its generators include inherited
averaging denominators; neither ambient integral Chow membership nor
cohomological integral saturation follows from those Smith forms.

The executable accepts only the complete named raw adapters, pointed
origin, complete rational surface orbit, four canonical Q coefficients,
and one of left/right/both. It checks literal maps and finite group-ring
algebra, then evaluates the proved relation. It is not a rational-
equivalence search oracle. Eight tests passed through the documented
Sage10.9/glibc wrapper. The relevant geometric proof is written and
independently reconstructed, not Lean-verified or automatically promoted.

Open: integral torsion in the unaveraged relation, ambient integral
saturation, arbitrary changed isogenies/points, effectivity, classes outside
the marked span, the uniform10635/complement4072 frontier and all broad
Hodge benchmark gates. Generator descent is not added to this packet;
the inherited class-field results remain valid. A fresh cycle choice
without the fixed pointed projectors requires a new comparison.

The orthogonal source lane also proves a different bounded obstruction:
adjoining an elliptic factor or applying algebraic correspondences cannot
make ordinary Abel-Jacobi detect an old Deligne-trivial cycle. See
`theory320-corpus-hodge.md`. This is separate from the direct proof that
the particular residual R above is actually zero.
