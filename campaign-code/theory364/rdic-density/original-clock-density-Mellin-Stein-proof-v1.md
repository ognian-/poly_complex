# The exact original clock has a positive Gamma–Dirichlet law producer

This advisory proof follows the frozen actual current363_v2 Gamma/Thorin
query. The returned primary2609.24681v1 supplies the GGC convention; returned
2609.22952v1 suggests an alternate positive Stieltjes inversion, retained in
`positive-cut-alternate-proof-v1.md`. Their laws are not identified with our
law merely by proximity. The inherited original Ψ and selected-weight identity
are exact inputs. Root alone adjudicates; no broad parent is closed.

## The actual Thorin scale and the probability construction

For u>0 put α=u/2. Retain exactly

    Ψ(s)=(1/2)∫_0∞ e^(−x)log(1+3s/(4x²))dx,
    L_u(s)=exp(−uΨ(s)),    s≥0.

Let X_j be independent unit-rate exponential variables and put
Y_j=3/(4X_j²). Its positive base measure H has scale rather than rate
convention. For 0<p<1/2,

    E[Y^p]=(3/4)^p Γ(1−2p),
    E[Y^(−r)]=(4/3)^r Γ(1+2r),    r>0.

E log(1+sY) is finite: near X=0 its growth is a constant plus2|log X|,
and at infinity it is bounded. The scale Thorin measure is αH, with total
massα and infinite scale first moment. This exactly reproduces uΨ; it is
not the different asinh-square-root clock. The source GGC convention uses
log(1+scale·s); a reciprocal rate convention must transform its measure.

Independently take V_j~Beta(1,α), and define the actual GEM weights

    P_j=V_j ∏_(i<j)(1−V_i),   R_n=∏_(i≤n)(1−V_i).

R_n decreases to0 almost surely. For example −log(1−V_j) are independent
exponentials of mean1/α, and their sum diverges. Thus ΣP_j=1. Set

    M=Σ_(j≥1)P_jY_j,       G~Gamma(α,1) independent,
    Z_u=G M.

For any 0<p<1/2 the subadditivity of x↦x^p gives

    E M^p ≤ E Y^p · E V^p /(1−E(1−V)^p)<∞,
    E V^p=Γ(p+1)Γ(α+1)/Γ(α+p+1),
    E(1−V)^p=α/(α+p).

In fact Σ(P_jY_j)^p has finite expectation and is finite almost surely;
this implies ΣP_jY_j<∞ almost surely. M>0 almost surely. The producer is
a genuine positive random variable, not a formal infinite sum with undefined
tail. Its first moment is infinite; no finite-mean source theorem is imported.

## Gamma/Dirichlet identity reconstructed from finite partitions

Here is a proof of the infinite identity without treating a named Dirichlet
mean theorem as an unverified import. Partition the marks into finitely many
colors, with probabilities h_1,…,h_m>0. The total weights in each color are

    Q_j=Σ_i P_i 1_(color_i=j).

They satisfy the distributional recursion
Q=V e_J+(1−V)Q', where J has probabilities h, V~Beta(1,α), and Q' is an
independent copy. The distribution Dirichlet(αh_1,…,αh_m) is invariant:
given J=j, independent Gamma(1) and Gamma(αh_i) variables give, by the
literal radial/simplex Jacobian, V~Beta(1,α), Q'~Dirichlet(αh), independent,
and V e_j+(1−V)Q'~Dirichlet(αh+e_j). Its density relative to
Dirichlet(αh) is Q_j/h_j. Mixing with probabilities h_j sums this ratio
to ΣQ_j=1. The recursion has a unique probability solution on the compact
simplex: after n steps any two terminal simplex points have distance≤2R_n,
which tends to0 almost surely. Therefore the GEM color totals are precisely
Dirichlet(αh).

