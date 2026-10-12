# Independent skeptical review of Theory389 analytic and retained scale packets

This advisory reviews all 18 analytic and 10 root mathematical records. It does
not register a rule or promote an atlas claim. The primary packet baseline is
c430cd308d4c16f3dad60f241aeed6dc80d646c6; the review records current dependency
hashes separately. Source mirrors were read only. The strong conclusions below
are independently reconstructed mathematics; finite checks, source statements,
and Lean kernels retain separate authority. No broad parent closes.

## Native interval admission decision

The three constructors and one interface are mathematically justified as a
**partial, guarded enclosure construction**, conditional on the integration
requirements in `native-admission-conditions-v1.json`. The unchanged candidate
is not itself a satisfactory global route: its guards raise `ValueError`, whereas
the native engine catches `GuardError`/`CategoryGuard`; its diagnostic wrapper
also computes a final reciprocal after a two-checker engine stop. These are
integration defects, not a counterexample to the enclosure theorem.

Here is an independent derivation of the inherited Euler bound. Define
G_n(z)=n^z n!/[z(z+1)...(z+n)] for z>0. The beta integral gives
G_n(z)=integral_0^n u^(z-1)(1-u/n)^n du <= Gamma(z). Also

    log(Gamma(z)/G_n(z))
      = integral_0^z [digamma(n+1+t)-log n] dt
      <= integral_0^z log(1+(1+t)/n) dt
      <= (z+z^2/2)/n.

The first inequality uses digamma(x)<=log x, which follows from Jensen applied
to log under the Gamma(x,1) law. Thus the bound works at z=a+b up to 8, as well
as at a,b up to 4. Writing G_n(z)=n^z F_n(z), cancellation of n powers is exact.
The beta ratio is bracketed by F_n(a)F_n(b)/F_n(a+b) multiplied respectively by
exp(-delta(a+b)) and exp(delta(a)+delta(b)). A positive reciprocal gives the
Dirichlet normalizer Gamma(a+b)/(Gamma(a)Gamma(b)).

Every primitive uses exact rational endpoints. MPFI encloses the corresponding
real operation; floor/ceiling onto the declared grid widens it. Induction on the
executed expression therefore preserves containment. Shared subexpressions do
not invalidate interval arithmetic; any lost dependence only widens the result.
Literal arity, equal precision, endpoint order, grid membership, positive-log,
and zero-free divisor conditions are essential. The rounded primitive is an
explicit discrete primitive, not an analytic exp/log expression.

`native_review_v1.py` reconstructs every arithmetic node independently with
rational operations and Arb384 exponentials. It confirms 2334 nodes and exactly
three native checker actions at the requested (3/521,5/7,192,192), plus 990 nodes
for changed (2/313,7/11,80,128). Both contain independent Arb384 Gamma ratios.
With budget two, the actual engine returns no terminal value and retains the
factors and beta partial. Forged raw factor/beta objects are rejected. Direct
calls to `reciprocal` accept a forged tagged intermediate, so producer provenance
is indispensable; a tag or receipt digest by itself is not a proof.

Positive shape below the dyadic grid can round to an interval containing zero
and be rejected. Positivity of the exact input therefore does not promise
successful finite execution. The operation guard 20n+100 dominates the actual
12n+30 arithmetic nodes; checker budget and arithmetic-node budget are distinct.

## Cantor, original clock, and actual algebra

Weighted conditional expectations are orthogonal in the product-state Gram
matrix, not generally in counting measure. Conditional suffix summation proves
E_jE_k=E_min(j,k), so the detail projections are orthogonal of ranks 2^(k-1).
The telescoping heat mixture is positive, unital and state preserving. The
operator and form domains have respectively weights 16^(2k) and 16^k. Cylinders
are a core by spectral truncation. Norm convergence of positive-time heat must
not be transferred to E_N -> I at time zero, which is only strong convergence.
Fresh exact checks at p=2/7 and 4/9 confirm the state distinction.

For M_(2^N)=M_d tensor M_e, d=2^k,e=2^(N-k), the expectation is
Id_d tensor (Tr_e/e times I_e). Its Choi matrix is the tensor of the rank-one
identity-channel Choi matrix, eigenvalue d, and I_(e^2)/e. Hence its nonzero
eigenvalue is d/e with multiplicity e^2. Detail dimensions are 3*4^(k-1).
The Hilbert-space trace and normalized algebra trace must stay distinct.

