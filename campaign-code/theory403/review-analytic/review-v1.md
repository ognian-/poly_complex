# Independent review of Theory403 analytic and root receiver mathematics

This is a bounded advisory review. The reviewer owns only this directory;
root adjudication remains required, and automatic promotions are zero. The
primary packets were read before writing an independent constructor. No
primary constructor was imported and no historical computation was replayed.
The actual killed kernel and the marked Theory399 cycle are necessary inputs
to the new comparison, so their defining data were inspected.

The overall verdict is **PASS WITH QUALIFICATIONS** for the selected claims.
Two publication corrections are required. The Heisenberg oscillator spectrum
is restricted to nonzero central charge. Also, the D-period artifact's phrase
“fourth-root branch” should say “positive square-root branch”; the factor four
comes from the closed marked cycle, not from a fourth root. Neither correction
changes the nonzero-charge computations or the certified period intervals.

## Independent reconstructions

`reconstruct_v1.py` passes under the repository's Sage launcher. Its receipt
records changed inputs and exact rational checks. In particular:

* The chain rule transforms the asserted equation for I(a) into 36z times
  the hypergeometric equation after removing the common a power. The second
  derivative coefficient is 26z/3. The positive Euler density yields the
  claimed Fisher expression. New rational parameters 2/7, 5/8 and 7/9 have
  rigorous positive lower bounds using independently generated coefficients
  and geometric tail bounds. These are metrics of this representation.
* At alpha = 7/3, k = 11, r = 1 and b = 5/7, moments reconstructed from
  cumulants satisfy the fixed-point recurrence through order five. The jump
  and whole-law first moments differ. The Mellin equation follows by
  independence and E[A^(s-1)] = alpha/(alpha+s-1). The fractional moment
  formula follows by integration by parts in the Laplace moment identity,
  with -t L'(t) = alpha L(t)(1-L_K(t)). It is not a gamma-product formula.
* The sparse state's squared L2 coefficients sum to 1/48; multiplying each
  selected coefficient square by the required rate floor gives 2^(j-4).
  The uniform logarithmic divided-difference bound therefore gives infinite
  production for bounded faithful density. A changed finite spectral tower
  verifies the exact Tonelli identity with beta_k-beta_N; replacing this by
  beta_k gives the stated upper bound. Positive-time convergence requires a
  fixed positive floor and bounded density, as the primary packet states.
* Independent Koszul/Clifford multiplication gives the shift -1/4. Twelve
  changed rational oscillator blocks reproduce the squared nonzero-charge
  frequency. Source equation 3.2 and Theorem 3.1 agree with that normalization.
  At zero charge the standard trivial-spin lattice instead has
  -1/4 +/- 2*pi*sqrt(p^2+q^2), (p,q) in Z^2. The (0,0) block has two constant
  spinors at -1/4. The zero-charge block must be included in a full heat trace.
* The killed Q's Perron vector was independently reconstructed with first
  component one, rather than using the primary spectral projection. The
  displayed stationary measure, Perron eigenvalue, ground-state projection
  identity and rank-two constant-expectation defect all hold. Its finite
  weighted Hilbert spaces and lambda clock factor remain essential guards.
* The Beta(3,3) numerator identity holds as an exact polynomial identity, and
  three different input events preserve the <= versus > boundary convention.
  This review does not claim to replay the primary finite-machine transition
  histories. Their host composition remains distinct from an original
  seven-rule program, and unary size is exponential in bit length.
* At new AF levels 5 and 6 the refinement and constant coefficients of B_n
  are positive, sum to one, and satisfy the compatible rho square exactly.
  The all-depth proof below checks the dimension-group and heat conclusions.
* Direct address summation reconstructs the forgotten-ancilla effect on E00
  and E01, followed by four new matrix units. Normalized faithful traces on
  both UCP maps force the forward map to be multiplicative by Schwarz;
  hence 6 divides 81d and d = 2 is minimal. This is an algebraic state
  receiver and does not identify the old physical generator.
* A separate 257-interval, outward rational quadrature verifies the endpoint
  regularization of the genuine D-period. The unweighted mean is preserved
  by averaging, whereas multiplication by a nonconstant density does not
  commute with a block average. The claim is a finite geometric quadrature
  adapter, with no identification of infinite operators or geometric classes.

## All-depth arguments and source guards

