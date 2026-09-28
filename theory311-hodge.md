# Theory311 — the diagonal Fermat quotient supplies the missing128

Advisory primary-attacker proof, for independent review and receiver-local
main adjudication. Baseline `c07f455c2de5c5134b34cfaa85930a87b0232fbb`
(closed Theory310). No atlas, grammar, inherited evidence or corpus file is
changed by this lane. `automatic_promotions=0`.

## Outcome, scope and guards

There are **128 additional rational algebraic directions on every smooth
complex fibre** of the native two-parameter octic family. They are exactly
Theory310's sixteen type-only surface characters, including `(1,2,1,4)`.
An actual degree-eight quotient of the signed Fermat curve supplies the
missing correspondence. The quotient has the same fixed genus-three target
as the native curve maps, and an actual inversion automorphism supplies the
necessary deck action. No abstract CM-type or equality-of-j argument is used
to produce this constant sector.

The new rank128 sector is disjoint from the accepted rank336 sector. Thus
the constant receiver becomes464, and the total algebraicity-projector rank
becomes `10507+128=10635`, leaving a **rank4072 projector**, not a Hodge-space
dimension. The accepted336, its contained old32, and the old10507 statement
remain valid without reinterpretation or double counting.

A separate small rank4 varying-factor block in that remainder has rational
Hodge rank0 off the specified elliptic-isogeny loci and rank2 on them.
An explicit special fibre with j1728 has actual graph producers. It does
not contribute two all-fibre directions to10635.

All geometry is over C, all cycles are signed with Q coefficients, and the
base is exactly `(s^2-4)(t^2-4)!=0`. Roots are chosen on finite etale covers.
There is no general Hodge theorem, integral generation, NS saturation,
Chow-idempotence, arbitrary-class period inversion, absolute native-column
calibration, individual labelled generator descent, or priority claim.

## 1. Actual elliptic refinement, with its deck-stability limitation

Write `lambda=zeta16`, with `lambda^8=-1`, and identify the inherited
`H:V^2=1-U^8` with `Hplus:Y^2=1+X^8` by

    k:(U,V)->(X,Y)=(U/lambda,V).

The three degree-two maps from the Theory310 successor note are

    pi+:(v,w)=(X+1/X,Y/X^2),  w^2=v^4-4v^2+2;
    pi-:(v,w)=(X-1/X,Y/X^2),  w^2=v^4+4v^2+2;
    rho:(u,w)=(X^2,Y),        w^2=1+u^4.

Substitution proves the equations, and the quadratic equation for X proves
degree2. Each target quartic has distinct roots, hence its smooth compact
model has genus1. In `omega_j=X^(j-1)dX/Y`, their differential pullbacks are

    pi+^*(dv/w)=omega3-omega1,
    pi-^*(dv/w)=omega3+omega1,
    rho^*(du/w)=2omega2.

Their coefficient determinant has absolute value4. Trace/pullback and
duality consequently give an isogeny
`J(Hplus) ~ E+ x E- x Ei`; the statement comes from these actual maps.
The isomorphism `(v,w)->(i*v,w)` takes E- to E+. The birational adapter

    xi=2(w+v^2)-4, eta=2v*xi

takes E+ to `eta^2=xi(xi^2+8xi+8)`, the literal j8000 cubic of the
inherited explicit CM construction. Its inverse on the affine open is
`v=eta/(2xi), w=(xi+4)/2-v^2`; smooth compactification extends it.
Thus the odd rank4 summand of H is genuinely E8000 squared.

But pi+ and pi- are **not separately deck-stable**. With

    r:(X,Y)->(zeta8*X,Y), d:(X,Y)->(zeta8^-1*X,-Y),

r is diagonal with eigenvalues zeta8 and zeta8^3 on omega1,omega3, while
the elliptic maps use their sums and differences. Selecting one elliptic
factor and pretending it has an order-eight scalar deck action is invalid.
The producer below retains the full odd rank4 summand and its actual deck
action. This is precisely the information an isogeny type alone loses.

## 2. The missing Fermat factor has a literal fixed quotient

