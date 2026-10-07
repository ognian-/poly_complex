# Theory349 — an actual collapsing product Ricci and spectral pilot

The receiver is the complex surface X=P¹×E, where
E=C/(Z+iZ) has the flat unit-square metric, area one and form β=dx∧dy.
The affine Fubini–Study chart has

    ω_FS = i dz∧dbar(z)/(1+|z|²)²,   ∫_P¹ ω_FS=2π.

The round FS metric has radius squared 1/2, Gaussian curvature 2 and
Ric(ω_FS)=2ω_FS. For τ=1−t, 0≤t<1, the ACTUAL product flow is

    ω(t)=2τ ω_FS+β,   g(t)=2τ g_FS+g_E.

Ricci is invariant under constant rescaling on each factor, so
∂tω=−2ω_FS=−Ric(ω(t)). Sphere radius squared is τ, curvature is 1/τ,
and product volume is 4πτ. This proves this product's flow and collapse;
it does not reconstruct the general surface Type-I source theorem.

The source motivation and its guards are frozen in
[the source packet](theory349-source-packet.json), especially the complete
selected proof of 2610.01643 Proposition prop:exact, lines 1445–1605.
The code independently checks rational coefficients, mode multiplicities,
cohomological summands and finite response signs. Infinite spectral,
domain and limiting assertions below have written analytic proof authority.
No numerical heat sum, quadrature, formal proof or global RDIC adapter is
represented by those finite receipts.

## 1. Actual integral classes and cycle-by-cycle scale quantization

Use the complex orientation on P¹ and orientation dx∧dy on E. On the overlap
of z and w=1/z charts, the tangent frames satisfy
∂w=−z²∂z. The transition function −z² has equatorial winding two, the
degree of the tangent line bundle O(2). The tangent bundle of E has its
global nonvanishing frame ∂z and is trivial. Therefore, with u the integral
P¹ cohomology generator and a=dx, b=dy the E generators,

    c1(X)=2u,  v=a∧b,  ∫_P¹ u=1,  ∫_E v=1.

The actual fibre F=P¹×{e} has c1 pairing two and area 4πτ. The base cycle
B={p}×E has area one. An integral two-cycle with class nF[F]+nB[B] has
period 4πτ nF+nB. This is a full H² integral comparison for this receiver.
It is not a claim that every global cycle can occur in a fixed local-limit
chart.

For the source's connected smooth local limits, choose r_i→0 with
τ_i/r_i²→∞, a FIXED finite smooth integral two-cycle A, and finitely many
paths connecting its support to a fixed point. The projection f to E is
uniformly Lipschitz, so the images eventually lie over a contractible E
disc. Stokes removes the base β period. The remaining rescaled period is

    ∫_A Ω_i = 2π (τ_i/r_i²) k_i,  k_i=<c1(X),ψ_i#A>∈Z.

For this product every k_i is even; integrality is the mechanism and the
additional evenness is an actual receiver property. If the periods converge,
their absolute values divided by 2π are bounded by a fixed B. Whenever
τ_i/r_i²>B, integer k_i must be zero. The index depends on A and B.
There is no asserted uniform threshold over infinitely many cycles.
Universal coefficients and de Rham pairing then give a global primitive on
the smooth limit; the finite receipt does not emit this primitive.

The explicit smaller-scale recipe r_i²=τ_i² has gap 1/τ_i→∞.
A nonzero GLOBAL fibre has normalized rescaled period 2nF/τ_i and diverges.
It therefore fails the bounded-fixed-cycle hypothesis; it cannot be used
as a compact nonzero two-cycle in the flat local limit.

The remaining-time recipe r_i²=τ_i has gap one. The rescaled sphere keeps
radius one, while the torus unwraps locally to C. The actual limit is
P¹×C and the fibre period is 4π, so the limit is nonexact. This is a
correct hostile to the scale-gap hypothesis. For r_i²=τ_i², the rescaled
sphere has radius squared 1/τ_i and both factors unwrap locally to C:
ordinary smooth coordinate expansions give a flat C² local limit, whose
Kähler form has a standard radial primitive. The product has no singular
fibres or orbifold classification debt.

## 2. Full integral cohomology retains the vertical summands

The product cellular/exterior decomposition gives the following integral
bases; there is no torsion.

