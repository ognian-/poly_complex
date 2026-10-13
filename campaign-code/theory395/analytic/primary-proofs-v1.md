# Theory395 analytic derivations and precise receiver limits

This advisory packet consumes the 21 assigned successor tests. The six questions
in `question-frozen-v1.json` were frozen before their actual reviewed searches
and before constructor selection. The baseline is the pushed Theory394 closure.
The source mirror is read-only; root alone admits atlas claims. Every original
parent and completion predicate remains pending unless root separately decides
otherwise. No numerical optimization run, source association, or count of copied
binding rows supplies a theorem. The only proposed newly callable service is the
strict exact beta-ratio instance; all other new claims are written mathematics
with the accompanying exact or interval computations.

## 70: stationary bulk, chosen infinite continuation, and actual form convergence

Write Q for the unchanged substochastic matrix with rows (8/15,4/15) and
(6/25,9/25), and μ0=(3/7,4/7). Its two eigenvalues are
λ±=(67±sqrt1609)/150. Put κ=λ-/λ+, Π=(Q-λ-I)/(λ+-λ-),
a=Π1, b=1-a, l=μ0Π, v=μ0-l. The exact ordered field proves a,l>0,
0<κ<1/3, and absolute values of v_i/l_i, b_i/a_i and μ0b/μ0a are below2.
The Q-process P_ij=Q_ij a_j/(λ+a_i) has stationary distribution
π_i=l_i a_i/(μ0a). Each π_i and P_ij exceeds1/10.

For a word w of length d, observed after B steps and with C further survival
steps after its last letter, H=B+d-1+C, the survival-H law divided by its
stationary P-law is exactly

    (1+κ^B v_first/l_first)(1+κ^C b_last/a_last)
    / (1+κ^H μ0b/μ0a).

Consequently its relative error is bounded by

    e=(2·3^-B+2·3^-C+4·3^(-B-C)+2·3^-H)/(1-2·3^-H).

This includes both end corrections. The source Q-process statement and mixing
lemma at arXiv2609.22499 distinguish the stationary interior from the final QSD;
we implement that distinction, not a relabelled initial distribution. Exact
computations reconstruct all 28 words at changed depths2,3,4 and the bounds at
6 depth/buffer choices.

A finite window does not itself determine an infinite operator. We now choose
a specific continuation: d=n, B=C=n², followed by the exact P-tail conditional
on its last symbol. Let μ be stationary P measure and μ_n this continued law.
Then h_n=dμ_n/dμ is constant on depth-n cylinders and |h_n-1|≤e_n on the entire
infinite path space. Thus *every* cylinder, including cylinders deeper than n,
has mass ratio in[1-e_n,1+e_n]. We always require e_n<1.

For any of these measures ν define diameter[w]=ν[w]² and the binary
choice-function quadratic form with parameter s=1/2:

    Eν(f)=Σ_w ν[w]^-3/(ν[w0]ν[w1])
                ∫_[w0]∫_[w1] |f(x)-f(y)|² dν(x)dν(y).

