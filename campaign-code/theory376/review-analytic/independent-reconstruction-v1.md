# Independent Theory376 analytic reconstruction

This is an advisory skeptical review of the ten sealed analytic candidates,
their ten pending companions, and the additional retained stochastic chart.
The author advisory hash is
`510e80ede45646f24142b25e31311a7dc56ace059c103303e38b5637d710c34a`;
the author seal hash is
`47cb60c46922ffeb74117cd9b57dbc0a70e907915e9f023ceda62950c5515b18`.
All 49 sealed files were byte-checked. Both append-only qualification files
were consumed as part of the claims. Root alone may change authority.
`automatic_promotions=0`; no native port, Lean theorem, broad parent closure,
or full-source certification is asserted.

The exact receipt comes from a separately authored script, run with
`./campaign-code/theory361/run-python.sh campaign-code/theory376/review-analytic/independent_checks_v1.py`.
The plain system Python lacked SymPy; the documented Sage environment supplied
it. The successful run uses exact rational and symbolic arithmetic, with no
quadrature or random simulation. The written arguments below establish the
infinite-dimensional and analytic steps; finite symbolic checks do not replace
those arguments. Historical results were read only where necessary inputs to
these new claims or their proposed narrow lifecycle changes.

## 1. Whole original-clock scalar CP optimum

Let d=q+1, q=1139, and X_n denote the sum of reduced words of length n.
Counting cancellations gives AX_1=X_2+d and AX_n=X_(n+1)+qX_(n-1)
for n>=2. In the full-group state Phi_r, Phi_r(X_n)=d q^(n-1)r^n
for n>=1. Applying D_r=1+qr²-rA gives expectation 1-r² at n=0 and
zero at every other n. The exact checker separately checks the exceptional
n=1 and symbolic n>=2 calculations. The X_n are a monic polynomial basis,
so Stone-Weierstrass on the full interval [-d,d] proves the signed measure
identity D_r nu_r=(1-r²)nu_0. On x<0, D_r>=1 and hence
nu_r=f_r nu_0, f_r=(1-r²)/(1+qr²-rx). Any extra measure lies at the
positive root qr+1/r and cannot meet the chosen common negative interval.

The inherited reduced adjacency endpoint proof and trace faithfulness imply
positive nu_0 mass in every neighborhood of -2sqrt(q). This is the precise
necessary historical input, together with the all-positive-time word floor.
The optional complementary atom formula is consistent but unnecessary here.
I did not rely on an unverified complementary-series decomposition.

