# Theory317 — complex filtered comparison and its strict real obstruction

Baseline `f353c86b90853b7d9015e4554d85fa5a27730d79`; advisory written
mathematics and exact local checks. `automatic_promotions=0`. This continues
the actual Theory316 endpoint CDGA and its projective-bundle companion, not
the noncommutative S,T Hom receiver.

## 1. The actual coefficient and geometric objects

Retain the rational Koszul CDGA

    K=Q[X,C] tensor Lambda(a,b),
    |X|=|C|=2, |a|=5, |b|=3,
    da=X³, db=C²-XC,
    F(X)=F(C)=1, F(a)=3, F(b)=2,
    W(X)=W(C)=2, W(a)=6, W(b)=4.                       (1)

Theory316's literal filtered maps `P <- K -> R0` remain, where
`R0=Q[X,C]/(X³,C²-XC)`. The sequence of relations is regular, so
`H(K)=R0`; its degrees0,2,4,6 have dimensions1,2,2,1.

The geometric receiver is the actual quotient-line projective bundle
`Z=P_quot(O⊕O(1)) -> CP²`. Write x for the pulled-back hyperplane and
c for c1(O_Z(1)). The projective-bundle formula gives
`H*(Z,Q)=Q[x,c]/(x³,c²-xc)`, with integral_Z x²c=1. These are algebraic
divisor classes of type(1,1), so all cohomology is generated in diagonal
Hodge types; in particular H³(Z)=H⁵(Z)=0.

## 2. A genuine rational geometric model, with explicit choice obligations

Use the actual rational PL de Rham algebra `A_PL(Z;Q)` (equivalently the
algebra on a smooth triangulation). Its cohomology is rational singular
cohomology by the PL de Rham theorem. Choose rational closed representatives
x_Q,c_Q for the named divisor classes. Their relations are exact, so choose
rational primitives

    d a_Q=x_Q³,       d b_Q=c_Q²-x_Q c_Q.               (2)

The assignments `X,C,a,b -> x_Q,c_Q,a_Q,b_Q` define an actual rational
CDGA map K→A_PL(Z;Q). No higher generators or multiplicativity correction
is required because K is free graded-commutative on these four generators.
It induces the displayed cohomology-ring isomorphism, hence is a
quasi-isomorphism. This is a choice-parametric mathematical construction,
not a finite triangulation/cocycle computation and not a claimed canonical
producer. Formula (2) specifies its exact missing executable inputs.
It is stronger than deducing geometry from matching Betti numbers, but does
not alone give a strict rational/complex filtered comparison square.

## 3. A complex F-filtered geometric quasi-isomorphism

Let omega be the pullback of a normalized Fubini–Study curvature form on CP²,
and eta a real Chern curvature form for the tautological quotient line on Z.
Then omega³=0 pointwise and

    theta=eta²-omega eta

is a closed exact form of pure type(2,2). Compact Kähler geometry supplies the
ddbar lemma; choose a smooth (1,1)-form chi with
`partial barpartial chi=theta`. Define

    beta_C=-partial chi,   d beta_C=theta.               (3)

The map

    f_C:K_C -> Omega*(Z;C),
    X↦omega, C↦eta, a↦0, b↦beta_C                     (4)

is a literal CDGA map. It preserves the source F because omega,eta have type
(1,1), beta_C has type(2,1), and zero lies in every filtration. It induces
the marked cohomology-ring isomorphism. In fact it is an F-filtered
quasi-isomorphism: the differential of K is split by F degree and its graded
cohomology is the displayed diagonal ring; the Hodge-to-de Rham sequence of
the compact Kähler Z degenerates at E1, and all its Hodge classes are generated
by the same x,c. On each associated graded, (4) identifies exactly those
bases. This upgrades the real unfiltered companion in a specified complex
Hodge-filtration direction. It does not assert a geometric weight-filtration
comparison, rationality of chi, or a supplied DB endpoint diagram.

There is a useful explicit comparison to a real map. Put
`beta_R=(beta_C+conj(beta_C))/2`. Its differential is theta, so the analogous
map f_R is real. The closed difference delta=beta_C-beta_R has degree3,
and H³(Z;C)=0, so choose gamma with d gamma=delta. In coefficient-first
notation the assignment

    b ↦ beta_R+t delta+gamma dt,                         (5)

with X,C fixed at omega,eta and a=0, is a CDGA homotopy from f_R,C to f_C.
Indeed D(t delta)=-delta dt and D(gamma dt)=delta dt. The homotopy is not
claimed F-filtered: its real endpoint generally cannot be. Comparison of
the separate rational PL arrow (2) with (4), through geometric PL/smooth
comparison maps and all required endpoint/weight markings, remains explicit
diagram debt rather than an automatically commutative square.

## 4. Exact first obstruction to the naive strict real upgrade

A real degree-three differential form lying in F² also lies in conjugate F².
There is no bidegree (p,q) with p+q=3 and p,q at least2, so that form must
vanish. Therefore any **real** CDGA map from the split-F model (1), whose
complexification preserves F, must send b to zero. If it sends X,C to the
fixed real curvature forms omega,eta, it would force theta=0 pointwise.

