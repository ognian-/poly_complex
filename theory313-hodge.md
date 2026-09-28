# Theory313 — a crosswise varying-varying/non-Tate special-locus producer

Advisory mathematical packet for main-agent receiver-local review. Baseline
`7c3180e319b03915b24ea2b0dbb0f32ff07733f0` (closed Theory312). Dependency
and atlas/grammar digests are in the companion JSON. No atlas, grammar,
inherited evidence or mirrored corpus is edited. `automatic_promotions=0`.

## Outcome and exact scope

There are two explicit independent rational codimension-two native cycles
in a rank8 **varying-varying/non-Tate** receiver on the named root-covered
special locus

    s^2=t^2=-49/8,  c_s^2=9s/7,  c_t^2=9t/7.                 (1)

They span all rational middle Hodge classes of that receiver at (1). Their
raw marked Gram matrix is `4096 I_2`; dividing each cycle by64 gives an
orthonormal rational basis. This is a marked cycle-span normalization, not
an absolute native period or integral-lattice calibration.

The smallest non-Tate rational surface orbit suffices:

    N={(2,2,2,2),(6,6,6,6)}, types (2,0),(0,2).              (2)

The construction crosses Theory312's divisor-product obstruction: it pairs
each varying elliptic curve with a different Fermat-curve factor dominating
the surface. It does **not** multiply an elliptic-product divisor by a
surface divisor. The old10635 algebraicity-projector rank and4072 uniform
complementary-projector rank are unchanged. No all-fibre increment is claimed.

All cycles are signed with Q coefficients over C. Every displayed root is
chosen on a labelled finite cover; no individual generator descent is
asserted. No integral saturation, effectivity, Chow-idempotence, full varying
decomposition, arbitrary isogeny compiler, general Hodge theorem or priority
claim is made. The exact computations below accompany the proof; they are
not a formal verification of the geometry.

## 1. A literal elliptic factor on each Fermat curve

Keep the actual signed Fermat curves and surface resolution of Theory310:

    Q:x^8-y^8=z^8,  Q':u^8-v^8=w^8,
    chi:Q x Q' --> T,
    [A:B:C:D]=[x*w:z*v:y*w:z*u],
    T:A^8+B^8-C^8-D^8=0.                                (3)

Its64 base points are exactly z=w=0. The base ideal at each is `(z,w)`,
so the point blowups give a smooth resolution and a proper degree8 map.
Write its graph correspondence as Gamma_chi. These are the inherited
resolved map and degree, not a degree formula applied to an unresolved map.

Fix a^8=4. There is an actual map to the fixed smooth elliptic quartic

    E_i:r^2=1+q^4,
    p:Q -> E_i,  q=a^2*x^2*y^2/z^4, r=(x^8+y^8)/z^8.     (4)

The identity proving containment is

    (x^8+y^8)^2-z^16-4*x^8*y^8
        =(x^8-y^8-z^8)(x^8-y^8+z^8).

This is rho composed with the actual degree8 diagonal quotient of
Theory311, where rho:(X,Y)->(X^2,Y) has degree2. Alternatively, on z=1
a generic (q,r) fixes x^8 and y^8, and gives two choices of xy and eight
choices of x for each, after which y is fixed. Thus deg(p)=16. Smooth
compactification extends the rational formula uniquely. Apply the identical
formula to `(u,v,w)` to define p' on Q'.

On z=1,

    p^*(dq/r)=2*a^2*x*dx/y^6.

Consequently the H1 image consists exactly of the two Fermat characters
`(2,2,4)` and `(6,6,4)`. Under (3), a surface character `(a,b,c,d)` pulls
back to curve characters

    (a,c,-a-c), (d,b,-d-b).                              (5)

For the two characters in (2), these are respectively `(2,2,4)` on both
factors and `(6,6,4)` on both factors. This identifies the **actual** p,p'
images, not merely isogeny types of abstract factors.

Put F=p x p', of degree256, and let p_N be the rational complete-orbit
projector in the actual order512 surface diagonal group. The correspondence

    L=F_* Gamma_chi^* p_N                               (6)

