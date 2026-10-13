# Theory396 analytic receiver mathematics

Baseline: pushed Theory395 commit `70ebc7bde2de8a7aacf0ea66dffbcc302c32c838`.
This is an advisory packet. Root alone adjudicates atlas/grammar authority.
The 21 tests sequence all 950 assigned bindings, their 257 distinct facets and
17 original parents. Shared proofs are not 950 independent executions. All
original completion predicates and source conditions remain binding. New
mathematics below is separated from necessary inherited inputs and from new
producers supplied by the other lanes. No Lean or native compiler claim is made.

## 52: all graded periods on the actual punctured carrier, with sharp domains

The new integral and geometry producers identify the original three-skeleton
with a strong retract of U=A minus D, where A=E_i squared, periods are 3 and 3i,
and D is the translated set of 81 three-torsion cube centers. Their integral
marks and algebraic/MHS statements are inputs, not analytic discoveries. The
new analytic question is what the residue classes cost in the original metric.

On an oriented punctured Euclidean four-ball, write R=sum x_j partial_j and

    omega_q = q/(2 pi²) r^-4 i_R vol_4.

Its integral on every positively oriented linking three-sphere is q; it is
closed, tangential, and coclosed. Its norm is |q|/(2 pi² r³). Cauchy--Schwarz
on S³_r proves for *every* three-form with that flux

    integral_(S³_r) |omega|² >= q²/(2 pi² r³).

The displayed angular form achieves equality. Thus for the exactly radial
weight r^beta its squared L2 norm near the puncture is precisely

    q²/(2 pi²) integral_0^epsilon r^(beta-3) dr.

A nonzero residue is integrable if and only if beta>2. Any original density
which extends positively and smoothly across the removed point remains
comparable to a constant, so it cannot fix this divergence.

Integrability is not a statement about the compactly supported Hodge core.
For a radial cutoff chi the only singular graph term is

    ||d(chi omega_q)||² = q²/(2 pi²) integral |chi'|² r^(beta-3) dr.

The weighted codifferential of omega_q vanishes because contraction with the
radial weight gradient vanishes; its cutoff codifferential also vanishes.
The minimum cutoff energy between epsilon and R, with endpoint values 0 and 1,
is q²/(2 pi²) divided by integral_epsilon^R r^(3-beta)dr. This follows directly
from Cauchy--Schwarz and is attained by chi' proportional to r^(3-beta).
It tends to zero at the puncture exactly when beta>=4. At beta=4 use a logarithmic
cutoff, whose energy is 1/log(R/epsilon); to make its support transition itself
shrink, choose for example R=sqrt(epsilon). For beta>4 ordinary annular cutoffs
suffice. Their L2 error tends to zero because beta>2.

For necessity, average any proposed compactly supported approximating form over
SO(4). The weighted L2 and graph norms contract under averaging, and the only
invariant three-form is a radial multiple of omega_1. Its coefficient converges
to q on a fixed annulus in the one-dimensional graph norm. The same sharp
capacity inequality prevents its derivative energy tending to zero when
2<beta<4. Thus the residue form is in the maximal d-domain for beta>2, but in
the minimal d-domain, and locally the compactly supported joint d/delta graph
closure, precisely for beta>=4. Smooth compact corrections do not change this
local conclusion. A density multiplier extending smoothly with bounded positive
inverse has bounded logarithmic gradient and adds only an L2-bounded contraction
term; an arbitrary smooth function on U with uncontrolled derivative needs a
separate check.

There are actual global closed representatives. Given rational residues q_p with
sum q_p=0, take disjoint local angular forms with cutoff equal to one near each
puncture. Their sum eta has compactly supported d eta, and integral_U d eta is
minus sum q_p=0. For connected oriented U, integration identifies top compactly
supported de Rham cohomology with R; this can also be proved by transporting
compact four-form mass through a finite set of coordinate tubes. Hence there
is a compactly supported three-form xi with d xi=d eta. Then eta-xi is closed
and has exactly the prescribed residues. The 80 vectors e_p-e_p0 give 80
independent residue classes. Four pulled-back torus three-forms supply the
remaining four top classes. Together with degree ranks 1,4,6 this realizes the
95 graded de Rham period classes on the actual U. This does not identify
reduced weighted L2 cohomology, a Hodge harmonic basis, or an original force map.

