# Theory315 independent review — primitive lattices and Grushin receiver

Role: independent mathematical reviewer, separate from the producer. Baseline
commit `6ad629b9e1cdc4e23a3ef273299922ff79f950f2`; `automatic_promotions=0`.
Read `theory315-metric.md`, `apoly/theory315_metric.py`, current metric
receipts, `theory315-filtered.md`, `apoly/theory315_filtered.py`, and its
receipt. No producer code was edited by this review. No old mathematical
test was replayed; the independent computation below addresses new claims.

Verdict: the lattice saturation, minimal period, complete enumeration bound,
declared Grushin spectral decomposition, heat observer and norm-resolvent
estimate are mathematically correct within their stated receivers. One minor
literal-input composition guard was reported separately to the parent.

## 1. Saturation and every primitive port

The leading principal minors of A are48,704,12800, so A is positive definite.
For the extended-gcd operation on a pair(a,c), the inserted2-by2 block is
`[[s,-c/g],[t,a/g]]`, whose determinant is `(as+ct)/g=1`. It replaces that
pair by(g,0). Repeating across coordinates, including negative/zero entries,
gives bU=(1,0,0) for primitive b. Consequently U and its inverse are integral.
The last two columns span the entire integral kernel, not a sublattice of
finite index. This proves every affine fibre is `n w+B Z²`.

The subsequent Gauss steps are unimodular. Swapping does not change the
lattice; subtracting the nearest multiple decreases the relevant positive
integral norm unless in the half-integer tie case, where the next reduced
inner product has the opposite sign and the algorithm stops. Thus it
terminates and retains saturation. I independently checked bU=(1,0,0),
det(U)=±1, and integral U inverse for all five published examples. Doubling
one kernel column does not satisfy this certificate and really loses half
the affine lattice.

For v and alpha as defined in the producer, `A v=alpha b^t` and bv=1. Hence
the cross term between nv and x-nv vanishes on bx=n. Positive definiteness
then makes the correction zero exactly when nv itself is integral. With p
the least common multiple of the reduced coordinate denominators of v,
translation by pv gives the period, and the zero-set proves no smaller
positive period exists. This is an all-primitive-port theorem on the fixed
positive rational form; the finite service's bit and enumeration bounds are
separate, honest operational restrictions.

The rounding bound `tr(H)/4+|H01|/2` follows from coordinate rounding errors
at most1/2. Since `lambda_min(H)=det(H)/lambda_max(H)>=det(H)/tr(H)`, the
enclosing ball/square bound includes every minimizer. The extra integer
radius in the implementation covers displacement between the rational centre
and its floor. Completeness therefore does not depend on the sample-box tests.

## 2. Independent reconstruction of all2131 minima, with a different algorithm

The reviewer script `apoly/theory315_review_metric_filtered.py` imports no
production constructor. It solves the port(2,3,5) congruence directly:

    (x,y,z)=(t,-3n-4t-5k,2n+2t+3k),  t,k in Z.

This uses the different unimodular affine basis

    U_alt=[[0,1,0],[-3,-4,-5],[2,2,3]], det=-1,
    H_alt=[[820,898],[898,1025]].

Let `(c_t,c_k)` be the continuous kernel centre. Completing the square gives

    correction = (34096/1025)(t-c_t)²
       +1025[k-c_k+(898/1025)(t-c_t)]².                 (1)

For each fixed integer t, every minimizing k is one of the floor/ceiling
of its exact rational conditional centre. A feasible rounded seed supplies
an upper bound M. Equation(1) excludes all t outside
`(34096/1025)(t-c_t)²<=M`. This is a complete one-dimensional closest-lattice
search, not the producer's two-dimensional enclosing-square algorithm.

The independent run checked all2131 residues, scanning5579 admissible t
slices. Every minimum, correction and FULL minimizer set agrees with the
published receipt. Exactly8 residues have ties; the maximum minimizer count
is2. Thus this check would catch losing a nearest-state branch, not merely
changing the scalar minimum. The exact continuous vector is
`v=(45,277,242)/2131`, alpha=800/2131, and translation=(45,277,242).
The other four families' bases, continuous minimizers and periods were
independently recomputed, without rebuilding all their residues.

The initial review targeted metric-v2 as assigned. During review v3 added
tuple rejection in the consumer; the v2/v3 family arrays were exactly equal.
The review JSON pins the actual checked versions; later interface hardening
must not retrospectively change the numerical result recorded here.

## 3. Actual operator domain and the Fourier decomposition

Use exactly `L²(R x (R/2piZ), dx dy/(2pi))`. On the compact-x smooth periodic
core, the vector fields X, Y and Z are skew-symmetric. If f_j tends to0 and
their derivatives converge, integration by parts against compact tests
forces each derivative limit to0. Their combined nonnegative sum-of-squares
form is therefore closable. Its closure has a well-defined nonnegative
Friedrichs self-adjoint operator; no pointwise rank-only object is substituted.

