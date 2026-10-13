# Independent mathematical review of the Theory396 analytic lane

This review consumes the sealed analytic packet at baseline
`70ebc7bde2de8a7aacf0ea66dffbcc302c32c838`. It is advisory. It does not change
atlas authority, close a campaign or parent, or rerun native execution. All 62
seal entries and 18 mirrored source pins were verified. Source hypotheses were
read in the pinned passages; whole source papers were not independently proved.

## Disposition and three required precision corrections

The new results are supported at the receiver and depth specified below. Publish
with these explicit restrictions, without rewriting the sealed primary packet:

1. **Moment family:** the fifth-residue exclusion applies to every solution in
   the 800 saved boxes. Existence for every point in the original regular-moment
   interval is certified. No exhaustive classification of all positive
   three-scale mixtures was done. In particular, the phrase “this three-scale
   family” must mean this certified family, not the entire parameter space.
2. **Small jumps:** choose `0<a<min(1,t/2)` when using
   `||(I-exp(-uA))rho_t||_1 = O(u^a)`. The separately proved membership in
   `Dom(A^a)` for every `0<a<t/2` is consistent, but an `O(u^a)` first difference
   estimate is false in general for `a>1`. A nonzero eigenvector is an immediate
   hostile example: its first difference is asymptotic to `u lambda f`.
3. **Martingale series:** the infinite expansion requires the actual
   `lambda_n -> infinity`, together with exhaustion by the expectations. For
   a finite tower ending at `N`, include `exp(-z lambda_N)E_N`. Without that
   term even the constant vector fails: the truncated coefficient sum is
   `1-exp(-z lambda_N)`, not one. The actual unbounded tower satisfies the
   required condition, and its stated sector bound survives.

## Linking forms and the original graded carrier (52,12,34,59)

Independently reconstruct the calculation on a four-ball with the origin removed.
The angular form is `omega=q r^-4 i_R vol/(2 pi^2)`, with pointwise norm
`|q|/(2 pi^2 r^3)`. Sphere Cauchy--Schwarz gives the lower bound
`q^2/(2 pi^2 r^3)` for the integral of the squared norm on each sphere.
Consequently the radial weighted norm is finite exactly for `beta>2`.
This is a lower bound on every form with nonzero constant flux, not merely a
successful chosen ansatz.

For a cutoff transition from zero to one, weighted Cauchy--Schwarz gives
`1 <= (integral |chi'|^2 r^(beta-3)dr)(integral r^(3-beta)dr)`.
The reciprocal resistance tends to zero exactly at `beta>=4`. At the endpoint
choose transition radii `epsilon` and `sqrt(epsilon)`; the energy is proportional
to `1/log(1/sqrt(epsilon))` and the discarded norm vanishes. For `2<beta<4`,
SO(4)-averaging a putative compactly supported graph approximation contracts its
norms and reduces to precisely this one-dimensional obstruction. The invariant
three-form space at a point is the single angular line, so averaging cannot hide
an additional radial three-form. The tangential form has weighted codifferential
zero, as does its radial cutoff. This proves the claimed minimal joint d/delta
closure statement for this local representative. It does **not** compute the
reduced weighted cohomology or its harmonic representatives.

The conformal weights are consistent: a three-form norm times volume scales by
`r^(-2a)`, while a four-form norm times volume scales by `r^(-4a)`. Thus the
conditions are `beta-2a>2` and `beta-4a>=4`, simultaneously. The cylindrical
choice `a=-1,beta>0` passes both. Changing metric and density is explicit.

Global residue representatives follow by cutting off the angular forms. Their
compactly supported four-form derivative has total integral zero exactly when
the residues sum to zero. On connected oriented U this is the sole obstruction
to a compactly supported primitive. Subtract that primitive and retain all 80
residues. The four torus classes and lower graded ranks rely on the independently
supplied marked topological/algebraic carrier; this review does not reprove that
producer. It independently verifies the analytic consequence conditional on it.

