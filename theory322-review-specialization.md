# Theory322 independent specialization review

Status: advisory skeptical review; no atlas/grammar promotion and no edits
to the reviewed mathematics or code. `automatic_promotions = 0`.
Reviewer was the separate geometry/fold worker, not the specialization
author. Review scope: actual regular representation, fixed versus varying
metric, normalized diffuse collapse, kernel/determinant discontinuity,
and generated star-algebra jump.

## 1. Frozen inputs and disposition

| Input | SHA-256 |
|---|---|
| `theory322-specialization.md` | `cf5e85a6acb98b49d9977a8460c64a6fac12b0e11a65e53bfdb85de8473df514` |
| `apoly/theory322_specialization.py` | `f04881a044e719d52ec81b4a40c2d498ab75f4f986db597753d2f4dcb507df57` |
| `tests/test_theory322_specialization.py` | `d9690f48e769ae642c929521d9abdf69f93be86804ebeca40cdebf0f56658fa5` |
| `theory322-specialization.json` | `f8fe3faf4ddcf8919b158b4f4413f3a7564f97e452606b586d9ceecd3960a223` |
| `theory322-specialization-clarification.md` | `5bf75ec3a453fb22890dfae8a3f26057fa925861243a5b5aafef8783714b4291` |

Disposition: the stated model-level results survive review **with the
trace-Hilbert receiver explicitly supplied by the clarification**. The
original proof did not specify the topology when saying that the diffuse
image is dense and nonclosed. The reviewer requested that qualifier;
the author supplied the separate append-only clarification, which was
then read and verified. No remaining mathematical blocker was found in
the reviewed scope. This does not authorize broader geometric or spectral
claims, and independent agreement does not increase source authority.

## 2. Actual algebraic specialization, not matching lengths

The ordered basis `1,u,...,u^(r-1)` of
`C[t,u]/(u^r-t)` is free over C[t] because the relation is monic. Left
multiplication is faithful: an element acting by zero sends1 to zero.
The coefficients specialize in this basis, so the same multiplication
matrix represents the specialized quotient at every t. This directly
proves the commuting specialization square; no dimension-only argument
or implicit nearby-cycle functor is needed.

At zero the algebra is `C[u]/u^r` with length r and shift J_r. At nonzero
t its polynomial has r distinct roots. The finite-flat cycle r[0] and
the chosen operator at zero therefore share a literal producer. This
still supplies neither a comparison with an unspecified elliptic family
nor a canonical analytic trace or positive metric.

An independent quotient-basis reconstruction gives, for every k>=0,

    C(t)^k e_j = t^floor((j+k)/r) e_((j+k) mod r).

Writing `k=qr+s`, exactly r-s columns have exponent q and s have exponent
q+1. The columns are orthogonal in the fixed coefficient metric, giving
the claimed two-atom squared-singular-value distribution, with coincident
atoms merged and zero-multiplicity terms ignored. At t=0 the convention
0^0=1 gives kernel dimension `alpha min(k,r)` for positive k. This also
clarifies why eigenvalue collapse does not force every singular value to
collapse: the fixed-metric family is nonnormal away from |t|=1.

## 3. Diffuse receiver and the topology clarification

For `1<=k<=r`, the trace measure is the pushforward of
`alpha dt/epsilon` under t -> t^2 in k channels, plus r-k unit channels.
The density `alpha k/(2 epsilon sqrt(lambda))` and total trace mass alpha r
follow by direct substitution. For each bounded continuous test function f,

    (alpha k/epsilon) integral_0^epsilon f(t^2)dt -> alpha k f(0).

Together with the fixed unit channels, this proves precisely the asserted
weak convergence to the special-fibre measure. The normalized measure is
essential: unnormalized dt would make the diffuse mass vanish as epsilon
tends to zero. No comparison is available without that measure choice.

The clarification correctly places d on `L2(M,tau_epsilon)`, where
`M=L-infinity((0,epsilon),M_r)`. Since C(t)^k and its adjoint are invertible
for almost every t>0, both Hilbert kernels vanish; the range is therefore
dense. For an explicit failure of closed range, choose a rank-one column
projection P_j in one of the k small-singular-value channels and let

    x_delta(t)=sqrt(epsilon/(alpha delta)) 1_(0,delta)(t) P_j,
    0<delta<epsilon.

Then `||x_delta||_2=1` and `||d x_delta||_2^2=delta^2/3`. A bounded-below
estimate cannot hold, hence the injective Hilbert operator has nonclosed
range. This is not operator-norm density in M. Reduced Hilbert cohomology
vanishes in both degrees; the ordinary cokernel is not silently discarded.

The zero fibre instead has positive trace kernel alpha k. Weak convergence
therefore fails to preserve kernel dimension even though the total mass
and every nonnegative integer moment have the asserted limits.

