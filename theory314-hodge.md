# Theory314 — actual degree-two enlargement of the non-Tate producer

Baseline `1e1f4b9be4e50ef5af3a9d0f988155d41af599a4`, closed Theory313.
The frozen `theory314-blind-halo.json` was read before this construction.
This lane reuses a prior read-only Wave40 reviewer as a constructive attacker;
the parent owns the fresh blind/corpus lanes and authoritative integration.
`automatic_promotions=0`.

## 1. Outcome and the exact new locus

Fix a labelled root r with r^2=2. For epsilon in {+1,-1}, put

    e_epsilon=(-40+32 epsilon r)/21,
    u_epsilon=(-57-352 epsilon r)/441,
    v_epsilon=(-71476+50787 epsilon r)/32.                 (1)

There is an actual degree-two map from the varying elliptic factor to E_i
on the labelled locus

    s^2=v_epsilon, c_s^2=s/u_epsilon,
    E_i: R^2=1+q^4.                                     (2)

Either epsilon may be chosen independently for s and t. The crosswise
Theory313 correspondence therefore gives two independent rational native
codimension-two cycles on each of these four pairs of square-value loci.
They span the entire rational middle Hodge space of the rank8 N2222 receiver.
Their raw marked Gram matrix is `16384 I_2`; division by128 gives Gram I_2.

The new square values satisfy

    512v^2+2287232v-24910081=0,                           (3)

and neither is -49/8, the old Theory313 square value. They are also distinct
from4 and0, so the source fibres and normalizations used below are smooth
and defined. The source elliptic j-invariant is287496, not1728. Consequently
degree2 is minimal for a map from these elliptic factors to E_i: a
degree-one morphism of smooth projective curves would be an isomorphism.
This is a new parameter-locus enlargement, not a new uniform projector rank.
Uniform10635 and its4072 complement remain unchanged.

All cycles have Q coefficients on complex varieties; individual roots and
generators live on labelled finite covers. No integral saturation, generator
descent, effectivity, Chow-idempotence, absolute native period marking,
arbitrary-degree isogeny compiler or general Hodge theorem is asserted.

## 2. From the actual varying factor to a literal quotient

Use the inherited actual factor and degree16 curve maps of Theory312/313:

    J_s^c: Y_J^2=X_J(X_J^2+8c X_J+8(c^2+s)), c^4=s^2-4,
    f_s^+,f_s^-: C_s -> J_s^c,
    C_s: x_C^8+y_C^8+s x_C^4 y_C^4=z_C^8.                (4)

Choose r_c^2=c, set x=X_J/c, y=Y_J/(c r_c), u=s/c^2.
The normalized equation is

    J_u: y^2=x(x^2+8x+8(1+u)).                          (5)

The relation `v=4u^2/(u^2-1)` follows exactly from c^4=s^2-4.
Conversely, (1),(2) give c^4=s^2-4 and u=s/c^2, so these are
actual branches of (4), not free values of u unrelated to the family.

For (1), `e^2+8e+8(1+u)=0`. Thus (e,0) is a nonzero order-two
point on the smooth cubic (5). Translate x=X+e and define

    A=3e+8, B=2e(e+4),
    y^2=X(X^2+A X+B).                                   (6)

Here B is nonzero. The following are explicit rational functions:

    z=X+A+B/X, Y=y(1-B/X^2).                            (7)

They satisfy

    Y^2=z(z^2-2A z+A^2-4B),
    A^2-4B=(e+8)^2.                                    (8)

Indeed, as an identity before imposing the source equation,

    Y^2-z(z^2-2A z+A^2-4B)
       =(1-B/X^2)^2 [y^2-X(X^2+A X+B)].                  (9)

This is checked exactly over Q(A,B,X,y). No equality of j-invariants
is used to create (7), and no numerical or modular equality is promoted.

For the two e in (1),

    63e^2+240e-64=0,
    8A^2=9(e+8)^2.                                     (10)

Put k=2A/3 and choose l^2=k. All these k are nonzero. Substitution

    x0=z/k-1, y0=Y/(k l)                               (11)

changes (8) into `y0^2=x0^3-x0`. Finally choose h^2=2 and use

    q=y0/(h x0), R=x0-q^2.                             (12)

Then `R^2=1+q^4`. The inverse to (12) on dense opens is
`x0=R+q^2, y0=h q x0`; thus (12) is an actual birational map
of smooth compact genus-one curves, hence an isomorphism.

The composite of normalization (4)->(5), translation, (7), (11),
and (12) is the desired supplied map `b_s:J_s^c -> E_i`.
Its function expressions and each root equation are part of the literal
recipe. A change of root need not preserve the same labelled formula;
the implementation does not silently identify different adapters.

## 3. Projective extension, degree and differential

The smooth projective model of (8) is nonsingular: its cubic discriminant
is proportional to `B(A^2-4B)^2`, and both factors are nonzero.
The rational functions (7) therefore determine a rational map between
smooth projective curves. It extends uniquely at every missing point:
the local ring of a smooth curve is a DVR and the target is proper.
This applies also to the apparent poles introduced in (11),(12).

