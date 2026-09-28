# Theory310 — constant genus-three quotients pay a non-Fermat remainder

Advisory primary-attacker packet for receiver-local main adjudication.
Mathematical baseline `7aa3d78819329e24b72335951cd525ee5888488d`; parent
planning advanced HEAD while this lane ran. No atlas, grammar, old evidence,
or corpus file was changed by this lane. `automatic_promotions=0`.

## Outcome and exact scope

The native smooth two-parameter octic family has a new **rank336 rational
algebraic sub-local system**, containing Theory299's rank32 constant
non-Tate receiver. Thus **304 additional directions** in the inherited
rank4504 remainder receive actual signed rational cycle producers on every
smooth complex fibre. Combining the disjoint old Tate/zero-pair receivers
gives algebraicity-projector rank **10507**, with complementary projector
rank **4200**. Neither remainder rank is a rational Hodge dimension.

This is not inferred from all-conjugate Hodge tests. The producer uses two
literal degree-four maps to a fixed genus-three curve, an explicitly
resolved degree-eight surface map, finite group graph correspondences,
and the inherited resolved degree64 native transport. A further rank128
constant tensor receiver passes the same type test but is **not promoted**
by this packet: its crossed surface producer is absent.

All varieties and cycle groups below are over C; coefficients are Q.
The smooth base is exactly `(s^2-4)(t^2-4) != 0`. Finite étale root choices
are named. No integral generation, denominator minimality, effectivity,
individual generator descent, arbitrary period inversion, general Hodge,
or historical-priority assertion is made.

## 1. The discarded genus-three quotient is an actual fixed factor

Retain the native curve

    C_s: x^8+y^8+s*x^4*y^4=z^8.

Choose `a_s^8=1-s^2/4`, nonzero on the smooth base. Define

    H: V^2=1-U^8,
    h1: U=a_s*y/z, V=(x^4+(s/2)y^4)/z^4,
    h2: U=a_s*x/z, V=(y^4+(s/2)x^4)/z^4.                 (1)

The exact containment identity is

    (x^4+(s/2)y^4)^2+(1-s^2/4)y^8=z^8.                 (2)

The weighted projective formulas `[a_s*y:x^4+(s/2)y^4:z]` of weights
`(1,4,1)` have no common zero on C_s; similarly after swapping x,y.
Thus these are actual morphisms, not just a guessed period reduction.
H is the smooth double cover of P1 branched at the eight roots of unity;
Riemann--Hurwitz gives genus3. For a generic target `(U,V)`, fixing y/z
then fixing x^4/z^4 leaves four distinct x/z values. Each map has degree4.

The old elliptic maps f1,f2 factor through

    rho:H -> E={v^2=1-u^4}, (u,v)=(U^2,V), degree2.

Thus keeping only f1,f2 had discarded four H1 dimensions from each h_i.
Keep also Theory299's actual degree8 maps

    f+: u=b_+*xy/z^2, v=(x^4-y^4)/z^4, b_+^4=s+2,
    f-: u=b_-*xy/z^2, v=(x^4+y^4)/z^4, b_-^4=s-2.       (3)

The four maps in use are h1,h2,f+,f-, not six independent factors:
the old f1,f2 are already inside h1,h2.

### Polarization orthogonality, on every smooth fibre

Let `tau_x:x->i*x`, `tau_y:y->i*y`, and `sigma:(x,y)->(y,x)`.
These are actual automorphisms of every C_s. The first H image is fixed
by tau_x. On the second H image, tau_x acts as `U->iU`, with H1
eigenvalues i,-1,-i and no invariant vector. Both elliptic extra images
have tau_x eigenvalues i,-i, hence are orthogonal to h1. Similarly h2 is
fixed by tau_y and the extras have nontrivial eigenvalues i,-i. Finally
sigma acts as -1 on f+ H1 and +1 on f- H1. Since these automorphisms
preserve the intersection polarization, all four H1 images are pairwise
orthogonal. This uses two independent phase automorphisms, not tau_x
alone: its eigenvalues would not separate h2 from the extras.

Adjointness of trace and pullback, together with the map degrees, gives

    pi_s=(h1^*h1_*+h2^*h2_*)/4
         +(f+^*f+_*+f-^*f-_*)/8                       (4)

