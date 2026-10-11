# Theory378 analytic constructions, actual runs, and receiver boundaries

This is advisory receiver-local mathematics. Root adjudication, native atlas
composition, and formal Lean verification are not asserted. The original
clock and the changed positive cusp law retain their distinct Thorin measures.
The six before-search files were executed after the prospective question
freeze and before code construction. The conditional bridge was a manual
hypothesis before retrieval; it is not reported as search's first discovery.
A subsequent exact-source search found the Ewens/paintbox mechanism in the
otherwise distant recursive-tree paper 2609.30135v1, lines3732–3767. Its
partition formula is an input motivation; the Gamma conditional identity
below is reconstructed independently.

## 1. A conditional forward Gamma-reference kernel

Let A>0, 0<B1<B2, Delta=B2-B1. Given an already supplied Gamma(A,B1)
base value G1=g>0 and its separate old jump list, perform:

1. M conditional on g is Poisson(Delta*g).
2. Partition the M labelled marks by the Chinese restaurant rule: after i
   marks, a new block has probability A/(A+i), and an old block of size n
   receives the next mark with probability n/(A+i). Keep order of discovery.
3. Given block sizes n1,...,nk, draw
   (G2,Y1,...,Yk)/g ~ Dirichlet(A,n1,...,nk).
4. Keep every old jump and its marks unchanged. Mark new jumps separately.
   Given Yj=y, a reference-rate mark Rj has density proportional to
   exp(-r*y), B1<=r<=B2. An independent original Thorin mark has law U/theta.

Then G1=G2+sum Yj pathwise. Unconditionally G2~Gamma(A,B2) and the
new jumps form an independent Poisson process with intensity

    A (exp(-B1*y)-exp(-B2*y)) dy/y.

This is an actual conditional direction, not merely an independently generated
coupling later named conditional. It supplies the missing conditional bridge
for each g; reverse coarsening is deterministic. It is not an invertible
operation, because it creates new random marks.

Here is a direct proof, including the partition/Dirichlet input. Start with a
Gamma Poisson cloud on [0,1] times (0,infinity), of intensity
A du exp(-B1*y)dy/y; the first coordinate is a diffuse auxiliary label.
Its total has Laplace transform (B1/(B1+s))^A and hence Gamma(A,B1).
Place a rate-Delta Poisson process on the cloud's total mass: conditional on
all masses, component y gets Poisson(Delta*y) marks independently. Given total
g, their total M is Poisson(Delta*g), and conditional on M the marks sample
components with probabilities y/g. A cloud component remains unhit with
probability exp(-Delta*y). Poisson thinning therefore leaves an independent
Gamma(A,B2) cloud and the displayed finite hit cloud. Its mass is
A log(B2/B1), as required by the earlier reference decomposition.

For completeness, conditional on a specified partition of m marks into k
blocks of sizes n_j, the Poisson factorial-moment identity multiplies each
selected intensity by y_j^n_j. Integrating the unselected cloud total z with
Gamma(A,B1) density, and setting z+sum y_j=g, gives density proportional to
z^(A-1) product y_j^(n_j-1) on that simplex. The exponential factors are
exp(-B1*g) and cancel against the total-density conditioning. The simplex
beta integral then gives

    P(partition pi | g,M=m) = A^k Gamma(A)/Gamma(A+m)
                              product Gamma(n_j),

and normalized masses Dirichlet(A,n1,...,nk). These are independent of g.
This also proves the Chinese-restaurant recursion by taking probability
ratios. It supplies the Gamma/paintbox connection not stated by the tree
paper itself. The rate-mark identity is
(exp(-B1*y)-exp(-B2*y))/y = integral_B1^B2 exp(-r*y)dr.
The original independent U/theta mark then restores the same marked Thorin
intensity as the B2 chart. The old list is not reweighted or regenerated.

Expected auxiliary mark count conditional on g is Delta*g; conditional block
count is at most that mark count. Without conditioning, expected mark count
is Delta*A/B1, while the number of extra jumps has mean A log(B2/B1).
These are different costs. In particular M is not the new-jump count.
The probability of no extra jump given g is exp(-Delta*g), a simple
independent falsifier. For integer A, grouped uniform spacings give the
Dirichlet vector without an unresolved Gamma primitive.