`-Hess(log r^beta)` has radial eigenvalue `beta/r^2` and three tangential
eigenvalues `-beta/r^2`. Thus every flat residue-integrable power weight has no
finite curvature lower bound at the punctures. The cylindrical product instead
has weighted Ricci eigenvalues 0 and 2. Its end potential `beta^2/4` does not
establish a global spectral gap. The weighted divergence correction
`div_rho(x/r)=(3+beta)/r` also confirms that a prescribed smooth force cannot be
silently retained after changing the weight.

## Connections, finite matrix transport, and sector limits (10,12,34,59,62)

For a real unit section s, differentiating `s*s=1` gives `s*ds=0`. Hence
`A=s ds*-ds s*` is skew and `As=-ds`. The associated line and its orthogonal
complement are parallel, so the scalar compression of the connection Laplacian
has exactly the original constant kernel. An independent rational unit-vector
check verifies this identity. In two components the connection is a pure
rotation gauge. Two angles differing by a nonzero amount give a transport matrix
with a negative entry. Its heat kernel therefore fails coordinatewise positivity.
This is a substantive order obstruction, not an obstruction to Hilbert geometry.

For the matrix extension let `alpha(X)=W X W*` pointwise. The proposed maps are
`J=alpha o constant`, `P=integration o alpha^-1` and
`E_N=alpha o E_AF o alpha^-1`. These identities prove the star-homomorphism,
UCP, left-inverse and state claims directly. The state is the transported product
state; it is not an assertion about unweighted Hilbert trace. Product generator
conjugacy is exact on the transported operator domain because the internal matrix
factor is finite dimensional. Differentiating `WE_ijW*` gives the claimed ordinary
derivative, while the covariant derivative vanishes. The anisotropic geometric
operator is preserved by the same conjugation. These statements require the
original scalar generator and the supplied finite internal channel, not a new
claim about a scalar-algebra embedding of M81 or an infinite tower in rank 81.

The hostile scalar observable `fI`, with integral f zero, gives `JP(fI)=0`.
Thus the source's two-sided approximation of spatial observables remains missing.
This also rules out treating a larger internal matrix size alone as a cure.

With the correction above, summation by parts gives the actual martingale heat
series. Its coefficient variation is bounded by
`integral_0^infinity |z|exp(-Re(z)u)du=|z|/Re(z)`.
UCP expectations have cb norm one, proving the sector estimate at all matrix
sizes. The finite terminal term has to be retained before taking the limit.
The Fock-specific ordered Riesz theorem is not inferred from these general maps.

## Positive-time nonfactorizing quantum cusp (35 and 34)

The common relative floor is the critical hypothesis. A unital finite pinching
channel preserves `R>=mI`, and a spatial positive kernel preserves it after
normalizing the weighted average. Thus the evolved field can be written
`rho_t=a_t R_t`, with trace R_t one and the same lower bound m, without claiming
that R_t remains a unitary orbit.

The earlier signed-Levy comparison was checked at its literal input: comparing
`exp(-4x^2u/3)/(2u)` to `exp(-4u/3)/(2u)`, integrating the absolute difference
first, gives total variation bounded by `integral exp(-x)|log x|dx <2`.
It defines a bounded commuting correction on L1. Gamma(shape t/2) heat
subordination then gives `Dom(A^a)` for `a<t/2`, using the inherited analytic
heat estimate. Choose a smaller exponent also below one for the first-difference
bound and the absolute small-jump integral. This checks the new domain inference;
the original scalar heat estimate is a pinned input, not a new independent proof.

Set `F(X)=Tr X log(9X/Tr X)`. Its differential is
`DF_X(H)=Tr H log(9X/Tr X)`. On the convex relative-floor cone the logarithm has
uniformly bounded operator norm, so the integral functional is L1 Lipschitz.
The segment between two cone elements remains in the cone, even when their
scalar traces differ greatly. Consequently normalized cusp caps converge in this
conditional entropy uniformly for every time under L1 contraction.