For a conformal metric g_a=r^(2a)g and weight r^beta relative to dvol(g_a), the
three-form norm integral has exponent beta-2a-3 and the d-cutoff energy exponent
beta-4a-3. Thus the two conditions become beta-2a>2 and beta-4a>=4. In the complete
cylindrical case a=-1, every beta>0 gives both properties. This is a changed
metric/state, with an explicit finite end normalizer, not the old full density.

## 12,34,59: Gamma and curvature on this new carrier

The flat radial probability weight changes the scalar generator to
L=Delta+beta r^-1 partial_r; its scalar Gamma remains |df|². Its Bakry--Emery
Ricci tensor is

    -Hess(log rho)= beta/r² (2 dr tensor dr - g).

The radial eigenvalue is +beta/r² and the three tangential eigenvalues are
-beta/r². The script independently checks these tensor identities. Every flat
weight beta>2 that makes the residue integrable therefore has unbounded negative
weighted curvature near each puncture. A positive or even finite uniform
curvature lower bound cannot be copied onto it. Scalar energy has a different
threshold: Gamma(log r) integrates like integral r^(beta+1)dr and is finite for
beta>-2. Scalar and three-form domains cannot be interchanged.

On the cylindrical end t=-log r, g_c=dt²+g_S³ and weighted measure is
exp(-beta t)dt dvol_S³. Weighted Ricci has radial eigenvalue 0 and angular
values 2. Under u=sqrt(rho)f, the negative end generator becomes
-d_tt+Delta_S³+beta²/4. The end potential alone gives no global gap: the compact
part and matching conditions still matter. Weighted Neumann transforms into
partial_n u-(partial_n log rho)u/2=0, retaining the outward-normal sign. These
are new exact receiver computations with direct source guards: the mirrored
Lorentzian Heisenberg Ricci formula is not a positive elliptic heat formula;
the Robin source needs a fixed family and an isolated eigenbranch; the closed
three-manifold heat-curvature source cannot be applied to this punctured
four-manifold or to an uncontrolled collapsing end.

## 10: remove the Fisher defect, then test the order structure

For the actual positive heat-partition probabilities p_i, put s_i=sqrt(p_i).
In the unweighted vector module define the skew-adjoint connection one-form

    A=s ds* - ds s*,    nabla=d+A.

Since s*s=1 and ds*s=0, A s=-ds and nabla s=0. Also nabla(ss*)=0, so the line
bundle generated by s and its orthogonal complement are parallel and reducing.
Consequently nabla(sf)=s df, and compression of nabla* nabla to this line is
exactly the original scalar Laplacian, including its constant kernel. Conjugate
by the old unitary diag(sqrt p_i) to obtain the connection on the original
weighted direct-sum Hilbert module. The script checks the identities on a
nontrivial rational three-component tangent and in actual dimension 81.
This is an explicit correction, not a repeated statement of the Fisher defect.

The correction does not preserve the original coordinatewise positive cone.
For two components s=(cos theta,sin theta) with nonconstant theta in (0,pi/2),
parallel transport is rotation by theta(x)-theta(y). One of its off-diagonal
entries is negative whenever those angles differ. A positive heat kernel
localized in such a pair of small neighborhoods gives a negative component
when applied to a nonnegative one-component input. Thus this connection heat
operator is not generally positive in the original direct-sum order, and does
not provide the source's ordered Lp/CP return. Nor does merely subtracting the
scalar Fisher potential from the old transported module Laplacian work: its
quadratic form is then negative on a nonzero old parallel section supported
where that potential is positive.

## 12,34,59,62: a genuine finite geometric matrix extension

Let the original scalar geometric state be mu, let B=M81 with its declared
balanced-tail state or finite PF density D, and retain an actual state-preserving
AF expectation and generator on B. Choose the original smooth cosine coordinate
f and W(x)=diag(exp(i k_j f(x))), k_j=j modulo 7. On
N=L-infinity(M,mu) tensor B use state integral tr(D W*XW)dmu and maps

    J(B)=WBW*,
    P(X)=integral W*XW dmu,
    E_N(X)=W E_AF(W*XW)W*.

