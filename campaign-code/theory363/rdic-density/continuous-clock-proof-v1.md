# A positive complete entropy rate on the actual full-metric original clock

This is an advisory receiver-local proof. The frozen question/proposal packet
and first actual current362 query precede constructor selection. Root alone
adjudicates. Automatic promotions are zero. The construction consumes the
actual carrier proof in Theory361 and the commuting-expectation proof in
Theory362; it does not replay their finite receipts.

## Receiver and heat-kernel operand

Retain K=T^3×C3, G=C3^4, M=L∞(K,τ_K)⋊G, its canonical normalized trace τ,
and its full pullback metric G_log=(2π)^2H. Here
H=I+uu^T+vv^T, u+iv=(z1^3,z2^3,z3^3)/h, h=1+Σzj^3,
ε>0, 3ε^3<1, and τ_K=μ(θ)dθ/(3Z), μ=√det H. The principal cube root
on Re h>0 and all three branches remain fixed. Let L_geo be its actual
positive compact elliptic generator and L_deck=Σj(2Id−Adλej−Adλ−ej).
For q>0 put A=L_geo+qL_deck and L=Ψ(A), with the original

    Ψ(a)=(1/2)∫_0∞ e^(−x) log(1+3a/(4x²)) dx,
    k(t)=(1/(2t))∫_0∞ e^(−x−4tx²/3) dx,
    Ψ(a)=∫_0∞(1−e^(−at))k(t)dt.

This clock has infinite first moment; no moment differentiation at a=0 is
used. The actual fixed expectation E=E_geo E_deck is onto C[G]. At finite
ancilla n, use τ_n=Tr/n⊗τ and E_n=Id⊗E. The reference is E_nρ, not a
primitive scalar state.

Use the actual scalar heat kernel p_t(θ,y) on one connected angular branch,
relative to the probability measure dm=μ(θ)dθ/Z. Smooth uniform ellipticity
on the connected compact torus gives a smooth strictly positive kernel for
every t>0. Positivity follows from the strong parabolic maximum principle
(or positivity-improving heat evolution), and compactness then gives

    η(t)=min_(θ,y∈T3) p_t(θ,y)>0,       η(t)≤1.

The upper bound follows by integrating the Markov kernel in y. This is an
actual, generally uncomputed geometric operand. It is not the flat torus
kernel, a numerical eigenfunction, or an assumed curvature constant. Metric
and measure invariance make the kernel equivariant under G. Thus
P_t−η(t)E_geo is completely positive on the crossed product: in its regular
representation it integrates positive matrices against p_t−η(t), exactly
as in the inherited crossed-heat proof. It scales the identity and trace by
1−η(t). This argument remains valid under every finite amplification and
uses global coefficient functions, with no Borel matrix-unit seam.

## Exact deck minorization and the joint channel

For one C3 coordinate, the actual walk at time v has weights

    a(v)=(1+2e^(−3v))/3 at 0,
    b(v)=(1−e^(−3v))/3 at both nonzero elements.

The four independent coordinate weights multiply. Their least weight is
b(v)^4. Consequently, with R_v=e^(−vL_deck),

    R_v−δ(v)E_deck is CP,        δ(v)=81b(v)^4=(1−e^(−3v))^4.

Subtracting the uniform measure from each conjugation weight proves this
literal CP-order statement; it is not a spectral-gap sufficiency argument.
Strong commutation gives T_t=e^(−tA)=P_t R_(qt). Expanding the two
minorization decompositions and using E_geo E_deck=E yields

    T_t=ε(t)E+(1−ε(t))S_t,
    ε(t)=η(t)(1−e^(−3qt))^4,

where S_t is normal UCP, trace preserving, and S_tE=ES_t=E. For finite t>0,
δ(qt)<1, so the division defining S_t is legitimate even if η(t)=1. Every
remaining term in the expanded composition is CP and has its stated scalar
identity/trace normalization. E being preserved follows directly from
ET_t=T_tE=E. No separate clock of L_geo and L_deck has been introduced.

For a bounded faithful density ρ at any finite ancilla, define
D_E(ρ)=D(ρ∥E_nρ). Joint convexity and data processing give

    D_E(T_tρ) ≤ (1−ε(t))D_E(S_tρ) ≤ (1−ε(t))D_E(ρ).

The non-scalar reference is unchanged because E_n S_tρ=E_nρ. This is a
complete finite-ancilla discrete-time bound for the actual joint heat.

## Original-clock entropy production

First take globally smooth coefficients with mI≤ρ≤MI, m>0. Smoothness also
makes logρ smooth by holomorphic functional calculus on a fixed positive
spectral interval. All such coefficients lie in Dom A and Dom Ψ(A), since
Ψ has at most linear growth. E_nρ is bounded faithful and fixed.