If the mark has bounded simple values y_j, the same Gamma radial/simplex
change of variables says that independent G~Gamma(α,1) and Q~Dirichlet(αh)
have independent components GQ_j~Gamma(αh_j,1). Consequently

    E[(1+sΣQ_jy_j)^(−α)]
       = E exp(−s GΣQ_jy_j)
       = ∏_j(1+sy_j)^(−αh_j)
       = exp[−α E log(1+sY)].

Approximate Y from below by bounded simple positive functions of its marks.
The corresponding GEM means increase to M; dominated convergence on the
left and monotone convergence of the integrable logarithm on the right give

    E(1+sM)^(−α)=exp[−α E log(1+sY)]=L_u(s).

Conditioning on M integrates out G. Hence Z_u has exactly L_u and, by
Laplace uniqueness of finite measures on [0,∞), exactly the original clock
law μ_u. Gamma–Dirichlet structure is therefore an actual law producer and
an alternate proof of its positive probability realization.

## All inverse moments of M, with the stick-order guard

The first K size-biased GEM weights do NOT have total mass Beta(K,α).
No such assertion is needed. Let S_K=1−R_K. Then

    S_K≥max_(j≤K)V_j,
    M≥S_K min_(j≤K)Y_j.

For a prescribed r>0 choose integer K>r. On0<t≤1/2 the Beta density is
at most A_α=α max(1,2^(1−α)), so

    P(max_(j≤K)V_j<t) ≤ (A_α t)^K,
    E[(max V_j)^(−r)]
       ≤ 2^r + r A_α^K 2^(r−K)/(K−r)<∞.

The formula comes from the layer-cake integral of the inverse power,
splitting at2^r. Also (min Y_j)^(−r)=max Y_j^(−r)≤ΣY_j^(−r), whose
expectation is K(4/3)^rΓ(1+2r). Marks and sticks are independent. Thus

    E M^(−r) ≤ K(4/3)^rΓ(1+2r)
             [2^r+r A_α^K2^(r−K)/(K−r)]<∞.

This correct local joint-near-zero bound establishes every negative M moment.

## Ordinary density and its exact small-value coefficient

The conditional Gamma density yields the normalized, strictly positive
ordinary density for every u>0,

    f_u(z)=z^(α−1)/Γ(α) · E[M^(−α) exp(−z/M)],      z>0.

Tonelli proves its integral is1. All inverse M moments proved above justify
every derivative on a compact subinterval of(0,∞), so f_u is smooth there.
Dominated convergence gives f_u(z)/z^(α−1)→E M^(−α)/Γα at zero.
This is not merely an existence statement based on infinite divisibility.

Its coefficient is explicit. Write

    Ψ(s)=(1/2)log s+(1/2)log(3/4)+γ
          +(1/2)∫_0∞ e^(−x)log(1+4x²/(3s))dx.

The last integral decreases to0 as s increases; domination at s≥1 is
integrable. Therefore

    s^α L_u(s) → C_u:=exp(−uγ)(4/3)^α.

The Gamma/Dirichlet identity and dominated convergence of
(M+1/s)^(−α) show E M^(−α)=C_u. Hence

    f_u(z) ~ [exp(−uγ)(4/3)^α/Γα] z^(α−1),       z→0+.

Here γ is Euler's constant, and α=u/2. There is no atom at0. This exact
asymptotic is compatible with, and strengthens, the earlier infinite-activity
law statement. Smoothness on(0,∞) does not assert smoothness at0.

## Maximal original and selected literal Mellin strips

For q>0 the standard positive Gamma-integral identity, proved by Tonelli,
gives

    E Z_u^(−q)=Γ(q)^(−1)∫_0∞ s^(q−1)L_u(s)ds.

Its large-s asymptotic just computed proves finiteness exactly q<α, and
logarithmic divergence at q=α. For0<p<1, the positive identity

    E Z_u^p = p/Γ(1−p) ∫_0∞ [1−L_u(s)]s^(−p−1)ds