These are respectively a unital injective star homomorphism, a state-preserving
UCP left inverse, and the transported conditional expectation. Define

    delta X=dX+[-dW W*,X],
    L_N=AdW (A_geom tensor 1+1 tensor L_AF) AdW*.

The ordinary derivative of J(E_ij) is i(k_i-k_j)df J(E_ij); its covariant
one is zero. The script checks four changed pairs including index 80. On the
actual domain AdW(Dom A_geom tensor B), L_N J=J L_AF and E_N J=J E_AF. The
scalar fI corner retains the original A_geom and Gamma. In the Heisenberg
comparison use the actual anisotropic 9 A_h+81 A_v in place of A_geom; the
same unitary construction preserves that exact operator and its graph domain.
The product scalar/internal semigroup is CP, and unitary transport preserves CP.
Unlike the preceding vector connection, this is an algebra order construction.

It is a *changed matrix-valued extension* of the original geometry. It is not
a representation into the original scalar algebra, a Hilbert-trace identity,
an infinite AF embedding into fixed rank 81, or a physical force realization.
Unbounded matrix sizes require an increasing-rank or infinite module. For the
new surprise copy factor, use rank 81 times 6 and the actual PF prefix density
tensor tr_6. The transported mode J(e_ab tensor E_03) retains eigenvalue 3^-n
under (ARA)^n and squared norm rho_prefix[b,b] 9^-n/6. The geometric extension
therefore preserves the newly discovered memory mode rather than erasing it.

There is also a reusable sector estimate on the actual infinite martingale
module. For increasing lambda_n with lambda_0=0 and compatible UCP E_n,

    T_z=sum_n (exp(-z lambda_n)-exp(-z lambda_(n+1))) E_n.

The sum of coefficient absolute values is bounded by
integral_0^infinity |z| exp(-Re(z)u)du=sec(arg z). This holds at every matrix
amplification and by normal limits. Combining it with the inherited geometric
complex heat-kernel L1 bound gives C_theta sec(theta) on the product module.
The weak-star core and contour estimates are thus on a specified receiver,
without a finite Fourier invariant-core assumption. The source's special
Fock inclusion, modular hypotheses and ordered Riesz factors are still not
automatically furnished by this general module.

## 13: four residues and a regular value do not determine the whole law

The new family has three positive scaled BetaPrime(5/2,1/2) components. Put
z_i=1/theta_i and use leading-residue tilted weights w_i. The exact targets are

    sum w_i=1,
    E_w z=8/9,
    E_w z²=272/189,
    E_w z³=23680/5103,
    E_w z^(-5/2)=T=2 exp(5c0)/sqrt(pi),
    E_w z^(-3/2)=3 T p1.

Here p1 is the actual original regular inverse moment; its inherited rigorous
interval is a necessary input. Ordinary mixture weights are
pi_i=w_i z_i^(-5/2)/T, so the fifth equation makes them positive and normalized.
The six equations therefore match the first four actual right Mellin residues,
the original value at p=1 and the full physical strip (-1/2,5/2).

The five unknowns are z1,z2,z3,w1,w2 with w3=1-w1-w2. Each of 800 closed cells
covering the inherited p1 interval has a rational center and coordinate radius
box. The script evaluates the exact Jacobian of the five moment equations by
outward intervals, takes a rational midpoint inverse C and proves the weighted
sup-norm contraction bound ||I-CJ||<1/2. Each radius is greater than twice the
corresponding bound on C F(center), uniformly for *every* p1 in its parameter
cell. Thus x -> x-CF(x) maps the positive box into itself and is a contraction.
Banach supplies a positive solution for the actual p1, not merely a numerical
fit to a midpoint. The discovery runs remain separately labelled numerical.

A fifth residue independently rejects every solution in these boxes. Its
required tilted fourth moment is 14279168/505197, whereas the union of certified
candidate fourth-moment intervals lies strictly below it. The files preserve all
800 boxes and their actual rational bounds. Finite positive beta-prime mixtures
have simple poles on both endpoint progressions; the literal far-pole logarithmic
structure remains another whole-law guard. This new family is not a global
no-go for positive mixtures or Fox-H laws. The next step is a richer moment
family or a proof of a moment-cone obstruction, with another regular Mellin
point, full pole multiplicities and physical positivity retained.