### Executed rational and outward implementation

`analytic_receivers_v1.py --input bridge-input-v1.json` and the changed input
execute this kernel with integer A in1..32, rational g and references,
Delta*g<=64, Poisson cutoff<=256, and explicit output bits. These are
sufficient implementation guards, not mathematical restrictions on the
ideal kernel. The source live receiver is the actual Theory375/376 cusp
measure; A=u*theta is made integer by declaring u=A/theta. Both reference
rates exceed its support; the code requires the convenient sufficient
B1>=1024/3. No identification with the original exp(-t) clock is made.

The Poisson CDF is enclosed by an alternating exp series after range
reduction, with rational arithmetic and outward dyadic rounding. Its finite
categorical error is bounded by (K+1) times the largest cumulative error;
Poisson overflow is a separately reported event with an outward probability.
The CRP uses exact bounded-integer rejection draws. For M<=K, use A+M-1
independent dyadic uniform cuts and group their sorted spacings. Coupled to
ideal uniform cuts rounded downward, each endpoint moves by at most2^-b.
The sum of absolute mass errors is at most2g(k+1)2^-b, and the rounded
masses sum to g exactly. This is an error in a declared continuous observer,
not TV to the continuous conditional mass vector (that TV remains1).

Reference-rate quantiles are enclosed by rational exponential bisection.
For y in[0,g] on the interval of length Delta, the rate density is at least
exp(-Delta*g)/Delta. Its CDF changes by at most
Delta exp(Delta*g)|dy| when y changes: compare the normalized exponential
densities using their likelihood ratio. A deliberately loose valid bound on
the quantile change is Delta^2 exp(2Delta*g)|dy|. Add the uniform-bit
quantile error Delta exp(Delta*g)2^-b and each final bisection radius.
The recorded rate error is the sum of these terms. Large Delta*g can make
this certificate unhelpful; the code reports the number rather than claiming
uniform efficiency.

The actual U/theta submark is also executed. Its low mass and all512 atom
cumulative masses telescope using exp(-t_j); the algebraic t_j are enclosed
by six outward square roots and integer powers. Midpoint cumulative tables
are dyadically rounded with a recorded finite-category TV bound. A selected
low t uses a dyadic uniform with explicit physical-coordinate error; an atom
retains its exact symbolic algebraic rate. This categorical approximation
error is separate from mass/rate errors and Poisson overflow. Existing marks
are opaque retained data and are copied, including their original order.

The CLI uses Python's seeded pseudorandom bit stream for reproducible execution.
Probability bounds are the mathematical contract under independent fair bits;
the seed is not a physical-randomness certificate. Samples are finite rational
outputs, never exact continuous samples. An initial unbounded rational
intermediate growth was stopped and replaced by outward dyadic range
compression before the published successful runs. No failed run is a theorem.

## 2. Source entropy comparison becomes a checker on the original block

The literal original M3 inside the crossed algebra and a literal M3 ancilla
are inherited constructed inputs. On it the original E81 restriction is
pinching in U's Fourier basis, with normalized trace tr/9. Define the
actual normal UCP comparison channel

    T_r = r Id + (1-r)(E81 tensor Id), 0<=r<=1.

This is a declared comparison channel on the actual original algebra. It is
not silently substituted for the full angular Gamma heat. It preserves the
original reference and all original fixed directions.

Source2609.15902v1, Lemma entropy-deficit, lines824–839, asks for positive
trace-preserving T, faithful sigma, T(sigma)=sigma and rho<=C sigma. It gives

 D(rho||sigma)-D(T rho||sigma) >=
 [H_sigma(rho-sigma)-H_sigma(T rho-sigma)]/(2C).

On this actual pinching receiver C=3, sigma=E rho, and T_r rho=sigma+rA.
The following independent proof suffices for our tested family and does not
import every general source theorem. Put rho_s=sigma+sA. Its entropy Hessian
is H_(rho_s)(A,A). Since rho_s<=3sigma, the resolvent order bound and
Tr(A R A R)>=Tr(A S A S) for R>=S>=0 give
H_(rho_s)(A,A)>=H_sigma(A,A)/3. To check the trace inequality expand R=S+D:
the two cross terms are Tr(D A S A)>=0 and the last is
Tr((D^(1/2) A D^(1/2))^2)>=0. Scaling t in the resolvent integral supplies
the factor1/3. Entropy derivative vanishes at s=0, so integrating twice,
first0..s then r..1, gives

    finite entropy defect >= (1-r^2) H_sigma(A,A)/6.