| Degree | Basis | Rank | Sphere degree zero / two |
|---|---|---:|---|
| 0 | 1 | 1 | 1 / 0 |
| 1 | a,b | 2 | 2 / 0 |
| 2 | v,u | 2 | 1 / 1 |
| 3 | u∧a,u∧b | 2 | 0 / 2 |
| 4 | u∧v | 1 | 0 / 1 |

The ring has u²=0, a²=b²=0, a∧b=−b∧a and u commuting with a,b.
Its top evaluation is ∫u∧a∧b=1. The degree-two intersection Gram on
(u,v) is [[0,1],[1,0]], determinant −1; the comparison is integral.

For fixed geometric cohomology representatives, the raw product L² norm
squared of u is 1/(4πτ), while the norm squared of the horizontal v is
4πτ. A vanishing or diverging norm of a chosen representative does not
erase its cohomology class. The unit sphere-harmonic two-form is volume
divided by the square root of sphere area; this normalization varies with τ.

## 3. Actual Hodge modes, unitary carrier and maximal domains

Sphere scalar harmonics have eigenvalue ℓ(ℓ+1)/τ and multiplicity 2ℓ+1,
ℓ≥0. Hodge star supplies degree-two harmonics with the same eigenvalues.
For ℓ≥1, dY and *dY give the two degree-one families, total multiplicity
2(2ℓ+1). There is no ℓ=0 degree-one mode. Completeness follows from the
scalar spherical-harmonic decomposition and Hodge decomposition on the
round sphere: every one-form splits into exact and coexact parts because
H¹(P¹)=0.

On the square torus, the literal Fourier functions
exp(2πi(mx+ny)), (m,n)∈Z², have eigenvalue 4π²(m²+n²).
Tensor with constant forms of degrees r=0,1,2; multiplicities are 1,2,1.
The tensor product formula for d and the product Hodge star gives

    Δ_p=Δ_sphere⊗I+I⊗Δ_E
    λ_(q,ℓ,r,m,n)=ℓ(ℓ+1)/τ+4π²(m²+n²),  p=q+r.

These are complete orthogonal modes of the actual geometric operator,
not merely a finite matrix analogy. A literal basis uses spherical
harmonics Y_(ell,k), k=-ell,...,ell, given in polar coordinates by
associated Legendre polynomials times exp(i*k*phi), with their ordinary
round-sphere L² normalization. For q=0 take Y, for q=2 take *Y, and for
q=1, ell>=1 take dY/sqrt(lambdaS) and *dY/sqrt(lambdaS). Tensor these with
the displayed torus exponentials times 1, dx, dy or dx∧dy. This specifies
the actual geometric eigenforms; magnetic indices are aggregated only
when the receipt reports an eigenvalue multiplicity.

For sphere degree q, raw L² norms
squared relative to the fixed FS×E carrier scale by c^(1−q), c=2τ.
The actual unitary is

    U_τ α = (2τ)^((1−q)/2) α

on the component with sphere degree q. Under this declared identification,
the operator is c⁻¹Δ_FS⊗I+I⊗Δ_E, diagonal in the fixed product eigenbasis.
The degree-dependent unitary is not a cohomology-preserving identification
with E alone.

For each τ>0, the selfadjoint maximal domain is exactly the coefficients
z_ν satisfying

    Σ |z_ν|²<∞,   Σ λ_ν(τ)² |z_ν|²<∞.

The minimal smooth operator's closure has this domain: finite mode sums
approximate in graph norm, and integration by parts identifies the
nonnegative selfadjoint closure. Equivalently it is H² forms on the compact
product. Comparison with a fixed positive τ makes all these domains equal
as sets; comparison constants deteriorate as τ→0. No uniform graph-norm
equivalence at τ=0 is claimed. The resolvent is compact for every τ>0:
only finitely many spherical/Fourier modes have bounded eigenvalue.
For every total degree the first positive eigenvalue is
min(2/τ,4π²), hence it is at least 2 throughout 0<τ≤1. This uniform
positive gap does not imply uniform graph-norm equivalence at collapse.

## 4. Full heat traces and the actual collapse carrier

