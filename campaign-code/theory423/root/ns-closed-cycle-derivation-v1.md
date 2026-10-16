# Actual closed cycles and integral intersections on C49

Candidate receiver-local proof for independent review. The operative input is
the Theory422 field isomorphism, all49 holomorphic forms, and its independently
reviewed compact normalization. No new identification with the older18/84/134
or Work2 marking is assumed.

Write E0: w²=(v²+1)(v²+9), and

    t=((v²+1)w-8v)/(16v), q=(t+1)/v,
    h²=q, s³=1/t, p³=(2t+1)/t.

The normalization of this degree18 cover is the actual C49. Its deck group
over E0 is G=C2×C3×C3, acting on(h,s,p). The two circle constructions below
avoid every zero and pole of all three radical inputs. Consequently ordinary
covering path lifting applies, with no interpretation of an open path as a
cycle. The named branches at the initial points specify actual geometric
points; paths along these loops give tethers to their common intersection.
They do not yet give a tether to the historical marked basepoint.

## The first cycle and an exact period

Let v=2 exp(iθ), 0≤θ≤2π, with

    w=3v sqrt(1+v^(-2)) sqrt(1+v²/9).

Both square roots are the analytic branch with positive real part. Their
arguments lie in disks centered at1 with radii1/4 and4/9. This formula is
single valued on the circle and squares to the actual quartic. At θ=0 it
has v=2,w=sqrt65>0. Take the positive real h,s,p there and continue them.

The interval computation gives the exact windings

| function | v | w | t | t+1 | 2t+1 | h² | s³ | p³ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| winding |1|1|2|0|2|-1|-2|0|

Thus one turn acts by (h,s,p)↦(-h,ζ3 s,p). Its order is6; concatenating
six continued turns produces a closed oriented cycle A on C49. Two or three
turns do not close. This is not merely a closed projection.

Here is the certification boundary. Each of1024 parameter intervals is
evaluated with160-bit real/complex interval arithmetic. The root arguments
remain in the right half-plane. Every resulting function rectangle misses0;
the rectangle is convex, so the image arc is homotopic, relative endpoints,
to its chord in C\{0}. The endpoint polygon's winding is counted by strict
interval signs of a rotated ray and oriented determinants. No undecided sign
or sampled-only winding is accepted. Changed radii5/3 and7/3 independently
satisfy the same checks. The source mechanism is analytic continuation of
radical branches as in Molin–Neurohr1707.07249§3.2–3.3, adapted here to the
actual elliptic-base tower. Their full superelliptic homology theorem is not
being applied to this different receiver.

Put a_n=(-1)^n binom(2n,n)/4^n. Uniformly and absolutely on this circle,

    dv/w=(1/3) Σ_m a_m v^(-2m) Σ_n a_n v^(2n)/9^n ·dv/v.

Only m=n contributes to its contour integral. Therefore

    ∫_A dv/w = 4πi S,
    S=Σ_(n≥0) binom(2n,n)^2/144^n.

The ratio of successive positive terms is
((2n+1)/(2n+2))²/9<1/9. After N terms the remaining sum is at most9/8
times the first omitted term. The resulting certified imaginary period is

    [12.939093884997859412632049992801932173184661298,
     12.939093884997859412632049992801932173184661299].

In particular A is nonzero in integral homology: a holomorphic differential
has zero integral on a boundary. This proves an actual cycle/form pairing,
not the rationality of a period or algebraicity of an unrelated Hodge class.

The existing49 forms have characters h^ε s^j p^k. Under the above one-turn
deck action their eigenvalue is(-1)^ε ζ3^j. Summing the six continued segments
annihilates their periods unless ε=j=0. Exactly42 of the49 forms therefore
pair to zero with A. Seven are allowed by this character test; only the
displayed dv/w pairing is evaluated here. This is a precise limitation, not
evidence for a complete98-column marking.

## A transverse cycle

Let z=v-2i=(5/4)exp(iθ) and set

    w=i sqrt15 z sqrt(1+z^(-2))
                    sqrt(1+z/(3i)) sqrt(1+z/(5i)).

Again the three square roots have right-half-plane arguments and the formula
squares to the same quartic. The contour encloses i and3i. Interval arc
certification with2048 subdivisions gives windings

    (v,w,t,t+1,2t+1,h²,s³,p³)=(0,1,1,1,2,1,-1,1).

Its radical monodromy is(1,2,1) in G, also of order6. The changed radius4/3
has the same verified windings. Let B be the six-turn closed lift.

Shrink the E0 contour to the upper imaginary cut. On its right side the
chosen w tends to+i sqrt((y²-1)(9-y²)), v=iy,1<y<3. The counterclockwise
orientation travels upward there, so

    ∫_B dv/w=12∫_1^3 dy/sqrt((y²-1)(9-y²))
             =2π Σ_(n≥0) binom(2n,n)^2/18^n >0.

For the second equality use y²=1+8sin²φ, then expand
(9-8cos²φ)^(-1/2). Its positive term ratio is less than8/9, so the tail
bound is9 times the first omitted term. The720-term certificate encloses
the real period between

    10.114502128875576257227221946794461937001147450
    and10.114502128875576257227221946794461937004845504.

The two real-linear independent periods already show A,B are independent
homology classes. Their actual integral intersections provide more data.

## Integral intersections and the degree18 comparison

The projected circles meet in the v-plane at

    v=±5sqrt231/64 + (103/64)i.

At the positive-real intersection the displayed w branches agree; at the
negative-real one they are opposite. This is certified by strict interval
signs of their ratio, which must be ±1 because the exact squares agree.
Thus the two curves on E0 meet at just one point. Their tangent determinant
is -2Re(v), so their oriented intersection is -1.

Label sheets at that common point. The three components over the first
circle are cosets of H_A=<(1,1,0)>; those over the second are cosets of
H_B=<(1,2,1)>. Each subgroup has order6, their sum is G, and their
intersection has order2. Every coset pair therefore meets in exactly two
sheets above the unique crossing, both with the same orientation. The
3×3 cross-intersection matrix is consequently the constant matrix -2.
Each individual lifted circle is embedded; components over the same base
circle are disjoint. The six-cycle alternating matrix has rank2 and
nonzero Smith factors2,2.

The sum of the three A components and sum of the three B components are
the integral transfers of the two E0 cycles. They intersect -18, precisely
the degree18 projection formula. This supplies an actual geometric integral
comparison with a quotient, including its pairing scale. A selected pair
with intersection2 is not thereby a primitive symplectic basis. Nor does the
radical of the restricted six-cycle pairing establish four homology relations.
Those are explicit hostile controls against forgetting the integral lattice.

The same-A-cycle p-deck translates are disjoint. The integral/history lane
uses two of them to build a genuine collision-free configuration torus and
a geometric braid commutator cell. The analytic lane independently computes
certified Haar averages/details of this same dv/w period integrand. These
are actual cross-line interfaces; their historical marking comparisons remain
separate, persistent obligations.

## Authority and successor

The curve identification and holomorphic forms are accepted422 inputs. The
new topological and period arguments are written proofs supported by rigorous
interval/exact companions, pending independent423 review. No Lean proof or
native atlas constructor is inferred. The full144 action, integral Prym
gluing, remaining period characters, original98-cycle symplectic marking,
and maps to18/84/134, Work2, K3 and octic receivers remain open. The existing
nonisogeny obstruction to the named old K3 elliptic factors is unchanged.