Let F(ρ)=τ_n(ρlogρ−ρlogE_nρ), along any channel retaining E_nρ. Convexity
of xlogx in its trace form gives

    J_t(ρ):=τ_n[(ρ−T_tρ)(logρ−logE_nρ)]
            ≥ D_E(ρ)−D_E(T_tρ) ≥ ε(t)D_E(ρ).

The derivative term 1 vanishes by equal traces. The reference term vanishes
because τ_n[(ρ−T_tρ)logE_nρ]=0. This is the tangent support inequality for
entropy; it holds for noncommuting ρ and T_tρ. In particular J_t≥0.

The Lévy representation converges in L2 on Dom A: for t≤1,
||ρ−T_tρ||_2≤t||Aρ||_2, while for t≥1 it is bounded by2||ρ||_2;
∫min(t,1)k(t)dt<∞. Pairing with the bounded logarithm therefore gives

    I_L(ρ)=τ_n[Lρ(logρ−logE_nρ)]=∫_0∞ J_t(ρ)k(t)dt
          ≥ c(q,H)D_E(ρ),
    c(q,H)=∫_0∞ η(t)(1−e^(−3qt))^4 k(t)dt >0.

This is an actual positive continuous complete entropy-production constant
for the original nonadditive clock. It is nonoptimal and implicitly depends
on the full metric through its heat kernel. It is independent of n.
Finiteness is exact: near zero, η≤1, 1−e^(−3qt)≤3qt and k(t)≤1/(2t),
so the integrand is ≤(81q^4/2)t³; at infinity it is ≤k(t), integrable.
Positivity follows from positive η, q, and k on any positive interval.
An explicitly guarded lower operand is, for t0>0,

    c ≥ [min_(t∈[t0,2t0],θ,y) p_t(θ,y)]
        (1−e^(−3qt0))^4 ∫_(t0)^(2t0) k(t)dt >0.

This formula records the exact missing quantitative producer if a numerical
rate is requested: a certified positive lower bound for that actual compact
space-time heat kernel. Existential compact positivity is sufficient for the
written theorem and insufficient for a numerical value.

## Continuous decay and bounded-faithful extension

For smooth faithful initial ρ, Q_u=e^(−uΨ(A)) preserves faithfulness,
normalized trace, fixed marginal and smoothness. Smoothness follows from
commutation with every spectral power of A and elliptic regularity. The
entropy derivative is −I_L(Q_uρ); hence Gronwall gives

    D_E(Q_uρ) ≤ e^(−c(q,H)u)D_E(ρ),       u≥0.

For arbitrary bounded faithful ρ with mI≤ρ≤MI, approximate by
ρ_s=e^(−sA)ρ, s>0. Heat smoothing gives globally smooth coefficients;
ρ_s has the same bounds and fixed marginal. It converges to ρ in L1 and L2.
The trace of xlogx is continuous on these fixed bounded spectral intervals
under L1 convergence, and E is L1-contracting. Therefore both relative
entropies converge. Q_u commutes with the approximation, so the decay
inequality extends to every bounded faithful density at every finite n.
An extended-production statement can be obtained from the right derivative;
the finite trace formula above is claimed only on its stated smooth domain.
No assertion about arbitrary unbounded densities or infinite/semi-finite
ancillary algebras is made.

## New source hostiles and bounds

The fresh source 2609.15902v1 explicitly works on finite-dimensional B(H)
and uses the Pimsner–Popa index C(E). The actual diffuse receiver fails this
finite-index operand. For an angular set B of arbitrarily small positive
τ_K measure, p=1_B is a projection in the scalar coefficient algebra and
E(p)=τ_K(B)I. Any operator inequality p≤C E(p) requires
C≥1/τ_K(B). Nonatomicity therefore gives C(E)=∞ already without ancillas.
This does not refute the source theorem; it rejects its quantitative import
and explains why heat CP minorization supplies a different producer.

A fresh Ricci comparison source assumes a declared Ricci lower bound. The
actual torus admits no strictly positive Ricci lower bound: a harmonic
one-form representing a nonzero H1(T3;R) class exists, and the integrated
Bochner identity is 0=∫(|∇ω|²+Ric(ω,ω)); Ric≥κg with κ>0 would force
ω=0. Thus positive-curvature LSI shortcuts are invalid even though the
heat-kernel construction proves a positive original-clock entropy rate.
A finite negative Ricci lower bound exists by compactness, but its value
and a quantitative heat estimate remain guarded, separate obligations.

The inherited smooth branch hostile continues to give the actual upper bound

    c_opt ≤ Ψ(3q)log2/[3log(9/8)] <2Ψ(3q).

Our c is a lower bound for that same receiver, so it cannot identify the
optimum or promote the restricted sharp2Ψ(ell+3q) family constant. All
source hypotheses, domains, finite-ancilla normalization and native metric
quantification remain explicit. Standing benchmarks and broad parents stay
open.

