# Geometric cyclic covers: positive metric transport without a uniform gap

Authority: the elementary all-degree proofs below, exact rational companions,
and explicitly identified inherited circle formulas. No finite sample proves
the continuum claims. This is a new positive geometric receiver for the
Theory324 metric criterion, not a removal of its star-collision obstruction.

## 1. Finite etale geometry supplies the metric and trace

Over `R=Q[r,r^-1,z,z^-1]` take

    B_n=R[x]/(x^n-r^n z), n>=1.

It is finite free of degree n. Since x and n are units, its derivative
`n x^(n-1)` is invertible: this is an actual finite etale cover. Restrict
the base to real r>0 and |z|=1. The involution is `r*=r`, `z*=z^-1`,
`x*=r^2/x` and complex conjugation on coefficients. It respects the
relation and squares to the identity. The normalized algebraic trace

    <f,g>_z = (1/n) Tr_(B_n/C)(f* g)
            = (1/n) sum_(w^n=z) conjugate(f(rw)) g(rw)                 (1)

is positive definite. In the monomial basis 1,x,...,x^(n-1) its Gram
matrix is `G_r=diag(1,r^2,...,r^(2n-2))`. This is derived from geometric
evaluation and the involution, not entered as a metric assertion.

In the balanced algebraic basis `1,x/r,...,(x/r)^(n-1)`, (1) is the
identity and multiplication by x is `r U_z`, where U_z is the cyclic shift
with last entry z; `U_z* U_z=1`. If D=diag(1,r,...,r^(n-1)), then
`D C_mon = r U_z D` and `C_mon* G_r C_mon = r^2 G_r`.
For r in [1/2,2], the monomial metric satisfies

    2^(-2(n-1)) I <= G_r <= 2^(2(n-1)) I.                            (2)

These constants are uniform in r and z for each fixed n, not uniform in n.
The balanced basis is an isometry for every n. The transformation uses the
specified invertible parameter r; it does not extend through r=0.

Local root evaluation divided by sqrt(n) is unitary in this basis. A choice
of the n roots need not extend around the base circle: root labels permute.
The direct-image Hilbert bundle and (1) do glue, since permutations are
unitary. Forgetting root monodromy would falsely turn a local diagonalization
into a global labeling. Keeping the whole fibre gives a valid typed fold.

Use `N_n=L-infinity(S1_z,M_n(C))` with the specified trace
`tau_n(T)=integral Tr(T(z))/n dz/(2*pi)`. On its standard right module,
left multiplication by `A_r=r U_z-1` defines a two-term complex. The
coefficient matrix trace, its Haar measure, and ordinary chain degrees 0,1
are separate data. No isomorphism of the full matrix algebra with a
commutative algebra is claimed.

## 2. Cover disintegration and exact trace spectral measure

For any integrable function f on S1,

    integral_(z) (1/n) sum_(w^n=z) f(w) dz/(2*pi)
      = integral_(w) f(w) dw/(2*pi).                                 (3)

Proof: partition the w-circle into n half-open root arcs, substitute
arg(z)=n arg(w), and sum. Endpoints have measure zero. Formula (3) is
compatible with composing degree n and m covers: averaging over n then m
roots is the same as averaging over nm roots. Trace normalization is
essential. This is an actual geometric measure-preserving transport, not
an equality inferred from matching ranks.

Consequently `L_r=A_r* A_r` has trace spectral measure independent of n,
the pushforward of normalized Haar by

    lambda_r(theta)=1+r^2-2r cos(theta)
                   =(r-1)^2+4r sin^2(theta/2).                       (4)

Its CDF, for r>0, is zero below (r-1)^2, one above (r+1)^2, and otherwise

    N_r(lambda)=(2/pi) asin sqrt((lambda-(r-1)^2)/(4r)).               (5)

There is no atom at zero, even at r=1. The diffuse reduced homology has
trace dimension zero in both degrees. At r=1 the range is not closed:
positive-measure arcs have arbitrarily small nonzero lambda. For r!=1
the gap is (r-1)^2 and the inverse is bounded. Spectral projection traces
`tau_n(1_[0,lambda](L_r))=N_r(lambda)` give genuine continuously varying
real module dimensions without fractional chain degrees or fractional cells.

The point fibre (r,z)=(1,1) instead has matrix kernel trace 1/n. A
measure-zero fibre cannot be substituted for the diffuse kernel. With
unnormalized matrix trace, all diffuse masses are multiplied by n.