## 41: the source objective is minimized over every compactified atom law

Consume the independently certified395 pair (u0,w0), where the second atom
is u=1 (infinite physical support). Set phi_i(u)=u/[1+(c_i-1)u], with the same
c_i=1/3,2/3,4/3 and actual source weights L_i and targets y_i. Let
v_i=w0 phi_i(u0)+(1-w0)phi_i(1), r_i=v_i-y_i, and

    g(u)=sum_i L_i r_i (phi_i(u)-v_i).

The old stationary equations imply g(u0)=g(1)=0 and g'(u0)=0. Indeed weight
stationarity equates the two values, and their w0-weighted average is zero.
Let D(u)=product_i [1+(c_i-1)u], which is positive on [0,1]. The numerator of
g has degree at most three, so exactly

    D(u) g(u)=C (u-u0)²(u-1).

A fresh rigorous evaluation gives g(0)>0, hence C=-g(0)/u0²<0. Therefore
all g(u)>=0, with zeros exactly u0 and 1. For any probability law nu of atoms
on [0,1], finite or not, expand the squared norm to obtain

    F(v_nu)-F(v)=2 integral g dnu + ||v_nu-v||_L² >=0.

Equality forces support in {u0,1}, and distinct atom vectors force the original
weight. This proves a unique global optimizer over *all* compactified positive
atom distributions for this literal three-observer objective. Every law on
finite positive physical supports still fails to attain it. This closes only
that enlarged objective subproblem, not the original law-identification or
Fisher/Stein parameter problem.

Derivative tails are explicit. For physical atom s, phi=s/(1+cs), and for k>=1
its kth derivative is (-1)^(k+1) k! c^(k-1)/(1+cs)^(k+1). Since c>=1/3,
all derivative orders have uniform polynomial decay; colliding atoms and
vanishing weights still obstruct parameter identifiability. The source's
compact identifiable parameter-space theorem is therefore not asserted for
the unrestricted moving-support chart.

## 14,49: decreasing damping, exact trace threshold, and dependency guards

On the actual time-five Thorin law put c_n=1/(n+1) and
h_n(x)=2^(-n/2) exp(-c_n x)(x-kappa(c_n)). The finite Thorin mass is 5/2,
so kappa(c)<=5/(2c). Hence

    |exp(-cx)(x-kappa(c))| <= (1/e+5/2)/c,
    sum_n |h_n(x)|² <=12(1/e+5/2)².

The kernel sum h_n(x)h_n(y) converges uniformly and is positive; its same-copy
Gram is positive trace-class and infinite rank. Four new damping values tending
closer to zero have positive outward-enclosed Gram minors. Unlike395, no uniform
lower bound on c is assumed. Damping of each source leg is still performed
before integrating its Thorin variable, so s/(1+cs)<=1/c controls each leg and
both independent-leg integrals. The undamped first moment stays infinite.

There is a sharp trace criterion for polynomially weighted families. Rescaling
the exact kappa and minus-kappa-prime integrals by sqrt(c), dominated convergence
gives

    kappa(c) ~ (5 sqrt(3) pi/8)c^-1/2,
    -kappa'(c) ~ (5 sqrt(3) pi/16)c^-3/2.