An actual unital representation of M81 on C^(2^N) decomposes into copies of its
81-dimensional irreducible representation, so 81 must divide 2^N. This excludes
finite unital star embeddings, not CP maps or an infinite diffuse realization.
A fair finite binary partition cannot have cell mass 1/81. At p=4/9, every atom
over denominator 9^N has numerator 4^k5^(N-k); only one is odd, while all 81
putative mass-1/81 cells require odd numerator 9^(N-2). This proves the stated
finite weighted partition obstruction as well.

For the Pearson–Bellissard comparison, reconstruct the choice form by averaging
(f(x)-f(y))(g(x)-g(y)) over opposite children of every vertex. With uniform
measure and quarter metric, a depth-d vertex has coefficient 8^d at s=1/2.
The direct depth-three calculation gives eigenvalues 0,4,66,66,1058,1058,1058,1058.
Generally an n-level Haar vector receives
2(sum_(j=0)^(n-2)16^j+2*16^(n-1)), proving
L=(120/31)A_PB+(16/31)(I-E0). The source's triadic metric theorem is not literally
the quarter-metric receiver; this transfer is the displayed new calculation.
The source's counting asymptotic must retain the integer floor: on either
geometric or affine geometric spectrum, two subsequences give distinct limiting
ratios. This rejects only that literal pointwise constant-asymptotic inference.

Mellin integration of the nonconstant heat trace is justified for Re(s)>1/4 by
absolute convergence. Bilateral completion supplies the inversion directly.
Its periodic profile P has coefficient Gamma(1/4+2*pi*i*m/log16)/(2log16), with
the plus sign fixed by the substitution y=j-x. Splitting the bilateral sum
gives A(t)=sum_n (-t)^n16^n/[n!(2*16^n-1)], and its real Taylor remainder is at
most t^(M+1)/(M+1)!. Rotating Euler's Gamma integral yields the stated Fourier
tail because the origin arc vanishes for Re(s)=1/4 and the large arc decays.
Fresh direct bilateral sums at phases 0,1/2,3/8 overlap M=20 Gamma Fourier
enclosures and certify a nonconstant profile. The finite real-slope Fox-H
exclusion follows because finitely many Gamma factors have poles on finitely
many horizontal lines; cancellations cannot create the observed vertical set.
Complex slopes and infinite products remain outside that exclusion.

For the actual logarithmic Psi, exp(-tPsi(16^k)) is a fixed positive constant
times 16^(-tk/2) times a factor bounded above and below away from zero.
The multiplicities give geometric ratios 2*16^(-t/2), or 4*16^(-t/2) in the
matrix tower. This proves the strict thresholds t>1/2 and t>1; at equality the
summands do not tend to zero. A heat trace infinite on an interval of positive
times has no ordinary all-positive-time Mellin integral at any exponent.
Markov semigroup existence for all times is a separate assertion.

## Original angular, domain, entropy, and probability receivers

The angular derivative bound is valid, but its trace estimate deserves the
missing explicit justification: the nuclear norm of d Re(aa*) is at most
2||a||||da||. Consequently |Tr(H^-1 dH)| is bounded by D without an extra
dimension factor. The beta estimate follows from three operator-norm terms and
Cauchy–Schwarz on the trace terms. Spectral variance about the Rayleigh mean is
no greater than the squared residual about 9 divided by ||sin u1||^2. The
positive gap excludes the constant eigenvector, since simultaneous conjugation
proves the test function's exact zero mean. The second-derivative Psi estimate
then gives V/(4g^2). `angular_fourier_review_v1.py` rederives this bound and
uses changed directed quadrature: 2048 cells per octave, lower cutoff 2^-36,
upper cutoff 40. It verifies a strictly positive q=4.955 margin above 3.20e-6.
The separate finite global three-amplitude optimization is not solved.

The same script reconstructs the three metric derivatives with rational Sage
arithmetic before restricting to z2=z3=1. It recovers the proposed denominator
up to a nonzero scalar and independently checks gcd(numerator,denominator)=1.
Its nonmonomial factor has nonzero complex roots. A finite Laurent polynomial
cannot have those poles, so no finite Fourier space containing this cosine is
generator invariant. Infinite spectral systems and weak-star sector estimates
are untouched. Fejer stationarity would force every nonzero Fourier coefficient
of the smooth invariant density to vanish, so raw Fejer cannot preserve the
actual nonconstant volume density.

For the stopped CIR receiver, z=2sqrt(x) changes x*dxx+(3/2)*dx to
dzz+(2/z)*dz. On 0<a<z<b, the z Doob transform of killed Brownian motion gives
(w/z)k_D relative to dw. Solving the two-boundary harmonic equation gives
h=a(b-z)/(z(b-a)); multiplying by h(w)/h(z) leaves (b-w)/(b-z)k_D. The lower
absorbing atom is needed for total mass one. Sending a to zero is a singular
conditioned limit; it is not conditioning Bessel3 on a positive-probability
zero hit. Inverse-radius clock and excursion-entrance obligations survive.