No simultaneous diagonalization is assumed. This proves the source comparison
on a genuine noncommuting family with the same reference.

The first callable family rho_delta=delta I+9(1-delta)|psi><psi| has an
explicit correlated3-dimensional block. Write s=3-2delta, a=9-8delta,
a_r=s+6r(1-delta), c_r=s-3r(1-delta). Then

 D(rho_delta||sigma)=[a log a+2delta log delta-3s log s]/9,
 D(T_r rho_delta||sigma)=[a_r log a_r+2c_r log c_r-3s log s]/9,
 H_sigma(rho_delta-sigma)=6(1-delta)^2/s.

The actual runs delta=1/2,r=2/3 and delta=1/3,r=1/4 pass with positive
outward margin. Their partial-transpose eigenvalues4delta-3 are negative.
This tests entangled states, but those two rho/sigma pairs commute. The
separate `matrix-entropy-defect` mode therefore accepts a real symmetric
positive3 by3 correlated block with unequal diagonals and offdiagonal entries,
embedded in the same literal M3 tensor M3. The other six diagonal coordinates
are chosen to normalize trace. Strict Gershgorin positivity is an executable
sufficient guard. E81 retains the supplied diagonal; an exact nonzero
commutator certifies that the tested reference and density do not commute.

Logarithms are certified using

 log X = 2 sum_(j=0)^(n-1) Z^(2j+1)/(2j+1) + R_n,
 Z=(X-I)(X+I)^-1,
 ||R_n|| <= 2 r^(2n+1)/[(2n+1)(1-r^2)],

where r bounds the spectrum of Z via the actual Gershgorin interval.
All matrix operations and the tail are rational. The BKM offdiagonal weight
is (log sigma_i-log sigma_j)/(sigma_i-sigma_j), with equal-diagonal limit
1/sigma_i. The changed matrix input also passes; an indefinite input and a
non-CP convex coefficient are rejected. This is a reusable bounded checked
instance, not an original full-generator action, optimal entropy constant,
arbitrary state interface or native Source port.

## 3. An actual outward marginal CDF and rounded-law draw

`cusp_cdf_v1.py` executes the earlier positive Volterra recursion for the
actual continuous-low+512-atom changed law, A=1, u=1/theta, B=512. It retains
the low continuum in every bound. With Lambda from the exact positive rate
integral, h(y) is a decreasing positive mixture of exponentials. At y>0 its
atomic part is evaluated with interval exp, while the low part is bounded
between0 and (u/Lambda)*epsilon*B/2. At y=0 its low part is the exact
polynomial integral. This low-part enclosure is conservative but rigorous.

The Gamma base CDF is exactly1-exp(-Bx). For mesh delta=R/N and
F_(n+1)(x)=integral_0^x F_n(x-y)h(y)dy, monotonicity gives on each interval
[jdelta,(j+1)delta] the lower product F_n(x-(j+1)delta)h((j+1)delta)
and upper product F_n(x-jdelta)h(jdelta). The code propagates these sums
using outward integer fixed-point arithmetic. Positive Poisson weights are
interval-enclosed; the omitted count tail is added only to the upper bound.
Thus each output CDF interval contains the full actual changed CDF.

The interval transcendental primitive is mpmath.iv's outward binary interval
arithmetic (the executed version is recorded), not ordinary mpmath quadrature.
Every conversion of its binary endpoints to Fraction is exact. Integer
rectangle sums do not use floating arithmetic. A separately executed rational
exp comparison tests selected interval endpoints against the independent
alternating-series implementation.