For positive time the graph-domain solution is locally absolutely continuous in
L1. Fubini yields almost-everywhere pointwise absolute continuity, and the bounded
gradient justifies the chain rule. The small-jump integral is absolutely
integrable in the required L1 pairing. Symmetry and
`log(aR)=log(a)I+log(R)` give the extra production
`a D(R||S)+b D(S||R)` in addition to scalar Jeffreys production. Both terms are
nonnegative. The finite pinching term is handled by the same conditional entropy.
For caps, the integrated quantum production over `[0,delta]` equals their Q drop;
uniform Q convergence bounds its limit by `Q(0)-Q(delta)`, which tends to zero by
strong L1 continuity. This proves no initial quantum atom under the stated
hypotheses. The full identity additionally consumes the inherited scalar cusp
identity. Arbitrary matrix LlogL data lacking a relative floor remain open.

## Mixture, objective, and damping (13,41,14,49)

The independent verifier does not import the primary optimizer or Jacobian code.
It reconstructs all five moment equations and derivatives, uses independent
220-bit rational preconditioners, verifies the exact gapless coverage by all
800 parameter cells, and checks weighted-box self-mapping and contraction.
Maximum Lipschitz bound is below 0.251887; maximum self-map ratio is below
0.751887. All component positions and weights stay positive. Every saved box has
fourth tilted moment at most 21.566908, whereas the required value is
`14279168/505197` (greater than 28). This is an independently reconstructed
certificate for this family, subject to the pinned original moment/residue inputs.
The original residue derivation is not redone here. Other parameter branches were
not excluded.

For the three-observer objective, the prior exact stationary point and its
rigorous narrow intervals are retained inputs. Weight stationarity implies
`g(u0)=g(1)`, their weighted average is zero, and location stationarity gives
`g'(u0)=0`. Multiplying by the positive product denominator leaves degree at most
three. The primary outward evaluation `g(0)>0` therefore gives the exact sign
factorization `C(u-u0)^2(u-1)` with C negative. Expanding squared distance to the
moment vector proves the global variational inequality for every probability
measure, without reducing to a finite number of atoms. Equality forces support
on those two zeros and then the unique mixture weight. This proof genuinely
extends the prior two-atom optimization. I inspected the outward g(0) calculation
but did not independently re-integrate the old Thorin observer constants or redo
the prior stationary root isolation. No new Fisher or parameter-identifiability
result follows.

For decreasing damping, the finite Thorin mass bound controls each feature by
`C/c`; `sum 2^-n(n+1)^2=12` proves uniform kernel convergence and trace class.
Distinct exponential rates give linear independence on the actual positive
support. The exact integral for kappa is proportional to
`integral exp(-x)/(x^2+3c/4)dx`. Scaling x by sqrt(c) yields the recorded c^-1/2
constant, while its derivative has order c^-3/2. In the squared feature norm all
products of kappa have order at most c^-1; the derivative term is the positive
leading term. The p-series criterion is therefore precisely `p>1+3a/2`, with
harmonic divergence at equality. This does not justify undamped moments.

## Entangled, angular, and native computations (9,45,8,11,30,49,65)

The independent tensor checker reconstructs full 54-by-54 matrices from the
population, target and ancilla indices, reconstructs the two channels, and
verifies the full reference exactly. It discovers support components from matrix
adjacency rather than reading primary block outputs: 42 singleton and six 2-by-2
components, all faithful. Full ancilla partial transpose has a test vector of
quadratic value `-2/45` in each population, confirming NPT. Both selected coupled
directions retain the exact fixed expectation. Independent 210-bit logarithmic
divided differences certify the negative pinching coefficient and negative total
at lambda=17/10, hence descent for every larger lambda. No claim compares the
result to the previous optimum or transports the angular generator.

The additional angular center script and its divided-difference convention were
inspected. The imaginary first derivatives vanish by real-conjugation symmetry.
The numerical interval for the second derivative and moving-reference diagonal
signs were not independently recomputed; they retain primary computational
authority rather than receiving an independent interval-reconstruction label.
No full stationary-neighborhood certificate is asserted by this review.

