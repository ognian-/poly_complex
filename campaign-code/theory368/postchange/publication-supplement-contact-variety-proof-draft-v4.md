# Contact algebraic carrier, compact metric extension and global action — advisory proof collection

Nonauthoritative proof collection for root review. Original files below are retained verbatim.
The first profile is the earlier incomplete open-carrier metric; the second is its separately checked compact all-a family.
The third records historical antecedents, the nonisogenous old Fermat base, and the actual global nonspin moment graph.
The fourth is the preferred independent compact-chart/divisor/lift route: explicit O_E(p) removes essential GAGA; at p the theta index pairing is n->1-n, while n->-n-1 applies at p-1.
No source-byte pin, arithmetic descent, original native map, ambient Ricci flow, Floer functor or flow/history sensor is supplied by concatenation.

---

## Retained proof variant 1: campaign-code/theory368/postchange/contact-variety-proof-v1.md

Exact input SHA256: `07f812f4c68dc0971b001076ea37ee034f8c7b662ff39daac698de8ef0b4d582`.

# Actual contact receiver as an algebraic punctured line bundle

Fresh bounded advisory reconstruction. The root task froze the hypothesis and
hostile questions before this construction. This is receiver-local written
mathematics, not an authoritative atlas promotion. All broad commitments stay
pending. No Source owner was imported or altered.

Retain the actual compact receiver

    N = R³ / ((a,b,C)·(x,y,c) = (x+a,y+b,c+C+a y)),
    α = dc−x dy,  g_ell = ell² dx²+ell⁻² dy²+4α²,  ell>0.

The x shear and primitive central period one are essential. Set q=ell⁻²,
z=x+i q y, Λ_q=Z+i q Z, and E_q=C/Λ_q. The base complex structure is the
one compatible with the retained oriented horizontal tensor; in particular
J∂x=q⁻¹∂y. Changing ell changes this complex structure on the same marked
real torus. This construction fixes that choice rather than recovering it
from the determinant alone.

## Holomorphic factors, metric, and the actual embedding

On C×C form a holomorphic line bundle by the lattice identifications

    (z,v) ~ (z+a+i q b, j_(a,b)(z)v),
    j_(a,b)(z)=exp(2π a z/q+π a²/q),   a,b∈Z.

These factors are nowhere zero and holomorphic. Their composition identity
has only the extra factor exp(2π i a b′)=1, so this is an honest cocycle for
the FULL integer lattice. It is not a merely unitary smooth gluing.
The Hermitian norm

    ||v||²_h=exp(−2π x²/q)|v|²

is invariant under every lattice identification. The actual map

    ι_ell:[x,y,c] ↦ [x+i q y, exp(π x²/q) exp(2π i c)]

is well-defined: its a shear contributes exp(2π i a y), precisely the
imaginary part of j_(a,b). Its central integer C contributes one. Its image
is the entire unit circle bundle. Conversely, every unit vector gives c
mod Z by its phase in a lifted chart; the ambiguity is exactly the original
lattice shear. These mutually inverse local smooth maps identify N with
that unit circle bundle, with its central marking and base projection.

Writing the holomorphic-frame Chern connection as ∇=d+∂log h gives

    A=−2π x dz/q,  F_∇=−2π i dx∧dy,
    ι_ell* (unitary connection form)=2π i α.

Use the explicit convention c₁(L)=[i F_∇/(2π)]=[dx∧dy]. Thus the holomorphic
line bundle has degree +1. The real normalized principal connection has
dα=−dx∧dy; silently equating c₁(L) with [dα] would reverse the associated
line convention. Both displayed signs are checked together, not changed
to match an intended name for the bundle.

There are retained choices. Multiplying the factors by the unitary character
exp(2π i(a ξ+b ζ)) changes the flat holomorphic twist. The analogous phase
map c↦c+ξx+ζy pulls the unitary connection to α+ξ dx+ζ dy. Such twists have
the same degree and underlying smooth bundle, but do not automatically
preserve the original connection holonomies. We use the zero-character
factors above and the exact original α. No canonical choice in Pic¹ is
asserted solely from c₁.

## Honest algebraic carrier and a marked deformation retract