Use the same signed Fermat curves and resolved surface map as Theory310:

    Q:x^8-y^8=z^8,  Q':u^8-v^8=w^8,
    chi:Q x Q' --> T,
    [A:B:C:D]=[x*w:z*v:y*w:z*u],
    T:A^8+B^8-C^8-D^8=0.

Choose a constant `a^8=4` and define

    q_diag:Q->Hplus,
       X=a*x*y/z^2, Y=(x^8+y^8)/z^8;                  (1)
    q_u:Q'->Hplus,
       X=w/v, Y=u^4/v^4.                              (2)

The exact first identity is

    (x^8+y^8)^2-z^16-4*x^8*y^8
      =(x^8-y^8-z^8)(x^8-y^8+z^8).

The second is the defining equation `u^8=v^8+w^8`. Both rational maps
extend uniquely between the smooth projective curves. On z=1 a generic
point (X,Y) in (1) fixes `xy=X/a`, `x^8=(Y+1)/2`, `y^8=(Y-1)/2`;
there are exactly eight x choices and then y is fixed. Hence degree8.
On v=1 the second fixes `w=X,u^4=Y`, so has degree4.

The first map is the quotient by
`(x,y,z)->(zeta8*x,zeta8^-1*y,z)`. Its H1 image consists precisely of
the six Fermat characters `(j,j,-2j)`, j=1,2,3,5,6,7. For example on
z=1, `q_diag^*(dX/Y)=a*dx/y^7`; multiplication by X^(j-1) gives the
character `(j,j,-2j)`. Thus the rational orbit of `(1,1,6)` is literally
the odd summand of this Hplus, and its E8000-squared refinement is given
by the actual compositions pi± q_diag, not by a CM inference.

The second map is the quotient by `u->i*u`, so its H1 image consists
precisely of the Fermat characters with u-exponent4.

For the first requested surface orbit

    O1={(1,2,1,4),(3,6,3,4),(5,2,5,4),(7,6,7,4)},

the pullback through chi has curve characters

    (a,c,-a-c)=(a,a,-2a),
    (d,b,-d-b)=(4,b,-4-b).                            (3)

Every term in (3) is in the image of (1) and (2). This is the missing
crossed producer: the first pair need not have sum4.

## 3. Resolution and nonzero coefficients before any dimension count

The graph of chi is resolved by blowing up the64 points z=w=0 in Q x Q'.
Its base ideal at each is `(z,w)`, and the resulting morphism has degree8,
as proved in Theory310. The common phases `(x,y)->(zeta8*x,zeta8*y)` and
`(u,v)->(zeta8*u,zeta8*v)` fix each exceptional divisor class. On the
surface they scale (A,C), respectively (B,D). On O1 these characters are
`a+c=2a` and `b+d=-2a`, neither zero. Therefore the exceptional H2 has
no O1 component, and the resolved degree identity gives

    Gamma_chi,* Gamma_chi^* = 8 id on H2(T)_O1.         (4)

This is the same valid exceptional-exclusion argument with nonzero pair
sums, not an unjustified extension of a rational-map degree formula.

By (3), the pullback in (4) belongs to the image of
`(q_diag x q_u)^*` in H1 tensor H1. Trace composed with this pullback is
32 id. Consequently

    Theta_O1=(q_diag x q_u)_* Gamma_chi^* p_O1          (5)

has a nonzero coefficient on **every** surface character in O1. Here (5)
means the corresponding codimension-two graph-composition cycle on
Hplus x Hplus x T. The graph's curve components are the dual eigenspaces.
The nonzero assertion follows from actual pullback/trace and (4), before
counting types or dimensions.

The rational projector p_O1 is the complete Galois-orbit group average
for `(mu8)^4/mu8`, order512. Its coefficients are rational; individual
complex character projectors are not being called rational cycles.

## 4. Exact deck adapters and actual native source cycles

Scaling A by zeta8 lifts to x->zeta8*x in Q. Under q_diag it induces r.
Scaling B by zeta8 lifts to v->zeta8*v in Q'. Under q_u it induces d.
Both inherited native genus-three maps h1,h2 intertwine the native deck
`z->zeta8*z` with d after the fixed isomorphism k.

There is an actual automorphism

    Jplus:(X,Y)->(1/X,Y/X^4),  Jplus*d=r*Jplus.         (6)

