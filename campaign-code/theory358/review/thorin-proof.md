# Independent actual Thorin quadrature review

The pinned actual Theory353 measure is

`ν(dλ)=c exp(−b sqrtλ) dλ/sqrtλ`, `c=sqrt3/8`, `b=sqrt3/2`.

With r=sqrtλ it becomes2c exp(−br)dr. Thus its total mass is2c/b=1/2,
and for a>0

`Ψ(a)=2c ∫₀∞ exp(−br) log(1+a/r²)dr`,
`Ψ′(a)=2c ∫₀∞ exp(−br)/(a+r²)dr`.

Differentiation is justified on every compact positive a interval by the
integrable majorant2c exp(−br)/a_min. This uses the Thorin measure; it does
not require a finite first moment of the corresponding probability law.
The law's infinite first moment remains consistent with Ψ′(0+)=∞.

The root producer uses only rational arithmetic inside native quadrature.
Its sqrt3 fence is s0=floor(10⁸ sqrt3)/10⁸ and s1=s0+10⁻⁸. Direct rational
checks give s0²<3<s1². Set c0=s0/8,c1=s1/8,b0=s0/2,b1=s1/2.
The reviewer independently constructs a tighter dyadic fence by integer
binary search at scale2⁸⁰, without relying on the root's integer sqrt.

For x∈[0,20], the positive exponential partial sum S80=Σ₀⁸⁰ x^k/k!
satisfies

`S80 ≤ exp(x) ≤ S80 + (x^80/80!)*(x/81)/(1−x/82)`.

Indeed every subsequent term ratio is at most x/82<1 after the first
omitted term. Taking reciprocal reverses the positive inequalities and
encloses exp(−x). Outward rounding to denominator10¹² preserves them.
The independent exp checker instead uses an alternating40-term series at
x/2^k≤1/16, bounds its next remainder, and repeatedly squares with outward
rounding at denominator10⁵⁰. The tighter independent fences are contained
in every tested root fence, including x=0 and20.

For a reduced logarithm ratio z∈[1,2], write y=(z−1)/(z+1)∈[0,1/3]. Then

`log z = 2 Σ_(k≥0) y^(2k+1)/(2k+1)`.

The first40 terms form a lower bound. The remaining tail is at most
2y⁸¹/[81(1−y²)]. Binary reduction writes any native ratio as2^k z and adds
k log2, with the same directed fences. The independent checker uses64
exact terms and their geometric remainder. All tested fences, from1 through
10⁸, contain these independently calculated tighter intervals.

On [η,R], both exp(−br) and log(1+a/r²) are positive and decreasing in r.
Their product is decreasing. Each lower rectangle uses right endpoints,
c0,b1 and lower exp/log fences; each upper rectangle uses left endpoints,
c1,b0 and upper fences. These rectangles rigorously enclose the middle
integral. The reviewer reconstructs them with the independent primitive
algorithms for three changed native cases. Atomic Thorin masses are similarly
enclosed using2c exp(−br), and every atom node is independently checked to
be the squared interval midpoint.

For0<r≤η,

`log(1+a/r²) ≤ log(1+a/η²)+2log(η/r)`.

This follows by multiplying1+a/η² by η²/r²≥1. Since the exponential is
at most1 and ∫₀η log(η/r)dr=η, the omitted near-zero integral is at most

`2c1 η [log(1+a/η²)+2]`.

For r≥R, log(1+a/r²)≤a/r²≤a/R² and exp(−br)≤exp(−b0r). The tail is at most

`2c1 a exp(−b0R)/(b0R²)`.

The lower near-zero/tail contribution may safely be taken as0. The displayed
root error bounds use upper primitive fences and therefore remain valid.

The derivative integrand is continuous at zero for a>0 and decreasing on
[0,∞). Lower/right and upper/left rectangles on [0,R] bound its integral.
Its remaining tail is at most

`2c1 exp(−b0R)/(b0(a+R²))`.

Every changed-case root rectangle/error interval encloses the reviewer's
independent tighter rational fence. The tested cases are a=7/3,1/7,4 with
16,12,8 cells and changed η,R. Separate70-digit mpmath integrations of the
actual integrals lie inside both final enclosures. Those floating point
integrations are diagnostics, not certified evidence. Eleven independent
primitive fences and eight hostile ingress controls also pass.

This supports actual Ψ and Ψ′ enclosures and local atomic approximations of
the Thorin measure. Thorin atoms are not atoms or masses of the actual
infinitely divisible probability law. The code correctly marks those law
masses absent and makes no broad Stein-chart or solid/infinite-limit
adapter claim. No root implementation, ledger, atlas or frozen geometry
file was changed by this advisory review.