For h>0, expansion into Fourier modes gives

    tau_n(exp(-h L_r))=exp(-h(1+r^2)) I_0(2hr),
    I_0(u)=sum_(k>=0) (u^2/4)^k/(k!)^2.                              (6)

Absolute uniform convergence justifies integration termwise. At r=1,
(5)-(6) and the log moment below recover the already registered Theory200
circle receiver and Theory214 trace-measure lineage. They are not claimed
as newly discovered special functions. The new content is the native
finite-etale metric construction, radial no-gap uniform control and its
finite-cover sampling obstruction.

## 3. Uniform logarithmic control while the gap closes

For all r in [1/2,2], `0<=L_r<=9`. For 0<lambda<1, (5) and
`asin(u)<=pi*u/2` imply `N_r(lambda)<=sqrt(lambda)`; the same bound holds
when lambda is below the lower support edge. Integration by parts gives

    integral_(0<lambda<=delta) |log(lambda)| dN_r(lambda)
      <= sqrt(delta)(|log(delta)|+2), 0<delta<1.                     (7)

There are no zero atoms to subtract. The bound is uniform in r and n and
tends to zero as delta tends to zero. Infinity tails vanish beyond 9.
Weak convergence under r_j->r follows directly from (4) and bounded
convergence for continuous test functions. Truncating the logarithm and
using (7) therefore proves convergence of logarithmic moments, including
through r=1 where every uniform positive-gap hypothesis fails.

For r<1, the absolutely convergent series for log(1-r exp(i theta)) has
zero mean. For r>1 factor out r and apply the same argument to 1/r.
The preceding uniform-tail argument supplies the value at r=1. Thus

    log det_tau'(L_r) = 2 log max(1,r),
    log det_tau'(|A_r|) = log max(1,r).                               (8)

The two conventions must not be interchanged. The logarithmic determinant
is continuous but has a derivative jump at r=1. The kernel trace stays
zero there. A cusp in this observer is therefore not evidence of a
homology jump. This supplies a constructive positive answer to the metric
frontier, complementary to Theory324's collapsing-evaluation-metric family.

## 4. Uniform diffuse control does not license moving finite quotients

At z=1, the finite cyclic matrix has eigenvalues r*zeta_j-1 and

    det(L_(r,1)) = (r^n-1)^2, r!=1.

At r=1 its reduced determinant is n^2 (empty product 1 for n=1), since
`product_(j=1)^(n-1) (1-zeta_j)=n`. Fixed-r finite averages converge
weakly to (4); the r=1 reduced normalized log is 2 log(n)/n ->0.

But let `r_n=(1+2^(-n^2))^(1/n)`. Then r_n->1, every finite matrix is
invertible, and its exact normalized log determinant equals

    (1/n) log((r_n^n-1)^2) = -2n log(2) -> -infinity.                (9)

Its empirical spectral measures still converge weakly to N_1: the radius
perturbation tends uniformly to zero, and roots of unity are equidistributed
(proved for continuous functions by ordinary Riemann sums). Their zero
atoms are all zero. Thus even weak convergence plus zero-atom convergence,
actual geometric cover ancestry and positive metrics are insufficient for
this diagonal finite-sampling limit. The atom at the root 1 contributes
the unbounded negative logarithm and violates uniform log integrability.

This does not contradict (7): the finite point-fibre trace is not the
Haar-integrated trace in (3). It does not refute fixed-operator approximation
theorems: the operator r_n U-1 changes with n. Finite-cover functoriality
and a finite-cover approximation limit are distinct typed operations.

## 5. Executable scope and remaining debt

The strict service accepts n=1..12, rational r in [1/2,2], and the rational
circle points z=+/-1. It checks the actual Gram/isometry identities,
finite determinant and rank, and retains the written diffuse formulas and
uniform-tail certificate. Its finite tests do not prove the all-circle
theorem. Parameter 0, unnormalized trace, point measure substituted for
Haar, invented spectral atoms, and unsupported branch/metric fields reject.
The diagonal hostile (9) is recorded symbolically with exact powers of 2;
floating underflow is not used as evidence.

This receiver provides no measurable boundary map, building globalization,
perfectoid realization, or universal Hodge-cycle producer. It does give a
native positive tracial-module client, explicit cover-fold residuals, and
an effective no-gap logarithmic modulus available to those lines after
their own comparison maps are supplied. The geometric r=0 degeneration
remains outside its etale and positive-metric domain.