as an actual algebraic-correspondence projector on H1(C_s), of rank
`6+6+2+2=16`. No Chow-idempotence or all-degree idempotence is asserted.

The native curve deck `z->zeta8*z` acts on H by

    d:(U,V)->(zeta8^-1*U,-V).                          (5)

On `U^(j-1)dU/V`, j=1,2,3, its eigenvalues are `zeta8^(4-j)`.
The two H images therefore have deck multiplicity2 at each exponent
1,2,3,5,6,7; the extras add multiplicity2 at2,6. There is no exponent4.
All images are fixed Hodge structures after the root cover, not Fermat
classes asserted to stay Hodge merely because their rank is constant.

At s=0 their holomorphic character span is

    (4,1,3),(4,2,2),(4,3,1),
    (1,4,3),(2,4,2),(3,4,1),(1,5,2),(5,1,2).           (6)

The two extras jointly span the last two lines, not individually. These
labels are used only for the independently checked native-address count;
orthogonality and all-fibre type were proved geometrically above.

## 2. An actual surface correspondence through H x H

Keep the exact signed surface `T:A^8+B^8-C^8-D^8=0`. On two copies of
the signed Fermat curve

    Q:x^8-y^8=z^8,  Q':u^8-v^8=w^8,

define the rational map

    chi:Q x Q' -> T, [A:B:C:D]=[x*w:z*v:y*w:z*u].       (7)

Its polynomial containment identity is

    A^8+B^8-C^8-D^8
       =w^8*(x^8-y^8-z^8)-z^8*(u^8-v^8-w^8).

It has generic degree8: on the open `A^8-C^8 != 0`, normalize z=w=1
and choose one of the eight roots `lambda^8=A^8-C^8=D^8-B^8`, then set
`x=A/lambda, y=C/lambda, u=D/lambda, v=B/lambda`. These are precisely
the eight preimages. This is not the native degree64 map.

The base locus consists exactly of the64 pairs with z=w=0. At each,
x,y,u,v are units and the base ideal of the four displayed coordinates
is `(z,w)`. Blowing up that point resolves this ideal and hence the map.
Blow up all64 disjoint points to obtain `b:Qtilde->Q x Q'` and a proper
degree8 morphism `p:Qtilde->T`. Its graph correspondence is denoted Gamma_chi.

Let beta=(a,b,c,d) be a primitive surface character. The first pair
`(A,C)` has sum a+c and the second `(B,D)` has sum b+d. A common phase
of x,y fixes every base point, and similarly a common phase of u,v.
Each exceptional divisor class is therefore invariant under both common
phases. Consequently the exceptional H2 contributes only pair character0.
For the selected pair character4 it is absent. On

    S_AC={beta: a+c=b+d=4 mod8},                        (8)

the resolved degree identity therefore gives

    Gamma_chi,* Gamma_chi^*=8 id.                      (9)

This is proved using the actual resolution and character exclusion; it
is not the invalid uncorrected degree formula for arbitrary rational maps.

There are actual degree4 quotients

    q:Q->H, (U,V)=(y/x,z^4/x^4),
    q':Q'->H, (U,V)=(v/u,w^4/u^4).                    (10)

