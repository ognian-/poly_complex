# A certified full-metric rate, including arbitrary normal ancillary states

This is an advisory receiver-local derivation, selected after the three actual
current363_v2 queries in `current-source-query-receipt-v1.json`. Root alone
adjudicates. The actual carrier, original joint clock and CP heat extension of
Theory361–363 are inputs; their old finite computations are not replayed.

## The metric gives explicit curvature and diameter operands

On each connected angular branch retain

    h=1+Σ ε³ exp(6πiθj),  c_j=ε³ exp(6πiθj)/h,
    g=(2π)²H,  H=I+Re(c)Re(c)^T+Im(c)Im(c)^T,
    0<3ε³<1,  dm=dv_g/vol_g(T³).

The three branches have the same metric. Put r=ε³, d=1−3r and

    C=√3 r/d,  M=1+C²,  B=3(C+C²),  K=4B²,
    D0²=3π²M.

Then |c|≤C and I≤H≤MI. A shortest flat-torus coordinate path has length
at most π√3 in the metric (2π)²I; its g length is at most √M times that.
Thus diam_g(T³)²≤D0².

The literal logarithmic chart is also the graph immersion into the flat
ambient product T³_(2π)×R² of f=(1/3)log h. Re h>0 fixes its global periodic
branch. Direct differentiation, with θ coordinates of period1, gives

    f_i=2πi c_i,
    f_ij=−3(2π)²(δij c_i−c_i c_j).

The ambient Hessian has real bilinear norm at most
3(2π)²(C+C²). A g-unit tangent has θ-coordinate norm at most1/(2π).
Normal projection cannot increase norm, so its second fundamental form
satisfies |II(v,w)|≤B for g-unit vectors v,w. The flat-ambient Gauss equation
gives, for an orthonormal pair,

    Sec(v,w)=<II(v,v),II(w,w)>−|II(v,w)|² ≥−2B².

Summing the two perpendicular directions in dimension3 gives Ric_g≥−Kg.
These are bounds for the actual full nonconstant metric, not for a replacement
flat metric or a shrinker. In particular no positive Ricci hypothesis appears.
The metric volume is exactly the retained state. No invalid rank-one estimate
for det(I+uu^T+vv^T) is needed.

## A closed-manifold Harnack estimate reconstructed locally

Here Δ=−L_geo and a positive scalar heat solution satisfies u_t=Δu. Write
f=log u, y=|∇f|² and Q=t(y−α f_t), α>1. Bochner's identity and
Ric≥−K, together with |Hess f|²≥(Δf)²/n, give

    (Δ−∂t)Q ≥ 2t(Δf)²/n −2<∇f,∇Q>−2Kty−Q/t,
    Δf=−[Q/t+(α−1)y]/α.

For a smooth positive initial condition Q=0 at time0. At a positive maximum
over the closed manifold and times≤T, put X=Q/t and A=α−1. The maximum
principle gives

    0 ≥ 2t(X+Ay)²/(nα²)−2Kty−X.

If Q>nα²/2+nα²KT/(2A), then Q>nα²/2 and
X>nα²K/(2A). Expanding the square, the coefficient of y is nonnegative;
the remaining 2tX²/(nα²)−X is strictly positive. This is a contradiction.
Taking T=t proves

    |∇f|²−α f_t ≤ nα²/(2t)+nα²K/[2(α−1)].

For kernel initial data apply this argument to the positive smooth solution
p_(t+δ)(x,·) and let δ decrease to0. Integrating along a minimizing
space-time path from (s,z) to (t,y), using
|∇f|²/α+<∇f,γ'>≥−α|γ'|²/4, proves

    u(s,z) ≤ u(t,y)(t/s)^(nα/2)
             exp[α dist(z,y)²/(4(t−s))
                 + nαK(t−s)/(2(α−1))].

This coarse classical estimate is also checked against the primary
Bakry–Qian paper, exact equation(3), but the above compact proof is retained.
It requires no singular Kähler/RCD approximation theorem.

Use n=3, α=2, s=t/2, and u(a,z)=p_a(x,z), where the kernel is relative to
the actual probability dm. Integrating in z at time s, whose kernel mass is1,
gives a fully specified positive floor:

    p_t(x,y) ≥ η0(t):=(1/8)exp[−D0²/t−(3/2)Kt]
                       =(1/8)exp[−3π²M/t−6B²t].

This bound is a new quantitative operand for the unchanged full-metric
receiver. Compact positivity in Theory363 alone did not provide its value.

## An explicit original-clock constant

Retain the same M=L∞(T³×C3)⋊C3⁴, conditional expectation E onto C[C3⁴],
and joint heat T_t=exp[−t(L_geo+qL_deck)], q>0. The inherited exact deck
minorization and regular crossed-heat argument give the normal CP order

    T_t ≥ η0(t)(1−exp(−3qt))⁴ E.

For any t0>0 and t∈[t0,2t0] define

    e0=(1/8)exp[−D0²/t0−3Kt0](1−exp(−3qt0))⁴.

