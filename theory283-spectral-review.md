# Theory283 spectral receiver — independent skeptical review

Reviewer: AC-lane author, not the spectral author. Advisory verdict: accept
the stated noncommuting-coupling, framed-measure and finite-control claims,
with their written analytic authority and explicit limitations.
`automatic_promotions=0`. This is not independent formal verification of
infinite functional calculus.

The review design was frozen before execution, SHA256
`97379e7444289c38c3255a422709f0b368a8eafd18ba0f81f590688e90c84768`.
The first run passed, receipt SHA256
`f632a0314d4e826f2f994c68deaf4b102ec10f5250be862a248aa6143578ee02`.
The independent script imports neither the author algorithm nor any other
repository arithmetic. The author receipt is read only for comparison.

## Infinite receiver and normalization

The block inverse is correct without commuting U and L. The two triangle
norm inequalities give `||B||<=M+c` and
`||B^-1||<=g^-1+c*g^-2`, hence the claimed compact positive spectral box.
The inherited actual free-tree gap is a necessary input; it is not derived
from these finite tests or from abelianization.

I verified the determinant input in de la Harpe: the invertible determinant
is multiplicative, and the exponential formula uses the real trace. These
apply to the matrix finite von Neumann algebra with its displayed normalized
trace. [Source, Sections 3 and 6](https://arxiv.org/pdf/1107.1059).
Here `det(diag(L,L))=det_tau(L)`, not its square, precisely because the
matrix trace is divided by two. The off-diagonal nilpotent has trace zero
and its exponential is `1+N`. Therefore `det(B*B)=det_tau(L)^2=729/64`.
This checks both the noncommuting factorization and the normalization; the
finite ordinary determinant is not silently substituted for it.

The positive compact spectral box makes the complex power trace entire;
dominated scalar functional calculus gives the heat-Mellin identity in
`Re z>0` and its stated gamma residues. These facts supply no exact lower
edge, edge exponent, finite Fox-H packet or determinant-approximation theorem.

## Independent mixed-moment derivation

Set `A=L^2`, `Q=cLU`, `S=cU*L`, `D=A+c^2`. Expanding closed block paths and
using only trace cyclicity gives the unnormalized third trace

`tau(A^3+D^3)+3tau(AQS+DSQ)`.

Now `QS=c^2 A`, whereas `SQ=c^2 U*AU` must retain its conjugation. Dividing
by two gives exactly the displayed term `(3/2)c^2 tau(A U*AU)` and all the
other coefficients in the manuscript. The first two moments likewise use
only cyclicity and unitarity. No commutativity assumption enters this step.

The support-overlap proof for `T_m` also checks out. Pure x-words contribute
530 after nontrivial conjugation. At distance one exactly four mixed words
remain in the length-two support. At distance at least two none survive.
This proves the all-m statement; checking m up to twelve is only a companion.
Constancy of this one correlation at m>=2 does not identify whole laws.

The independent computation acts successively by B and B* on actual
`(matrix slot,reduced free word)` basis vectors. Its reducer deletes adjacent
inverse pairs repeatedly, and it never imports the author's sparse matrix
multiplication. It matched all 32 supplied scalar AND framed moments.
It additionally checked 84 parameter/moment rows for c=0,1,2; m=0..6;
p=0..3, and 84 signed-frame identities, plus thirteen direct support
correlations. The c=0 rows are a normalization hostile, not a changed theorem.

## Fixed frame, resolvent and finite singular mode

The map `id_M2 tensor tau` is unital completely positive, so applying it to
the spectral projection measure gives a positive matrix-valued measure.
Compact support and polynomial approximation determine every entry measure
from all matrix moments. This is the framed one-operator measure only.
The diagonal conjugation `diag(1,-1)` fixes both corner projections but flips
off-diagonal entries, which are already nonzero in the first moment for
m=0,1. Thus the manuscript correctly distinguishes full matrix units from
merely two corner observers. No intrinsic inequivalence of unframed unitary
conjugates is claimed.

For nonreal z the lower diagonal resolvent and full resolvent exist, so
ordinary operator block elimination gives the stated Schur complement in
the von Neumann algebra. The nonmultiplicative conditional expectation
cannot cross either inverse. An exact independent test on
`L=diag(2,5), U=swap, c=3, z=1+i` verifies the formula and rejects commuting
away U.

I also checked a new connected four-regular six-vertex graph: K6 minus its
opposite perfect matching, with a vertex transposition not commuting with
its Laplacian. This retains the constant zero mode and verifies exactly
`pdet Delta=c^2(pdet L)^4`, with corank one. It tests the new finite claim's
actual noncommuting scope, not just a diagonal matrix substitute or a
claimed infinite tower limit.

No mathematical correction is required. The principal residuals remain
higher mixed moments, actual supplied intertwiners, exact edge behavior and
any general approximation theorem. Every code/source/receipt dependency of
this bounded review is SHA-pinned in its frozen design.