It preserves Hplus and extends across zero and infinity. Use **Jplus k h_i
on the odd native curve slot**, and k h_i on the even slot. This differs
from Theory310's two-coordinate-four presentation: the adapter belongs on
the odd slot here, as dictated by the literal maps, not by a slot convention.

If the even channel is one of the inherited f+,f-, push the even Hplus
factor of (5) through rho before native pullback. These exponents are2,6;
rho has exactly that H1 image and trace nonzero there. The actual map on
the native elliptic target is
`k_E:(U,V)->(U/lambda^2,V)` from `V^2=1-U^4` to Ei. It satisfies
`rho*k=k_E*rho_old` and respects the induced native deck `(-i*U,-V)`.

Pull back (5) by these native maps and apply the actual order64 K-average
from Theory297. Each intended coefficient survives because its curve
deck exponents are exactly -a,-b; the corresponding surface exponents
are a,b. The nonzero proof uses (4), the degree32 trace, positive-degree
native pullbacks, and (6). K also eliminates unwanted curve H0/H2 terms
since a,b are nonzero.

A concrete hostile shows why (6) matters. Omit Jplus on the odd slot.
The curve class dual to the surface exponent a has r exponent -a, but d
exponent `4+a`. Its K exponent is `4+2a`, namely6,2,6,2 for a=1,3,5,7.
None is zero: the intended component is killed by averaging.

Swapping C,D and swapping A,B are actual automorphisms of the signed T.
They produce the other three rational orbits, represented by

    (1,2,4,1), (2,1,1,4), (2,1,4,1).

After swapping A,B, transpose the two Hplus factors in the correspondence;
the Jplus adapter still belongs to the **odd native slot**. No equality
between unrelated coordinate presentations is presumed.

## 5. Rational orbit spanning and the native degree64 transport

Fix one of the four orbits O and a permitted ordered channel pair.
There are two choices h1,h2 on the odd slot and four choices h1,h2,f+,f-
on the even slot. Section4 gives a rational source cycle Z whose every
O coefficient is nonzero. Scaling an odd surface coordinate by zeta8
gives four distinct eigenvalues on O. Therefore

    Z, g^*Z, (g^2)^*Z, (g^3)^*Z                       (7)

are rational cycle classes with coefficient matrix equal to an invertible
diagonal matrix times the four-root Vandermonde matrix. They are independent
and span the entire rank4 orbit block. Different native channel pairs are
separated by Theory310's pairwise orthogonal channel projectors, and
different O by their rational surface projectors. Hence the actual span is

    4 surface orbits * 2 odd channels * 4 even channels * 4 = 128.

Equivalently let `S_new` be these sixteen surface characters and let pi_s,
pi_t be Theory310's rank16 constant projectors. Then the source projector is

    R128=K_average*(pi_s tensor pi_t tensor p_S_new).   (8)

The actual cycles (7) span im(R128). All first surface entries are nonzero,
so Theory297's resolved native graph and Theory298's equal-rank source
identification apply without an exceptional correction:

    P128=(1/64) Gamma_Psi,* R128 Gamma_Psi^*.           (9)

The literal pushforward of every cycle (7), divided by64, is a native
rational codimension-two cycle. Its coefficient need not be individually
normalized to any arbitrary user-provided Betti class; the nonzero span
statement does not require that stronger inverse problem.

All sixteen surface characters are non-Tate, all have nonzero first pair
entries, and none belongs to Theory310's crossed set. Thus this128 is
disjoint from old6300, old3871 and accepted336. The correct accounting is

    336+128=464,  6300+3871+464=10635,
    14707-10635=4072,  4200-128=4072.                  (10)

The independent native-six-tuple enumeration matches all128 addresses,
all have sum24 at Fermat and are closed under the four units mod8. This
enumeration checks addresses; (1)--(9), not the sum24 test, prove cycles on
all smooth fibres. The old32 remains contained in336 and is not re-added.

Root changes postcompose native maps by target automorphisms; their
rank16 source projectors, K average and rational surface projector are
unchanged. The new degree-four cohomological projector descends by normalized
trace. This does not descend every labelled generator individually.

## 6. A small varying block in the complementary curve receiver

