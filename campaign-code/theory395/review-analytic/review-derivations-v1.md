# Independent analytic review of Theory395

This is an advisory mathematical review of the sealed 21-test analytic packet.
It does not promote an atlas claim. The primary seal was verified before the
review; no primary artifact was modified. Computations here rebuild the main
claims from their displayed inputs rather than invoking their constructors.

## Angular receiver

The independent calculation expands `log A` in powers of `I-8A` at the exact
rational center. Its operator norm is below `4/5`. The first and second matrix
derivatives are obtained by differentiating matrix powers, with tails bounded by

    q^(N+1)/((N+1)(1-q)),
    q^N/(a(1-q)),
    q^(N-1)(N-(N-1)q)/(a²(1-q)²),

where `a=1/8`, `N=500`. This is independent of the primary implementation's
spectral projector and divided-difference formulas. Every reconstructed center
gradient and Jacobian interval overlaps the primary enclosure.

Resolvent differentiation gives the claimed logarithm derivative bounds. The
third derivative of `I=Tr(V(log A-log sigma))` has three second-log terms and one
third-log term, giving `9/m²+6v/m³`. Differentiating `G_i=I_iD-ID_i` gives the
eight terms bounded by `I3 D + 3 I2 D1 + 3 I1 D2 + I D3`. The perturbation terms
correctly separate `rho` changing by epsilon from normalized production changing
by at most `3 epsilon`. The strict bound `v=1/10` has ample slack for this latter
change. The trace-zero directions remove the extra derivative of `Tr rho`.

The fresh certificate has preconditioned residual below `1.314493e-8` and
contraction below `0.427148` on the radius `1e-7` cube. Its image lies strictly
inside that cube, and all three leading Jacobian minors are positive. At the
unique zero the Jacobian divided by `D²` is the symmetric Hessian of `I/D`.
The local minimum claim is justified for the actual bounded nonconstant field,
without substituting sampled field moments. It remains local in three amplitudes;
there is no claim about arbitrary spatial, diagonal or ancillary directions.

## Bulk measure, closed form and resolvent

The independent exact quadratic-field calculation reconstructs the Doob
transition matrix and its stationary law. It tests 192 depth-six cylinders for
the depth-two, three and four continued windows. The relative density is exactly
constant on the designated first `n` symbols, including when the cylinder is
deeper than `n`. It also compares all 120 unordered depth-four leaf pairs for
each window. Their conductances satisfy the seven-factor form bound.

The infinite argument is valid on the declared continued measures. A positive
countable jump kernel gives closability on the locally constant core by Fatou
after extracting an almost-everywhere convergent subsequence from an
energy-Cauchy sequence converging to zero in L2. Locally constant functions are
dense; contractions preserve this core and decrease energy. Uniform comparison
of both L2 norms and the forms identifies their minimal closed domains as sets.

The additional square-root-density argument is essential and is present. A
depth-n multiplier has differences only across its first n ancestors. On each
ancestor the integrated opposite-child kernel is `mu[w]^-3/mu[child]`, bounded
by `10^(4n)`. The multiplier energy is thus at most a constant times
`e_n² n 10^(4n)`. Since `e_n=O(3^(-n²))`, multiplication by `h_n^(±1/2)-1`
tends to zero in graph-form operator norm. These multipliers preserve the core,
so the estimates extend to its closure. Relative form convergence on the common
Hilbert space then gives norm-resolvent convergence at -1 by subtracting the two
coercive variational equations. This is a written infinite-dimensional argument,
supported but not replaced by the finite conductance checks.

The source Q-process passage was checked directly: its interior stationary law
and endpoint quasi-stationary law are different. No canonical zeta-residue
measure, arbitrary infinite continuation, original geometric core, or terminal
endpoint identification follows from the new construction.

## Literal law and compactified optimizer

Fresh Arb integral enclosures use cut 200 and 240-bit arithmetic, independently
of the primary cut 240. Eliminating the weight reconstructs the degree-five
stationarity polynomial. Its Bernstein signs are `+++++-`; the auxiliary weight
polynomial has only negative Bernstein coefficients. Opposite endpoint signs
therefore locate exactly one stationary root in `(0,1)`, and the associated
weight is strictly between zero and one. The resulting intervals reproduce

    u = 0.790000684357672176...,
    w = 0.776569529576941197...,
    objective = 9.83150773466603947... × 10^-7.

The previous complete compact-face localization is a necessary historical
input, not a new result of this review. Its proof and independent prior review
were inspected: nonzero interior interpolation Jacobian, impossible support
product, one-atom root isolation, and complete outward boundary coverage force
the global minimum to this face. Combining that input with the new unique root
justifies uniqueness on the ordered compactified two-atom chart. “Infinite
support boundary” must mean that one atom's location tends to infinity. It does
not mean a probability law with infinitely many finite atoms. The `K/t` bound
follows by bounding each rational feature error by `1/(c²t)` and expanding the
squared residual; it is an upper approximation-cost bound, not a sharp rate.

The positive two-scale BetaPrime mixture was independently reconstructed. The
two tilted moments are exact rational identities; a fresh bracket supplies the
normalizing root and positive ordinary weights. A separate exponential-series
expansion supplies the fourth literal coefficient. Its mismatch and the
independent `p=1` mismatch both survive the new intervals. Matching three poles
and the physical strip therefore fails to identify this law. The exclusion is
of the constructed mixture, not of all positive mixtures or Fox-H laws.

Uniformly positive damping bounds all countably many features and gives a
trace-class same-copy Gram. Linear independence of any finite collection follows
by isolating the slowest exponential successively. No limiting argument as the
damping tends to zero, or finite undamped first moment, is available.

