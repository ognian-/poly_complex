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