For the AF system, the identity P_(n+1) R_n = R_n P_n shows
B_n = a_n R_n + (1-a_n) 1 nu_n, where
a_n = (1-epsilon_n)/(1-epsilon_(n+1)) lies strictly between zero and one.
Every connecting multiplicity is therefore positive. Unitality follows from
the row sums and the equal matrix sizes at each stage. The chosen q_n factors
clear B_n, T_n inverse and C_n denominators. The factorial factors eventually
clear every fixed rational denominator; together with the stage's inverse-T
factor this represents every rational locally constant function. If f is
strictly positive, T_n inverse f is positive for sufficiently small epsilon_n.
Thus both directions of the claimed strict-order dimension group hold.

The colour-matching permutation is valid because equality of B_n C_n and
C_(n+1) R_n gives equality of the integer multiplicity of each cylinder colour
inside every target matrix block. This is enough to choose a conjugating
permutation, without allocating the enormous matrix. Positive ranks ensure
that every nonempty cylinder projection survives. The uniform stage traces
are compatible and restrict to the actual cylinder measure. These statements
do not produce an equivariant lift or identify an earlier AF heat.

In the tracial von Neumann closure, each finite cylinder algebra has its
trace-preserving conditional expectation. The L2 projection characterization
proves the conditional square on the embedded commutative algebra. Each finite
positive sum of I-E_j is a bounded symmetric Markov generator and its heat
intertwines. For the divergent coefficient sum, any nonzero vector in the
orthogonal complement of the commutative L2 space is damped by exp(-t sum a_j).
This complement is nonzero: the faithful GNS closure contains noncommutative
matrix blocks, so it cannot equal the closed L2 space of an abelian algebra.
The limiting family cannot be strongly continuous at zero on all ambient L2.
This is a proof for this chosen hierarchy, not an impossibility theorem for
other noncommutative exhausting filtrations.

For the cup obstruction, deleting finitely many points from a four-manifold
changes no ordinary cohomology in degrees one and two. The four-torus has six
independent degree-two products of its four degree-one classes. An ordinary
graph has zero H2. Thus a degree-preserving algebra map to graph cohomology
cannot preserve those six products faithfully, irrespective of cable metric
or vertex measure. A different higher-dimensional or nonlocal complex remains
an admissible future receiver.

The source Fisher matrix and the identifiability of the supplied Laplace
objective are also sound: E[Y log Y]-E[Y]E[log Y] = 1 gives the cross entry
-1/r, and the trigamma series implies k psi_1(k) > 1. The strict derivative
sign of the one-parameter Laplace transform proves uniqueness of the supplied
objective's minimum. No general multivariable statistical or RKHS objective
has been solved by this calculation.

The finite-band positive spectral channel requires positive source eigenvalues,
trace-orthonormal bounded selfadjoint eigenoperators and bounded orthonormal
mean-zero target functions with matching eigenvalues. Under these hypotheses,
the positive kernel defines a state-preserving UCP map and the rank-limited
adjoint return is valid. The Pauli example is a positivity fixture; the actual
old AF eigenoperator remains an input.

The additional written checks of the vector seam and derived perfection are
consistent. Koszul gives rough Laplacian(xY) = xY/2-Z and Ricci cancels the
xY/2 term. The sawtooth's harmonic dy component is 1/2. The cotangent complex
for F3[e]/e10 has derivative e9, and derived base change followed by the shift
gives the two claimed negative degrees. The alternating e/e9 resolution has
one F3 in every Tor degree after tensoring. These checks do not solve the
original boundary-value force problem or the original solid/Ainf comparison.

## Provenance and limits

The exact Euler formulas are the locally pinned DLMF 15.6.1 and 15.10.1.
Their current official pages were independently inspected. The global spin
spectrum was cross-checked against the primary
[Ammann–Bär paper, equations 3.2 and Theorem 3.1](https://arxiv.org/html/math/9801091).
The local pinned PDF remains the campaign's content-addressed source.
The direct formula for the closed D-cycle was checked in Theory399 section 4;
it uses v = +sqrt(1-r^6) on the path from -1 to 1.

This review independently reconstructs the selected proof families above.
It does not independently audit every one of the 934 analytic binding rows,
every source-consumer assignment, the six NPT continuation steps, all tape
transitions, every prior global marking, or the original geometric comparison
maps. It supplies no new Lean proof, native construction port, broad parent
closure or automatic atlas promotion. Those limitations must remain distinct
from the stronger local mathematical conclusions.