## 4. Heat, zeta, logarithms and metric controls

The diffuse heat integral is
`alpha k/epsilon integral_0^epsilon exp(-h t^2)dt`, yielding the stated
erf expression. The spectral zeta is
`alpha(r-k)+alpha k epsilon^(-2z)/(1-2z)`, with convergence precisely
`Re(z)<1/2`. The heat Mellin interchange additionally requires `Re(z)>0`:
the heat trace is bounded at zero and decays like h^(-1/2) at infinity.
The proof retains this correct distinction between the spectral domain
and the initial Mellin strip.

For the Laplacian, not d itself, the logarithmic moment is

    (alpha k/epsilon) integral_0^epsilon log(t^2)dt
      = 2 alpha k(log epsilon-1).

It is finite at each positive epsilon even though there is no spectral
gap. Its full Fuglede-Kadison determinant is the displayed positive
exponential and tends to zero. At the zero fibre, the full determinant
is zero because the kernel has positive trace; deleting the kernel leaves
only eigenvalue1 (or an empty positive spectrum if k=r), so the reduced
determinant is exp(0)=1. These are distinct determinant conventions. The
claim is not that every logarithmic integral is continuous under weak
convergence; the reduced convention has a jump here.

For positive t, the stated similarity
`S C(t) S^-1=t^(1/r)P` is correct in the ordered coefficient basis. The
root-evaluation matrix divided by sqrt(r) has Gram diagonal
`1,t^(2/r),...,t^(2(r-1)/r)`. Thus the paragraph's comparison of singular
values for C itself is correct; for the differential C^k its varying-metric
squared singular values are instead all t^(2k/r). No contradiction with
the fixed-metric two-atom formula exists. The condition number for t<=1
is t^(-2(r-1)/r), so the varying metric does not extend positively at zero.
The metric degeneration is a genuine adapter debt, not a coordinate
change that can be forgotten at the collision.

## 5. Independent star-closure reconstruction

The star-algebra claim admits an explicit matrix-unit proof stronger than
a dimension count. For |t|!=1,

    P_last = (C* C-I)/(|t|^2-1) = E_(r-1,r-1).

The operators `(C*)^(r-1-i) P_last` are `E_(i,r-1)` for 0<=i<r: no
wrap-around factor is crossed in these backward steps. Multiplying these
columns by one another's adjoints gives every E_ij. This works at t=0 as
well. Thus the generated unital star algebra is all M_r.

For |t|=1, C is unitary and its r eigenvalues are distinct, so its unital
star algebra is the diagonal algebra in its eigenbasis, of dimension r.
This confirms the closure jump and shows why regular representation may
commute with specialization while generated star-algebra formation does
not. It is not evidence for an invariant von Neumann algebra structure on
the nonreduced commutative zero-fibre algebra itself.

## 6. Executed exact checks and bounds

The command
`PYTHONPATH=apoly python -m unittest discover -s tests -p test_theory322_specialization.py -v`
passed all9 tests. In addition, the reviewer executed three independent
bounded reconstructions using exact `Fraction` arithmetic:

- **315 general-power checks:** r=2,...,8, k=1,...,3r,
  t in `{0,1/2,-2/3}`. The computed diagonal of `(C^k)*C^k` agreed with
  the independently counted quotient exponents q and q+1; all
  off-diagonal entries vanished. This tests beyond the service's k<=r
  range without claiming that the service accepts those inputs.
- **30 star-word closure checks:** r=2,...,6,
  t in `{0,1/2,-1/2,1,-1,2}`. Starting with I, left multiplication by C
  and C* was iterated, retaining a word only when its flattened exact
  matrix increased rational row rank. Closure dimensions were r at
  t=+/-1 and r^2 otherwise, without using the service dimension formula
  as an oracle for span membership.
- **20 matrix-unit families:** r=2,...,6,
  t in `{0,1/2,-1/2,2}`. The displayed spectral projection and backward
  columns were formed explicitly and every product checked against its
  literal E_ij matrix. This independently checks the written argument.

These computations validate their finite bounds; the unrestricted
statements rest on the displayed algebraic derivations. The service
accepts only rational real parameters, r between2 and12, k between1 and r,
and its declared finite positive measures and coefficient metric. The
complex-parameter mathematics is not mislabeled as fully executed by that
bounded service. No formal kernel verification or new external source
intake occurred in this review.

The needed topology qualifier is resolved by the pinned clarification.
All remaining boundary conditions in the proof must survive integration:
fixed chosen metric and trace, normalized parameter measure, distinguished
full versus reduced determinant, fixed supplied finite-flat family, and
no inference from the collision to any standing hard benchmark discharge.