Their pullbacks select exactly the H1 characters with third exponent4:
they are the invariants of z->i*z (respectively w->i*w). All selected
characters in (8) therefore satisfy

    Gamma_chi^* H2(T)_(S_AC)
        subset (q x q')^*(H1(H) tensor H1(H)).          (11)

The right-hand side and the source of (11) each have dimension36. More
importantly (9) proves injectivity before this dimension count is used.
The trace `(q x q')_*` is injective on this image, since its composite
with pullback is multiplication16. Hence the algebraic correspondence

    Theta_AC=(q x q')_* Gamma_chi^*                     (12)

has a nonzero coefficient on **every** one of those36 surface character
lines. Here (12) specifies a codimension-two cycle on H x H x T, with
the usual transpose convention if the cycle is read as a map from T.
Only its H1 tensor H1 tensor H2 component is used.

Swapping the actual coordinates C,D of T supplies Theta_AD for
`S_AD={a+d=b+c=4 mod8}`. This is a second geometric map, not an equality
of two unrelated period equations.

### The second-factor deck adapter cannot be omitted

On the first H source in (10), A->zeta8*A acts as d of (5). On the
second, B->zeta8*B acts as `r:(U,V)->(zeta8*U,V)`. Use the actual
automorphism of the smooth H

    J:(U,V)->(1/U,i*V/U^4),   J d=r J.                 (13)

Its formula extends across0 and infinity. The elliptic analogue
`J_E:(u,v)->(1/u,i*v/u^2)` satisfies `rho J=J_E rho`.
Thus on the second native curve use J h1 or J h2, and J_E f+ or J_E f-.
This retains the exact native deck action, not merely its multiset of
eigenvalues. The graph of (12) pairs dual eigenspaces, as any algebraic
correspondence does; after (13), each coefficient has exactly the required
curve-deck exponents `-a,-b`.

## 3. Literal rational cycles and their span

Let S be the union of S_AC and S_AD with **all rational Tate surface
orbits removed**. Tate means that every unit-mod8 conjugate of beta has
sum16, not that one complex character happens to have type(1,1).
The finite check gives26 non-Tate characters for each crossing, overlap6,
hence46 in S. S is a union of one rational orbit of size2 and eleven of
size4. All graph projectors used below are rational sums because complete
unit orbits, not isolated complex character projectors, are used.

Fix a rational orbit O in S. Choose the AC construction when available,
otherwise AD, and apply the actual rational surface projector

    p_O=(1/512) sum_(g in (mu8)^4/mu8)
                       (sum_(beta in O) chi_beta(g)^-1) g^*.

For each first-curve channel and each second-curve channel:

- h1,h2 are permitted for every beta in O;
- f+,f- are permitted only if the corresponding a or b is2 or6.

For a permitted elliptic channel push the corresponding H factor of
Theta through rho to E before pulling back. This loses no selected term:
rho_*rho^*=2 and precisely exponents2,6 survive. Pull the resulting
Theta_O back along the chosen native maps, using the second-factor
adapter (13), then apply the actual K deck average. Call this rational
codimension-two cycle Z_(O,i,j) on `Y=C_s x C_t x T`.

Every component of its intended H1 tensor H1 tensor H2 block is nonzero:
(9)--(12) give nonzero surface pullbacks, rho has nonzero trace on the
specified subspace, the native maps have positive degree, and (13) makes
the component K-invariant instead of letting averaging kill it. K
averaging kills the irrelevant H0/H2 curve terms because a,b are nonzero.
An unrelated support or an uncorrected second-factor action cannot be
substituted in this argument.

Choose a coordinate j such that the beta_j for beta in O are all
distinct (an odd coordinate for size4; a2 or6 coordinate for size2).
Let g_j scale that actual surface coordinate by zeta8. The cycles

    Z_(O,i,j), g_j^* Z_(O,i,j), ...,
                         (g_j^(|O|-1))^* Z_(O,i,j)      (14)

are rational cycles and are independent: in the complex character frame
their coefficient matrix is a diagonal matrix of the proved nonzero
coefficients times the Vandermonde matrix in the distinct roots
`zeta8^(beta_j)`. Its determinant is nonzero. This gives exactly |O|
independent rational classes, so they span the full rational orbit block.
No arbitrary Hodge algebraicity theorem for products of curves is invoked.

Different channel pairs are separated by the pairwise orthogonal source
projectors (4); different surface orbits are separated by p_O. Therefore
all the cycles (14), across channels and orbits, are independent and span

    R=K_average*(pi_s tensor pi_t tensor p_S).           (15)

Each surface beta contributes `m(a)m(b)` where
`m(1)=m(3)=m(5)=m(7)=2`, `m(2)=m(6)=4`. The exact totals are

    AC:192, AD:192, overlap:48, union:336.               (16)

These are actual cycle-class dimensions, not a guess from a Hodge-profile
count. At each fibre the 336 cycles (14) span im(R), so it is entirely
of type(2,2). The independent all-conjugate type check agrees but has no
promotion authority.

## 4. Native transport and overlap with the established receivers

Theory297's explicit resolution proves `Gamma_Psi,* Gamma_Psi^*=64`
on the rank10836 native nonzero-pair receiver. Theory298 also records the
same-rank K-invariant source receiver, so Gamma_Psi^* is an isomorphism
onto it, with inverse Gamma_Psi,*/64. All first two entries a,b of S
are nonzero. Thus the actual algebraic correspondence

    P_336=(1/64) Gamma_Psi,* R Gamma_Psi^*               (17)

is a degree-four cohomological projector of rank336. Pushing the cycles
(14) through Gamma_Psi and dividing by64 gives actual signed rational
native codimension-two cycles spanning it. This degree is independent
of the degree8 used in the surface construction.

S is non-Tate and has nonzero pair sums, so P_336 is disjoint from the
old rank6300 Tate receiver and rank3871 zero-pair receiver. The old
rank32 uses exactly beta=(2,2,2,2),(6,6,6,6), both in S. For those
exponents h1,h2 contain exactly the old rho h1,rho h2 elliptic images,
and the extra f+,f- are unchanged. Therefore P_32 is contained in P_336,
not an additional disjoint contribution. The correct update is

    6300+3871+336=10507,  14707-10507=4200,
    336-32=304 new directions, 4504-304=4200.            (18)

The finite companion independently enumerates native six-tuples alpha,
using beta=(alpha0+alpha1,alpha3+alpha4,alpha2,alpha5), and exactly matches
all336 tensor-derived addresses. They are distinct, closed under all
four units, and have sum24. Root changes postcompose h_i by H
automorphisms or f± by E automorphisms, preserving the images and (4).
Consequently the degree-four projector descends by normalized trace.
Individual labelled generators need not descend to the unlabelled base.

## 5. Hostiles, residuals, and successor

1. The actual surface orbit of `(1,2,1,4)` satisfies the all-conjugate
   type test with the constant curve factors but has neither crossed
   producer. Together its sixteen-character family would account for128
   further native directions. They remain a named missing-correspondence
   problem, not an unearned update10507->10635.
2. An f± channel cannot represent a deck exponent1 or3. The recipe compiler
   rejects such requests even when the same surface orbit has an h_i route.
3. The single complex surface character `(3,3,3,7)` is (1,1), but its
   rational orbit is not Tate. The old divisor-only argument still cannot
   be extended by inspecting just this character.
4. The smooth boundary s=±2 or t=±2 is excluded. Zero roots do not define
   the same maps or a smooth proper local system.
5. Degree8 surface transport, degree64 native transport, degree4 h_i and
   degree8 f± are different maps. Their degrees cannot substitute for one
   another or for absolute period/cycle normalization.
6. Same-rank or pure-type receivers outside (15) are not provided cycles
   by this construction. It neither fills the entire non-Fermat remainder
   nor says those remaining directions are Hodge/non-Hodge on each fibre.

The natural concrete successor is the sixteen missing surface characters
of item1, beginning with `(1,2,1,4)`: seek an actual correspondence through
the known fixed elliptic factors of the Fermat octic curve, retaining the
correct two deck actions. A different successor studies the variable
complement of (4), where constant CM-factor arguments no longer suffice.

This does not reopen already closed debts: Theory295 established rank24
all-fibre pointwise algebraicity, Theory296 established relative signed
rational existence on the named marked curves, and Theory300--303 supplied
full rational Fermat cycle generation and the selected Chow-Tate summands.
The new336 sector is genuinely all-smooth-fibre and distinct from merely
transporting extra Fermat symmetries to a deformed fibre.

## 6. Authority, provenance, and exact checks

No new source theorem or external/corpus item was consumed by this lane.
The required existing inputs are pinned by SHA256 in theory310-hodge.json:
Theory295's native degree64 map and source families; Theory296's actual
Tate projector and rank accounting; Theory297's resolved nonzero-pair
identity; Theory298's geometric transport convention; and Theory299's two
extra elliptic maps and rank32 baseline. Existing historical status guards
are pinned separately. The new proof retains the standard smooth-curve
trace/pullback, point-blowup cohomology, projective correspondence and
finite-group character formalism already used in those inputs.

`apoly/theory310_hodge.py` checks literal polynomial identities, adapter
identities, all surface characters, all native addresses, orbit closure,
the336 cyclic generators and128 type-only unpromoted directions. Its
guarded `compile_cycle_recipe` emits the above finite composition of
actual maps and graph operations; it does **not** output expanded native
equations or accept arbitrary geometric premises from a paper identifier.
`apoly/test_theory310_hodge.py` keeps coefficient, receiver, character,
channel and type-only hostiles. These computations corroborate the written
proof; they do not formalize its geometry. Independent reviewer and main
adjudication, plus the campaign's recurrent lanes, remain parent-owned.