Fourier expansion in y is unitary. Finite Fourier sums with compact smooth
x-functions form a core: truncate the orthogonal sum in its form norm, then
approximate each of finitely many one-dimensional components by its form
core. This gives the actual orthogonal sum

    H_n=-d_x²+n²x²+epsilon²n².

The operator domain can be stated without identifying different epsilon
domains: each component lies in its one-dimensional operator domain, and
the sum of squared component operator norms is finite. This is sufficient
for the spectral and bounded-resolvent claims.

For n!=0, unitary dilation yields the usual Hermite oscillator with eigenvalues
`|n|(2k+1)+epsilon²n²`. Gaussian-polynomial density supplies completeness, not
the finite thirty-identity check alone. For example, if an L² function is
orthogonal to every Gaussian times polynomial, the Gaussian-weighted function
has an entire Fourier transform with every derivative zero at0; it vanishes
identically, and Fourier uniqueness gives the original function zero.

The n=0 channel is the free real-line Laplacian, with domain H²(R). Fourier
transform in x gives continuous spectrum[0,infinity) and no L² zero state.
It is unaffected by epsilon. Its heat operator is not trace class: the
translation-invariant heat kernel has constant positive diagonal on an
infinite-length line. Thus the full-cylinder heat trace is not finite and
the full resolvent is not compact. This guard is essential and is present.

## 4. Mean-zero heat and the quantitative limit

On the closed reducing subspace with no n=0 mode, only finitely many(n,k)
lie below any fixed energy, proving compact resolvent. At epsilon0 the
multiplicity at positive integer lambda is twice its number of positive odd
divisors: choose `2k+1` and recover positive n; the factor2 is n versus -n.
The sixteen reported initial multiplicities were independently enumerated.

Summing the geometric k-series gives exactly

    2 sum_(n>=1) exp(-s n-s epsilon²n²)/(1-exp(-2s n)).

For every s>0 the denominator is at least1-exp(-2s), and the numerator is
at most exp(-s n). This proves absolute convergence and the stated mean-zero
heat trace, without a full-cylinder trace claim.

The Hermite eigenvectors do not depend on epsilon, and the free channel's
resolvent is unchanged. On every other mode set a=|n|(2k+1)+1. The difference
of reciprocal eigenvalues is

    epsilon²n²/[a(a+epsilon²n²)]
      <= epsilon²n²/a² <= epsilon².

The norm of the orthogonal sum is the supremum of these bounded differences,
so the full-space norm-resolvent estimate holds. No common unbounded-operator
domain, norm convergence of unbounded operators, Ricci flow, general singular
groupoid calculus or Hodge/categorical reconstruction follows. The producer
does not make those inferences.

## 5. Operational note and authority

During review, the v3 producer accepted a Python tuple covector while its
new literal-JSON consumer rejected the preserved tuple. This cannot occur
through an actual JSON-list input, but violates producer-to-consumer closure
for that direct Python call. The suggested repair was a list-only guard at
the public producer boundary, leaving tuple support in the mathematical
primitive-basis helper. It was reported to the parent; this note does not
misclassify it as a failed saturation or period theorem.

The review's analytic reconstruction and exact independent computation support
the named mathematical claims. They are not formal kernel checking, blanket
promotion, an audit of old lineages, or discharge of any broad standing gate.

## 6. Authorized guard repair and final pinned receipt

After the review, the parent authorized the reviewer to implement the
list-only guard in `receive_family`. The mathematical `primitive_basis`
still accepts tuples. The new regression checks producer-to-consumer
composition for three supported JSON ports at four positive/zero/negative
boundaries, rejects the tuple at the producer, and preserves tuple use in the
mathematical helper. All seven metric unit tests pass.

An actual regeneration of the complete `certificate()` was exactly equal
to v3 after removing the producer field. The producer file digest changed,
so full evidence bytes differ and `theory315-metric-v4.json` is the active
append-only receipt; v3 was not overwritten. The independent Schur search
was rerun on the finalized v4 receipt: all2131 minimizer sets still agree.
Its final pins are in `theory315-review-metric-filtered-v2.json`.

```text
4440441b265a67ae2223b3b2f8154056b9521b6ad32fc338499623286cdb3dc3  apoly/theory315_metric.py
608f9dc69497742273fe74c4287ebcd048b040711ef27ccd494643dbcebd04fd  tests/test_theory315_metric.py
d36dd0001a78bde12823c7c6157426034762facc6f95493c0ba721eb961103b8  theory315-metric-v4.json
8ce777e61c6aea8bfe8e813d76ed3187a273f52cdfd78dec59ce4e221a2804a3  theory315-metric.md
```

The operational finding is repaired, not an open blocker. The review's
earlier statement that it edited no producer code describes its initial
review phase; this explicit later section records the authorized exception.
