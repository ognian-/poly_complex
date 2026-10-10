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