The Robin h=cos(pi(x-1/2)/2) is positive and bounded away from zero on [0,1].
Both outward derivatives equal -alpha h with alpha=pi/2. Multiplication by h
therefore maps the Neumann H^2 domain bijectively to the Robin H^2 domain, and
the product rule yields the stated conjugacy after subtracting pi^2/4. It is
unitary between appropriately normalized weighted L2(h^2 dx) and ordinary L2.
The transformed diffusion preserves h^2dx, not the old unweighted state.

For the original Thorin integral, monotonicity in x brackets each positive
atomic approximation. Near zero, replacing e^-x by 1 and bounding the logarithm
by its endpoint value plus 2log(ell/x) gives the displayed omitted-tail bound.
At infinity monotonicity gives e^-R log(1+3c/(4R^2)). These brackets converge,
but compact Laplace error cannot imply global Mellin error. For the executed
u=5 approximation, total shape exceeds 2, giving the common moment strip
-2<Re(z)<1/2. Each finite approximation still has an exponential far tail.
Independent full Hessian differentiation reproduces the negative determinant;
indeed its ss diagonal entry is already negative. A Gauss–Newton matrix would
miss that curvature. No asymptotic statistical theorem is imported.

Finite-prefix events under the unconditioned or event-conditioned unused 4/9
product bits have odd denominator, hence cannot be fair. Pair rejection has
success probability 40/81, output fairness by equal 01/10 masses, mean input
cost 81/20 and failure (41/81)^J. Countably many disjoint streams prove independent
outputs independently of the fixed initialized event. Their product law supplies
an almost-sure law port, not deterministic physical randomness. The inherited
Gamma rejection producer consumes genuinely disjoint stream labels. The new
finite damped Stein assertion follows directly by differentiating its finite
Laplace product; independent legs center to zero, and the shared-leg square has
the extra positive tilted variance. Repeated deterministic word values are not
independent samples and do not invalidate distinct random coordinates.

For the actual M9 pinching and classical reset, the density-channel adjoints
commute. Each reset entropy derivative equals its rate times the two directed
relative entropies. Conditional Pythagoras plus data processing bounds joint
conditional entropy by the sum of the two single-reset conditional entropies.
This proves the constant min(Psi(3q),r), including every finite ancilla, while
retaining the 27-dimensional pinching algebra. It proves neither optimality nor
the source paper's general primitive-channel theorem. Faithfulness is retained;
an extension by lower semicontinuity is not silently added.

For noncommuting positive jump endpoints A,B>=cI, separate diagonalization gives
Tr((A-B)(log A-log B)) as a sum of scalar divided-log expressions weighted by
nonnegative eigenvector overlaps. The scalar bound is (a-b)^2/c. Integration
with the very same jump kernel yields the stated quadratic comparison, and
finite-energy dominated convergence gives fixed-core small-jump convergence.
The bound is not uniform in the cusp truncation: quadratic N^2 control cannot
be obtained from an N log N entropy estimate. The source regular-core
square-root identity is a separate hypothesis and does not hold by substituting
this nonlocal form.

The marked metric's 1/3 period follows from exp(6pi i theta), but period gluing
can lose marked deck information. Under t=e^-Y, the seam joins Y=0 to Y=infinity.
Reflecting truncation is a changed domain. A derivation (deterministic recorder)
has zero carré by the Leibniz rule, whereas a rank-three diffusion has positive
carré; smooth conjugacy preserves this distinction. Neither a matching event
mass nor a matching metric determinant supplies the absent physical map.

For the Heisenberg cover, delta_n has index n^4 and local metric dilation n.
Pulling back volume multiplies it by n^3 while source volume is n times target
volume, so normalized pullback is an isometry and its adjoint is exactly the
uniform n^-4 fibre sum. This proves TU=I and the conditional expectation UT.
The differential metric identity gives A_source U=n^2 U A_target and the form
identity on the smooth core, extending through the compact self-adjoint domains.
Time and evolving metric parameters must both follow the stated rescaling.
The subgroup is nonnormal: conjugating a horizontal n-step produces a central
n-step, not necessarily an n^2-step. Thus a fictitious global deck-group sum is
excluded. Conditional entropy decomposition requires a pullback reference;
central Hermite mode labels are not identified by the toral frequency rule.
This review accepts positive-density orientation only; the bar-cycle/orientation
claim remains subject to the separate integral review.