The first actual run R=1/32,N=128,K=32,48 fixed-point bits,40 decimal
interval digits,40 sampling bits, tolerance1/1000 stops honestly:
CDF maximum width0.0015729895157 exceeds the request. Its positive Poisson
tail is below1.508e-12. The changed run uses N=512 and an8-bin output table;
the integration mesh and output mesh are deliberately distinct. Both costs,
actual maximum width, categorical error and draw are in the receipts. The
latter is TV to the explicitly clipped/rounded pushforward Q(X), with tail
included in the last bin. It is not TV to the continuous physical law.

This is an implemented bounded-range CDF and rounded-law sampler with an
actual failed tolerance followed by a refined successful tolerance. The
chosen small R clips substantial physical tail; it is not a useful whole
physical-law sampler. A full requested-range/tail/observer optimizer,
adaptive mesh and arbitrary noninteger A remain live producer obligations.
The existing broad marginal-sampler facet remains pending; the new conditional
bridge did not replace that question.

## 4. Quantitative original-to-changed fractional transport

The inherited Gamma-random-measure coupling is used on a new fully rational
receiver: epsilon=2^-20, T=16; subdivide each of24 dyadic annuli into32 equal
intervals, giving768 positive middle atoms with v_j=(3/4)/(a_j b_j).
The original low component is coupled identically. For p=1/2 the explicit
upper bound is

 u sqrt(pi) [ sum_j (exp(-a_j)-exp(-b_j))/2
                      *sqrt(max(v(a_j)-v_j,v_j-v(b_j)))
              +sqrt(3/4)*epsilon/2
              +sqrt(3/4)*exp(-T)/(2T) ].

This follows from the old coupling inequality by replacing each compact
integrand by its interval supremum. Rational exp and sqrt bounds are used;
pi<22/7 supplies a conservative square-root upper bound. The execution gives
less than0.023982 at u=1/64 and less than0.095925 at u=1/16. All three
contributions are retained in the receipt. These are actual useful finite
bounds, not just an effective schedule. They control bounded half-Holder
observers of constant1, or differences whose two expectations independently
exist. Each marginal half-moment diverges: no subtraction of infinities,
TV/density/score estimate, Fox-H identity or Mellin continuation is inferred.
The new768-atom changed law is named and not confused with the old512 mesh.

## 5. Corrected hard-selection uniqueness and a concrete resolvent

For the declared Exp(rate1) atom selected on[a,b], set t=x-a,T=b-a.
The exact corrected operator is

    A f(t)=t f(t)-integral_t^T exp(t-s)f(s)ds.