For (7) this extension is concrete at the two kernel points. At source
infinity, X and y have pole orders2 and3, and z,Y have the same orders.
At (X,y)=(0,0), smoothness and B!=0 give X of order2 in a local
parameter y, so z,Y have pole orders2 and3 there too. Both points
map to the target infinity. These are extensions on actual compact curves,
not a projective-coordinate formula wrongly required to be basepoint-free.

The relation `X^2+(A-z)X+B=0` shows that the function-field degree
of (7) is at most2; y is recovered from Y and X generically. The nontrivial
involution

    tau(X,y)=(B/X,-B y/X^2)                             (13)

fixes both z and Y, so the degree is exactly2. It is the translation
by the kernel point in the elliptic group law, though that identification
is not needed for the function-field degree argument. Infinity is fixed
as origin by the map to the cubic (8); a morphism between elliptic curves
preserving origins is an isogeny. Equation(12) need not use a prescribed
quartic origin; its graph and H1 map suffice in all later constructions.

The derivative identity `dz/Y=dX/y` follows directly from (7).
Thus the morphism is separable, and Riemann--Hurwitz between the smooth
genus-one curves gives total ramification0. The complete adapter has

    b_s^*(dq/R)=(l/h) dx/y=(l r_c/h) dX_J/Y_J.          (14)

This explicitly nonzero holomorphic pullback is another map-level check.
Composing each degree16 `f_s^+` or `f_s^-` with b_s gives degree32,
still with total ramification40: the second map is unramified. The same
construction is made independently on t with its own labelled roots.

## 4. A complete bounded degree-two locus, not all isogeny loci

Every degree-two isogeny from a smooth complex elliptic curve has a
kernel of order2. For (5), its nonidentity point is one of the three
distinct roots of `x(x^2+8x+8(1+u))`. After quotienting by that
kernel, a degree-two map to E_i can exist exactly when the quotient
is isomorphic to E_i. For a smooth cubic `Y^2=z^3+a z^2+b z`,
the invariant `c6=-32a(2a^2-9b)` vanishes exactly when j=1728.
This invariant is used here to classify possible kernels; actual maps
for the new branches have already been supplied above.

For kernel root0, (7) has A=8, B=8(1+u), and (8) has
`a=-16,b=32(1-u)`. The target has j1728 exactly at u=-7/9.
This gives only the old base square -49/8, not a new geometric locus.

For a nonzero root e, coefficients are (6),(8). The condition c6=0 is

    (3e+8)(63e^2+240e-64)=0.                            (15)

The first factor gives e=-8/3 and u=7/9: the old isomorphism locus
also admits a degree-two self-isogeny. In this case the quotient equation
is `Y^2=z^3+(256/9)z`; the scale `z=(16i/3)x0` and a
chosen square root of16i/3 identifies it with `y0^2=x0^3-x0`.
For u=-7/9, the old-locus root0 quotient instead uses k=16/3 in (11).
These two old-locus degree-two formulas are proved to exist here but are
not accepted by the new-branch native constructor.

Eliminating e between its root equation and (15) gives exactly

    Res_e(e^2+8e+8(1+u), (3e+8)(63e^2+240e-64))
       =512(9u-7)(3969u^2+1026u-4991).                  (16)

The two roots of the last factor are precisely (1), realized by (7)-(12).
All four u values are smooth and distinct. Thus the complete degree-two
locus of this normalized family is

    (9u-7)(9u+7)(3969u^2+1026u-4991)=0.                 (17)

The new two u values have j287496, checked from
`j(J_u)=64(5-3u)^3/((1-u)(1+u)^2)`. Equation(3) and the
two old square values follow by the actual parameter relation, not by
counting modular-polynomial roots without checking kernels or branches.
This classification concerns degree2 only. Larger isogeny degrees and
other ways of producing rational Hodge classes are not excluded.

## 5. Both curve channels, K survival and the actual cycle

Retain the inherited surface orbit

    N={(2,2,2,2),(6,6,6,6)}, types (2,0),(0,2),           (18)

and the actual Theory313 cycle Theta_N on `E_i x E_i x T`.
It is constructed from two degree16 Fermat-curve quotient maps, the
resolved degree8 Fermat-product surface map, pointed H1 projectors and
the rational complete-orbit projector. The inherited geometric calculation
is `L^dagger L=2048 id_N`, hence `Theta_N^2=4096`, with
`Theta_N . g^*Theta_N=0` for the actual surface A-scaling g.
These are necessary previously proved inputs, not replayed trust rituals.

Write `e_s^i=b_s f_s^i` for i in {+,-}. Inherited curve correspondences
satisfy `f_s,i,* f_s,j^*=16 delta_ij id` on H1(J_s^c). Since an
actual degree-two finite map of smooth curves satisfies `b_s,* b_s^*=2 id`,

    e_s,i,* e_s,j^*=32 delta_ij id.                     (19)