## Retained chains, metrics, composition, and sources

For B=(-I,I)^t the prefix expectation chain square is literal. Equal word masses
give refinement adjoint R^t/2 and B*B=2I; the hierarchical operator is extra
structure. The quotient (u,v)->u+v has kernel im B, proving integral H0=Z^(2^N)
and H1=0. Removing detail loses genuine homology. Haar columns are orthogonal
but have norm squared 2^(1-k), not all norm one.

Finest sibling row sums give the integral recurrence
A_N ~ diag(I_(2^(N-1)),2A_(N-1)), proving all Smith multiplicities and determinant
2^(2^N-1). Child indicators give a triangular unimodular anchored basis.
A symmetric integral section would solve 2a=1 and is impossible. Walsh's
Kronecker recurrence gives binomial Smith multiplicities; each character is an
integral sum of Haar details on its deepest active level, so A^-1W is integral.
Fresh depth four reconstruction gives relative index 2^17. Its difference from
Boolean-noise Hamming weight is visible on masks 1 and 1+2^(N-1).

The actual torus boundary defect ranks follow by tensoring the rank-two circle
commutator through the other three circle factors. Historical G is a COCHAIN
metric, so d2*=B3 G and L3=B3^t B3 G+G^-1 B4 B4^t. This differs from putting G
on chains. The rank-two active block has determinant one and inverse exactly
as stated. The changed t=2/9 probe has nonzero actual cochain adjoint and
Laplacian commutators, while t=0 is the reopening guard. Chain commutation plus
metric self-adjointness would imply Hodge commutation; chain commutation alone
does not.

The gasket maps are rechecked independently at coarse level two with last-tie
choice. All entries are integral, both section identities and both boundary
squares hold. Restricting the fine boundary to exact rational kernel bases
independently yields kernel H0=0 and H1=27. More generally the graph counts give
H1 difference 3^(level+1). These are finite graph statements with a specified
tie convention; no arbitrary refinement-level geometric theorem is inferred
from the three tested levels. Detail cannot be discarded as acyclic.

For composed chain sections, every feasible difference lies in the complete
homogeneous tangent V={Z:pZ=0,DZ=Zd}. Positive G and Q make the weighted matrix
inner product positive definite. Orthogonal projection onto V therefore gives
a unique feasible minimizer and the exact gap b^t H^-1 b. This proves basis and
initial-feasible-section independence. Consequently endpoint normalization is
independent of parenthesization only when the endpoint projection, metric and
grading agree. Plain composition is not thereby optimal. The exact three-point
hostile is independently reconstructed: correcting (1,0,0)^t gives
(3/2,-1/2,0)^t and weighted energy gap 1. Positivity is not an output theorem.

Conditional expectation of f proves the KL identity since log(Ef) is measurable
for the retained sigma-algebra. The four-cylinder formula follows by summing
two pairs, and differentiating gives 1/[2(1+a)]. Thus independent quadratic
scale costs cannot model the nonlinear response with a fixed child coefficient.
The carry identity is the entropy chain rule applied twice. Given total sum,
the high-block sum has at most two values; independence is needed for the
source's Ruzsa interpretation, not for that chain rule alone. The 4/9 and
changed 3/8 exact one-bit laws both retain positive conditional carry entropy.

Exact source-hypothesis reads agree with the guarded use: 2609.19299v1 requires
independent finitely supported integer inputs for its block lemma;
2609.24573v1 requires character H0=delta_(chi,1) and acyclicity in positive
degrees; the absolute interval-cylinder has H0=1 for every character and fails
that premise. In 2609.24458v1 the algebraic adjoint is -E T Pi in that order,
while the Lp conclusion additionally uses a state-preserving inclusion and
modular compatibility. The finite coordinate example supplies only the first
mechanism. Lang supplies a carry-free dyadic character setting, not Z2 carry
addition or the new integral lattice. The Schur source supplies a constrained
quadratic mechanism, not this receiver's geometric/PDE conclusion.

The Lean file was rechecked under the pinned Lean environment. All four
theorems compile without sorryAx; the axiom receipts are recorded. They prove
abstract ring projection identities and integer-average obstructions. They do
not formalize Haar matrices, measure, the unbounded generator, or a geometric
receiver. No computational or source statement inherits this formal authority.

Source references checked include [Pearson–Bellissard v2](https://arxiv.org/pdf/0802.1336v2)
and [Lang 1998](https://www.math.uh.edu/~hjm/pdf24(3)/13LANG.pdf); the remaining
source paths and exact pinned slices are recorded in the review manifest.