is represented by a signed rational codimension-two cycle Theta_N on
`E_i x E_i x T`. Sandwich the two elliptic slots with their pointed pi1
projectors. The chosen origin only fixes these projectors; translations
would act trivially on the H1 calculation. In (6) the cycle is read as a
map from T; its cohomological elliptic slots in the cycle tensor are dual
to the output of that map. Thus its two nonzero terms have types

    H01(E_i) tensor H01(E_i) tensor H20(T)_N,
    H10(E_i) tensor H10(E_i) tensor H02(T)_N.             (7)

## 2. Exceptional exclusion and a nonzero normalized surface pairing

The common phase of x,y fixes each of the eight z=0 points, and similarly
for u,v and w=0. Both actions therefore fix each exceptional divisor
class in the resolution of (3). For (2), the corresponding surface pair
sums are a+c=b+d=4, nonzero modulo8. Thus no exceptional H2 term has
these characters. The resolved projection formula gives

    Gamma_chi,* Gamma_chi^*=8 id on H2(T)_N.             (8)

By (4),(5), the pullback in (8) lies in `F^*H2(E_i^2)`; on this image
F^*F_* is256. Hence, before any dimension count, both coefficients in
(7) are nonzero. More precisely, using cup pairings and transpose as the
adjoint,

    <Lx,Ly>_(E_i^2)=256 <Gamma_chi^*x,Gamma_chi^*y>
                  =2048 <x,y>_T,
    L^dagger L=2048 id_N.                               (9)

There is no assertion of an inverse on the entire cohomology of either
surface. The identity is confined to the rational rank2 N receiver.

The pairing of the associated correspondence cycle with itself is the
trace of `L^dagger L`. Both relevant degrees are2, so this tensor-to-map
identity has no additional odd-degree sign. Consequently

    Theta_N^2=4096.                                    (10)

The sign inside H1(E_i) tensor H1(E_i) is nevertheless the usual Koszul
minus. The companion independently implements that sign in the product
pairing `-J tensor J`; it does not replace it by the unsigned tensor form.

Surface A-scaling g acts by i,-i on N. It follows directly by pairing
opposite character lines that

    Theta_N . g^*Theta_N=0, (g^*Theta_N)^2=4096.         (11)

In particular these are two independent rational cycles. No rational
surface divisor has an N component, since both its surface Hodge types
are (2,0) or(0,2). All exterior products of cycle classes across
`E_i^2 | T` are therefore annihilated by p_N: the possible T degrees0,4
also have trivial character. The nonzero (7) is not such a decomposable
cycle class. This does not claim indecomposability in any different tensor
category or prohibit other presentations using correspondences.

## 3. Literal branch maps from both varying elliptic factors

Retain the actual degree16 varying maps `f_s^+,f_s^-:C_s->J_s^c` of
Theory312, with

    C_s:x^8+y^8+s*x^4*y^4=z^8,
    J_s^c:Y^2=X(X^2+8cX+8(c^2+s)), c^4=s^2-4.           (12)

For completeness, their affine formulas are

    v=z^2/(xy), W=x^4/y^4-y^4/x^4,
    q_+=v+c/v, q_-=i(v-c/v), Z=W/v^2,
    X=2(Z+q_±^2)-4c, Y=2q_±X.                          (13)

Their total ramification degrees are40; they are not etale. On H1 their
trace matrix is16 times the two-channel identity. Native deck acts only
on the rational multiplicity space by

    V_s=H1(J_s^c) tensor Q^2,
    M=[[0,1],[-1,0]], M^2=-I.                           (14)

The rank4 V_s is orthogonal to the inherited rank16 fixed curve receiver,
as proved by the actual diagonal quotient action in Theory311. The same
facts hold for t. This separation continues to hold at (1): specialization
does not merge orthogonal projector images when elliptic targets happen
to become isomorphic.

Here are all the branch maps needed for the special pilot. Choose r_c with
r_c^2=c, and put x=X/c, y=Y/(c*r_c), u=s/c^2. Then (12) becomes

    y^2=x^3+8x^2+8(1+u)x.