This part deliberately does not extend the constant-factor theorem.
Let `g:(x,y,z)->(zeta8*x,zeta8^-1*y,z)` on C_s and use the actual map

    C_s -> H_s,  v=z^2/(xy), W=x^4/y^4-y^4/x^4,
    H_s:W^2=v^8-2s*v^4+s^2-4.                        (11)

The identity follows by squaring the defining equation of C_s. The map
has degree8: on y=1, v,W fix x^4 by `x^4=(v^4-s+W)/2`, then x has
four choices and z^2=v*x has two. H_s is smooth because its eight branch
points satisfy `v^4=s+2` or `s-2`, distinct and nonzero on the smooth base.
It is the quotient by g.

The native deck delta:z->zeta8*z acts by `(v,W)->(i*v,W)`. The rank4
odd summand of H1(H_s) is cut out by `(1-delta^2)/2`. Its pullback V_s
is therefore an actual rank4 rational algebraic-correspondence summand in
H1(C_s). It is orthogonal to the fixed rank16: the latter has no g-invariant
H1 (on h1,h2, g induces d and its inverse, neither with eigenvalue1;
on f+,f- it induces the hyperelliptic involution). Polarization invariance
gives orthogonality on every smooth fibre, not only at Fermat.

Choose `c^4=s^2-4`. The inherited actual elliptic maps are

    q+=v+c/v, q-=i*(v-c/v), Z=W/v^2,
    E_s:Z^2=q^4-4c*q^2+2c^2-2s.

Their pullback differentials are `(v^2-c)dv/W` and
`i*(v^2+c)dv/W`. Their determinant is a nonzero scalar times c, so the
induced map gives `V_s ~= H1(J_s) tensor M`, M=Q² of type(0,0), with

    J_s:Y^2=X(X^2+8cX+8(c^2+s)).

The actual delta pullbacks of the ordered two differential images are
`(alpha+,alpha-)->(-alpha-,alpha+)`. This holds on full H1: on the
quartic targets the transformations are `(q,Z)->(q,-Z)` and
`(q,Z)->(-q,-Z)`, acting on H1 by -1 and +1 respectively. Thus the
deck matrix on the rational multiplicity space is

    M_delta = [[0,1],[-1,0]],  M_delta^2=-I.            (12)

It is not legal to regard one individual varying elliptic map as a
deck-stable channel.

Fix one constant Ei channel on C_t, say `rho k h1 = k_E rho_old h1`,
and the actual non-Tate
surface rank2 receiver `N={(2,2,2,2),(6,6,6,6)}`. K averaging

    V_s tensor H1(Ei)_t tensor H2(T)_N                (13)

gives a rank4 source receiver, hence a rank4 native receiver through (9).
It is disjoint from the uniform constant receiver because V_s is orthogonal
to pi_s. It is also disjoint from old Tate/zero-pair sectors.

To identify its Hodge structure, split (12) over Q(i). For beta=2 the
multiplicity eigenline has deck -i, the fixed elliptic line has type(0,1)
and deck -i, while the surface line has type(2,0). Their product is a
rank1 complex line of type(2,1); its conjugate has type(1,2). The two lines
form a rational rank2 Q(i)-module W. The actual A-scaling acts by i on
the (2,1) line, so W is isomorphic as a rational Hodge structure to
H1(Ei)(-1): a nonzero Q(i)-linear map preserves these two eigenspaces.
This is a **Hodge-structure identification for a diagnostic block**, not
an algebraicity promotion from a type count. Thus (13) is

    H1(J_s) tensor H1(Ei)(-1),
    (h31,h22,h13)=(1,2,1).                            (14)

Polarization identifies its rational (2,2) space with
`Hom_HS(H1(J_s),H1(Ei))`. For elliptic curves this is Hom of elliptic
curves tensor Q: a rational Hodge map, after clearing denominators,
respects the period lattice and complex structures, hence is a holomorphic
group homomorphism of compact tori and an algebraic elliptic morphism.
Therefore the rational Hodge rank in this block is

    0 if J_s is not isogenous to Ei;
    2 if J_s is isogenous to Ei.                      (15)

In the latter case Hom is a one-dimensional module over Q(i).

## 7. Generic versus special loci, with actual special producers