The naive operator replacing t by x has positive residual a E f. For any
C1 h with integral_0^T exp(-t)h(t)dt=0, its unique bounded solution is

 f(t)=h(t)/t - exp(t)/t^2 integral_0^t exp(-s)h(s)ds,
 f(0)=(h'(0)-h(0))/2.

Differentiate J(t)=integral_t^T exp(t-s)f(s)ds, use J'=J-f,
and obtain t f'+(2-t)f=h'-h. Multiplying by t^2 exp(-t) and integrating
proves the formula. Its boundary at T is exactly the centering condition.
Any difference of two bounded solutions is C exp(t)/t^2, hence C=0.
The integral form with h(t)-h(s) also gives the explicit bound

 ||f||infinity <= exp(T)(||h'||infinity+||h||infinity)/2.

A probability annihilating all bounded smooth A-tests has interior density
q satisfying t q(t)=integral_[0,t] exp(-(t-s))q(ds). On(0,T), derivative
yields q'=-q. A possible atom at0 then has to be zero by substitution in
that same equation; an atom atT is ruled out by the nonzero multiplier T.
Normalization therefore forces the truncated exponential. Thus the full
corrected test family is characteristic on probabilities on[0,T]. Four
polynomial tests were integrated symbolically for arbitrary positive T.
This closes the explicit exponential receiver subproblem, not general
original-clock hard selection, arbitrary selectors or uniform a-down-to-zero
conditioning. The original physical density and its influx remain operands
for those other questions.

## 6. Original and selected generators differ by a bounded cb reset

Fix the actual same normal UCP base semigroup P_s on the original algebra,
its retained trace, E81 and all declared amplifications. Write
nu(ds)=k(s)ds/s and m=Psi(c)=integral(1-exp(-cs))nu(ds), c>0.
The Bochner integral on the predual (and normal weak-star integral on the
algebra) defines the normal UCP map

    R_c = m^-1 integral (1-exp(-cs))P_s nu(ds).

The original and positively exponentially selected subordinated generators
satisfy on their common initial core

    L-L_c = B_c = m(I-R_c),       ||B_c||cb<=2m.

This integral is finite; no first moment of the original clock is invoked.
The maps commute with P, Q, Q_c and each other's resolvents. Bounded
perturbation on the strongly continuous predual semigroup gives common
generator domain and the closed identity L=L_c+B_c. Taking adjoints gives
the corresponding weak-star generator identity. These are actual Banach
and amplified operator domains; a Hilbert eigenvalue comparison is not used
as their substitute.

Because bounded B_c commutes with the resolvents, it preserves every domain.
Induction gives D(L^k)=D(L_c^k) and

 ||L^k x|| <= sum_(j=0)^k binom(k,j)(2m)^(k-j)||L_c^j x||,

and the reverse estimate with L and L_c exchanged. The same proof applies
at every matrix amplification, with the same constants, and on each declared
strong or weak-star domain. It does not equate either graph domain with a
geometric Sobolev space.

Root's independent refinement of the initial linear-time bound uses the
actual compound-Poisson factor

 Q_t = Q_c,t exp[-tm(I-R_c)].

Its zero-jump weight is exp(-tm), hence

 ||Q_t-Q_c,t||cb <= 2(1-exp(-tm)) <= min(2,2tm).

The elementary Duhamel bound is an alternate proof of the final inequality.
For Re z>0, the normal completely bounded resolvents obey

 ||(z+L)^-1-(z+L_c)^-1||cb <= 2m/(Re z)^2.

Each resolvent separately has norm<=1/Re z by the Laplace integral of its
UCP semigroup. Full sectorial analyticity remains a separate question;
bounded perturbation gives equivalence of local analyticity properties, not
a proof that either side has them. A finite Fourier scalar spectral maximum
cannot establish its L-infinity/cb counterpart. Nonmatching base metrics,
Nielsen word markings, references or nonlinear compressed generators do not
satisfy the commuting same-base hypotheses.

## 7. Cross-line receiver consequences and still-open interfaces

The bridge, finite entropy checker and cb generator comparison produce actual
new operands. They have different types. A conditional probability kernel is
not an integral cochain map or a deterministic Fold update. Its k>0 strata
have positive probability; reverse coarsening has a k-dimensional kernel.
On an extra-mass/remainder vector e_y-e_g the refined Euclidean graph metric
has nonzero energy while any pulled coarse metric gives zero. Keeping marks
makes this lost tensor direction visible; it does not invert coarsening.
A changed full torus shear (x,y)->(x+2sin y,y) has determinant1 but full metric
[[1,2cos y],[2cos y,1+4cos^2 y]], and an explicit squared column length5 at
y=0. Density equality does not supply a full metric or Gamma generator map.

The geometry lane's new exact fibre splitting of the actual ruled E3,5 is
O plus O(-2), two O(-3), three O(-4), three O(-6), O(-10). Its global
weight5 invariants vanish on vertical jets. Our Markov kernels and matrix
entropy functions cannot turn that missing vertical section into a global
geometric response: a kernel acting on state labels supplies no holomorphic
section, weight change or supported jet. Local/supported and other-weight
adapters remain genuine reopening routes. Likewise its newly constructed
CM15 H1 maps on nonproduct ample complete intersections have zero exceptional
ordered cups; positive H1 realization alone cannot import an analytic entropy
or Gram witness as that missing period. These are concrete composition
checks against new cross-line producers, not replacement benchmark claims.

The per-group guard packet applies these new operands to every inherited
analytic facet and source action. Partial and blocked receiver constructions
remain pending. Completed old clauses are inputs only; their proofs are not
replayed as discoveries. The contact endpoint u=3 remains trace divergent;
normalizing an increasing cutoff or a newly sampled clock does not create the
missing endpoint trace. The full retained historical guards remain binding.

## 8. Selection tunes the contact crossover, but not its trace endpoint

There is a further cross-line consequence of the same selected generator.
Fix c>0 and ell>0 independently of h. Its spectral weight is
q_(c,u)(lambda)=exp(u Psi(c))q_u(lambda+c). The inherited contact sums
can be compared term by term: on the central sector lambda>=pi^2 h, the
ratio (lambda+c)^(-u/2)/lambda^(-u/2) tends uniformly to1 for3<u<=4.
The old J remainder remains uniformly bounded there. Consequently the
central asymptotic constant becomes exp(u Psi(c))C_central(u).
The toral Riemann-sum proof uses the same positive tail majorant and gives

 C_toral,c(u)=exp(u Psi(c))/(4pi) * integral_c^infinity q_u(s)ds.

Thus when (u-3)sqrt(h)->kappa, the new central-mass limit is

    K(c)/(K(c)+kappa),
    K(c)=4 c_3 / [pi integral_c^infinity q_3(s)ds].

All signs, n copies and moving central labels are retained in the same
conditional model as before. The denominator is strictly decreasing in c;
therefore K(c) is strictly increasing. A positive exponential selection of
the same physical clock genuinely changes the limiting sector mixture.
Using q_3(s)~c_3 s^(-3/2), integral_c^infinity q_3(s)ds~2c_3/sqrt(c),
so K(c)~2sqrt(c)/pi as c->infinity, after the fixed-c limit. No simultaneous
c(h) uniformity is proved. The formula at c=0 recovers the inherited result.

At every fixed c, q_(c,3)(lambda) still has positive constant times
lambda^(-3/2) tail. The same central multiplicities therefore force infinite
trace at u=3. Selection does not repair the endpoint. A scalar fixed-point
CDF calculation, a bounded cb perturbation, and an infinite spectral trace
are different observers; finite cb distance never implies finite trace norm
on this infinite multiplicity receiver.

Geometry itself is not changed by c. On the same contact metric, a=2h^-3/2,
volume2sqrt(h), R=-a^2/2 and |Ric|^2=3a^4/4. Source28380's actual a2
formula 360a2=integral(3R^2+6|Ric|^2) gives

    a2=(7/480) a^4 volume = (7/15) h^(-11/2).

This is an explicit new source substitution into the full current metric,
independent of selected clock trace. The central geodesic remains length
2/sqrt(h); hence the curvature/short-loop diagnostic is unchanged by clock
selection. Geometric heat coefficients cannot be reconstructed by pretending
the selected Gamma trace has the local Laplace heat expansion. The full
universal a3/a4 polynomial coefficients remain separate source inputs.

For the actual gap branches A/h and pi^2 h+2pi/h, select ell=2, so A=pi^2.
They cross at h*=sqrt(1-2/pi)>0, and their derivative difference is exactly
2pi^2. Composition with Psi_c has positive derivative; therefore neither
selection nor the cb closeness estimate removes the transverse cusp. The
Robin source's affine-form/simple-eigenvalue hypotheses fail at this exact
crossing. Intervals away from it still require their declared parameter and
full form-domain map.

## 9. Same-reference entropy comparison from the cb producer

On a bounded faithful original density rho with m0 I<=rho<=M0 I, both
semigroups retain that order interval, the trace and sigma=E81 rho. Their
relative entropy difference has no reference term, since
E81(Q_t rho-Q_c,t rho)=0. With
C=max_(m0<=x<=M0)|1+log x|, the usual trace Lipschitz bound for x log x gives

 |D(Q_t rho||sigma)-D(Q_c,t rho||sigma)|
 <= 2 C (1-exp(-t Psi(c))).

The predual estimate follows from the same completely bounded Poisson
factor and tau(rho)=1. This is an actual state/reference comparison on the
same receiver. It is not a claim for unrestricted unbounded entropy tails.

At a density in the common original generator core,

 I_L(rho)-I_Lc(rho)
 = m [D(rho||sigma)-D(R_c rho||sigma)+D(R_c rho||rho)] >=0.

Expand the three relative entropies to obtain
m tau[(rho-R_c rho)log rho]; the sigma terms cancel under E81. Positivity
uses actual data processing and positive relative entropy, not a diffusion
chain rule. It follows that on this declared common class original entropy
production dominates the exponentially selected production. This creates a
source-relevant, nonlocal comparison operand. It does not compute the
optimal complete constant or prove convergence of entropy and integrated
energy at arbitrary normal-state endpoints. The finite matrix checker can
certify individual analogous reset defects, but is not substituted for the
infinite-dimensional R_c or its full angular generator.

## 10. Literal Gamma normalization DAG and actual marked Nielsen follow-up

The generic CDF alone would not execute the separate certified Gamma/Beta
normalization request. `gamma_beta_enclosure_v1.py` now executes that precise
finite exp/log-limit adapter for positive rational a,b. Let

 G_n(x)=n! n^x/[x(x+1)...(x+n)].

Euler's limit and the harmonic-series expression give

 0 <= log Gamma(x)-log G_n(x) <= [x+x^2/2]/n, x>0.

Indeed H_n-log n-gamma lies between0 and1/n by the elementary integral
comparison of successive logarithms, and
0<=x/k-log(1+x/k)<=x^2/(2k^2), whose tail is at most x^2/(2n).
Thus all errors are positive and quantified. For the shared beta
normalization G_n(a)G_n(b)/G_n(a+b), the factors n^a n^b/n^(a+b)
cancel exactly BEFORE approximation. The remaining center is a rational
product. Its log error lies between -delta_n(a+b) and
 delta_n(a)+delta_n(b). Rational outward exp bounds give a positive beta
interval. The individual Gamma values use the same n and the same certified
log n, retaining the shared expression DAG.

Actual changed runs a=1/15,b=2/15,n512 and a=1/19,b=3/19,n1024 achieve
relative widths below0.000843 and0.000447, both under requested1/1000.
A zero argument is rejected. These are actual CM-parameter examples and a
reusable positive-real constructor. A beta/Gamma enclosure is neither an
algebraic period relation nor a rational CM15 H1 map or a Hodge cycle.
The complex branch/whole Mellin strip and native operation lowering remain
independent debt. This executes one literal normalization schedule without
claiming the broader Gamma evaluator or CM source theorem complete.

The retained Heisenberg Nielsen map is also a different question from changing
free word length. Its supplied map is
Phi(x,y,c)=(x,x+y,c+x(x+1)/2), with Phi*alpha=alpha+dx/2,
alpha=dc-xdy. Retain the actual full pulled metric and unitary Uf=f∘Phi.
The inherited exact Laplace conjugacy H_(Phi*g)U=UH_g supplies all hypotheses
of the new selected comparison. Consequently

 L_c,(Phi*g) U=U L_c,g, R_c,(Phi*g)U=U R_c,g,

on the actual full domains, and their cb bounded perturbations conjugate too.
This is a fresh use of the actual three-generator connection/metric producer,
not the incorrect flat word-length identification. The half-period remains
1/2 around the original X loop and is not removed by selection. One obtains
a selected scalar normal heat conjugacy with the full metric and retained
flat marking. It still does not supply the missing original81 expectation
or initialized native history map; that is a distinct source/target algebra.

For the original bar/augmentation question, the new normal UCP R_c on an
actually supplied original semigroup preserves1, trace and E81 and preserves
its common strong/weak-star core by commuting resolvents. Therefore it is a
real candidate normal channel with the requested unit/state/E/core data on
that SAME original receiver. It cannot equal bar augmentation: on a nonzero
positive eigenmode A with trace0 its output is r_c(lambda)A, with
0<r_c(lambda)<1, while augmentation sends a nontrivial group basis word to1.
This tests a real original normal producer against the literal additive
map. A new variance-correct bar-to-operator map is still required.

The completed finite integral stabilizer/choice data also does not fix a
normal VN entropy state. An explicit kernel construction makes this visible:
for the same finite group orbit measure p, lifting by the conditional bridge
preserves entropy BETWEEN lifted coarse priors, but adding a different fine
conditional density creates the extra nonnegative conditional relative
entropy E_p D(Q(.|g)||K(.|g)). Thus identical finite orbit entropy and exactly
the same coarsened state can coexist with different normal fine-state entropy.
This is the precise new finite-to-normal observer comparison; state/reference
and full-core maps remain necessary for the anisotropic and four-period
original questions. No finite orbit cardinality is promoted to a complete
VN rate or an infinite entangled endpoint theorem.