## Actual physical event and strict beta checker

The event depends only on z,u and the displayed original density is independent
of h. Conditional on this event, the source h remains uniform. The new map
`H=(h+1)/2`, `K=floor(36H)`, `R=36H-K` has a uniform finite label and independent
uniform residual. A separate depth-four pullback calculation verifies all 576
joint finite-label/digit cylinders. The joint infinite law follows from the
cylinder sigma-algebra and countable additivity. Three disjoint digit
subsequences supply independent product spaces and hence independent uniforms;
inverse Gamma CDFs retain the shared numerator in the two requested ratios.
This is a measurable construction on the original source, conditional on
explicitly retaining R. The existing finite initializer discards R. No diffuse
variable is recoverable from its 36-state image, and neither a timed access port
nor a force-flow semiconjugacy has been supplied.

The stopping construction was independently checked by enumerating its entire
finite decision tree, rather than following only its unresolved cylinder. Its
first twelve conditional tails agree exactly. Each accepted cylinder's affine
tail is an independent copy of the original Bernoulli stream; retaining the
decision time and stopped word does not change this conditional factorization.

The beta checker passes two new exact valid instances and rejects eight new
schema/dependency/shape hostiles. A depth-2000 JSON input within its byte budget
also returns a structured rejection in this environment. The mathematical
identity is exact for independent `Gamma(a,1)` and `Gamma(b,1)` primitives,
or for a common positive rate. This common-rate guard should be explicit in
the admitted contract. The input labels assert independence; the parser does
not prove a physical producer is independent. For a concrete hostile, independent
exponentials of rates 1 and 2 have ratio density `2/(2-u)^2`, not the uniform
Beta(1,1) law. Their mean is `2-2 log 2`, not `1/2`.

## Other receiver-local conclusions and required precision corrections

The L2 correspondence construction and its Fisher potential are correct.
However, distinguish the domains explicitly:

    Dom(nabla_h) = Dom(A_h^(1/2)) = U_h^-1 H1,
    Dom(A_h) = U_h^-1 Dom(Delta).

On the stated compact smooth closed receiver, the latter is `U_h^-1 H2`.
The primary phrase “Domain=U_h^-1 H1” immediately after the operator equality
must not be published as the operator graph domain of `A_h`. The partial isometry
and the positive Fisher defect do not depend on that ambiguous wording. The
source ordered reverse-Lp theorem still needs its algebra inclusion and modular
conditional expectation, as its inspected proof expressly states.

The lower entrance clock is correctly a time-changed variance-two Brownian
motion with drift one after its first hit of the chosen a. Five new Euler-ODE
polynomials verify its resolvent exponents. Its negative-clock prehistory is not
an independent two-sided Brownian extension. The upper entrance is a different
process with the stated drift and cannot share the claimed exit law.

The scalar H1 projection obstruction is valid by the Sobolev product rule and
connectedness. It applies to a scalar strongly local core, not to matrix-valued
smooth projections. The elliptic Heisenberg counting exponent is 3/2, including
charged multiplicities; the Cantor exponent is 1/4. This separates the specified
full pre-subordination spectra without ruling out general correspondences.

The spatial quantum cusp identity was reconstructed algebraically, including
the `1/3` commutator, `4/9 log 10` relative entropy and `20/9 log 10` weighted
contribution. The common spectral floor bounds relative entropy quadratically
by Hilbert-Schmidt distance. Compact heat second moments and the Bernstein
integrability condition then give the stated uniform *initial* extra production.
Evolution need not preserve the product shape, so the evolved integrated
identity remains a real obligation. Independent partial-transpose checks confirm
the NPT controls. The unequal-coupling entropy comparison follows coefficient
by coefficient from its convergent even series and retains the full expectation.

The Roos map is valid on the integral product: multiplication by `3^h` is
continuous into uniform c0 because `3 in I`; the supplied continuous inverse
then makes `F0=H_C W delta`, `F1=W` a chain map. For the rapid target,
`h+j²-Nj` tends to infinity outside finite sets, which proves continuity in each
graph seminorm. Galois equivariance follows from the central weights and the
actual transported unit identity. The finite eight-row numerical check uses a
different integral matrix specialization; it is a computational shadow of the
written argument, not an exact arithmetic implementation of Ainf itself.

Multiplication by `3^-j` does **not** preserve the integral source product.
Its commutation with the new map is an algebraic identity on a common admissible
localized/controlled-growth domain, and is an operator identity on the rapid
target. A source vertical-chain square requires that invariant source domain
or its declared controlled-growth extension. It does not follow merely from
the new integral chain map. Arbitrary localized arrays, solid completion and
unspecified index-changing differentials remain outside the proved scope.

Independent construction of the actual periodic cubical incidence matrices gives
`rank d3=240`, `rank d4=80`, retained `H3` rank 84 and completed rank 4. Omitting
the marked root still leaves 80 independent four-cell boundaries. Stokes kills
these 80 classes for closed forms extending across the added four-cells. The
complete torus de Rham period receiver has rank 4 in degree three; an arbitrary
adapter extending across it has rank **at most** 4. The full graded count 95
cannot be replaced by 95 one-forms on a contractible box. Finally, the wrapped
shear has the stated polynomial Bowen spanning bound and hence entropy zero;
the obstruction is for this global periodic shear at a constant step only.

All 21 broader original tests remain pending where their recorded producer,
state, grading, domain, timing or native-realization guards are absent. Source
association fields must retain the distinction between actual source mechanism
adaptation, a failed source guard, and independently derived adjacent mathematics.