is again Tonelli. Set b=√(3s)/2 and rescale x=by in Ψ. Dominated
convergence uses the integrable function log(1+y^(−2)); its integral isπ
(integration by parts gives2∫_0∞(1+y²)^(−1)dy). Thus

    Ψ(s) ~ (π√3/4)√s,   1−L_u(s) ~ u(π√3/4)√s.

Positive moments exist exactly p<1/2; the endpoint p=1/2 diverges
logarithmically. Every larger positive moment must also diverge, since
z^(1/2)≤1+z^p for p≥1/2. Consequently the literal, absolutely convergent
Mellin moment E Z_u^w, w complex, has the maximal open strip

    −u/2 < Re w < 1/2.

The complex power uses the positive real logarithm. Its absolute value is
z^(Re w). Analyticity inside the strip follows domination on compact smaller
strips. A meromorphic continuation, if later supplied, is not a moment outside
this literal strip.

For the retained selection U~Gamma(a,1) independent of Z_u, a>0, condition
on U≤Z_u. Its density is

    f_(u,a)^sel(z)=w_a(z)f_u(z)/Z_a(u),
    w_a(z)=γ(a,z)/Γa,  Z_a(u)=E w_a(Z_u)∈(0,1).

w_a(z)~z^a/Γ(a+1) at zero and tends to1 at infinity. The original density
asymptotic therefore gives the exact selected small-value asymptotic and
negative endpoint−(α+a). At infinity selected and original positive moment
integrals have the same convergence, because w_a is bounded below away from
zero beyond1. Thus the new maximal selected literal Mellin strip is

    −(a+u/2) < Re w < 1/2.

Both endpoints diverge. The event really changes the lower endpoint and
keeps the heavy-tail upper endpoint; no selected finite-Gamma/Beta substitute
has been made. Exact original law sampling and this ordinary selected density
are new operands for the earlier Gamma/FoxH/object/Stein questions.

## Quantitative exact-law sampling through positive finite objects

The first n sticks give M_n=Σ_(j≤n)P_jY_j and Z_(u,n)=G M_n increasing
almost surely to Z_u. The remaining mean is R_n M', with M' an independent
copy of M. For0<p<1/2 the preceding bound simplifies to

    E|Z_u−Z_(u,n)|^p
      ≤ A_(α,p)[α/(α+p)]^n,
    A_(α,p)=α Γ(p)(3/4)^p Γ(1−2p).

Indeed E G^p=Γ(α+p)/Γα, E R_n^p=[α/(α+p)]^n, and the displayed bound
on E M^p cancels the other Gamma factors. Therefore

    P(Z_u−Z_(u,n)>δ) ≤ A_(α,p)δ^(−p)[α/(α+p)]^n.

This is a rigorous truncation guarantee for the literal clock, despite its
infinite first moment. It does not use a Monte Carlo receipt as proof of a
distribution. Given the independently drawn G,V_1,…,V_n,X_1,…,X_n, the map

    z=(3G/4)Σ_(j≤n)V_j∏_(i<j)(1−V_i)/X_j²

is rational on its declared positive chart. Keeping every mark coordinate,
the change (G,marks)↦(z,marks) is an actual diffeomorphism: its positive
Jacobian is M_n and inverse G=z/M_n. The product Gamma/Beta/Exp state
pushes forward to the conditional Gamma density of shapeα and scale M_n.
This supplies concrete finite positive-real objects of dimension2n+1,
their retained state/Jacobian and an algebraic EML auxiliary graph. The
transcendental probability state is not a cubic polynomial generator.
The infinite limit has a quantitative probabilistic completion; it is not
silently made into a finite originalpoly carrier or a native compiler port.

Selection also has a quantitative producer. If a≥1 the gamma CDF has
bounded derivative m_a, with m_1=1 and
m_a=(a−1)^(a−1)exp(−(a−1))/Γa for a>1. If0<a<1 its increments obey
w_a(x+y)−w_a(x)≤y^a/Γ(a+1). Thus for any0<p<min(a,1/2) there is an explicit
Hölder coefficient

    D_(a,p)=m_a^p                    if a≥1,
             Γ(a+1)^(−p/a)          if0<a<1,
    0≤w_a(x+y)−w_a(x)≤D_(a,p)y^p.