## Two genuinely noncommuting smooth modes and their full Fisher matrix

There is also an explicit analytic family with two noncommuting tangent
operators, rather than a detector placed next to one tangent. In the actual
real χ1-plus-inverse character space choose a nonzero smooth real normalized
geometric eigenfunction x, L_geo x=ell1 x, ||x||∞≤1. In the distinct
χ2-plus-inverse space choose y with eigenvalue ell2>ell1 and ||y||∞≤1.
These spaces are the real spans of the first/second angular C3 character
pairs, with trivial branch character. They are reducing, contain no zero
mode and are infinite dimensional. Compact resolvent and finite eigenvalue
multiplicities therefore give unbounded positive spectra in each space,
which supplies the requested ell2>ell1. Real elliptic regularity supplies
smooth representatives. Normalize their nonzero sup norms to one.

Both have zero actual μ mean and deck eigenvalue3. Thus, for
rj=Ψ(ellj+3q), r2>r1>0. Let σ1,σ2,σ3 be the Pauli matrices and put

    V1=xσ1, V2=yσ2,  ρ_(a,b)=I+aV1+bV2,
    |a|+|b|<1,   d²=a²x²+b²y².

The density is normalized, globally smooth and bounded faithful, with
E_2ρ=I. Its exact evolution is a(u)=a e^(−r1u), b(u)=b e^(−r2u).
The two tangents obey [V1,V2]=2i xyσ3. This is nonzero: the full metric
is real analytic, so its elliptic eigenfunctions are analytic; neither
nonzero eigenfunction has an open zero set, and their nonzero open dense
sets intersect. Equivalently, weak unique continuation gives the needed
nonzero product. This extra unique-continuation premise is stated explicitly;
no finite shadow is claimed to prove it.

Put h(d)=((1+d)log(1+d)+(1−d)log(1−d))/2 and
G(d)=atanh(d)/d, defined analytically at0. Pauli multiplication gives
(aV1+bV2)²=d²I. Exact normalized trace calculus then gives

    D(a,b)=∫ h(d)dτ_K,
    I(a,b)=∫(r1a²x²+r2b²y²)G(d)dτ_K ≥2r1D(a,b).

Thus the same restricted2r1 estimate applies to a genuinely noncommuting
mixed-mode surface, and positivity is preserved as its modes decay at
different original-clock rates. It is sharp over this open two-parameter
family: let a→0 and b/a→0 through nonzero b. If b/a is fixed at λ≠0,
the small-amplitude ratio instead tends to

    2(r1∫x²+λ²r2∫y²)/(∫x²+λ²∫y²)>2r1.

The distinction rules out identifying a fixed mixed ray's local ratio with
the slow-mode rate. The all-density branch hostile still forbids extending
2r1 to the entire receiver.

This surface also has a genuinely noncommuting BKM pullback. Write
B(d)=[1/(1−d²)−G(d)]/d², with B(0)=2/3. The entropy Hessian is

    Haa=∫[x²G(d)+a²x⁴B(d)],
    Hbb=∫[y²G(d)+b²y⁴B(d)],
    Hab=∫ab x²y²B(d).

It equals τ_2[(∂iρ) Dlog_ρ(∂jρ)] by differentiating trace entropy;
Dlog_ρ(K)=∫_0∞(ρ+t)^−1 K(ρ+t)^−1 dt. Here G≥1 and B≥0, so the
matrix is positive definite because ∫x²,∫y²>0. Every apparent division
by d has an analytic removable limit; zero sets cause no seam or singular
chart. Unlike the inherited one-parameter commuting-tangent metric, this
uses [∂aρ,∂bρ]≠0 and retains its full cross coefficient.

## Fresh shrinker source: the full metric/state guard is an exact separator

The current-source query returns 2609.18594v1, whose primary TeX defines a
Ricci shrinker by Ric+Hess f=g/2 and its heat kernel relative to e^(−f)dv_g.
Its Proposition6.1 transports weighted heat to an induced ancient Ricci flow
using different endpoint diffeomorphisms, logarithmic time, the initial
potential exp(−f(y)), and the initial volume scale (1−s)^(−n/2). These
factors preserve kernel mass and the intermediate heat pairing; none is a
free identification with the actual K heat kernel.

On our literal metric, the actual branch probability measure dm is exactly
the normalized Riemannian volume dv_(G_log). To preserve both that metric
and state in the source's weighted operand, exp(−f) must be constant.
Then Hess f=0 and the shrinker equation would require strictly positive
Ric=g/2, impossible on T3 by the preceding Bochner argument. Thus the
literal full-metric/full-state shrinker import is ruled out, rather than
merely lacking a numerical estimate. A receiver-changing Doob transform or
new metric/potential has a distinct comparison obligation and is not ruled
out universally. The source's valid mass/pairing transport remains a
portable guarded component; the actual heat minorization proof supplies
our entropy rate independently.