Put `u=s/c^2`; normalization of J_s gives

    y^2=x^3+8x^2+8(1+u)x,
    j(u)=64(5-3u)^3/((1-u)(1+u)^2).

This is nonconstant. For each integer degree n there are finitely many
elliptic targets of degree-n isogenies from Ei up to isomorphism (finite
subgroups of Ei[n]); their j preimages are proper algebraic subsets of
the root-covered parameter curve. Consequently (15) has rank0 outside
a **countable union of proper algebraic loci**. This is a very-general
assertion, not a claim about one nonempty Zariski open avoiding every
isogeny locus.

At s=0, J_s has the inherited actual endomorphism squaring to -2, so
End^0(J_0)=Q(sqrt(-2)). End^0(Ei)=Q(i). Isogenies preserve endomorphism
algebras, hence the origin has rank0 in this block, despite its complex
(2,2) dimension2.

An explicit special locus is

    u=7/9, equivalently s^2=-49/8 with c^2=9s/7.

Indeed `j(u)-1728=128(9u-7)^2/((1-u)(1+u)^2)`. At this branch the
normalized cubic has coefficient8(1+u)=128/9; putting x=X-8/3 gives

    y^2=X^3-(64/9)X.

Scaling X=(8/3)x0 and y=(8/3)^(3/2)y0 gives
`y0^2=x0^3-x0`. The fixed quartic Ei:w²=1+q⁴ has the actual adapter
`xi=2(w+q²), eta=2q*xi`, yielding `eta²=xi³-4xi`; then
`xi=2x0, eta=2sqrt(2)y0` reaches the same cubic. These displayed maps,
not j equality alone, give an isomorphism J_s~Ei on this special locus.

More generally, whenever an actual isogeny J_s->Ei is chosen, compose it
with either of the two actual degree16 native maps C_s->J_s. Pull the
inherited E_i²-to-T_N correspondence (transported from the old minus
quartic to Ei by k_E on both factors) back along that composition and the
fixed `rho k h1` channel on C_t, then K-average. Each chosen multiplicity basis vector
has a nonzero component in both eigenlines of (12), so both conjugate
coefficients survive. The cycle and its actual [i] transform span the two
rational Hodge directions. Push through the resolved native graph and
divide by64. These are genuine **special-locus** signed rational cycles.

This argument does not claim to compute an arbitrary marked ABCD column,
nor does the rank2 special increase alter the all-fibre10635 number.
It leaves4072 as the uniform complementary projector rank while resolving
the Hodge behavior of a small explicitly isolated rank4 part.

## 8. Exact evidence, hostiles and residuals

`apoly/theory311_hodge.py` checks the polynomial maps, elliptic refinement,
variable quotient identities, deck matrix, special cubic, all128 native
addresses and the32 four-dimensional rational orbit blocks. The guarded
compiler requires the literal receiver, Q coefficients, a supported surface
orbit, and the correct native deck channel. The companion tests reject
Boolean/inexact residues, changes of coefficient or receiver, unsupported
orbits and f± on odd deck exponents. They also record the omitted-J hostile.

Seven tests pass under the audited Python via

    PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=/home/ogi-agent/github/poly_complex/apoly
    /home/ogi-agent/.local/bin/glibc-local-run
    /home/ogi-agent/.local/share/mamba/envs/apoly-audit4/bin/python
    -m unittest discover -s /home/ogi-agent/github/poly_complex/apoly
    -p test_theory311_hodge.py -v

The JSON records the baseline and SHA256 pins of the exact inherited
inputs and atlas/grammar manifests. The corpus gate opened during the
work, but no external source or mirror was necessary for this construction.
No new source theorem is imported. The proof uses the already-adjudicated
surface/native resolutions, constant-channel projectors and elliptic maps
as inputs to new mathematics, not repeated evidence-replay rituals.

Remaining obligations include the rest of the variable curve complement,
further mixed constant/varying native blocks, explicit absolute native
cycle columns when requested, and integral cycle images. A finite type
test, rank count or isogeny type still does not supply a missing graph.
The sixteen old type-only characters no longer pose that particular debt:
their actual maps, deck adapters, nonzero coefficients, rational spanning
cycles and degree64 transport are all displayed above.