For the feature exp(-cx)(x-kappa(c)), its squared L2 norm equals
L(2c)[kappa(2c)²-kappa'(2c)-2kappa(c)kappa(2c)+kappa(c)²]. Only the derivative
term has order c^-3/2. Therefore c_n=(n+1)^-a and squared coefficients
(n+1)^-p give trace class exactly when p>1+3a/2, for a>0. The simpler uniform
pointwise estimate requires p>1+2a and is only sufficient. Equality at the
trace threshold diverges harmonically. None of this makes shared primitive
outputs independent or invokes the source's excluded finite first-Thorin-moment
hypothesis. Public beta-service policy evaluation remains root's lane.

## 9,45: additional angular directions and a true coupled entangled descent

The extra angular script independently diagonalizes the rational395 center.
For the reference-preserving imaginary direction i(E12-E21), both first
variations vanish by real symmetry and the second derivative of I/D is enclosed
near 253.6966368128, strictly positive at that center. Two traceless diagonal
directions have negative derivatives only when their *actual reference*
E(rho)=sigma+tH is changed with them. Their outward intervals are preserved.
These are center calculations, not certificates on the entire old stationary
cube or an improvement with the reference frozen. That distinction is essential;
no actual spatial or ancillary transport is manufactured from a diagonal shift.

The finite entangled receiver has target M9 with three-M3 pinching, M3 ancilla,
and two-population reset with q=2/5. Choose ancillary population probabilities
(3/10,2/5,1/2) and unequal swap couplings (3/5,7/10,4/5). Each population corner
splits into the three true 2-by-2 swap blocks and diagonal singletons. Their
positive determinants are p_i p_j(1-eta_ij²)/27². Partial transpose has a
three-dimensional corner congruent to I minus the weighted adjacency; its
all-ones value is 3-2 sum eta=-6/5, so each corner is NPT.

The perturbation changes population diagonals in opposite directions in the
two reset components and changes the actual ancillary swap entries as well.
Thus E_pin E_pop H=0 and the full fixed reference q_r I27/27, including its
243-dimensional algebra, stays exactly fixed. For L=lambda(I-E_pin)+(I-E_pop),

    d(I/D)=[(Tr LH(log rho-log sigma)+Tr Lrho Dlog_rho(H)) D
               - I Tr H(log rho-log sigma)]/D².

Actual algebraic eigenvalues and outward log divided differences evaluate this
formula on every block. Two saved coupled directions have negative pinching
coefficient and negative total derivative already at lambda=17/10, hence for
all lambda>=17/10. Faithfulness and NPT persist for sufficiently small t by
openness. This supplies the requested improving *direction*, not a global
entropy constant or a proof that this family beats the old numerical witness.
The original angular and this finite pinching/reset generator remain distinct.

## 35: evolved nonfactorizing cusp and removal of an initial defect

Keep rho=gR/Z with the actual scalar critical-log cusp and
R(x)=U(x)(I9/18+Omega/2)U(x)*. In particular R>=mI with m=1/18 and Tr R=1.
The spatial Psi semigroup P_t commutes with the declared finite pinching channel
Phi_t. Its exact evolution is rho_t=P_t(g Phi_t(R))/Z. Writing g_t=P_tg gives
rho_t=g_t R_t/Z, where R_t is a conditional positive average of Phi_t(R(y)).
It has the same relative floor mI and trace one; it need not stay a unitary orbit.

There is enough actual L1 regularity for the positive-time calculation. The
pinned literal Psi differs from (1/2)log(1+cA) by a bounded signed-Levy operator
commuting with A. Thus exp(-tPsi(A)) is a Gamma(shape t/2) subordinate heat
operator times a bounded commuting correction. The original heat semigroup's
L1 sector bound gives ||A^a exp(-uA)||_1<=C_a u^-a. The Gamma integral has finite
negative a-moment for every 0<a<t/2. Hence rho_t and g_t belong to Dom(A^a) on
L1 and to Dom(Psi(A)) on L1 for t>0. This is not a claim of arbitrarily early
L2 or H1 regularity. The literal Levy density is O(1/u) near zero, so
||rho_t-exp(-uA)rho_t||_1<=C u^a justifies absolute small-jump integrals.

Split entropy as H(rho_t)=H(g_t/Z)+Q_t, where

    Q_t=integral (g_t/Z) D(R_t || I9/9).

This conditional matrix entropy decreases under the spatial channel and the
unital pinching channel, by applying data processing to the pair
(rho_t,(g_t/Z)I9/9). More concretely, the density function
F(X)=Tr X log(9X/Tr X) has differential Tr H log(9X/Tr X).
On the convex cone m Tr(X) I<=X<=Tr(X) I this gradient has a uniform operator
bound C_m. Integrating along a segment therefore gives

    |Q(rho)-Q(sigma)| <= C_m ||rho-sigma||_(L1 trace).

Normalized cusp caps have this same cone property. L1 channel contraction
shows their Q_N(t) converge uniformly for all t>=0. Strong L1 continuity of
rho_t also gives Q_t -> Q_0 as t decreases to zero.

On every [delta,T], the positive-time L1 graph domain makes rho_t an absolutely
continuous L1 path. The preceding bounded pointwise gradient gives its entropy
chain rule by pointwise absolute continuity and Fubini; its derivative is
-Tr(Psi(A)rho_t) log R_t, plus the finite pinching term. Absolute small-jump
integrability just proved permits symmetrization. Expanding the matrix logarithm
of aR gives precisely the nonnegative extra production

    a D(R||S)+b D(S||R)

in addition to the scalar Jeffreys term (a-b)(log a-log b), with
a=g_t(x)/Z and b=g_t(y)/Z. The pinching term is its ordinary conditional
Jeffreys production. This identifies the actual evolved term, not the old
initial decomposition. The scalar cusp production identity is a necessary
inherited input, with its own jump rather than diffusion convention.

Finally integral_0^delta quantum_production_N equals Q_N(0)-Q_N(delta).
Its limsup is at most Q_0-Q_delta, since Q_N converges uniformly. That tends
to zero. Thus there is no initial quantum dissipation atom. Combining the
positive-time identity, endpoint Q convergence and inherited scalar identity
proves the full integrated production identity for this nonfactorizing family.
The original deck/form map and an arbitrary matrix LlogL theorem without the
uniform relative floor remain separate obligations. In particular the mirrored
source's scalar truncation lemma gives an inequality under its own regular
hypothesis; it is not itself a proof of the strengthened receiver identity.

## 26,27: the correct localized source and its explicit cohomology loss

The inherited maps were F1=W, F0=H_C W delta_P from the integral product Roos
complex to uniform c0, with W_h=3^h or W_hj=3^(h+j²). They now extend to the
specific localized source union_m 3^-m P, where a whole array has one common
bounded denominator and the topology is the inductive limit of those lattices.
On each lattice all previous decay estimates merely shift their valuation
bounds by m. The actual Galois action fixes the central weights, so equivariance
persists. This is a genuine enlargement beyond integral coefficients.

Set K=H_C W from source degree one to target degree zero. Then

    F0=K delta_P,     F1=delta_C K.

Thus the actual comparison is explicitly chain-nullhomotopic. Every original
compatible compact section x with delta_P x=0 maps exactly to zero, even if a
new geometric producer supplies x. It cannot preserve a nonzero source H0 class;
nonclosed point sections having nonzero images do not change that conclusion.
For a bounded-width vertical complex whose *actual* differential commutes with
S and W, the signed K gives the total nullhomotopy using finite sums. An
unspecified or index-shifting vertical differential is not covered.

The product of individually localized coefficients is larger than this source:
x_h=3^-2h gives W_h x_h=3^-h, which is not uniform c0. The rapid-index shift has
weight ratio 3^(2j+1), so it also fails an undeclared commutation. The fresh
surprise insertion u -> (x,3u0,3u1,...) on c0 retains the parameter x through
u_j=3^j x; its weights are in the transition, whereas ours are in a nullhomotopic
comparison. This exact difference explains why decay alone cannot transfer the
source intersection theorem. The integral lane's new 71 V² relations and
nonzero cotangent H^-1=R on F4[e]/e10 further require a derived rather than
smooth Omega-only comparison. They are co-consumed producers, not analytic
Witt initiality or a supplied vertical operator.

## 8,11,30,49,65: new retained information, probability denominators, and clocks

The new integral producer executes all 432 three-word inputs, retains the fair
stopping bit in the actual tape, records two or three macro cuts, and verifies
full inverse recovery. The analytic consumer checks every source h-bin mass
and each of the 36 conditional graph-pair fibres. Each such fibre now has
12 equiprobable native states: six third graphs times two stop values. This
positively supplies a finite native observer and its native macro times.
It must no longer be described by395's missing finite-observer label.

It also has a new exact limitation. A deterministic bit on a twelve-point
uniform fibre has probability k/12. No integer k gives 4/9. Therefore this
particular retained native image cannot produce an independent Bernoulli(4/9)
bit conditional on the original graph pair. Retaining one further ternary
coordinate makes that denominator arithmetically possible; its native compilation
and observation would still need execution. An unused uniform continuum tail is
not retained merely because it exists on the source probability space.

More generally retaining N original biased bits with all positive cylinders,
independently of the graph pair, requires at least 36 times 2^N distinguishable
native states. Exact enumeration at four changed depths verifies this count.
Any deterministic function of a finite retained image has an atomic law and
therefore total variation distance one from a diffuse Gamma law, even when
other approximation metrics are small. These facts preserve shared-Gamma
primitive dependencies and all carry/stopping labels rather than just marginals.
The source carry entropy lemma needs independent integer blocks; the source
Gaussian/Gamma radial representation needs genuinely independent primitives.
Neither premise is created by a list of matching finite values.

There is a new regular-clock obstruction for the anchored entrance. Any C1
observable along a C1 deterministic orbit, after an increasing absolutely
continuous clock with absolutely continuous inverse on compact positive-time
intervals, has bounded variation and quadratic variation zero. The actual
anchored lower-entrance log process has quadratic variation 2s. Therefore an
exact pathwise event-to-excursion intertwiner in that regularity class is
impossible. Measurable digit observables or singular clocks are different
receivers; they are not ruled out. The upper h=3-z entrance stays distinct.

A broader but still bounded recurrent-flow pass concerns weighted-area-preserving
smooth planar flows with a global Morse streamfunction on a compact domain and
compatible boundary. Coarea disintegration places almost every point on a
regular one-dimensional level; each compact component carries a rotation flow.
Critical points are stationary and have zero area for a Morse function. The
invariant absolutely continuous measure is thus a mixture of zero-entropy
components, so its constant-time map has entropy zero. This extends the
specified-shear obstruction within an explicitly declared class. It does not
solve the original prescribed force by choosing a new streamfunction, nor
exclude higher-dimensional, time-dependent or singular constructions.

## 70: cheaper buffers and the actual canonical zeta measure

Keep the exact original killed Q over Q(sqrt1609), its Doob transform P and
stationary pi. A fresh exact ordered-field check strengthens every transition
and initial stationary mass lower bound from 1/10 to 1/4. The same survival
endpoint formula gives relative density error e_n=O(3^-3n) with B=C=3n.
The square-root density multiplier bound is now

    16 e_n² n 4^(4n)/(1-e_n)^3 = O(n (256/729)^n) ->0.

Hence the same core argument proves common closed graph domains after the
natural square-root unitary and norm-resolvent convergence. This replaces the
quadratic buffers by linear ones and includes 28 new exact cylinder checks.
Factoring the density into its first-letter and last-letter factors improves
burn-in further. The first factor changes only at the root and has energy
O(3^-2B_n), independently of n. The terminal factor has the displayed growing
ancestor bound. Thus any B_n tending to infinity, for example ceil(log_3(n+1)),
with C_n=3n suffices. A logarithmic terminal buffer fails this *sufficient bound*;
no universal impossibility of other convergence methods is claimed.

For this actual mass metric, the previously missing canonical zeta measure can
now be identified. Set diameter[w]=mu[w]². The two-choice-point triple has

    zeta(s)=2 sum_(n>=1) sum_(|w|=n) mu[w]^(2s),
    M(q)_ij=P_ij^q,       q=2s.

At q=1, M=P, its right PF vector is 1 and left vector pi. Its simple leading
eigenvalue has derivative sum pi_i P_ij log(P_ij)=-h, with h>0 (a fresh interval
is about 0.608784711743). Positivity of the finite matrix and its analytic
entries supply a local analytic simple eigenprojection. The summed tail has
simple pole 1/[2h(s-1/2)]; the factor two makes residue 1/h.

For a fixed cylinder v the deep descendant sum is
2 mu[v]^(2s) e_last M(2s)^k 1. Its residue is mu[v]/h. Ancestors and finitely
many arbitrary choice points contribute no residue. The normalized residue is
therefore exactly mu[v]. Uniform density of cylinder step functions and
positivity of normalized traces extend this to all continuous functions. Each
survival-prefix law mu_n followed by the same P-tail has the same entropy h;
its finite prefix weights sum to one at q=1 and give normalized residue mu_n.

Thus the chosen stationary/finite-prefix measures really are the canonical
Pearson--Bellissard residue measures for their own mass metrics. This is not
the fixed 16^n hierarchy, the root shifted AF spectrum, the terminal QSD, an
original physical event, or a normalized Hilbert heat-trace state. The metric
choice and exact P-tail continuation remain visible rather than being called
canonical before the choice was made.

## 64 and cross-line authority

Root's new shifted AF continuation and bounded nonreal evaluator are co-consumed
with pinned derivation and probes. Analytic independently checks the compact
majorant, pole residue, removable Pochhammer zero and nonreal noncancellation
arguments, and computes exact rational plus (1/log 6) coefficients of Z(-m)
for m=0,...,4. Those written values do not extend the first service API, which
explicitly rejects removable denominator points. Primary service execution
credit remains with root. The positive half-plane Mellin integral and its
meromorphic continuation remain different assertions; PF state and Hilbert
trace remain different functionals.

Every original parent stays open. The useful successor combines the actual
marked U with a chosen closed weighted domain and full original density/force
comparison; extends the finite matrix module without losing state, anisotropic
core or original observations; advances the whole-law moment family beyond
its fifth-residue failure; implements the newly identified native ternary
information requirement; and supplies actual derived/vertical data for the
localized Roos and Witt comparisons. All source and original guard residuals
are carried in the binding handoff, not replaced by these local examples.

## Final producer-sensitive revisit: the first native biased bit is now supplied

After the twelve-atom obstruction, the integral owner actually executed the
changed base9 selector encoder on all 324 inputs. Each original graph pair now
has nine equally likely selector states; all selector bits are retained in the
38-bit input, both actual native macros run, and the full inverse recovers it.
The analytic consumer checks all 324 interval masses and all 36 fibres.
Declaring output one for selectors 0,1,2,3 gives the required independent
Bernoulli(4/9) bit exactly. This resolves that *one-bit* gap and supersedes the
old absence label. The twelve-atom obstruction remains valid only for its
previous receiver, with its exact reopening history preserved.

The new next question is already substantive. Two independent such bits would
require conditional joint probability 16/81 for (1,1); no subset of the new
nine equally likely retained states has that mass. More generally, N iid biased
bits from M equally likely states force 9^N to divide M, since 4^N/9^N is in
lowest terms. Re-reading the one retained bit gives P(1,1)=4/9, not 16/81.
The remaining source residual R'=9R-floor(9R) is independent uniform data, but
must be retained by another actual native input to count as available. The
successor therefore names an actual two-selector encoder and its full joint
law, alongside the unchanged original physical first-passage/force clock and
infinite-stream obligations. Native execution credit belongs to integral-history;
this lane owns the receiver-law and denominator adjudication.

## Literal source guard addendum

The new algebraic U has complex tangent rank two. The GL3 third-jet source
therefore still needs an actual rank-three holomorphic/ruled prolongation;
95 graded de Rham generators cannot serve as its tangent rank. Flat translation
charts on U have zero second and third derivatives and do not supply the
original nonlinear ruled overlaps. This is an explicit changed-producer type
comparison, not a rejection of the source's jet theorem.

The new radial weight also gives a direct source14 transposition check.
For v=x/r in real dimension four, div(v)=3/r and div_rho(v)=(3+beta)/r.
The omitted weighted half-divergence would thus be beta/(2r), singular for the
residue-integrable weights. An original smooth prescribed force cannot be
silently substituted for this changed adjoint correction.

Finally the matrix module is not a two-sided approximation of all original
spatial observables. For any nonzero smooth mean-zero f, P(fI)=0 and hence
J P(fI)=0, while P J is exactly identity on the internal finite algebra.
Normalize f by its finite original Lipschitz norm: the L2 return error remains
strictly positive. Increasing internal matrix size alone does not repair this.
The source45 two-sided Lipschitz question therefore needs an increasing spatial
observation, in addition to the new internal CP map.

The canonical-measure definition used above is that of
[Pearson--Bellissard, Sections 7--8](https://arxiv.org/html/0802.1336v2#S7).
The Markov residue and domain calculations here are independent receiver-local
proofs, with the chosen metric and continuation specified explicitly.