Locally constant functions have finite energy. This is a countable positive
jump kernel. Its form on locally constant functions is closable: if f_j→0 in
L2 and is energy-Cauchy, take an a.e.-convergent subsequence and apply Fatou to
the positive kernel for each f_j-f_k. The minimal closed extension is Markov
by the scalar contraction inequality. This reproduces the elementary closure
argument of [Pearson–Bellissard, §8.1](https://arxiv.org/html/0802.1336v2#S8.SS1)
on the declared full-support measure. We do **not** infer that these measures
are the source's canonical zeta-residue measure. That separate identification
is still pending. No heat spectrum16^k is assigned to this nonproduct form.

The cylinder factor comparison gives, on the common locally constant core,

    (1-e_n)^2/(1+e_n)^5 Eμ ≤ Eμn ≤ (1+e_n)^2/(1-e_n)^5 Eμ.

The two positive mass factors arise from the integrals and the five negative
factors from the node and its two children. The equivalence extends to the
closures. Since μ_n and μ have uniformly equivalent L2 norms, these unitarily
unidentified form domains already coincide as sets of measurable functions.
This alone would not prove convergence of the natural generators after the
change of measure; the following multiplier estimate supplies the missing step.

Set U_n f=sqrt(h_n)f from L2(μ_n) to L2(μ). Both h_n^±1/2 are depth-n step
functions. For x in the child of an ancestor w, integrating the kernel over
the opposite child gives μ[w]^-3/μ[child]. As every transition and initial mass
is at least1/10, the sum over the n ancestors is at most n10^(4n). A multiplier
q=h_n^±1/2-1 has sup norm O(e_n/(1-e_n)^(3/2)) and changes only across these
ancestors. Hence its pointwise carré bound is at most

    16 e_n² n10^(4n)/(1-e_n)^3.

The elementary identity q(x)f(x)-q(y)f(y)=q(x)(f(x)-f(y))+
(q(x)-q(y))f(y), followed by Cauchy–Schwarz, proves

    ||q f||_(Eμ+L2) ≤ c_n ||f||_(Eμ+L2),
    c_n→0,

because e_n=O(3^-n²). This also proves equality of the domains after U_n.
The pulled-back forms a_n(f,g)=Eμn(U_n^-1 f,U_n^-1 g) therefore satisfy
|a_n(f,g)-Eμ(f,g)|≤δ_n ||f||_form ||g||_form, δ_n→0.
No interchange of unbounded infinite sums is needed; prove the bound on the
core and extend by completion.

For completeness, this graph-form estimate directly proves norm-resolvent at
-1. The variational equation for (A_n+1)^-1 f is coercive in the common form
norm for large n. Subtracting its equation from that for(A+1)^-1 f and testing
against their difference bounds its form norm by δ_n/(1-δ_n)||f||2. Thus their
L2 operator-norm difference tends to0. This implies strong resolvent and Mosco
convergence for this explicitly chosen continuation and scaling. It proves
neither an arbitrary continuation theorem nor a physical event/core map.
Without burn-in the initial law remains different; without a terminal buffer
one sees the QSD endpoint. These are retained hostile regimes.

## 9: full three-amplitude stationarity of the true angular receiver

The numerical `angular_discovery_v1.py` merely proposed a center. The certificate
independently uses the rational center

    x=(209024142080186,243762201222295,304703436195960)/10^16

and the cube |x_i-center_i|≤10^-7. Keep σ=diag(1/18,1/9,1/6), H1=E12+E21,
H2=E13+E31,H3=E23+E32, V=Σx_i Hi, ε=10^-12 and the **actual** nonconstant
field g=(1+B)^-1((cosu1-μcosu1)/2), B=Ψ(A+2973/200)-Ψ(2973/200).
The inherited resolvent bounds give |g|≤1, |Bg|≤2, and λ=Ψ(2973/200)≥1.
The same state's density is σ+V+εgH1. Dividing production by λ gives Y=V+εηH1,
where η=g+Bg/λ has norm at most3. These fields and the reference do not vary
with x. All traces retain the inherited finite block normalization.

Put D=∫Trρ(logρ-logσ), I=∫TrY(logρ-logσ), and G_i=I_i D-I D_i.
A zero of all G_i is a zero of all three derivatives of I/D. At ε=0, the
rational3×3 center is diagonalized in the exact real algebraic field. Spectral
projectors give logA, DlogA and D²logA through first and second divided
differences, evaluated outward in 200-bit intervals. Repeated eigenvalue
indices use the derivative limits of log, not an unstable finite difference.
The saved center, complete Jacobian and rational-preconditioner intervals are
reconstructible in `angular_certificate_v1.py`.

Here are the full error estimates, to make independent review possible. All
matrices in the cube and the ε perturbation have eigenvalues≥m=1/50 and
||V||≤v=1/10. Resolvent differentiation gives

    ||DlogA(H)||≤||H||/m,
    ||D²logA(H,K)||≤||H||||K||/m²,
    ||D³logA(H,K,L)||≤2||H||||K||||L||/m³.

The normalized trace is bounded conservatively by3 times operator norm, and
||logA-logσ||≤10 throughout the cube. Thus D2≤3/m, D3≤3/m²,
I2≤6/m+3v/m², I3≤9/m²+6v/m³. The first-derivative bounds d1,i1 and bounds db,ib
for D,I are obtained from their center intervals plus these Lipschitz estimates.
Every coordinate derivative of the Jacobian J_ij=I_ij D+I_iD_j-I_jD_i-I D_ij
is bounded by

    B3=I3·db+3I2·d1+3i1·D2+ib·D3.

The script uses the resulting 3rB3 variation over the coordinate cube.
For the nonconstant perturbation, the uniform center errors are

    eD=30ε; eI=90ε+3vε/m;
    eD1=3ε/m; eI1=12ε/m+3vε/m²;
    eD2=3ε/m²; eI2=15ε/m²+6vε/m³.

These follow by separating the change of Y (≤3ε) from the change of ρ (≤ε),
and integrating the resolvent identities along the segment. The full six-product
bound on G is I1 eD+eI1(D+eD)+I eD1+eI(D1+eD1). The Jacobian error is

    eI2(db+eD)+I2eD
      +2[eI1(d1+eD1)+i1eD1]+eI(D2+eD2)+ib eD2.

These estimates are uniform in the unknown moments of actual g, so no sampled
moment or substituted constant g enters the proof.

Let C be the exact rational inverse of the midpoint Jacobian. The saved bounds
are ||CG(center)||∞≤1.315e-8 (including ε), and
sup_cube||I-CJ(x)||∞<0.428. Thus center-CG maps the closed radius1e-7 cube
strictly inside itself and is a contraction. Banach's theorem gives exactly one
full three-amplitude zero in this cube. All leading principal minors of the
interval Jacobian box are positive. At the zero J/D² is the symmetric Hessian
of I/D; Sylvester's criterion therefore proves a strict local minimum.
The unperturbed center ratio is about1.962974706453; a wider rigorous interval
for the actual minimum is saved. There is no global or complete-ancilla optimum
claim, and no identification with the separate finite entangled generator.

## 13: positive mixture matches three residues and the physical strip, then fails

This is a genuinely different family from the prior one-scale variable-beta
attempt. Mix two scaled BetaPrime(5/2,1/2) laws. Write z_i=1/θ_i and use their
leading-residue tilted probability w,1-w. The first three time-five residues
require

    E_tilt z=8/9=m,
    E_tilt z²=272/189=m²+v,
    E_tilt z^-5/2=T=2exp(5c0)/sqrtπ.

Set z2=m+v/(m-z1) and w=v/[v+(m-z1)²]. The first two moment equations are exact.
The remaining continuous scalar equation has opposite rigorous signs on the
saved rational interval near z1=0.345395967684, giving an actual root. Define
the ordinary mixture probability p=w z1^-5/2/T; the normalization equation gives
1-p=(1-w)z2^-5/2/T, so both probabilities are positive and sum to1.
The candidate has z2≈2.08307184333 and p≈0.99493069537.

Both positive components have physical Mellin strip -1/2<Re p<5/2. Positivity
retains both endpoint singularities; their first four right poles are simple.
By construction all three leading residues match exactly. Nevertheless the
regular inverse moment is[p z1+(1-p)z2]/3≈0.118068258682, disjoint from the
previously independently certified literal interval[0.09402,0.10060]. The
fourth residue also differs, using the exact C3(5) from the retained Laplace
expansion and the candidate10E_tilt z³. The script saves both disjoint intervals.
This excludes this constructed positive mixture as the whole law. It does not
exclude all positive mixtures, unrestricted Fox-H constructions, or even assert
global uniqueness of this normalization solution.

## 41: unique compactified minimizer and quantitative finite-support cost

Retain the exact source objective, its three c values(1/3,2/3,4/3), and the same
omitted constant. Theory394's independently reviewed boundary localization is a
necessary input: every compactified global minimizer lies on v=1, away from
one-atom intersections. Replaying that localization earns no new effort credit.
On this boundary let d_i=1+(c_i-1)u and

    a_i=φ_ci(u)-1/c_i=-(1-u)/(c_i d_i), b_i=1/c_i-y_i.
    F(w,u)=A(u)w²+2B(u)w+C,
    A=ΣL_i a_i²>0, B=ΣL_i a_i b_i<0.

The stationary weight is w=-B/A. Put d=∏d_i,
NA=ΣL_i(d/d_i)²/c_i² and NB=-ΣL_i b_i(d/d_i)/c_i.
Then A=(1-u)²NA/d², B=(1-u)NB/d and the minimized expression is C-NB²/NA.
Its derivative numerator, apart from the nonvanishing factor NB, is the degree5
polynomial N=NB NA'-2NB'NA. Actual L_i,y_i are freshly enclosed by Arb integrals
with explicit positive tails. All six Bernstein coefficients of N on[0,1]
have signs+++++-. Variation1 and opposite endpoint signs prove exactly one root.
NB's Bernstein coefficients are all negative, so it supplies no omitted root.

Rational bisection with outward interval evaluations isolates
u≈0.790000684357672176 and w≈0.776569529576941197; 0<w<1 is certified. Combined
with the previous complete boundary localization, this is the unique global
compactified minimizer, with nonconstant objective≈9.83150773466604e-7. The
finite positive two-atom family still has an unattained infimum.

There is also a new explicit approximation cost. Replacing the infinite atom
by t≥max(s,1) changes each φ_ci by at most1/(c_i²t). Since each unperturbed
residual is bounded by1/c_i+y_i,

    |F_t-F_infty|≤ΣL_i[2(1/c_i+y_i)/(c_i²t)+1/(c_i^4t²)]≤K/t.

The saved outward interval for K is computable from the same literal objective.
Thus t≥K/ε is sufficient. A finite surrogate, a source compact identifiable
parameter space, a Fisher same-copy quantity and an independent-copy KSD remain
different receivers.

## 14,49,64: infinite damped family, strict beta checker, and near-pole service

Let c_n=1/2+1/(n+2), and h_n(x)=2^-n/2 exp(-c_nx)(x-κ(c_n)). These are genuine
features of the original time-five Thorin law, whose undamped first moment is
infinite. Since κ(c)≤(5/2)/c and xe^-cx≤1/(ec), |h_n|≤2^-n/2(2/e+5).
Consequently K(x,y)=Σh_n(x)h_n(y) converges uniformly and is bounded positive
definite. Its same-copy Gram operator is positive trace-class, with trace at
most2(2/e+5)². Distinct exponentials times affine factors are linearly independent
on(0,∞): remove the slowest-decaying exponential successively. Since the actual
law has positive density, every finite principal Gram is positive definite,
so this is an infinite-rank family. Four fresh rational damping parameters are
independently checked by actual Arb Gram minors. The uniform positive damping
permits the shifted Thorin integrations and all ℓ2 sums; it does not extend to
c↓0. The source's extra first-Thorin-moment hypothesis is not asserted.

The new exact `beta_ratio_service_v1.py` consumes labelled independent Gamma
primitives A,B, their ratio A/(A+B) and their *same* total A+B. The Jacobian T
factors the density into Beta(a,b) and Gamma(a+b). For nonnegative integer powers,
the exact beta recurrence verifies both integration-by-parts and size-bias
routes. The service accepts positive rational a,b≤100 and powers0..32, rejects
changed denominator/total dependency, singular negative powers, booleans,
duplicate keys and oversized input. The two changed valid cases and four
mathematical/schema hostiles are saved. This is one family, not many independent
training examples. Root owns actual held-out policy evaluation and admission.
The Gamma/beta source mechanism is pinned at arXiv2609.27752; arbitrary physical
primitive availability is not inferred from the Jacobian.

For the already admitted triangular trace service, new rational inputs approach
the leading real pole from both sides for classical(b,d)=(2,1) and matrix(4,3).
The exact residue at t0=log b/log4 is(d/b)exp(-c0t0)/log4. Only n=0 is singular;
all other triangular terms are locally analytic by the preceding normally
convergent representation. Four requested-width near-pole values are executed
within the unchanged strict budget, with scaled traces and residue differences.
The service is not relabelled native, not extended to unbudgeted inputs, and
not treated as a probability-law or geometric-state identification.

## 10,34: an actual L2 correspondence Riesz map and a Fisher defect

Keep p_i=P_(h²)1_cell_i, positive smooth with sum1. For
K_h=⊕L2(M,p_i dμ), U_h=diag(sqrt p_i) is unitary to ordinary de Rham modules.
Define ∇_h=U_h^-1 dU_h and A_h=∇_h*∇_h. Its exact graph domain is U_h^-1H1;
R_h=∇_h A_h^-1/2 is an L2 partial isometry on ker(A_h)^perp, with norm1 for
every h. The adjoint is in that order A_h^-1/2∇_h*. This supplies an ordered L2
construction; it does not borrow the source Lp reverse estimate, which needs an
actual algebra inclusion, modular compatibility and conditional expectation.

The original scalar embedding Vf=(f)_i has

    ||∇_hVf||²=||df||²+(1/4)∫|f|² Σ_i |dp_i|²/p_i dμ.

The cross term vanishes because Σdp_i=0. Unless all probabilities are constant,
the extra term is positive on f=1. Thus the original scalar constant kernel does
not intertwine with this transported correspondence Laplacian. The previously
proved sector constant10^10 remains an input; it cannot erase this exact
potential or supply an original E81 map.

## 11: a finite excursion-local clock origin, with unequal upper/lower laws

For the normalized lower entrance with generator dzz+2/z dz, let τ_a be its
first hit of a∈(0,3). Define C_a(t)=∫_(τ_a)^t Z_u^-2du, oriented for earlier t.
Continuity and strict positivity make it finite for each t>0; the prior
infinite-origin proof gives C_a(t)→-∞ at0. After clock0, logZ is Brownian motion
with variance2 and drift1, killed at log3, by Ito and time change. The negative
clock part is the actual pre-τ_a excursion; no independent two-sided increment
law is assumed. Its remaining clock Laplace transform is

    E_a[e^-qS3]=(a/3)^((-1+sqrt(1+4q))/2).

Solve the bounded Euler ODE and stop before0 and3 to verify it; nine rational
q=n(n+1),a instances are exact polynomial checks. The upper h=3-z transform
has log-clock drift -1-2z/(3-z), avoids3, and therefore cannot have this law.
This removes one clock-origin ambiguity on the declared entrance, while the
original physical event and its initialized labels remain missing.

## 12,59,62: locality obstruction has a precise target; grade remains retained

A scalar bounded projection p∈H1(M) on a connected positive-metric manifold
satisfies dp=d(p²)=2p dp, so dp=0 and p is constant. Nontrivial Cantor cylinders
have finite Haar energy. Thus an injective multiplicative map that sends them,
or the actual AF diagonal projections, into the **scalar strongly local H1**
core cannot exist. This is a concrete obstruction to one original smooth-core
adapter. It says nothing against matrix-valued smooth modules, nonmultiplicative
correspondences or a changed nonlocal core; root's new AF martingale generator
is not affected. Egrade and Enew remain distinct, and the complete PF state
remains nontracial.

The full fixed-metric Heisenberg seam spectrum also retains a quantitative
separator: charged eigenvalues2π|m|(2k+1)+4π²m² with multiplicity|m| have counting
orderλ^(3/2), by summing k up toO(λ/m) over m up toO(sqrtλ), with a matching
rectangular lower block. The quarter-Cantor hierarchy16^k of multiplicity2^(k-1)
has counting orderλ^1/4. A full unitary single-clock identification of these
pre-subordination generators therefore fails. This is compatible with the
actual anisotropic degree81 cover9Ah+81Av. No source pseudo-Riemannian heat
transfer or source curvature/Robin hypothesis is imported.

## 35,45: nonfactorizing quantum cusp and a different NPT family

Choose R(x)=U(x)R0U(x)* with R0=(I9/9+|Ω><Ω|)/2, a nonconstant smooth local
unitary U=exp(iεf(x)diag(1,0,-1))⊗Id, and the actual smooth cosine
coordinate f as its parameter. The exact commutator has(0,8)entry1/3.
At phaseπ the relative matrix entropy is(4/9)log10; with scalarsa=2,b=3
the full Jeffreys expression islog(3/2)+(20/9)log10, checked algebraically.
The matrices are faithful, have common floor1/18, and remain NPT under these
local unitaries. Unless the chosen Hermitian generator commutes with R0,
g(x)R(x) is genuinely spatially nonfactorizing. For a,b>0 and trace-one R,S,

    Tr[(aR-bS)(log(aR)-log(bS))]
      =(a-b)(loga-logb)+aD(R||S)+bD(S||R).

The logarithm of the positive scalar separates from the matrix logarithm; expand
all four terms to prove the identity. Relative entropy is bounded by
||R-S||HS²/(2m) on the common spectral-floor segment, using the Hessian integral
of Tr XlogX. Smoothness gives a squared-distance bound. The heat second moment
on the compact smooth receiver is O(min(t,1)); the Bernstein measure integrates
min(t,1). Thus the **additional initial** noncommutative jump production is
bounded by a constant times ∫g, uniformly over the original cusp caps. The
finite pinching production is also bounded byC∫g. Entropy itself is the scalar
cusp entropy plus D(R0||I9/9), so its tail control is unchanged.

This is the new uniform extra-production estimate requested by the source lane.
We deliberately retain the exact evolved-domain/integrated-identity question:
the full semigroup evolution need not preserve the displayed gR(x) form. An
initial decomposition alone does not identify all later-time production or
remove a hypothetical limiting defect. The original deck form is still absent.

Separately, a new genuinely unequal entangled coupling family has three swap
parameters(3/5,7/10,4/5) in M9⊗M3 with the actual three-block pinching and C2
reset at stationary q=2/5. Each 2×2 block has eigenvalues(1±η_ij)/27. Its
partial transpose contains a3×3 weighted adjacency corner with negative
all-ones quadratic value3-2Ση=-6/5, hence NPT. The full fixed expectation is
q_r I27/27 and its243-dimensional algebra is retained. For every such unequal
family, coefficient comparison of the convergent even log series gives
ηlog((1+η)/(1-η))≥2[(1+η)log(1+η)+(1-η)log(1-η)]. Therefore I/D≥2λ≥3.4.
The changed exact case is enclosed numerically; this whole named family cannot
improve the earlier1.9865032 witness. General population/ancilla coupling and
the actual common angular-generator transport remain open.

## 26,27: an actual nonidentity original integral Roos-to-decay chain map

The existing actual transition is T_h=[[0,ξ_h³],[-ξ_h²,0]], with transported
Galois unit actions already supplied. Let P=∏_h Ainf², with product I-adic
topology, and δ_P=1-S its original two-term Roos differential. Let C be uniform
I-adic c0 with the same transitions and the already supplied continuous inverse
H_C=δ_C^-1. Define W_h=3^h. W:P→C is continuous: for a target I^r seminorm,
only finitely many h<r are relevant, since all source coefficients lie in the
integral lattice. It is Galois equivariant because g(3)=3.

The naive use of W in both degrees fails: δ_CW-Wδ_P has row
(W_h-W_(h+1))T_h=-2·3^hT_h. The repaired **actual chain map** is

    F1=W, F0=H_C W δ_P.

Now δ_CF0=F1δ_P identically. Every factor is continuous and equivariant; the
same transported unit recurrence commutes with δ and its unique C-inverse.
The source point-section x_h=(1,0) maps in degree0 to
H_C(3^h(1,ξ_h²)); this really lies in C. Its degree1 image is3^h(1,0).
The script verifies changed finite chain squares and all naive defects.

For the rapid extra scalar index j≥0 use W_(h,j)=3^(h+j²). In the N-th graph
seminorm the exponent is h+j²-Nj, which tends uniformly to infinity outside a
finite set of pairs. This proves product-to-rapid continuity on integral
coefficient arrays, and scalar3^-j commutes with W and the row inverse.
A differential shifting j does not commute: its weight ratio is3^(2j+1).
Unbounded localized source products have no uniform lattice bound and are not
silently included. The target horizontal complex is contractible, so this map
cannot prove equivalence of any surviving source cohomology. The original
solid/completed-tensor and genuine vertical totalization comparisons remain
open; an actual map has now replaced a merely missing-map label.

## 8,30,49,65: actual global shear obstruction and stopping-time joint law

The same local prescribed-force shear now extends globally to[a,b]×S1,
0<a<b<1, by Φ_t(x,y)=(x,y+tV(x) mod1), V=-x²/4+x/2-log(1+x)/2.
It preserves(1+x)dxdy and its prescribed local force/PDE. Periodic y is an
explicitly changed boundary condition; the original boundary/traction and
initialized geometry are not thereby supplied. For a fixed stepτ,
the n-step Bowen metric is bounded by |dy|+(1+n|τ|sup|V'|)|dx|. A grid with
O(n/ε²) points spans the compact cylinder. Hence topological entropy is0.
Approximating any finite measurable partition by compact subsets shows its
metric entropy is at most this topological entropy. Every measurable
probability-preserving factor therefore has entropy0. The Bernoulli4/9 shift
has positive entropy. Thus **no** finite measurable partition of this actual
global shear supplies the claimed iid factor at a constant step. This strictly
extends the prior no-wrap two-horizontal-cell rejection. Other flows, variable
clocks and original initialized events are not excluded.

For the separately supplied changed CDF baker, retain the asymmetric event
U<2/3. The unresolved weighted cylinder at depth n is[l_n,l_n+L_n]; its
conditional undecided mass is(2/3-l_n)/(2/3). Exact recursion now gives the
first48 decision-time tails and a sharp interval for E[T], using the remaining
geometric bound L_N·(5/4)/(2/3). Every accepted stopping cylinder has its original
Bernoulli4/9 tail after affine rescaling. Thus the joint law of(T,stopped word,
post-T bits) factors with the entire iid post-T stream. The script verifies
changed three-bit joint tables for the first12 accepted stopping cylinders;
countable disjoint additivity proves the full infinite statement. This consumes
the source carry-independence hypothesis only **after** the actual stopping
restart. It preserves the shared A in A/B and A/C. None of this creates a
semiconjugacy to the zero-entropy shear, a native primitive or the original-12
physical clock.

## 52: recover the original graded95 specification and reject a false period adapter

Tracing the original source resolves an ambiguity: Theory348's95 generators
are the graded ranks1+4+6+84 of the retained3-skeleton. They are not a previously
supplied list of95 scalar functions or one-forms. The exact basis/duals are in
`apoly/theory348_integral.py`; the full integral period adapter is still a real
geometric construction obligation. This clarification is additive and does
not weaken any original completion test.

The present computation consumes all84 actual retained top basis columns and
projects them to the completed4-torus. Exactly80 B_v boundaries map to0 and
four coordinate tori survive. The differential-form consequence is exact: any
closed3-form on a smooth realization extending across the completed4cells has
∫_(B_v)ω=∫_(e_v)dω=0. Such a natural smooth closed-form adapter has top rank4
and total degree0..3 rank15, losing80 of the95 graded generators. A geometry
retaining those holes, a relative complex, currents or singular data is required
if the original markings must all survive.

The previous declared95-section model is not such a producer. For α_j=X^j dW,
dα_j=jX^(j-1)dX∧dW, so the closed span has dimension1 and its only class dW is
exact on the product box. Its95-dimensional global Gram is correct but has
zero cohomological image. This gives a concrete guarded rejection and a better
successor: construct the **graded**95 period/density adapter on a carrier that
preserves the80 retained top holes. Root's preserved85 top marked chains and
all original integral columns remain independent required data.

## Producer-sensitive revisit of 8,49,65: original event residual and retained information

The completed integral-history producer supplies an actual registered event E
and the finite event-to-initialized-native-state map. Its new physical encoder
uses h, which is independent and uniform on[-1,1] conditional on the original
z,u cylinder E. Its 36 matching native executions and 15 tail rejections are
pinned inherited executions, not fresh independent trials or analytic credit.

Set H=(h+1)/2, K=floor(36H), R=36H-K. Endpoints form a null set. For every
k in{0,...,35} and interval J in[0,1],
P(K=k,R in J | E)=|J|/36. Thus the initialized graph pair
(floor(K/6),K mod6) and R have the product of the uniform36 law and Lebesgue
measure. Split each residual interval into a left piece of length4/9 labelled1
and a right piece of length5/9 labelled0. Iteration gives iid Bernoulli4/9
digits. The new exact computation tests all36 times8 depth-three cylinders
in the actual h coordinate, including their endpoints and conditional masses.
Cylinder additivity proves the full product law, independent of both supplied
finite macro profiles.

Three disjoint subsequences give independent biased product spaces. Their
weighted distribution coordinates are independent uniforms, which inverse
Gamma distribution functions send to shapes3/5,11/4,13/5. The same first
variable A is retained in both A/B and A/C. This implements the independent
primitive hypothesis on the actual source coordinate; the literal Thorin
feature law and stopped changed-baker law remain separately labelled.

There is a sharp information guard: the existing finite initializer records
only K, so its image contains only36 initialized states. No deterministic
observable of that finite image can recover diffuse R. The result therefore
requires explicitly retaining R in the measurable source lift. It provides
no native continuum serializer, no access port with certified physical times,
and no smooth-force time semiconjugacy. The original static registered event
map is now supplied; the remaining defect is retained information and timed
access. The wrapped-shear fixed-step zero-entropy obstruction still applies.
