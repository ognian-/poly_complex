# Theory325 — an actual relative AW algebra and coherent gauge projections

Baseline `c9a958f1e9db27dd32656d8d73c841dfdacd670d`. This fresh relative,
exact-source and orthogonal role started after both paired blind packets
were frozen in `theory325-blind-halo.json` (SHA256
`a322781b701f3937fc34349a9b0244b1c535f87e7bc96dc732405bc35f594148`).
The native source remains `(P1_Q,{0,infinity})`, not an algebraization of
the old real costar. The construction below is receiver-local mathematics;
the exact service checks bounded companions. Root alone adjudicates.
`automatic_promotions=0`.

## 1. Outcome and the two different strictness statements

The full algebraic Cech-de Rham relative cone has a nonunital associative
Alexander–Whitney product. Its retained four-generator cone B is a strict
sub-DGA, and the Theory324 inclusion I is a strict bifiltered DGA
quasi-isomorphism. Thus this is an actual multiplicative finite algebraic
model, not a multiplicative adjective attached to a chain SDR.

No member of the old rational projection family P_q is a strict DGA map,
including q=0 and q=1. Instead we construct P_q as the unary component of
an explicitly given filtered A-infinity projection at every arity. Gauge
changes have bar-coalgebra homotopies and all-dimensional coherent
bar-chain simplices. The higher operations on B itself vanish: B remains
a strict, noncommutative DGA. This does not assert a commutative, E-infinity,
or native categorical-Kahler comparison.

## 2. Ordered AW and the right-cone product on the actual pair

Keep the charts, generators, ranges, differential and F/W of Theory324:

    U0=Spec Q[z], Ui=Spec Q[z^-1], U0i=Spec Q[z,z^-1];
    f0[k],a0[k]: k>=0; fi[k]: k<=0; ai[k]: k<=-2;
    g[k],b[k]: k in Z; c0,ci only at exponent0.

The Cech degree of g,b is1 and of all chart slots is0. The form degree
of a0,ai,b is1; it is0 elsewhere. Write A for the absolute ordered
Cech-de Rham totalization and f:A->Q^2 for endpoint restriction. Its
product on Cech/form bidegrees (p,q),(r,s) is

    (alpha cup beta)_(i0...i_(p+r))
       =(-1)^(q*r) alpha_(i0...ip) wedge beta_(ip...i_(p+r)).       (1)

The chart order is 0<infinity. No normalized Cech degree2 survives. This
is associative: both parenthesizations select the same front/middle/back
subintervals, and for bidegrees (p,q),(r,s),(t,u) their sign exponents are
`q*r+(q+s)*t = s*t+q*(r+t)`.
The Cech differential is a derivation with its Cech sign, the de Rham
differential is a derivation with its form sign, and their combination
`D=delta+(-1)^p d_dR` is a derivation with total degree. These observations
are also completely represented by the following nonzero basis products;
exponents add in every displayed row:

    f0*f0=f0, fi*fi=fi,
    f0*a0=a0*f0=a0, fi*ai=ai*fi=ai,
    f0*g=g, g*fi=g, f0*b=b, b*fi=b,
    a0*g=-b, g*ai=b.                                      (2)

All other absolute products vanish. The sign in a0*g is necessary; for
example Leibniz on f0[k]*g[l] uses it and the term -d(g[l]).
Endpoint evaluation is a DGA map since positive-degree forms restrict to
zero and each endpoint lies in only its own chart.

For a general DGA map f:A->L put C^n=A^n+L^(n-1), with

    D(a,b)=(da,f(a)-db),
    (a,b)*(a',b')=(aa', b f(a')).                          (3)