On u=7/9 set k=8/3 and choose e^2=k. Define

    x0=(x+k)/k, y0=y/e^3.

Literal substitution gives `y0^2=x0^3-x0`. Choose h^2=2 and then define

    q=y0/(h*x0), r=x0-q^2.                              (15)

It satisfies `r^2=1+q^4`. The inverse on the indicated affine open is
`x0=r+q^2, y0=h*q*x0`. These rational inverse maps extend to isomorphisms
of the smooth compact elliptic curves. Equivalently the quartic's cubic
adapter is `xi=2(r+q^2), eta=2q*xi`, followed by
`x0=xi/2, y0=eta/(2h)`.

The root equation and u=7/9 imply exactly

    c^2=9s/7, s^2=-49/8,

and conversely these equalities give the required branch. In particular
the fibres are smooth. The change c->ic changes u to -7/9; it is NOT the
same labelled adapter. The recipe rejects that branch. The maps (15),
not equality of j-invariants, provide `b_s:J_s^c~E_i`. Construct b_t
independently with its own labelled roots and condition in (1).

Put `e_s^±=b_s f_s^±` and `e_t^±=b_t f_t^±`. Each still has degree16,
and (14) and the trace matrix are unchanged by the target isomorphism.
No group-homomorphism assertion is required for an unpointed quartic
adapter: the graph correspondence and H1 pullback are sufficient.

## 4. Full K survival and native transport

On `Y=C_s x C_t x T`, define the actual cycle

    Z_ij=K_average (e_s^i x e_t^j x id_T)^*Theta_N,
       i,j in {+,-}.                                   (16)

This uses the actual order64 K from Theory297, generated by simultaneous
native curve deck and A- or B-scaling. For beta=(2,2,2,2) it selects
the -i multiplicity eigenline in each curve; for its conjugate it selects
the +i eigenline in each curve. Each of the two standard multiplicity
vectors has nonzero projection to both eigenlines of (14). Since K does
not act on the abstract J H1 factor in (14), it cannot annihilate the
nonzero anti-holomorphic/holomorphic tensor in (7). Both conjugate
coefficients of every Z_ij are therefore nonzero. Neither individual
plus/minus image is being called deck stable.

This is the full invariant calculation, not only a curve-surface type
match. The first two beta entries are nonzero, so the inherited native
resolution has no simultaneously K-invariant exceptional degree-four
summand on this receiver. In detail: its64 T exceptional centres have
nontrivial K eigenvalues from A,B; its A=0 and B=0 centres require the
corresponding character zero; its512 final P1 centres require both zero.
Theory297's resolved native map Psi has degree64, and Theory298 proves
that its image has the same rank as the entire invariant nonzero-pair
source receiver. Thus Gamma_Psi^* is an isomorphism onto that receiver,
with inverse Gamma_Psi,*/64, not only an injection into a larger space.

Consequently

    C_ij=(1/64) Gamma_Psi,* Z_ij                         (17)

is an actual signed rational native codimension-two cycle and
`Gamma_Psi^*[C_ij]=[Z_ij]`. It is nonzero. The denominator64 is the
native degree, not the degree8 surface map, degree16 curve map, or
degree256 product map. All pullbacks at rational maps mean their inherited
resolved graph correspondences; no unresolved pullback is used.

## 5. Native Gram, channel dependence and the exact special Hodge rank

In the two-channel multiplicity metric, each selected conjugate eigenpair
contributes half of the degree16 curve pairing, namely8. The two curve
slots therefore multiply the pairing of (10) by64. For Z=Z_++ and C=C_++,

    Z^2=64*4096=262144, Z.g^*Z=0,
    C^2=Z^2/64=4096, C.g^*C=0,
    Gram(C,g^*C)=4096 I_2.                              (18)

Here g is the actual A-scaling on T and its descended native action.
The factor1/64 in the second line is the native pullback degree identity.
The cup-dual basis is `(C/4096,g^*C/4096)`. Scaling both cycles by1/64
instead gives Gram I_2. These are normalization statements for the marked
constructed span, not denominator optimization or integral generation.