Then T_t−e0E is normal CP and e0<1. The original Lévy density is

    k(t)=(1/(2t))∫_0∞ exp(−x−4tx²/3)dx.

Restrict x∈[0,1] and t∈[t0,2t0] to obtain

    λ:=∫_(t0)^(2t0)k(t)dt ≥ (1/4)exp[−1−8t0/3].

Consequently a certified, explicit, strictly positive nonoptimal rate is

    c0=(1/32)exp[−D0²/t0−3Kt0−1−8t0/3]
                  (1−exp(−3qt0))⁴
      =(1/32)exp[−3π²M/t0−12B²t0−1−8t0/3]
                  (1−exp(−3qt0))⁴.

Any t0 gives a valid rate; numerical maximization is optional and does not
supply authority. The inherited sharp branch upper bound still applies, so
c0 is not an identification of the optimal relative/complete constant.

## Interval jumps remove the old density-domain restriction

The extension can be proved without differentiating the entropy of an
unbounded density. It is useful to retain this alternate semigroup proof.
Let R be ANY von Neumann ancillary algebra, including semifinite or typeIII,
and set A_R=R spatial-tensor M, E_R=Id_R tensor E. Every normal UCP map used
below has its normal spatial amplification. For a normal state ω put

    D_E(ω)=D_Araki(ω || ω∘E_R),

with the usual extended nonnegative value. In finite tracial cases this is
the inherited density/Umegaki relative entropy, so this is an actual extension
of that receiver, not a change to the clock or reference marginal.

Average the actual joint heat over its interval jumps:

    B0=(1/λ)∫_[t0,2t0] T_t k(t)dt = e0 E+(1−e0)S.

S is normal UCP, E-preserving, and E S=S E=E. Data processing of Araki
relative entropy under normal UCP maps holds on arbitrary von Neumann
algebras (fresh primary2607.07997v2, lines657–712). Joint convexity follows
also by applying data processing to the averaging channel on the two-block
direct-sum algebra; relative modular operators split over its central blocks,
so its entropy is the probability-weighted sum of the two block entropies.
Hence, for every normal ω of finite D_E,

    D_E(ω∘B0_R) ≤ (1−e0)D_E(ω∘S_R)
                         ≤ (1−e0)D_E(ω).

The reference stays literally ω∘E_R because all channels preserve E_R.
This reasoning makes no faithfulness, bounded density, finite first moment,
matrix size or ancillary trace assumption. For D_E=∞ the extended estimate
is true but gives no finite information.

Split the same original Lévy exponent into its finite interval component
and positive remainder:

    Ψ(a)=λ(1−b(a))+Ψ_rest(a),
    b(a)=(1/λ)∫_[t0,2t0]exp(−at)k(t)dt.

Ψ_rest is the Bernstein exponent with Lévy measure outside the interval.
Both pieces are functions of the SAME joint A=L_geo+qL_deck. Their normal
UCP semigroups commute, and their composition is exactly Q_u=exp(−uΨ(A)).
The interval factor is the compound-Poisson channel

    C_u=exp[uλ(B0−Id)]
       =exp(−uλ)Σ_(j≥0)(uλ)^j B0^j/j!.

Apply the preceding contraction j times. Countable joint convexity follows
from the countable central-block direct-sum modular decomposition and data
processing of its normal averaging channel; it does not require an entropy
continuity assertion for truncations. It gives

    D_E(ω∘C_(u,R)) ≤ exp(−uλe0)D_E(ω).

The remainder factor is E-preserving and contracts entropy by data
processing. Since λe0≥c0, the claimed extension is

    D_E(ω∘Q_(u,R)) ≤ exp(−u c0)D_E(ω),     u≥0,

uniformly over all ancillary von Neumann algebras and all normal states
with finite initial relative entropy. The ∞ convention extends the written
inequality to every normal state. Singular nonnormal states are not covered.

On the inherited smooth bounded-faithful trace domain, differentiation gives
the trace production bound I_Ψ≥c0 D_E. For arbitrary unbounded or typeIII
states only the semigroup/Araki statement and its extended right-slope
consequence are asserted; there is no fabricated finite trace formula.

## Controls, exact bounds and missing native producers

q=0 leaves branch states fixed, and c0=0, so the formula rejects a positive
joint-fixed-algebra rate in that hostile. As 3ε³ approaches1 the certified
metric constants deteriorate; no uniform boundary/seam estimate is inferred.
The source finite-index hypothesis remains false for angular small-set
projections. A source shrinker kernel with its changed weight is still not
the literal heat kernel. A mean derivative Ψ'(0) still diverges and was not
used. No summed-clock replacement or flat angular spectral pair appears.

The new result is a quantitative actual metric floor and a general normal
state entropy-decay theorem. The native metric/spectral callable port, optimal
global constant, actual eigenpair enclosures, originalpoly chart realization
and standing benchmark adapters remain separate pending producers. This local
result does not close any broad research parent.