This fails on actual standard Chern forms, not only abstract filtered vector
spaces. Choose local normal base coordinates and fibre coordinate w for the
quotient metric. At the base centre the quotient curvature has the form

    eta=lambda omega+nu,
    lambda=|w|²/(1+|w|²),
    nu=(1+|w|²)^(-2) times the normalized fibre area form.

This follows by applying the curvature operator to the local logarithmic
potential `log(1+|w|² exp(phi))`, with d phi=0 at the base centre. It glues
as the quotient metric curvature; the sign agrees with c restricting to the
hyperplane class on the O(1) quotient section. Since nu²=0,

    theta=(lambda²-lambda)omega²+(2lambda-1)omega nu.    (6)

At |w|²=1, lambda=1/2 and `theta=-omega²/4 !=0`, since omega is a Kähler
form on the base surface. Hence no such strict real F-preserving map with
these prescribed generator images exists. For all finite |w|² at least0,
the two independent form components in (6) cannot both vanish: they would
require lambda in{0,1} and lambda=1/2 simultaneously.

The obstruction is deliberately narrow. It does not refute complex filtered
map (4), rational PL model (2), longer comparison zigzags, other generator
choices, mixed Hodge formality, or the categorical Kähler conjectures.
Mixed Hodge diagrams do not require every complex comparison arrow to be the
complexification of a single real F-filtered arrow. The mirror's definition
also requires W, strictness, purity and a comparison diagram; those must not
be erased by calling (4) a complete geometric DB producer.

## 5. Exact receiver, sources and deferred extension

`apoly/theory317_transfer.py` computes (6) in the actual six-dimensional local
exterior algebra. It accepts a canonical rational value of |w|² in[0,100],
the fixed receiver, coefficient interpretation, b generator and comparison
request. It returns the nonzero four-form and the empty real-degree3/F² type
intersection. At the midpoint omega=e01+e23, its four-form coefficient is
`-1/2` on e0123. Five tests cover four other fibre values, wrong receiver,
coefficient and request, alias/float/Boolean bounds, and copy isolation.
This finite service certifies the local obstruction; it does not execute
Green operators, construct a global chi, or solve rational PL primitives.

Primary input: DGMS, *Real Homotopy Theory of Kähler Manifolds*, Theorem2.1
(PL/smooth de Rham comparison), the ddbar lemma and Proposition5.17/5.21
(filtration strictness and E1 degeneration). These supply the named analytic
and PL premises; (2)–(6) are receiver-local constructions. The 2609.21034
mirror supplies the mixed-Hodge-diagram hypothesis audit, not automatic
formality of every smooth projective variety.

The singular-unary noncommutative S,T Hom extension remains separate. The
following coefficient-CDGA companion supplies an actual bounded homotopy
comparison, not an identification with S,T. Full native
rational/complex W/F/endpoint compatibility and DB/relative-cyclic d,b,B
transport remain separate next obligations. No broad hard gate is discharged.

## 6. Singular-unary companion: actual SDR and first higher correction

At the main agent's request, retain the actual nonzero-differential coefficient
CDGA of Theory316,

    A=Q[x]/x³ tensor Lambda(y), |x|=2, |y|=1, dy=x,
    H=Lambda(v), |v|=5, dv=0.

Let i(1)=1, i(v)=x²y; let p retain only coefficients of1 and x²y; and let
h(x)=y, h(x²)=xy, with h zero on the other four basis vectors. Directly,

    pi=id_H,   dh+hd=id_A-ip,   hi=ph=h²=0.             (7)

Thus p and i are actual chain-homotopy inverses. The rank-two endomorphism
ip of the six-dimensional A is singular, and cannot be strictly inverted.
The inclusion i is multiplicative, but p is not:
`p(y x²)=v`, while `p(y)p(x²)=0`. This does not obstruct a higher morphism.

Write ordinary unshifted arity-two morphism conventions as

    p2(da,b)+(-1)^|a| p2(a,db)=p(ab)-p(a)p(b).          (8)

Since d_H=0 this is the complete arity-two equation. The tensor contraction
`H2=h⊗id+ip⊗h`, where the latter term has the Koszul sign (-1)^|a|,
satisfies `d H2+H2 d=id-ip⊗ip`. Applying p after multiplication gives

    p2(a,b)=p(h(a)b+(-1)^|a|i(p(a))h(b)).               (9)

This proves (8), because multiplication and p are chain maps and i is a CDGA
map. On the displayed basis the only nonzero values are

    p2(x,x²)=p2(x²,x)=v.                               (10)

For example, inserting (a,b)=(y,x²) in (8) forces p2(x,x²)=v. The first
higher component is therefore mathematically necessary for this projection,
not just an optional formal filler. It vanishes on unit inputs and has degree
-1. Both p and (9) preserve the inherited split W/F indices if v is assigned
(W,F)=(6,3): h preserves those indices, and multiplication adds them.

`receive_hom_packet` checks (7) on all six basis vectors and (8) on all36
ordered basis pairs, then returns the selected actual p2 value. This is an
SDR plus an arity-two morphism jet. No strict coalgebra inverse, all-arity
A-infinity extension, or comparison on the distinct native S,T is asserted.
Three additional tests cover the forced nonzero pair, the nonmultiplicativity
witness, and literal field/receiver/basis guards.