For fixed heat time s>0 define the convergent analytic series

    h_τ(s)=Σ_(ℓ≥0) (2ℓ+1) exp(−s ℓ(ℓ+1)/τ),
    Θ(s)=Σ_((m,n)∈Z²) exp(−4π²s(m²+n²)).

Gaussian comparison proves absolute convergence, including polynomially
weighted derivative series locally uniformly for τ bounded away from zero.
Sphere degree traces are (h,2(h−1),h); torus traces are
(Θ,2Θ,Θ). Their degree convolution is

    (H0,H1,H2,H3,H4)=Θ·(h,4h−2,6h−4,4h−2,h).

The exact coefficient receipts reconstruct this convolution and all mode
multiplicities, including truncations. They do not numerically evaluate h
or Θ. Alternating sum is zero, degree duality holds, and the s→∞ limit
gives Betti ranks (1,2,2,2,1).

As τ→0 at fixed s>0, each ℓ≥1 term vanishes. Dominated convergence uses
any upper bound τ≤τ0 and the convergent series at τ0. Thus

    (H0,H1,H2,H3,H4) → Θ·(1,2,2,2,1).

This is the heat trace of sphere-harmonic degree ZERO and TWO sectors,
the base de Rham complex plus a degree-two shift. It is not the base-only
trace (Θ,2Θ,Θ,0,0). The missing vertical copy would incorrectly remove
one harmonic two-class, both harmonic three-classes and the top class.

Under U_τ, heat operators converge strongly for every s>0 to
P_(sphere harmonic) exp(−sΔ_E). The analogous resolvents vanish on
nonharmonic sphere modes. This limit on the FULL fixed carrier has a
nontrivial kernel; it is not the resolvent of a densely defined
selfadjoint operator on that full carrier. Restriction to the retained
harmonic carrier gives the ordinary base-plus-shift operator. At EXACTLY
s=0 every original heat operator equals identity, so its pointwise collapse
limit is identity. The positive-time limiting family instead has strong
right-limit P as s decreases to zero. Thus the two iterated limits are

    lim_(τ→0) lim_(s↓0) exp(−sΔ_τ) = I,
    lim_(s↓0) lim_(τ→0) exp(−sΔ_τ) = P.

The ordinary full heat trace at s=0 is infinite; no finite trace value is
inferred from these operator limits.

## 5. An actual finite response stress and its parameter guard

For a fixed finite cutoff in ℓ and torus Fourier indices, remove actual
joint zero modes. The positive determinant is the finite product of λ
with the exact geometric multiplicities, and its log derivative is the
finite sum of λ'/λ. No zeta-regularized infinite determinant is claimed.

Write a=ℓ(ℓ+1), b=4π²(m²+n²), and inverse remaining time ρ=1/τ. Then

    λ=aρ+b,
    d_ρ log λ=a/(aρ+b),
    d²_ρ log λ=−a²/(aρ+b)²≤0.

Each positive mode is affine in ρ, so its log is concave, strictly when
a>0. Finite positive-mode log determinants inherit this concavity.
In remaining time τ,

    d_τ log λ=−a/[τ(a+bτ)],
    d²_τ log λ=a(a+2bτ)/[τ²(a+bτ)²]≥0.

The same log determinant is convex in τ, strictly if its cutoff contains
a positive sphere mode. This is an actual parameterization falsifier:
a concavity assertion cannot silently replace inverse time by remaining
time. The code preserves π² as its exact analytic constant and verifies
coefficient signs symbolically. Joint zero modes have no log determinant
and are excluded explicitly. Pure torus positive modes have response zero.

The finite response test provides a useful spectral/RDIC stress and a
guarded candidate interface. It does not prove a global RDIC theorem,
identify a finite von Neumann probability trace, or bridge a zeta
determinant through a singular collapse.

## Validation and authority boundary

The supplied modes use literal canonical rational time/heat-time strings,
integer mode indices and integral cycle coefficients. Domain, unitary
carrier, degree, trace, orientation, c1 and scale recipe are strict guards.
Tests reconstruct the convolution independently, compare exact mode counts
with truncated multiplicities, verify fibre/base intersection data and
positive/zero-mode response signs, and reject fractional periods, absent
scale gap and false base-only collapse carriers. Written arguments carry
the infinite geometry and analysis; exact receipts cover finite arithmetic.
All outputs retain automatic_promotions=0 and all standing hard gates open.