For Λ_q, the Weierstrass map z↦(wp(z):wp′(z):1), with the lattice origin
sent to (0:1:0), identifies E_q with the smooth projective cubic
Y²Z=4X³−g₄(Λ_q)XZ²−g₆(Λ_q)Z³. The discriminant is nonzero for a lattice.
This is the explicit projective premise needed for algebraization, not an
appeal to an arbitrary nonproper complex manifold. Milne's primary-author
text proves this in Chapter III, Lemma 3.6 and Proposition 3.7.
[Elliptic Curves, 2nd edition](https://jmilne.org/math/Books/EC2.pdf)

Serre's GAGA, Proposition 18, applies to this PROJECTIVE base and GL₁=C*:
the holomorphic line bundle above is the analytification of an algebraic
invertible sheaf L_ell on the cubic. Theorem 2 preserves its bundle
isomorphisms. This invokes existence and full faithfulness; it does not
compute a rational model or an arithmetic descent of its divisor.
[Serre, GAGA, pp. 19–20 and 31–32](https://www.numdam.org/article/AIF_1956__6__1_0.pdf)

Consequently W_ell=L_ell^×, the algebraic total space with its zero section
deleted, is an honest smooth algebraic C* torsor of complex dimension two.
It is quasi-projective, for example as the complement of the zero and
infinity sections in the projective bundle P(O⊕L_ell). Work over C; no
specified Q model, number-field coefficients, or effective polynomial
presentation of this particular line bundle is claimed.

Let r=||v||_h>0. The maps R_u([z,v])=[z,r^(−u)v], 0≤u≤1, descend, vary
smoothly, fix every unit vector, and satisfy R_1(W_ell)=ι_ell(N). They give
an actual strong deformation retract, preserving the displayed central
loop and base marking. The inclusion and radial retraction are smooth
maps; the retraction is not claimed to be holomorphic or algebraic.
Thus the existing Work2 central commutator and history loops genuinely
survive in the fundamental group of an algebraic surface. This supplies
no chain/cochain adapter to the original X or Q and no native CLI port.

## Global Hamiltonian Kähler carrier with exactly the original boundary metric

On W_ell let s=log r. The Chern horizontal splitting is global. In a lifted
holomorphic chart its two (1,0) forms can be written

    dz,  η=dv/v−2π x dz/q=ds+2π i α.

This proves the relevant complex compatibility directly: the horizontal
part has J∂x=q⁻¹∂y, and J∂s=(2π)⁻¹∂c. Put

    F(s)=½ tanh(4s/π),
    ω=(1−F(s)) dx∧dy+F′(s) ds∧α=d((F(s)−1)α).

Here −½<F<½ and F′=(2/π)sech²(4s/π)>0 for every finite s. The equality to
an exact form uses dα=−dx∧dy. In the actual (1,0) forms,

    ω = i(1−F)/(2q) dz∧dbar(z) + i F′/(4π) η∧bar(η).

It is therefore closed, real, of type (1,1), and positive on EVERY point of
the punctured line bundle: a global Kähler form on the algebraic carrier.
No localization to a deleted polydisk is needed.

For the algebraic fibre-scaling C* action, its unitary subgroup R/Z acts by
c↦c+θ. Its period-one generator V=∂c obeys ι_V ω=−dF, so in that stated
moment convention μ=F(s) is a global Hamiltonian. Its regular zero level is
EXACTLY the actual embedded N. For the induced metric g_ω(U,V)=ω(U,JV),
at s=0 the horizontal coefficient 1−F is one and the vertical coefficient
2π F′ is four. Hence

    ι_ell* g_ω = ell² dx²+ell⁻² dy²+4α² = g_ell.

The full tensor, shear, connection and units agree, not only the determinant.
This proves an actual global geometric producer for the contact/Gamma
receiver. It does not identify intrinsic N heat with ambient W heat, and
does not produce the original angular crossed-algebra expectation with its
81 retained coefficients. The Kähler metric here is not asserted complete;
its radial distance to the ends is finite because sqrt(F′) is integrable.
Nor is its nonalgebraic tanh potential an algebraic differential form.

The exact primitive restricts to −α on N; contact-type orientation must
retain this sign. Compact holomorphic curves cannot lie in W_ell: their
normalizations would have positive ω area but the exact form has zero
integral by Stokes. In particular algebraicity of this open carrier supplies
no new proper Hodge cycle. The degree-one elliptic divisor is an ordinary
base divisor; it is not the standing higher-codimension Hodge target.

## The ell=1 versus ell=2 isogeny and a hostile primitive-fibre test

The base lattices Λ₁=Z+iZ and Λ₂=Z+(i/4)Z have index four inclusion Λ₁⊂Λ₂.
The identity on C induces a degree-four isogeny f:E₁→E₂. They are not
isomorphic: an SL₂(Z) transformation taking i to i/4 would require
c²+d²=4, whose integer solutions have nonprimitive (c,d), contradicting
determinant one. Equivalently their endomorphism orders are Z[i] and Z[4i].

A map of principal circle bundles over a degree-d base map, equivariant for
the fibre homomorphism u↦u^k, requires f*c₁(L_target)=k c₁(L_source).
With both primitive degrees +1, this forces k=d. Thus the degree-four
base isogeny cannot be promoted to an identification preserving the
primitive central circle. This is an exact topological obstruction.

There IS an explicit changed-marking lift:

    Φ:N₁→N₂,  [x,y,c]↦[x,4y,4c],
    Φ:W₁→W₂,  [z,v]↦[z,v⁴].

The target factors pull back to the fourth powers of the source factors;
the full y period maps to four target periods. Thus both maps descend.
The relation f*L₂≅L₁^⊗4 is algebraic by GAGA full faithfulness over the
projective E₁, so the punctured-bundle map is algebraic. It is a covering
of degree 4·4=16, preserving unit norms since r₂=r₁⁴. Its marked pullback
is Φ*α₂=4α₁. Its metric pullback is

    Φ*g₂ = 4 dx²+4 dy²+64α₁²,

which is neither g₁ nor a scalar multiple of g₁. Therefore this actual
isogeny/lift supplies no isometry or original-clock heat intertwiner.

Finally W_ell is not a fibrewise algebraic-group extension of E_ell by C*
with this torsor: such a multiplication would force
m*c₁(L)=p₁*c₁(L)+p₂*c₁(L), whereas the actual class dx∧dy has nonzero
cross terms dx₁∧dy₂+dx₂∧dy₁ under addition. The algebraic C* ACTION is real;
a compatible Heisenberg algebraic GROUP structure is not supplied.

## Bounded conclusion and successor obligations

The circle-bundle, algebraization and global Hamiltonian Kähler hypotheses
pass with the displayed retained choices, signs and maps. This is one
mathematical contact-receiver family. Root review must decide authority.
The exact/symbolic receipt checks formulas, not GAGA or the analytic global
theorems by itself. No mixed-Hodge classification, compact Kähler structure
on N, closed Floer category, original X/Q marking, Hodge target, or Ricci
time/ambient heat identification is inferred.

Substantive successors are the actual marked native chain adapter, the
global action correspondence with its brane/support/Novikov guards,
coefficient-preserving compiler maps to an original receiver, and any
heat/clock comparison on its actual domains and fixed algebras. Ricci
metrics can be studied on N with their frozen geometric time, but this
particular Kähler extension has only been constructed for g_ell at time
zero. Primitive fibre power and changed complex-base guards must survive
every attempted cross-line adapter.


---

## Retained proof variant 2: campaign-code/theory368/postchange/contact-variety-compact-Ricci-extension-proof-v2.md

Exact input SHA256: `2502f59acef7ad2be1f47a87e77541f837cd961c0359598f57a108dc46ac25af`.

# Compact algebraic Hamiltonian carrier for the entire contact Ricci family

Append-only improvement of contact-variety-proof-v1.md. Its explicit
holomorphic gluing, Chern signs, algebraic punctured bundle, marked unit
embedding/retraction and degree-four isogeny tests remain valid. The earlier
tanh(4s/pi) open-carrier form was deliberately bounded and incomplete.
The root independently proposed the following better profile, reviewed here
against the actual complex structure and both projective compactification
charts. This is advisory mathematics, with root promotion still required.

Let L_ell be precisely the degree-one line bundle already constructed over
E_q, q=ell^(-2), and S_ell its compactification by the zero and infinity
sections. Concretely S_ell is the smooth projective ruled surface obtained
from L_ell by adding an infinity point to each fibre; this fixes the convention
for P(O⊕L_ell). Its dense open punctured bundle is W_ell. The original N
is its actual unit circle bundle, with central period one and α=dc−xdy.

## An explicit divisor representative removes a hidden Picard choice

Define Θ(w,T)=Σ_(n∈Z) exp(π i n² T+2π i n w), Im T>0. Gaussian estimates
give local uniform convergence of this series and all its derivatives.
For T=i/q and w=z/(i q), its transformations are

    Θ((z+i q)/(i q),i/q)=Θ(z/(i q),i/q),
    Θ((z+1)/(i q),i/q)=exp(π/q+2πz/q) Θ(z/(i q),i/q).

They follow respectively by periodicity and reindexing the integer sum.
Thus this is an actual holomorphic section of the already retained bundle,
with exactly its multipliers, not an unspecified degree-one line. It is
nonzero at z=0, where its terms are positive. At
p_ell=(1+i q)/2 modulo Λ_q, pair n with -n-1 to see cancellation (one may
equivalently use the representative (-1+i q)/2). Its divisor has degree one
because the Chern calculation gave degree +1; therefore that zero is simple
and is the whole divisor. Consequently L_ell is isomorphic to O_E(p_ell),
where p_ell is the actual indicated nonzero two-torsion point of the elliptic
curve. This supplies a concrete algebraic divisor representative over C.
Flat twists would change this retained divisor and cannot be discarded.

The only imported base/algebraization facts are the projective Weierstrass
model and the equivalence of analytic and algebraic line bundles on that
PROJECTIVE curve. Their actual primary statements were checked in Milne,
Chapter III, Proposition 3.7, and Serre GAGA, Theorem 2 and Proposition 18.
[Milne](https://jmilne.org/math/Books/EC2.pdf),
[Serre](https://www.numdam.org/article/AIF_1956__6__1_0.pdf).
No model over Q or compatibility with a specified arithmetic model follows
from this C construction.

## A global smooth compact Kähler extension at every frozen Ricci time

For each a>=1 put

    A_a=2/(π a),  F_a(s)=A_a tanh(s),  s=log ||v||_h,
    ω_a=(a−F_a(s)) dx∧dy+F'_a(s) ds∧α
        =d((F_a(s)−a)α)  on W_ell.

As before η=ds+2π i α=dv/v−(2πx/q)dz is of type (1,0). Therefore

    ω_a=i(a−F_a)/(2q) dz∧dbar(z)+i F'_a/(4π) η∧bar(η).

It is closed and positive on W_ell: F'_a>0 and
a−F_a>=a−A_a>0, since a>=1 implies a−2/(πa)>0.
The crucial compact-chart check is not supplied by this inequality alone.

Write r=||v||_h. Then

    F_a=A_a (r²−1)/(r²+1),
    F'_a ds∧α=4 A_a r dr∧α/(1+r²)².

In a local smooth unitary frame α=dθ/(2π)+B, where θ is the ordinary
fibre angle and B is a smooth base one-form. If v_unit=X+iY, r²=X²+Y²,
r dr=X dX+Y dY and r dr∧dθ=dX∧dY. Thus the vertical term is

    [2 A_a/(π(1+r²)²)] dX∧dY
    +[4 A_a/(1+r²)²](X dX+Y dY)∧B.

Every term is smooth at r=0. The mixed term vanishes there; the vertical
coefficient is strictly positive, and the horizontal coefficient tends
a+A_a. So ω_a extends smoothly and nondegenerately across the zero section.

At infinity take the reciprocal fibre coordinate, with R=1/r, S=log R
and the dual connection α_dual=-α. Then s=-S, F_a(s)=-F_a(S), and
ds∧α=dS∧α_dual. The identical radial calculation proves smooth vertical
positivity at R=0, while the horizontal coefficient tends a−A_a>0.
These are the actual reciprocal holomorphic line-bundle charts, so the
extensions glue; no arbitrary complex structure has been appended at the
ends. Closedness and type (1,1) persist by continuity. We obtain a global
Kähler form on the COMPACT smooth projective surface S_ell.

The displayed exact primitive is defined only on W_ell. It does not extend
as a global primitive on S_ell: its integral over a projective fibre is
F_a(+∞)−F_a(−∞)=2A_a>0. This explicitly falsifies an attempted promotion
of the punctured-bundle exactness to compact exact symplectic geometry.

The algebraic fibre C* action extends to S_ell, fixing the two sections.
Its unitary subgroup has period-one generator V=∂c on W_ell. The smooth
function μ_a=F_a(s) extends as -A_a on zero and +A_a on infinity. The
identity ι_V ω_a=-dμ_a extends globally, so this is a global Hamiltonian
U(1) action on an actual closed algebraic Kähler carrier. Its zero level is
the SAME embedded N, with unchanged connection and central marking.

The induced metric on N is exactly

    g_(ω_a)|N=a ell² dx²+a ell^(-2) dy²+(4/a) α²,

because F_a(0)=0 and 2π F'_a(0)=4/a. Taking
a=h(t)=(1+12t)^(1/3) reproduces every finite-time metric of the independently
proved contact Ricci flow on N. This is an all-time Kähler EXTENSION FAMILY
of the intrinsic Ricci trajectory. The ambient four-dimensional metric is
not asserted to solve Kähler Ricci flow or ordinary Ricci flow on S_ell.
The geometric time t remains distinct from the original Gamma channel time.
Intrinsic heat on N has no automatic ambient-heat intertwiner.

Its periods are explicit: the zero/infinity sections have areas a+A_a and
a−A_a, and the fibre has area 2A_a. On the dense open bundle, integrating
ω_a²/2 gives ∫_(−A_a)^(A_a)(a−F)dF=2aA_a=4/π. Removing the two sections
does not change this four-dimensional volume integral. Thus the ambient
Kähler volume stays fixed while the actual boundary volume is 2 sqrt(a)
and its original-clock gap follows the independent nonmonotone/monotone
Ricci calculation. The Kähler CLASS does change: these displayed divisor
and fibre periods vary. No fixed-class Kähler Ricci flow result is inferred.

## Remaining categorical, Hodge and marking guards

The carrier is compact and Kähler, but it is NONSPIN. The zero section is
an elliptic curve with normal bundle L_ell of degree +1. Restricting TS_ell
to this curve gives c₁(TS_ell) pairing +1, since its tangent degree is zero.
Hence w₂(TS_ell)=c₁(TS_ell) mod 2 has nonzero pairing. A closed-spin source
theorem still fails on this particular carrier. Background classes/relative
spin choices would be a new adapter obligation; no Floer counts or response
functor have been constructed.

The base, fibre and zero-section divisor classes are ordinary algebraic
cycles on a ruled surface. They supply a concrete geometric compiler
carrier, not a solution of the standing higher-codimension Hodge target.
N is a real three-dimensional moment level, not a complex algebraic cycle.
The ell=1 to ell=2 base isogeny and fourth fibre power from v1 preserve
neither the primitive fibre nor the actual metric. In particular isogenous
CM bases cannot be used to identify the two original-clock gaps.

The actual N inclusion, gluing, unit metric and global Hamiltonian action
now satisfy a stronger geometric carrier test. Native marked chains,
original X/Q receiver maps, original nonscalar RDIC expectation, categorical
brane and support data, Hodge tensor targets and ambient heat maps remain
explicit successor questions. A degree-two base pullback might change the
spin obstruction, but it changes the marked circle bundle and is only a
prospective lead here; it has not been executed or promoted.


---

## Retained proof variant 3: campaign-code/theory368/postchange/contact-variety-history-and-global-action-v3.md

Exact input SHA256: `8cd2f9443abd52d3c353b2cd35e7f392ed871f73bb9e90ae2a091f0dcb9703af`.

# Historical reopening and the actual global action correspondence

Append-only qualification and one further actual construction. The preceding
v1/v2 bundle and compact Kähler arguments are one contact-receiver family;
this file does not multiply their effective sample count or promote them.

## What already existed

The actual shear nilmanifold existed in Theory361, not first in Theory364
or in this packet. The proof in
campaign-code/theory361/work2-frontier/advisory-proof.md, at its paragraph
beginning “There is also a separately supplied geometric target”, gives
the same x side shear, universal R³ cover, torus mapping-torus CW structure
and integral homology Z²,Z²,Z. Theory364 then supplies the literal third
cell and higher receiver on the actual native Work2 graph. Those are
historical inputs; their rediscovery is not counted here.

Theory361 also already constructed genuine algebraic ruled surfaces, in
campaign-code/theory361/compact-followup/compact-construction-proof-v1.md,
section “All thirty cone resolutions and actual compact cylinders”. Their
actual formula is P_E(O⊕O_E(-1)), where E is the Fermat plane cubic and
the exceptional normal line has DEGREE -3. Their compact cylinder maps
into the compact Fermat threefold and their H³ pairings are existing
compiler operands. We preserve them and do not report “first ruled
surface” or “first elliptic algebraic carrier”.

The new packet matches the PARTICULAR primitive contact receiver to the
degree +1 line O_E(p_ell), with rectangular complex structure chosen from
its full metric, and extends its EXACT metric at every finite intrinsic
Ricci time to a compact globally Hamiltonian Kähler carrier. No such tensor,
moment level or Ricci boundary family occurs in the checked historical
arguments. This is a receiver-local improvement and historical reopening,
not a claim to exhaustive first origin throughout the repository.

The old degree -3 exceptional line cannot simply be renamed as this
primitive +1 line: their unit circle bundles have different signed Euler
classes. The degree-three bundle has abelianization Z²⊕Z/3, whereas the
primitive actual N has abelianization Z². The ell=1 and ell=2 rectangular
bases have CM field Q(i); the Fermat cubic has hexagonal CM field
Q(sqrt(-3)). No nonzero holomorphic elliptic isogeny identifies these
specified bases. One can see the obstruction directly on lattices: a
nonzero scalar carrying Z+iZ into Z+tau_hex Z would have
alpha=m+n tau_hex and i alpha=p+k tau_hex, tau_hex=(-1+i sqrt(3))/2.
Real/imaginary parts and irrationality of sqrt(3) force n=k=m=p=0.
Replacing i by i/4 gives the same contradiction. This excludes only the
two stated bases; other ell and changed covers are separate questions.
Thus the old cone's proper cycle producer and this new Hamiltonian metric
producer have not yet been joined by an actual marked algebraic arrow.

## Actual global moment graph on the compact carrier

Retain the compact S_ell, form ω_a, moment F_a and period-one circle
action from v2. Let θ denote the circle coordinate and ξ its cotangent
coordinate. Fix the cotangent convention

    ω_can=dθ∧dξ=−d(ξ dθ),
    ι_X ω_a=−dF_a.

Define the literal map

    G_a:(R/Z)×S_ell -> T*(R/Z)×S_ell^-×S_ell,
    G_a(θ,p)=(θ,F_a(p),p,θ·p).

It is globally defined even at the zero/infinity fixed sections because
the action and moment extend there. The (θ,p) output coordinates prove it
is an embedding; compactness of its source proves it is proper with
compact image. This is the actual GLOBAL action correspondence, in
contrast with a phase chart that can leave its original open carrier.

The pullback of the action factor is

    act*ω_a=ω_a−dθ∧dF_a,

since its θ derivative is X and ω_a(X,Y)=−dF_a(Y). The cotangent factor
pulls back to dθ∧dF_a. Therefore

    G_a*(ω_can−ω_a+ω_a)=0.

Its dimension is 1+4=5, half the ambient dimension 2+4+4=10, so the
embedded image is Lagrangian. This is a direct geometric argument with
variance and sign conventions explicit; it does not import a Floer functor.

There is a further exact categorical hostile. This graph is diffeomorphic
to S¹×S_ell and is NONSPIN, because its w₂ is the pullback of the nonzero
w₂ of S_ell established using the degree-one zero section. Thus both the
actual compact carrier and the actual Lagrangian graph fail an ordinary
closed-spin source hypothesis. Relative-spin/background choices remain a
real receiver adapter, alongside branes, Novikov coefficients, potentials,
counts and the comparison with the response receiver. An actual global
action arrow is progress, not an automatic categorical Kähler benchmark
discharge, nor a Hodge or original poly/RDIC intertwiner.


---

## Retained proof variant 4: campaign-code/theory368/postchange/contact-variety-independent-reconstruction-v4.md

Exact input SHA256: `210b0f2ced1997c7723d0523f65e288592c188d2cf317904ff5b08fab06a7700`.

# Independent compact-chart, divisor and lift reconstruction

Bounded skeptical follow-up. This preserves all previous proofs and pins;
it adds an alternate compactification proof and a GAGA-free algebraic route.
The exact local computations below are reconstructed rather than obtained
by invoking the earlier Sympy scripts. They are not atlas promotion.

## Holomorphic potentials on BOTH compactification charts

Keep q=ell^(-2), z=x+i q y, h=exp(-2πx²/q), ρ=h|v|²=r² and s=log r.
Set ω₀=dx∧dy. The two direct complex differentiations give

    i ∂bar∂ s = -π ω₀,
    i ∂s∧bar∂s = π ds∧α.

The first follows from ∂bar∂ x²=(1/2)dz∧dbar z and
ω₀=i dz∧dbar z/(2q); the second from 2∂s=ds+2πiα.
For any twice differentiable real f(s), consequently

    i ∂bar∂ f(s)=π f''(s) ds∧α-π f'(s) ω₀.

For A=2/(πa), a>=1, the form in v2 is therefore

    ω_a=a ω₀+(A/π)i∂bar∂log cosh(s)
       =(a+A)ω₀+(A/π)i∂bar∂log(1+ρ)           [zero chart],
       =(a-A)ω₀+(A/π)i∂bar∂log(1+ρ^(-1))     [infinity chart].

The zero-chart formula uses a smooth positive h and the actual holomorphic
coordinate v at zero. The infinity-chart coordinate is u=1/v, a fibre of
L^dual with Hermitian norm ρ^(-1)=h^(-1)|u|². It gives a smooth formula at
u=0. On their overlap the two potentials differ by log ρ=2s, whose complex
Hessian is -2π ω₀, exactly canceling the difference 2A ω₀ of horizontal
coefficients. Hence these two literal holomorphic-chart formulas glue.
This checks the transition using complex Hessians, independently of the
real unitary-polar calculation in v2.

At zero the vertical positive coefficient is (A/π)h i dv∧dbar v and the
horizontal coefficient is a+A. At infinity the corresponding coefficient
is (A/π)h^(-1)i du∧dbar u and the horizontal coefficient is a-A. Mixed
terms vanish on either section. Because a-A>0 for a>=1, both extensions
are nondegenerate and positive. They are closed and of type (1,1) directly
from these local formulas. This verifies a genuine global compact Kähler
extension, without claiming its metric satisfies ambient Ricci flow.

## Chern sign and theta effectivity, independently of GAGA

The actual unitary connection is 2πiα. Its curvature is -2πiω₀, so with
c₁=iF/(2π) the associated holomorphic line has degree +1. This sign is
confirmed independently by the zero count below, not chosen by convention
after the fact.

Let Θ_q(z)=Σ_n exp(-πn²/q+2πn z/q). Gaussian convergence holds with every
derivative on compact z sets. It obeys

    Θ_q(z+i q)=Θ_q(z),
    Θ_q(z+1)=exp(π/q+2πz/q) Θ_q(z).

Thus Θ_q is the exact section with the original holomorphic multipliers.
It is nonzero at z=0. Its zeros are isolated. Choose a translated fundamental
rectangle whose boundary contains none. The logarithmic derivative
K(z)=Θ'_q(z)/Θ_q(z) satisfies K(z+i q)=K(z) and K(z+1)=K(z)+2π/q.
On the positively oriented rectangle the top and bottom contributions
cancel; the right-minus-left contribution is (2π/q)(i q)=2πi. The argument
principle therefore gives exactly ONE zero, with multiplicity, and no poles.

At p=(1+i q)/2 the term indexed n equals the negative of the term indexed
1-n, proving this zero directly. At the equivalent representative
p-1=(-1+i q)/2, the correct pairing is n with -n-1. This is a precision
qualification of v2's shorthand pairing: both representatives give the
same point and divisor, but their index involutions differ. Since the
whole zero count is one, the zero is simple and Θ_q's divisor is [p].

The section consequently identifies the exact holomorphic line bundle
with the analytic divisor line O([p]): divide by its local defining zero
coordinate near p, and use the nonvanishing section elsewhere. Define
the algebraic line bundle O_E([p]) directly on the actual Weierstrass cubic
from Milne III Lemma 3.6 / Proposition 3.7. Its analytification has those
same divisor local charts. This is an actual algebraic existence argument
for THIS bundle that does not need GAGA. The old general GAGA argument is
retained as an alternate imported foundation, not represented as a pinned
full-PDF proof. Work over C; no arithmetic descent is claimed.

## The fourth-power lift is algebraic without GAGA

Let q₁=1, q₂=1/4, Λ₁⊂Λ₂ of index four, and f the identity-on-C quotient
map. The two Λ₂-Weierstrass coordinate functions wp₂(z),wp₂'(z) are
Λ₁-periodic meromorphic functions. Milne III Proposition 2.7 expresses
them rationally in wp₁(z),wp₁'(z); hence f is an algebraic rational map.
It extends across every point of the smooth projective source curve:
clear the minimum valuation of its projective coordinates in a local DVR
so at least one coordinate is a unit. The target cubic equation persists.
This gives an algebraic morphism and agrees with the actual quotient map.

The actual ratio

    R(z)=Θ_(1/4)(z)/Θ_1(z)^4

is Λ₁-periodic because its x multipliers cancel exactly and its source
i period is four target i/4 periods. It is meromorphic and nonzero. By
the SAME Proposition 2.7 it is a rational function on E₁. Its divisor is
f*[p₂]-4[p₁]. This gives an algebraic isomorphism
f*O_E₂(p₂) ≅ O_E₁(p₁)^4 by elementary divisor-line construction.

To verify the actual map, trivialize each divisor line with its canonical
section Θ_j and put b_j=v_j/Θ_j(z). The proposed lift v₂=v₁^4 then reads
b₂=b₁^4/R(z). This is an algebraic formula on the section-trivialized
dense open. The divisor identity exactly supplies its invertible line
isomorphism near the excluded zeros and poles, so it extends to an
algebraic map of the total line bundles and their punctured bundles.
It also extends to their projective fibre compactifications, with fibre
branching at zero/infinity; only the PUNCTURED map is an unramified
degree-sixteen cover.

The differential check retains both signs and units:

    Φ*(dv₂/v₂-(2πx/q₂)dz)=4(dv₁/v₁-2πx dz),
    Φ*s₂=4s₁,   Φ*α₂=4α₁.

Thus on N, Φ([x,y,c])=[x,4y,4c] and
Φ*g₂=4 dx²+4 dy²+64α₁², not g₁ or its scalar multiple. The degree-four
base cannot have a primitive degree-one fibre lift because degrees force
k c₁(L₁)=f*c₁(L₂)=4. This is an obstruction to that exact adapter, not a
general absence of algebraic correspondences.

## Global moment graph signs and the spin hostile

In the actual coframe, fibre translation by θ∈R/Z gives
act*α=α+dθ, with dx,dy,s unchanged. Hence
act*ω_a=ω_a+F'_a ds∧dθ=ω_a-dθ∧dF_a. On the literal graph
(θ,p)↦(θ,F_a(p),p,θ·p), the cotangent form dθ∧dξ gives dθ∧dF_a.
The total form dθ∧dξ-ω_a+ω_a therefore pulls back to zero, first on the
dense punctured bundle and then across both fixed sections by smoothness.
Dimension and injectivity are those in v3, so it is an actual embedded
compact Lagrangian.

The source convention with a negative infinitesimal action v#=-X uses
ι_(v#)ω_a=dF_a. The source cotangent Ω=d(ξdθ) has -Ω=dθ∧dξ. Thus its
signed product -Ω-ω_a+ω_a agrees exactly with our product. If one uses
radian angles φ=2πθ, the covector is η=ξ/(2π); ξdθ=ηdφ and the moment
becomes F_a/(2π) for the radian generator. This explicit conversion
prevents a silent generator or moment normalization change.

For the spin test no global cohomology calculation is needed. The zero
section normal complex line has degree +1, and its elliptic tangent line
degree zero. Therefore w₂(TS_ell) evaluated on that section is one.
For the graph S¹×S_ell, restrict the tangent bundle along any fixed-angle
copy of the section: the extra circle tangent is trivial, so the same
evaluation is one. Both carrier and graph are nonspin. This verifies the
actual source-hypothesis obstruction, not merely a naming convention.

## Precise primary endpoints and authority limits

Essential alternate-route source:
[Milne, Elliptic Curves, 2nd edition](https://jmilne.org/math/Books/EC2.pdf).
Chapter III Proposition 2.7 is printed pp. 90–91, PDF zero-based pages
94–95 (viewer page numbers 95–96). Lemma 3.6 and Proposition 3.7 are
printed p. 95, PDF zero-based page 99 (viewer page 100). Proposition 3.3
and Corollary 3.4 are printed p. 94, PDF zero-based page 98 (viewer page 99).
The theorem statements and proof text were read from this primary-author
PDF through web; full source-byte download/digest remains external to this
bounded advisory task. Its hash must not be confused with this proof hash.

Optional historical alternate foundation:
[Serre, GAGA, DOI 10.5802/aif.59](https://www.numdam.org/article/AIF_1956__6__1_0.pdf),
Theorem 2 printed p. 19, Theorem 3 printed p. 20; Proposition 18 printed
pp. 31–32, including the explicit GL₁=C* remark. These statements were
read in the earlier pass; later endpoint failures do not create a full
source-byte pin. An official-author mirror is
https://www.college-de-france.fr/media/jean-pierre-serre/UPL1698785858825941763_Serre_GAGA.pdf.
The GAGA-free route above makes this PDF optional for this particular
bundle and lift. No corpus mirror was downloaded or managed.

All-a positivity and compact gluing are written proofs. Exact arithmetic
receipts check the displayed local identities only; they do not prove the
elliptic-function theorem, complex analytic argument principle, or deeper
categorical, Hodge, heat and original typed-receiver statements.



---

# Later bounded relative-spin and historical receiver proof

This later advisory argument adds a relative-spin obstruction-condition candidate only; all categorical counts/coherences and the prospective changed degree-two carrier remain missing.

# Supplementary conditioned halo: spin and historical receiver tests

Fresh bounded skeptical pass after the Theory368 blind freeze. The expected
questions are pinned in supplement-halo-expected-goals-v1.json. This is advisory
mathematics; root alone adjudicates. No standing hard gate is discharged.

## One bounded attack: the actual global graph and its background

Write S for the compact ruled surface P(O plus L) with deg L=+1, and
j:S1 times S -> M=T*S1 times S^- times S for the actual moment graph
(theta,p) -> (theta,F(p),p,theta.p). The zero section C in S has elliptic
tangent degree zero and normal degree +1. Thus c1(TS)[C]=1 and
w2(TS)[C]=1 modulo two. Along a fixed-angle copy of C in the graph, its
tangent bundle is the direct sum of a trivial real circle line and TS|C.
Consequently w2(T(graph))[C]=1. The graph is oriented and NONSPIN. This
is an exact failure of the ordinary spin hypothesis on this actual graph,
not an absolute obstruction to every Floer theory.

There is a concrete relative-spin topology candidate. Let p_middle:M->S
be the projection to the unchanged source surface, and take the actual
oriented bundle E=p_middle^*TS, with background b=w2(E). Then

    j^*E = p_S^*TS,
    w2(T(graph)) = p_S^*w2(TS) = j^*b.

In particular the oriented stabilized bundle T(graph) plus j^*E has w2=0:
it is a trivial real line plus two copies of p_S^*TS. This satisfies the
ordinary topological obstruction condition for choosing a relative-spin
structure. A spin structure and all brane/categorical conventions have not
been selected here. It supplies no counts, unobstructedness, functor,
response matrix, or categorical benchmark output.

A useful hostile sharpens that candidate. If the equal background class b_S=w2(TS)
is used on BOTH surface factors, their product background restricts along
j to p_S^*b_S plus act^*b_S=0 modulo two. Indeed act(theta,p)=theta.p is
homotopic, locally in theta and on characteristic classes globally, to p;
for this fibre circle action there is the stronger tangent-bundle isomorphism
act^*TS isomorphic to p_S^*TS given by the derivative of theta's diffeomorphism.
The background classes therefore agree globally. The cotangent factor
is spin and adds no background. This equal-background product cannot match
nonzero w2(T(graph)). The single-factor repair is ASYMMETRIC background
data. It may require a correspondence between differently twisted source
and target categories, and cannot silently establish the same-object
response comparison required by the standing client. Choices, grading,
Novikov/support data and coherences remain missing even after the topology
condition is satisfied.

A second repair is only a prospective producer: E'=C/(2Z+i q Z) maps with
base degree two to E_q=C/(Z+i q Z). Pulling back L would have degree two;
the corresponding unit bundle would have the actual changed subgroup
(a even,b,C) of the original lattice. A successor must construct its compact
carrier, retained metric/connection, graph, spin choices, and the maps back
to the original receiver. No new spin carrier or metric-preserving cover has
been executed or claimed in this campaign's supplementary halo.

## Historical reopening preserves two distinct algebraic producers

The Theory361 Fermat cone resolution already is P_E(O plus O_E(-1)),
where E is the plane Fermat cubic and deg O_E(-1)=-3. Its compact cylinder
maps into the compact Fermat threefold are existing proper cycle producers.
The new surface's degree +1 section and primitive contact bundle are a
new matched metric/moment producer, not the first ruled surface in the atlas.

For an oriented degree-e circle bundle over a torus, abelianizing the usual
central extension presentation gives Z^2 plus Z/|e|. Thus the old degree
-3 circle bundle has Z^2 plus Z/3, whereas the new primitive contact bundle
has Z^2. This invariant forbids identifying their marked unit bundles.
Even forgetting the fibre marking does not erase this H1 obstruction.
No statement is made against other correspondences, changed covers, or
constructing a new metric on the older ruled surface.

The specified rectangular elliptic bases at ell=1 and ell=2 have CM field
Q(i); the Fermat base has CM field Q(sqrt(-3)). For these specified lattices,
a nonzero holomorphic isogeny cannot exist: a nonzero scalar carrying
Z+iZ into Z+tau_hex Z would satisfy alpha=m+n tau_hex and
i alpha=p+k tau_hex, where tau_hex=(-1+i sqrt(3))/2. The real equality
2p-k=-n sqrt(3) forces n=0 and 2p=k; the imaginary equality
2m-n=k sqrt(3) then forces m=k=p=0. Replacing i by i/4 gives the same
irrationality conclusion. This excludes only the specified bases; it is
not a general nonisogeny statement for every ell or every changed receiver.

The two proper surfaces therefore have no identified marked algebraic
arrow joining the old Fermat-cylinder/Hodge producer and the new exact
contact/Gamma/moment producer. Such an arrow is an explicit successor
question, with Euler class, CM field, primitive fibre and metric guards.

## Additional receiver-local falsifiers retained

The compact extension has fibre area 2A>0, so the exact primitive on its
punctured bundle cannot extend globally over S. Its constant volume does
not imply fixed Kahler class: section areas a+A and a-A and fibre area
2A vary. Its intrinsic N heat operator is not the ambient S heat operator.
The exact original-Gamma Hilbert trace threshold u>3 is read from the full
central oscillator multiplicities. At u=5/2 the base torus trace is finite
but the central sum is comparable to sum n^(-1/2) and diverges; at u=3 it
is harmonic. Thus positive gap and normalized algebra state never certify
finite Hilbert trace. No ambient heat intertwiner or nonautonomous evolution
is inferred.

The real dimension-three moment level is not a complex algebraic cycle.
The degree-one elliptic divisor and ruled-surface divisors are actual ordinary
cycle operands; they produce no codimension-two cubic329 target, Kuga-Satake
tensor/composition comparison, full rational span, or filtered period square.
The strict character-indexed all-positive chain power diagram keeps changed
coefficients at even powers and reverses arrows on cochains. A lone sign
summand has square in the trivial summand and is not an internal unital DGCA.
The original truncated X/Q receiver is not a simply connected input for the
source DG-model theorem. The full group resolution's fourth cells cannot be
removed while retaining its character-dependent top homology conclusion.

All claims here are scoped written reconstructions or guard analysis.
Imported foundational elliptic-function results remain imported. There are
zero automatic promotions, zero native executions, and zero hard discharges.