The events A_n={U≤Z_(u,n)} increase to A={U≤Z_u} almost surely (U has
a continuous law independent of the clock), so Z_(a,n)=P(A_n) increases
to Z_a(u), and

    0≤Z_a(u)−Z_(a,n)≤D_(a,p)A_(α,p)[α/(α+p)]^n.

For every real |g|≤1, Lip(g)≤1, comparison of numerator and normalization
gives

    |E[g(Z_u)|A]−E[g(Z_(u,n))|A_n]|
      ≤ [(2D_(a,p)+2^(1−p))/Z_a(u)]
                          A_(α,p)[α/(α+p)]^n.

The bound uses min(2,error)≤2^(1−p)error^p. A certified positive lower
bound for Z_(a,n), or the exact Z_1(u)=1−L_u(1), bounds the denominator.
This is a bounded-Lipschitz law bound, not a total-variation bound for the
different continuous variables Z_u and Z_(u,n).

## Stein uniqueness over probability measures without a first moment

For any probability ν on[0,∞), its Laplace transform F(t) is continuously
differentiable at EVERY t>0: x exp(−tx) is bounded, so no first moment is
needed. The probability is the original μ_u if and only if, for all t>0,

    ∫[x−uΨ'(t)]exp(−tx)ν(dx)=0.

Necessity follows differentiating L_u at positive t. Sufficiency solves
−F'(t)=uΨ'(t)F(t); continuity F(0+)=1 and Ψ(0)=0 fix
F(t)=exp(−uΨ(t)). Laplace uniqueness then fixes ν, including absence of any
atom0. These are the actual original jump-Stein operator's exponential
tests, since ∫ y exp(−ty)k(y)dy=Ψ'(t)<∞. The printed source2609.24681
assumes finite scale first moment for all bounded tests; its hypothesis fails
here. The exponentially damped family supplies our own valid uniqueness
argument with a narrower explicitly admissible domain.

For the selected law, consider a probability ρ on(0,∞) with the EXACT extra
guard

    H_ρ:=∫w_a(x)^(−1)ρ(dx)<∞.

The canonical selected law satisfies H_ρ=1/Z_a(u). Use the tests
φ_t(x)=exp(−tx)/w_a(x) in its retained weighted jump operator

    T_sel φ(x)=xφ(x)
       −u∫_0∞ y [w_a(x+y)/w_a(x)]φ(x+y)k(y)dy.

The weight cancels literally, and the identity becomes

    ∫[x−uΨ'(t)]exp(−tx)ρ(dx)/w_a(x)=0,       t>0.

All terms are absolutely integrable under the displayed guard, since
xexp(−tx) is bounded and Ψ'(t)<∞. Normalize the deweighted probability
ν(dx)=ρ(dx)/[H_ρ w_a(x)]. Original uniqueness forces ν=μ_u. Therefore
ρ=H_ρ w_a μ_u, and probability normalization forces H_ρ=1/Z_a(u).
This is a genuine selected-law characterization over probability measures,
not just over assumed smooth densities. The inverse-weight integrability and
support(0,∞) are part of the theorem; deleting them is an unproved extension.

## Remaining guards and successor obligations

There is now a positive smooth ordinary law, exact maximal original and
selected moment strips, quantitative Gamma/Beta sampling, actual finite
state/Jacobian objects and measure-level exponential Stein uniqueness.
The source finite-mean all-bounded-test theorem remains rejected. The
positive-cut alternate supplies exponential mixtures (and hence mixtures of
the elementary FoxH kernel), not a single finite Gamma-ratio Mellin formula
for μ_u. A finite-parameter native FoxH representation, original complex
poly probability realization, global operation-stable EML interpretation,
native law/sampling ports and optimal RDIC constants remain pending.