This is the **right-cone**, not the symmetrized cone product. It is
associative because its second component in both parenthesizations is
`b f(a') f(a'')`. For |(a,b)|=n, Leibniz in that component is exactly

    f(a)f(a')-db f(a')+(-1)^n b f(da').                   (4)

The first component is ordinary Leibniz in A. Thus (3) is a DGA without
a two-sided unit. In our L=Q^2 case it adds just

    c0*f0[0]=c0, ci*fi[0]=ci,                            (5)

to (2), with every product having a boundary generator on the right equal
to zero. These are formulas on actual algebraic chart sections and point
restrictions. They preserve unshifted F and the shifted cone W because a
nonzero product has at most one boundary input and retains its W=-1;
boundary-boundary products vanish. The service never truncates exponent
sums to its finite test window.

Native relative multiplication can be checked independently of a label.
The restriction f is degreewise surjective, and its kernel K is the
Cech totalization of `Omega(log A)(-A)=[O(-2)->Omega1]`. It is a
nonunital two-sided differential ideal in the ordinary de Rham algebra.
The literal map `K -> C, a |-> (a,0)` is a DGA map and a quasi-isomorphism:
its quotient is the contractible cone of `id_L`, by the short exact
sequence `0->K->A->L->0`. Hence (3) realizes the actual algebraic relative
cup product, not only a vector-space cone with the same ranks. This map
preserves F. Giving K the naive induced W would lose the boundary weight
piece and is still **not** a W-filtered quasi-isomorphism. The W-enhanced
receiver throughout is C, not a silent refiltering of K.

## 3. Strict finite inclusion, and a stronger obstruction for every P_q

Retain the generators `e,c0,ci,v`, degrees `0,1,1,2`, F-levels `0,0,0,1`,
W-levels `0,-1,-1,0`, and `de=c0+ci`. The nonzero finite products are

    e*e=e, c0*e=c0, ci*e=ci, e*v=v, v*e=v;              (6)

all others are zero. Associativity follows also by viewing B as the
right-cone of the graded algebra `Q[v]/(v^2) -> Q^2`, v of degree2,
with unit sent to (1,1). The element e is a right identity of the
underlying graded algebra, but is not closed and is not a DGA unit.
In particular `e*c0=0` while `c0*e=c0`. Leibniz gives
`d(e^2)=(c0+ci)e+e(c0+ci)=c0+ci`, with no commutative-idempotent paradox.

The old I maps `e -> f0[0]+fi[0]`, `c_j -> c_j`, `v -> b[-1]`.
Equations (2),(5) prove `I(xy)=I(x)I(y)` on all sixteen generator pairs.
The old chain SDR proves it is a bifiltered quasi-isomorphism; the new
product check is an additional, separate step. The finite period scaling
`v_B -> (2*pi*i)^(-1)v_dR`, with the other generators fixed, also respects
(6). Its known native Betti/de Rham **chain** comparison and normalization
are retained. A full multiplicative singular-Betti/E-infinity comparison
is not inferred from this finite product-table check.

The blind commutative obstruction is unchanged. There is a sharper AW
projection obstruction than its necessary idempotent test. Namely

    f0[0]*b[-1]=b[-1],       b[-1]*fi[0]=b[-1].           (7)

Strictness of P_q on the first pair requires q=1, and on the second pair
requires 1-q=1. Since v is a nonzero chain element over Q, no q satisfies
both. In particular endpoint gauges are not exceptions. The obstruction
is to this fixed P_q and AW product; it is not a universal prohibition on
other models or coherent maps.

## 4. All-arity explicit A-infinity projections

The inherited I,P_q,H_q are exactly the Laurent formulas in Theory324;
their identities are necessary inputs here, not replayed as a trust
ritual. They satisfy `dH+Hd=1-IP`, `PI=1`, `H^2=HI=PH=0`, and preserve
F/W. Work in the reduced tensor coalgebra

    T^c(sC)=direct sum_(n>=1) (sC)^tensor n, |sa|=|a|-1.

All displayed tensor signs use these shifted degrees. Define

    b1(sa)=-s da,  b2(sa tensor sb)=(-1)^|a| s(ab),
    h(sa)=-sH_q(a),  i=sIs^-1, p=sP_qs^-1, j=ip.

Extend b1,b2 as coderivations. On tensor length n put

    h_T=sum_(j=0)^(n-1) (ip)^tensor j tensor h tensor 1^tensor(n-j-1),
    i_T=i^tensor n, p_T=p^tensor n.

The tensor-product sign at h is `(-1)^sum_(k<=j)(|a_k|-1)`; the extra
minus is in h=-sH. Telescoping the n single-slot identities gives

    b1 h_T+h_T b1=1-i_T p_T,
    h_T^2=0, h_T i_T=0, p_T h_T=0.                       (8)

Now use the following **finite in every input length** formulas:

    R_q=sum_(k>=0) (-b2 h_T)^k,
    Pbar_q=p_T R_q, Hbar_q=h_T R_q, Ibar=i_T.            (9)

On length n, k>=n terms are zero because b2 lowers length. This is an
actual algebraic formula for every arity, with no convergence or cutoff
assumption. Every corestriction to length1 is the corresponding suspended
A-infinity projection component. For instance at q=1/2,

    (Pbar_q)_2(sg[0],sf0[0]) = -(1/4) se,               (10)

so the higher map is genuinely nonzero.

Here is the perturbation argument with its guards. Associativity and
Leibniz imply `(b1+b2)^2=0`. Expand the finite inverses
`R=(1+b2 h_T)^-1` and `S=(1+h_T b2)^-1`, so `h_T R=S h_T`.
Substitute (8) and cancel adjacent inverse factors. The resulting
identities are the tensor-contraction perturbation identities

    b_B Pbar=Pbar b_C,
    b_C Hbar+Hbar b_C=1-Ibar Pbar,
    Pbar Ibar=1, Hbar Ibar=Pbar Hbar=Hbar^2=0.           (11)

The potential corrected inclusion is `S i_T`. But I is strictly
multiplicative, so `b2 i_T=i_T b2_B` and `h_T b2 i_T=0`; hence `S i_T=i_T`.
For the same reason the transferred coderivation is precisely
`b1_B+p_T b2 i_T=b1_B+b2_B`, with every higher transferred operation zero.
This is where strictness of I, not strictness of P, is used.

For clarity, the extra coalgebra assertion is not supplied by a chain
SDR alone. Deconcatenation gives

    Delta h_T=(h_T tensor 1+i_T p_T tensor h_T)Delta.

The coderivation identity for b2, this equation, and the finite geometric
series prove by induction on tensor length

    Delta Pbar=(Pbar tensor Pbar)Delta,
    Delta Hbar=(Hbar tensor 1+Ibar Pbar tensor Hbar)Delta. (12)

One can perform the induction using `R=1-b2 h_T R`; all nontrivial terms
have smaller length and the terms crossing a deconcatenation cut are the
two displayed homotopy terms. Equations (11),(12) prove that Pbar is an
A-infinity morphism and that (9) is a coalgebra SDR. Merely checking the
unary homotopy would not give this conclusion. The executable tests
independently verify the chain, coalgebra and homotopy equations on full
words, not only their cohomology or unary components.

All factors in (9) preserve the additive input F and W levels. Therefore
`(Pbar)_n` has unshifted degree1-n, F output at least the sum of input F,
and W output at most the sum of input W. They also preserve the shifted
bar-weight `sum(W(a_i)+1)`, since every b2 lowers word length. These are
explicit filtration statements, not a declaration that the whole bar
coalgebra is automatically the source's mixed Hodge diagram. In particular
the diagonal `e -> c0+ci` and nonzero weight d1 remain. Its removal is
still obstructed by `H0 GrW0 B=Q` versus zero for the cohomology skeleton.

## 5. Gauge homotopies and coherent higher simplices

For gauges p,q define the degree-1 bar homotopy

    K_pq=-Pbar_p Hbar_q.                                  (13)

Equations (11) imply

    b_B K_pq+K_pq b_C=Pbar_q-Pbar_p,
    Delta K_pq=(K_pq tensor Pbar_p+Pbar_q tensor K_pq)Delta. (14)

The second equation follows by applying Pbar_p to (12), using
`Pbar_p Ibar=1`; the Koszul sign in `Pbar_q tensor K_pq` is retained.
At arity1, `K_pq(sg[0])=(q-p)se=-sT_(p,q)(g[0])`, exactly the
suspension sign required by `b1=-sds^-1`. Desuspending with that sign
recovers the old `T_(p,q):g[0] -> (p-q)e`. It is now enhanced to an
actual coalgebra homotopy, not renamed.

There is also an explicit coherence in every simplex dimension. For k>=0
set

    C(q0,...,qk)=(-1)^k Pbar_q0 Hbar_q1 ... Hbar_qk.        (15)

It has degree-k and satisfies

    b_B C-(-1)^k C b_C
       =sum_(j=0)^k (-1)^j C(q0,...,omit(qj),...,qk),     (16)

where k=0 means the chain-map equation. To prove (16), apply the graded
Leibniz rule to the composite in (15), insert `dH+Hd=1-IP`, and note that
every term containing `Hbar_q Ibar` vanishes. The first `Ibar Pbar` term
is the j=0 face; the identity terms give the remaining faces with exactly
the alternating signs. Adjacent equal gauges give zero by `Pbar_q Hbar_q=0`
or `Hbar_q^2=0`, so the simplices are normalized. In particular

    L_pqr=Pbar_p Hbar_q Hbar_r,
    b_B L_pqr-L_pqr b_C=K_pq+K_qr-K_pr.                  (17)

These are all-dimensional coherent homotopies of filtered **bar-chain**
maps; (14) additionally gives the precise coalgebra homotopy at dimension1.
No unconstructed higher-category universal property or arbitrary smooth
geometric gauge action is hidden in this terminology.

## 6. Orthogonal reopening: a nonzero relative/log module pairing

Internal positive-degree relative cohomology products all vanish. There
is nevertheless a geometrically nonzero product with a **different**
receiver: the ordinary logarithmic algebra of Gm. Let `ell=dlog z`, the
closed global log one-form represented on both charts by exponent-1.
It does not lie in the ordinary chart-form algebra A. The compact-support
complex K is a differential right module over `Omega(log A)`; wedge
products retain the (-A) twist. Right multiplication by ell is literally

    f0[k]*ell=a0[k-1] (k>=1),
    fi[k]*ell=ai[k-1] (k<=-1),
    g[k]*ell=b[k-1],
    a0[k]*ell=ai[k]*ell=b[k]*ell=0.                     (18)

It commutes with D, its square is zero, and (18) proves

    H_c^1(Gm)=Q(0) tensor H^1(Gm)=Q(-1)
                   -> H_c^2(Gm)=Q(-1),
    [g[0]] tensor [dlog z] |-> [b[-1]].                 (19)

The chosen relative path gives period1, the oriented logarithmic loop
gives 2*pi*i, and the sphere residue has period2*pi*i, so (19) preserves
the given normalization. This is an explicitly computed relative/log
pairing in this pair, not an asserted universal duality theorem.

B is a right DG module over `Lambda(ell)` by

    c0*ell=v, ci*ell=-v, e*ell=v*ell=0.                 (20)

`d(e)*ell=0` and ell^2=0 prove the module identities. The restriction
`P_q|K` respects (18),(20) for every q: at the only nonzero cohomological
slot its value is `(1-q)c0-q ci`, whose ell-action is v. Form-degree
compatibility uses F(ell)=1; complex-weight compatibility on B uses
W(ell)=1, not its cohomological weight2. The naive W on K is still not a
mixed relative comparison.

This module structure is not an extension by internal right
multiplications compatible with all B products: `(e*c0)*ell=0`, whereas
`e*(c0*ell)=e*v=v`. A correct module receiver or coherent module-algebra
adapter must retain that distinction. Thus a source formerly useful only
as a log/compact-support mismatch now suggests a real positive pairing,
without equating its two input types.

## 7. Service, validation and remaining debt

`apoly/theory325_fold.py` exposes `fixture()`, `receive_packet()` and
`evidence()`; direct stdlib invocation avoids the unrelated package-level
sympy dependency. Packets have exact fields and fixed native pair,
coefficient/comparison, product, filtration, period, retained-pair and
coherence labels. Booleans in integer positions, noncanonical rationals,
unknown fields, erased weights, period1 in degree2, strict-P and
commutative relabelings are rejected. Window1..4 and arity1..5 are honest
service bounds, with rational gauges having numerator absolute value and
denominator at most64. The formulas and proof have no Laurent-window or
arity bound. At arities1..3 all words on an eight-sector alphabet are
checked; arities4,5 use64 deterministic crossed words each. Separate
tests use exponent10000 and higher-simplex faces. No cache is used.

Run `PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=apoly python apoly/test_theory325_fold.py -v`.
The ten tests cover actual AW signs, associativity/Leibniz, strict I,
nonzero higher P, all-gauge strict-P counterexamples, bar coalgebra and
gauge equations, degree3 simplex faces, relative/log module pairing,
input hostility and non-aliasing. These exact companions do not become
a formal proof or an exhaustive search by being serialized. Parent-owned
Lean can certify its separately identified small algebraic kernel; this
file does not claim formal verification of the bar construction or geometry.

Native algebraic associative multiplication and explicit coherent Cech
gauge projections are now constructed. The old real-costar inherited-F
obstruction survives. A full singular-Betti multiplicative comparison,
commutative/E-infinity enhancement with filtered coherence, arbitrary
geometric gauge naturality and a native categorical-Kahler arrow remain
separate obligations. No standing benchmark obligation is discharged.
Discrete-Lie and condensed-perfectoid clients receive no change from
this lane. AW proof, code, tests and gauge examples are one mathematical
family, not independent training samples; the relative/log pairing is a
related historical-reopening question and not an extra independent source.