All 324 h-intervals were independently checked to cover [-1,1] without gaps,
with conditional mass 1/324, and the 36 graph fibres each contain exactly the nine
selector values. Four selectors yield one, proving the precise graph/bit product
law. The native executor and inverse receipts are pinned producer inputs, not
rerun by this law review. Two iid bits would need probability 16/81 on a uniform
nine-point fibre and therefore cannot exist. Reusing the same bit supplies 4/9,
not 16/81. The general necessary divisibility `9^N | M` follows because 4 and 9
are coprime. This is an information bound, not a barrier to an enlarged native
encoder.

A C1 observable along a C1 orbit is locally bounded variation. Any regular
increasing reparametrization of the stated class preserves that property, hence
has zero quadratic variation; the anchored entrance log process has variation
2s. This excludes only that regular pathwise realization. A finite retained
image remains atomic and has total variation distance one from a diffuse law.
For a compact planar autonomous flow with global Morse streamfunction, the
regular invariant level components are circles and the flow is conjugate to a
rotation on each. Critical levels have zero area except stationary components.
Disintegration therefore proves zero measure entropy in the specified class;
higher dimensions, singular observations and other clocks remain separate.

## Roos and canonical mass-metric limit (26,27,70,64)

The chain-nullhomotopy is immediate but important: with `K=H_C W`, the two
components are `K delta_P` and `delta_C K`. Thus compatible degree-zero sections
map to zero irrespective of a newly available producer. The common-denominator
union is essential. The sequence `3^-2h` is not in it and defeats the c0 claim
on the larger product of localizations. Bounded-width totalization additionally
requires the actual vertical map to commute with the shift and weights; the
index-shift counterexample preserves the limitation. I do not independently
reprove the integral lane's Witt or cotangent producer.

The independent receiver check solves the two-state Doob problem directly in
AA, verifies both stationary equations, all mass/transition bounds greater than
1/4, and the subdominant ratio below 1/3. The inherited graph multiplier proof
therefore changes its growth factor from 10^(4n) to 4^(4n); with terminal buffer
3n its error is `O(n(256/729)^n)`. Splitting the density into first-letter and
last-letter factors makes the first factor's energy a root-only quantity. Any
burn-in tending to infinity suffices with the linear terminal buffer. These are
form domains and their natural-unitary comparison; they do not assert equality
of all unbounded generator domains. Norm-resolvent follows from the common-form
coercivity argument, not from the finite-cylinder tests alone.

For the chosen diameter mu[w]^2 the trace is twice the sum of mu[w]^(2s).
Writing `M(q)_ij=P_ij^q`, its simple PF eigenvalue has derivative `-h` at q=1.
The numerator on the stationary initial distribution is one, so the residue
at s=1/2 is `1/h`. Descendants of a fixed cylinder contribute its mass times
that same residue; finitely many ancestor choices do not contribute. Positivity
and density of cylinder functions extend the normalized trace limit to every
continuous function. Finite-prefix laws with this exact P-tail have the same
argument. This matches the definition in [Pearson--Bellissard, sections 7–8](https://arxiv.org/html/0802.1336v2#S7),
checked against the original paper. Metric choice remains an input.

The analytic cross-check of root's shifted AF continuation was reviewed at the
formula and scope level. I did not independently execute root's zeta service or
re-certify every Arb tail estimate. That service needs its own review. Analytic's
five written removable values cannot enlarge a rejecting service API.

## Depth and authority

All 21 test statements received a mathematical scope pass. Detailed independent
reconstructions cover puncture domains, finite connection/matrix transport, the
cusp argument with the corrected exponent, all 800 moment boxes, full entangled
matrices, canonical Markov residues, native law consumption and the elementary
Roos/information/flow obstructions. The original scalar heat/cusp estimates,
Thorin residue and observer constants, old stationary root, actual marked U,
Witt input, and native execution are explicitly consumed dependencies. New
angular signs and root-service execution were reviewed only as described above.
A pass here does not create a native constructor, admit a callable service,
formally verify a theorem, or satisfy a broader parent completion predicate.