The toral minimum follows from the primary [DLMF theta product](https://dlmf.nist.gov/20.5.E3):
for real 0<a<1 every factor is positive and increasing in cos(2pi theta).
Thus theta=1/2 minimizes the one-coordinate heat density and the simultaneous
four-coordinate antipode minimizes k_s for every s>0. The minimum is at most
one because the density has normalized Haar integral one. This supplies the
explicit strictness premise added in qualification v1.

On a closed toral neighborhood avoiding zero, periodized Gaussian estimates
bound k_s uniformly for all s>0. On a compact negative x interval, f_r is
jointly continuous for r in [0,1] and bounded by one. Dominated convergence
therefore makes H_u(x,theta)=E[f_exp(-S_u)(x)k_Su(theta)] continuous at the
common negative edge and antipode. A localized square with positive
nu_0 x Haar mass has state/trace ratio tending to
a_u=E[beta(exp(-S_u))k_Su(theta_*)]. Approximation must be in the full
universal norm: reduced-norm approximation would not control Phi_u.

For completeness, the converse CP-to-PD step has no hidden normal-state
assumption. If a coefficient multiplier T is CP, apply its amplification to
[lambda_(g_i^-1 g_j)] and conjugate by diag(lambda_(g_i)); the result is the
scalar coefficient matrix [phi(g_i^-1 g_j)] tensor 1. It is positive.
Applied to Q_u-c tau this gives positivity of Phi_u-c tau on every universal
polynomial square, so the localized ratios force c<=a_u. Conversely, the
known word-floor residual and k_s-minorization tensor to a PD residual with
coefficient beta(exp(-s))k_s(theta_*); averaging over the actual whole clock
keeps it PD. GNS compression on the reduced von Neumann algebra produces a
normal CP multiplier. Thus the lower and upper bounds agree.

The actual clock has S_u>0 almost surely and is finite: its Laplace transform
has limits zero at infinity and one at zero. Therefore 0<a_u<1. Normalized
residual R=(Q_u-a_u tau)/(1-a_u) is unital and trace preserving. For each
finite-tracial ancilla it fixes the reference sigma=rho_N tensor 1 obtained
from that same input marginal. Joint convexity and data processing give
D((Id tensor Q_u)rho||sigma)<=(1-a_u)D(rho||sigma), also with infinite
right-hand side. This establishes a bound, not an optimal entropy ratio or
complete LSI constant, and does not identify sigma with coefficient-fixed B
or E81.

The new bound genuinely sharpens the old positive-event operand: the inherited
estimates give beta(exp(-s))k_s(theta_*)>(3/8)(999/1000)>1/3 for s>=4.
The [4,5] jump event gives P(S_u>=4)>=1-exp(-u c45)>=1-exp(-u c0).
Consequently the new a_u exceeds the old (1/3)(1-exp(-u c0)) for every u>0.
Numerical evaluation of the new expectation is a separate effectiveness task.

## 2. Changed cusp law: construction, derivatives and sharp strip

For the specified bounded-rate Thorin measure U, theta=U((0,B])>0 and
int log(B/b)U(db)<infinity. The low t integral is finite because log t is
integrable at zero. The positive identity

    log(1+lambda/b)-log(1+lambda/B)
      =int_0^infinity (1-exp(-lambda y))(exp(-by)-exp(-By))dy/y

follows either by integrating its lambda derivative with zero constant at
lambda=0 or directly by Tonelli. Hence the law equals an independent
Gamma(u theta,B) plus compound Poisson variable of intensity
Lambda=u int log(B/b)U(db). This is a finite jump count almost surely,
with E[N]=Lambda; it is not a finite deterministic Gamma sum.

The mark construction is correct. Bias U by log(B/b), choose R with density
1/[R log(B/b)] on [b,B], then draw Exp(R). Integrating first R gives
(exp(-by)-exp(-By))/(y log(B/b)); integrating b recovers h. On the low
branch, t/epsilon has density [L0-2log(t/epsilon)]/(L0+2), exactly the
specified mixture of one uniform and a product of two uniforms. The zero
weight endpoint b=B never needs a degenerate log-uniform draw. Primitive
Gamma/Poisson/uniform semantics are ideal probability constructions; finite
random-bit accuracy and native runtime remain pending.

The h bounds follow from h(y)=(u/Lambda)int U(db)int_b^B exp(-Ry)dR:
h<=H0 and |h'|<=H1, including y=0. For n>=1, g*h^n is bounded by H0.
For n=1, differentiating on h rather than g yields g(x)h(0)+g*h'(x).
For n>=2, (h^n)'=h(0)h^(n-1)+h'*h^(n-1), bounded by H0²+H1.
Convolution against the probability density g preserves this bound. These
facts justify the compact derivative tail C_ab eta_K for all A=u theta>0,
even when g itself is singular at zero. The no-jump contribution gives
p_K>=exp(-Lambda)min_[a,b]g=m_ab>0, and elementary division gives the
stated score bound. Conditional normalization of N<=K gives a mixture TV
bound eta_K. Floating evaluations of eta_K are not outward certificates.

At zero, every n>=1 convolution is at most H0 P(G<=x)=O(x^A), so
p(x)~exp(-Lambda)B^A x^(A-1)/Gamma(A). At infinity, the continuous-low
Levy density has a positive y^(-3/2) asymptotic; all atom and reference
corrections decay exponentially. Thus h has precisely p<1/2 positive
moments. The N=1 event proves divergence for p>=1/2, while subadditivity
and E[N]<infinity prove convergence below it. This gives exactly
1-A<Re(z)<3/2 as the physical Mellin absolute-convergence strip. Neither
meromorphic continuation nor comparison in TV with the original unbounded
Thorin-rate clock is supplied.

## 3. Fractional Stein characteristicness and finite-atom hostile

For fixed 0<r<1, the full shifted feature is bounded uniformly over x>=0
for b>=1. The first term has maximum ((1-r)/e)^(1-r), and k<=1/2 bounds
the second by u Gamma(1-r)/2. This includes an atom at x=0 and justifies
all feature expectations against finite signed measures.

The Gamma integral of a^(r-1)exp(-ax), applied separately to the positive
first term and nonnegative jump term, proves phi_(b,r)=I_-^r phi_(.,0).
For the difference mu of two probabilities, set F(a)=int phi_(a,0)dmu.
The bounds F(a)=O(a^-1), F'(a)=O(a^-2) follow from bounded damped powers,
Psi'(a)<=1/(2a), and |Psi''(a)|<=1/(2a²). The absolute beta-integral
composition is valid for F', because int_b^infinity |F'(a)|da is finite:

    I_-^(1-r) (I_-^r F)' = I_-^(1-r) I_-^r F' = -F.

The order of operations is essential. If mu=delta_0-delta_1, then its
Laplace transform tends to one and F(a)~ -u/(2a). Indeed
a Psi'(a)->1/2 by dominated convergence. Hence int F diverges logarithmically;
composing on F before differentiating is invalid for an actual zero-mass
signed difference of probabilities, not only for an arbitrary signed input.

The fractional feature means extend analytically to Re(b)>0: on a smaller
positive half-plane the singularity y^-r is integrable and exponential
damping controls all derivatives. Vanishing on the dense sequence implies
vanishing throughout this half-plane and hence F=0 by the inversion above.
If L_mu is the Laplace transform, F=-L_mu'-u Psi' L_mu, so
L_mu=C exp(-u Psi). Its mass-zero limit at b=0 forces C=0, and Laplace
uniqueness gives mu=0. The countable square-summable feature construction
therefore gives the stated characteristic bounded kernel and geometric tail.
The target zero feature mean follows from the original damped Stein identity
and absolute fractional integration. At r=1 the x=0 jump integral diverges.
No finite feature truncation is characteristic by this argument.

The historical Theory369 section 4 already gives the r=0 continuum result.
The new assertion is the fixed 0<r<1 family. Selected fractional operators
and arbitrary mixtures without a squared envelope are not acquired from it.

For the separately guarded finite atom X~Exp(1), the test f(x)=x^-r exp(-sx)
has first term x f(x), with expectation C=Gamma(2-r)/(1+s)^(2-r).
Its shifted term has exactly the same expectation:

    int_(x,y>0) exp(-x-y) f(x+y) dx dy
      =int_0^infinity exp(-z) z f(z) dz=C.

This calculation is nonnegative Tonelli, finite for 0<r<1 and every s>=0,
including s=0. Applying S on both independent legs yields the four terms
A(x)A(x'), -A(x)B(x'), -B(x)A(x'), B(x)B(x'), each absolutely integrable
with expectation C². The full product therefore has expectation zero.
The old incorrect reweighting has expectation
-r Gamma(1-r)/(1+s)^(2-r), retained as a hostile. The script independently
checks the explicit r=1/2,s=0 hostile value -sqrt(pi)/2. The finite atom and
the original infinite-mean clock remain different laws.

## 4. Entangled unbounded entropy balance

The independent matrix check confirms H=4P_Bell-I has spectrum 3,-1,-1,-1,
system expectation zero, and P_Bell partial transpose spectrum 1/2,1/2,1/2,-1/2.
Thus 1/3<eta<1 gives positive initial densities with genuinely entangled
blocks. Multiplication by a_j=2^j/(zeta(2)j²) preserves each normalized
block state and makes rho,sigma unbounded and outside L2. The scalar
term sum_j v_j log(a_j) diverges, proving infinite absolute entropy.

Relative entropy is instead calculated within each block before summing:
the a_j cancels in log(rho)-log(sigma), giving sum v_j F(z_j). Since
0<=z_j<=eta and F is increasing there, this sum is finite. Whole-clock
functional calculus on the changed direct sum gives rate Psi(exp(j));
integrating the original Levy factor (1-exp(-s exp(j))) recovers exactly
that same rate. Finite-dimensional differentiation gives
F(z_j(T))+int_0^T Psi(exp(j))z_j F'(z_j)dt=F(eta).
All energies are nonnegative, so Tonelli proves the direct-sum equality.

The original exponent has the direct asymptotic
Psi(lambda)=0.5log(lambda)+0.5log(3/4)+gamma+J(3lambda/4),
with 0<J<=4/(3lambda). This follows by splitting the logarithm and using
log(1+t²/z)<=t²/z under exp(-t)dt/2. Thus initial energy behaves as sum 1/j
and diverges, whereas positive-time damping gives finite energy and the
integrated identity stays finite. Replacing tail blocks by sigma preserves
the entire reference and loses at most F(eta)/(zeta(2)J) in entropy and,
separately, in integrated energy. No infinite-minus-infinite subtraction is
used. This is an explicit changed base generator, not a theorem for arbitrary
unbounded states or a comparison map onto original81.

## 5. Conditional contact TV and complete tensor arrays

The new TV proof uses exactly the inherited signed eigenvalues and 2n total
multiplicity. On each copy, the scaled leading mass is the midpoint rule
c4 Delta f_n((j+1/2)Delta), Delta=h^-2. For a decreasing f, each cell
error is bounded by Delta times its oscillation, so their absolute sum
is <=Delta f(0). Summing signs and copies yields
2c4 zeta(3)/(pi^4 h²)=Cinf e_h. The clock correction lies between
exp(-delta_h) and one, giving the extra delta_h Cinf(1+e_h). For positive
finite measures A,B with B-mass C, direct normalization and the triangle
inequality give TV(A/A(1),B/C)<=||A-B||_1/C. This proves the claimed bound.
The reverse kernel conditions nu on each positive-mass cell, so disjointness
of the cells makes its TV difference exactly the discrete TV difference.
The copied integer n marginal and scaled Pareto variable follow from the
exact integral 1/(4pi³n³), checked symbolically. These are normal Markov
maps between diagonal probability algebras. Central mass still vanishes in
the unconditioned full state; no fixed-Hilbert-space normal limit follows.

I reconstructed curvature by the three skew connection matrices G_i and
R_ij=[G_i,G_j]-G_[e_i,e_j]. I checked all Riemann symmetries and the first
Bianchi identity, then propagated tensors using the induced covector
representation on all slots. Every entry of all ten stored Riemann/Ricci
arrays through derivative order four agrees exactly. In particular the
derivative slots are differentiated again; omitting them would change the
second and subsequent derivatives. The a^(m+2) degree follows because each
connection action introduces one factor a. This is a finite constructor
through the declared order, with cost bounded in the finite output size;
it is not a uniform polynomial bound in an unbounded derivative order.
The closed central geodesic length and norm give
ell_min²|Rm|<=8sqrt(11)h^-4. Universal P3/P4 coefficients are still missing
source dependencies; the tensor arrays do not validate them.

## 6. Relative B-Dirac compactness and critical damping

Each flat Fourier mode is a finite free Hilbert B-module. The Dirac blocks
square to 4pi²|n|²I by the Clifford relation, so the two resolvents have
norm (1+4pi²|n|²)^-1/2 and finite-mode truncations converge in norm.
This proves B-compactness, with regular selfadjointness supplied by the
adjointable resolvents and dense finite-support range. It does not imply
ordinary compactness. To remove any possible ambiguity about the finite
number of free generators, take the infinitely many distinct words a^j
in a single free generator. Their coefficients are orthonormal in L2(B).
The functions a^j exp(2pi i theta1)/(2pi) have seminorm one and pairwise
L2 separation sqrt(2)/(2pi). Any B-constant is Fourier-orthogonal to their
difference, so quotient norm separation has the same lower bound. If a
selfadjoint Lipschitz ball is desired, replace each function by its real
part; the separation remains positive. Thus the norm-compactness hostile
is valid in either convention.

At a_c=log(q)/2, the inherited critical L1 state h_c pushed by the normal
whole multiplier gives the new normal coefficient density for every u>0.
Plancherel gives 1+(q+1)/q sum exp(-2u Psi(n)), which converges exactly
when u>1 by the direct logarithmic asymptotic above. For boundedness, the
mixture at r=q^-1/2 exp(-S_u) has density increasing in adjacency x and
edge limit E[(1-q^-1 exp(-2S_u))/(1-exp(-S_u))²]. This is finite exactly
when E[S_u^-2] is finite. The positive Laplace integral for that moment
has tail lambda^(1-u/2), hence converges exactly for u>4; it is harmless
near lambda=0. If the edge expectation diverges, monotone convergence and
positive spectral mass near the edge make the essential supremum infinite.
Normal L1, normal L2 and bounded density therefore have the three claimed
distinct thresholds. This changes the word damping; the original a=0
coefficient-state obstruction remains intact.

## 7. Actual theta transition and weighted transport

The exact script differentiates the map (z,w)->(z,r(z)w) through order
three and substitutes those jets directly into F1,F2. It verifies the
entire inherited M F+L identity for independent formal r,r',r'',r'''.
Substituting the actual Weierstrass r and derivatives therefore yields
the stated overlap formula, with its nonzero c and discriminant guards.
Squaring gives all three quadratic generators; their lower correction
has b-degree <=1 and homogeneous jet weight ten. The exact hostile values
show the lower correction is not dispensable. The cocycle is the ordinary
chain rule with the second L evaluated on the transformed jets, so the
pointwise independent-L symbolic check is valid once this evaluation is
retained. The result is a complete transition for these quadratic generators,
not an independent proof of all-weight invariant generation or of the
entire weight-ten filtered module's global classification.

For the actual positive periodic density mu, v=mu^-1(psi_2,-psi_1,0)
has div(mu v)=0 by commuting mixed derivatives. Compactness gives a
complete flow, invariance of mu, unitality, and a skew transport generator
on the smooth core. The symbolic check leaves mu arbitrary. In the flat
case the (1,1) Lie metric derivative at the origin is 8pi², proving that
conservative flow need not be Killing. Thus no heat intertwining follows;
prescribed force, seam, pressure, initialized observer and E81 maps persist.

## 8. Retained stochastic chart and variance qualification

On N=n, J for (g,y)->(x=g+sum y,y) is triangular with determinant one,
and its inverse is g=x-sum y on x>sum y_i>0 (with the obvious n=0 domain).
The fibre at x is the positive n-simplex sum y_i<x. For the forward map,
J^T J is the pullback of Euclidean target metric to the input coordinates.
If instead one transports Euclidean input metric into the retained
coordinates, the correct matrix is J^-T J^-1. Both have determinant one,
and both are nonidentity for n>=1. A typed result should name this direction.
Appending x gives the graph metric I+11^T on the n+1 input coordinates;
the matrix determinant lemma gives determinant 1+(n+1)=n+2 for every n,
including n=0. The script checks the directed matrices through n=8 as a
hostile control; the rank-one determinant argument proves arbitrary n.

Conditional only on N=n, marginalize b,R marks to obtain the density
g_Gamma(x-sum y) product h(y_i). Conditional on rates R_i, the density
instead is g_Gamma(x-sum y) product R_i exp(-R_i y_i); the full retained
law also keeps the independent mark-mixing distribution. One must integrate
the jump coordinates, and ultimately the count, to obtain the physical
scalar density. Marginalizing rates alone does not lose all jump coordinates.
These are exactly the qualifications made in author v2, with direction
made explicit here.

For B'>=B the total Gamma shape remains u theta and Lambda increases by
u theta log(B'/B), while the same Frullani decomposition proves the same
scalar law. Thus count distribution, graph dimension and graph volume are
representation data, not scalar-law invariants. This is a useful scoped
searchable result if these density and metric qualifications are carried.
No single fixed-dimensional native variety or original operation/history
map is constructed.

## 9. Lifecycle and authority recommendations

I inspected all six original/current incidence records for the three
proposed local lifecycle changes, with literal historical guards preserved
in selected-full-contexts-v1.json, and also read the Theory375 selected root
record and the Theory370 original hostile proof.

The t375 local question explicitly permits integration of beta(s) as the
improvement route and requires the same marginal. Section 1 supplies that
route and a strict improvement of the old event constant, so its narrow
operand may be answered. Its historical next numerical c45 probe is an
alternative proposal, not a stronger completion requirement. Optimal entropy
and complete LSI, the diffuse/native parent, E81 and fixed-B comparisons remain
pending. The two Theory370 duplicate questions specifically demand the actual
finite-mean atom, 0<r<1 and s>=0. Section 3 addresses every one of those
guards, including s=0 and both shifted legs. Their narrow reapplication
operand may be retired without retiring the hostile or their broad parents.

All ten pending companions remain necessary. No blocking mathematical issue
was found in the ten candidates when both qualification files are mandatory.
The optional chart needs the explicit metric direction and corrected density
conditioning stated above. The strongest remaining analytic frontier is
optimal entropy beyond CP reset, actual original receiver/core transport,
and effective original-law/native evaluation. Campaign-wide commitment
coverage, recurrent benchmark/literature lanes and trajectory evaluation are
root responsibilities; this bounded review does not certify their execution.