There is a significant overcount hostile. Let e_+,e_- be the multiplicity
basis. From `M e_+=-e_-`, projection to an eigenvalue lambda gives
`P_lambda e_-=-lambda P_lambda e_+`. K requires lambda to be the inverse
surface eigenvalue, and those surface eigenvalues are ±i. Hence, as cycle
classes (not an asserted Chow relation),

    Z_-+=g^*Z_++, Z_+-=g^*Z_++, Z_--=-Z_++.              (19)

The four channel pairs and their two translates span **two**, not eight,
directions. The exact companion checks (19) and rank2 of all eight columns
using a full rational32-by32 tensor K-projector and the signed cup form.

The rank4 rational varying projectors on both curves give the receiver

    R=K_average (V_s tensor V_t tensor H2(T)_N).          (20)

For each surface character, one multiplicity eigenline survives in each
curve and both elliptic H1 factors remain. Thus rank(R)=2*2*2=8. Its
Hodge numbers, in order h40,h31,h22,h13,h04, are

    (1,2,2,2,1).                                       (21)

For example the beta2222 surface line has type(2,0), and adding the two
elliptic H1 types gives one(4,0), two(3,1), one(2,2). The conjugate gives
the other half. Therefore the two rational classes in (18) exhaust the
middle Hodge space at (1); its rational Hodge rank there is exactly2.
Equation(21) is a receiver Hodge-number calculation on the smooth base,
not a claim that its h22 directions are rational away from (1).

This rank8 receiver lies in the inherited4072 complement: the surface
projector is non-Tate; its first two entries are nonzero; and each varying
curve projector is orthogonal to the fixed rank16 projector defining the
uniform464 non-Tate cycle sector. Thus it is disjoint from6300,3871,464.
The special two-cycle span is genuinely outside the previously accepted
uniform algebraicity receiver, but does not alter that receiver's rank.

Orbit(2) has the smallest possible rational non-Tate surface rank. A
rank1 primitive rational orbit would have to be fixed by conjugation,
hence every entry would be4, giving `(4,4,4,4)` of type(1,1), not non-Tate.
This minimality concerns surface orbit rank, not minimal global cycle
degree or a classification of every varying special-locus producer.

## 6. Exact evidence, guards and residuals

The companion checks the Fermat containment and elliptic maps, branch
shift/scaling and inverse, minimal orbit, both Fermat pullback characters,
nonzero exceptional pair sums, full rational K projector, signed cup
normalizations, channel dependence and strict symbolic recipe guards.
The 32-dimensional arithmetic realization normalizes the abstract surface
metric to I and encodes the **proved** adjoint identity2048 from (9); it
does not claim that this auxiliary surface basis is an actual integral
or marked native lattice basis. Geometry, not that model, proves (9).

Hostiles include: a same-j label without maps; changing to u=-7/9;
substituting float or Boolean branch data; using a fixed curve channel;
pretending plus alone is deck-stable; demanding another surface orbit;
replacing native64 by8,16,256; treating eight channel translates as
independent; dropping the odd-degree cup sign; requesting Z coefficients;
and converting a two-cycle special fibre into an all-fibre rank gain.

Run the seven tests with the inherited audited runtime:

    PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=/home/ogi-agent/github/poly_complex/apoly
    /home/ogi-agent/.local/bin/glibc-local-run
    /home/ogi-agent/.local/share/mamba/envs/apoly-audit4/bin/python
    -m unittest discover -s /home/ogi-agent/github/poly_complex/tests
    -p test_theory313_hodge.py -v

No external source or mirrored corpus was used by this bounded lane;
all geometric dependencies are pinned local proved inputs, read because
they are necessary in the new proof. The main campaign owns the recurrent
blind halo, corpus-observatory and trajectory-policy lanes, and performs
the authoritative integration.

Remaining debt: classify rational Hodge loci of the full rank8 receiver;
produce other actual isogeny branches with all maps/normalizations; attack
other varying/non-Tate surface orbits; recover arbitrary absolute native
columns and integral images; and treat the wider4072 complement. This
packet supplies one actual nondecomposable pilot, not a general replacement
for those obligations.