Thus both channels and their zero cross trace are retained. In the
description `V_s=H1(E_i) tensor Q^2` provided by these two maps, native
deck still acts on multiplicity by `M=[[0,1],[-1,0]]`, M^2=-I.
Indeed the same b_s is applied to both inherited channel maps, and its
H1 map is invertible over Q. This changes the H1 identification and its
pairing scale, not the multiplicity action. A plus channel alone is not
called deck-stable.

Use the actual order64 K and resolved degree64 native map Psi from
Theory297/298. Define

    Z_ij=K_average (e_s^i x e_t^j x id_T)^*Theta_N,
    C_ij=(1/64) Gamma_Psi,* Z_ij.                       (20)

For beta2222, K selects the -i multiplicity eigenline on each curve,
and for beta6666 it selects +i. Every coordinate channel has nonzero
projection to both eigenlines, and b_s,b_t have nonzero H1 pullbacks.
Both conjugate coefficients survive. K never acts on the abstract
elliptic H1 factor in this identification. The same nonzero-character
exceptional exclusions as Theory313 apply; the first two surface entries
are nonzero. Hence the inherited native push-pull identity gives
`Gamma_Psi^*[C_ij]=[Z_ij]`. These are actual signed Q codimension-two
cycles using resolved graph correspondences throughout, not matrices
declared algebraic after a Hodge-number calculation.

## 6. New normalization and unchanged rank accounting

Each selected conjugate channel eigenpair contributes half the trace32
pairing, namely16. For Z=Z_++, C=C_++, the two curve factors give

    Z^2=16*16*4096=1048576, Z.g^*Z=0,
    C^2=Z^2/64=16384, C.g^*C=0,
    Gram(C,g^*C)=16384 I_2.                             (21)

The divisor64 in this last transport is the native degree, not degree2
of b_s, degree32 of e_s, degree8 of the surface map or degree256 of
the Fermat product. The cup-dual basis is `(C/16384,g^*C/16384)`;
the orthonormal rational scaling is `(C/128,g^*C/128)`.

Exactly as a consequence of the unchanged multiplicity action,

    Z_-+=g^*Z_++, Z_+-=g^*Z_++, Z_--=-Z_++.              (22)

Thus four channel pairs and their translates span two directions, not
eight. These are cohomological equalities, not asserted Chow equalities.
The companion builds the full32D rational tensor K projector anew with
curve trace32, includes the odd-degree cup sign, and checks (21),(22),
rank8 of the projector, and rank2 of all eight cycle columns.

The receiver Hodge numbers remain `(1,2,2,2,1)`. The two rational algebraic
classes therefore exhaust its middle Hodge space at the named new loci.
The N surface factor is non-Tate and each curve factor lies in the varying
projector, orthogonal to the fixed receiver. Thus the span remains in the
inherited4072 complementary receiver and outside the divisor-product
sector; no surface divisor has a component of type(2,0) or(0,2).
No cycle ranks are added across different parameter fibres.

## 7. Certification, implementation and residuals

The post-blind source reread is the actual mirrored 2609.23124
`SurfaceNew.tex`, lines468–544,583–605,635–684,744–754. Its recognition
theorem is specific to degree13 sections on the Cartwright–Steger surface;
its intersection bound and j0 Eisenstein norm do not transfer to our j1728
target, where degree2 is possible. Its useful discipline is to separate
geometric recognition from exact equation certification. We use small
exact identities over Q and Q(sqrt2), so modular computation is unnecessary.
No finite-prime agreement without a height bound is used. The source's
large supplementary computations are not rerun or claimed independently
verified by this packet.

`apoly/theory314_hodge.py` implements the literal two-new-branch recipe,
exact identities, bounded degree-two elimination, and full tensor check.
`receive_packet` accepts an exact field set and rejects extra metadata;
branch signs, degrees and residues reject Boolean/float aliases. The
constructor supplies a symbolic family recipe on the declared algebraic
root cover; it does not pretend to validate arbitrary complex user inputs.
`tests/test_theory314_hodge.py` has nine tests, including all four new
parameter pairs, channel choices, wrong kernel/sign, wrong cubic coefficient,
wrong degree, same-j aliases, unsupported receivers and nested type hostiles.

Validation command:

    PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=/home/ogi-agent/github/poly_complex/apoly \
    /home/ogi-agent/.local/bin/glibc-local-run \
    /home/ogi-agent/.local/sage-10.9/bin/python \
    /home/ogi-agent/github/poly_complex/tests/test_theory314_hodge.py -v

The first run exposed a structural SymPy expression-equality assertion
despite polynomial equality; it was corrected to an exact expanded-zero
test. The subsequent nine-test run passed. An external mpmath deprecation
warning is harmless and was not suppressed as a mathematical result.

Strongest successor: an actual degree3 or another low-degree isogeny
branch, retaining all kernels and base-square collisions; or an actual
Fermat quotient realizing another non-Tate surface orbit. Larger degree
searches, complete rational Hodge-locus classification, arbitrary native
columns, integral images and absolute filtered-period comparisons remain
open. The source and code do not discharge the blind period-comparison
question or any of the fifteen broad benchmark obligations.
