# Theory276 — independent skeptical review of native arithmetic cofibers

ADVISORY independent reconstruction. Baseline
b093fb46ba89cd06bb84a5631753ab3dd94b5049; automatic_promotions=0.
Reviewed theory276-solid.md SHA-256
ca6170355f9b02e5b441994434c45ea98625e0274939bfb93392b1d33fcd4cff
and theory276-solid.json SHA-256
aba7f34195b92781a95310f74ea0adb0c6db5f11e05de5ef89c40b55cf6e85f6.
The author and reviewer are separate agents. No author proof, source
mirror, authoritative manifest or old evidence was changed by this review.

## Verdict

No blocking defect was found in the stated coprime integer family.
The ordinary quotient, actual native tower/completion construction,
native CRT triangle, rational invisible cofiber and equivariant slope
separation withstand independent reconstruction with the printed guards.

This is not verification of the entire solid-category foundation from
scratch. The necessary Theory273–275 local foundations were checked as
proof inputs: compactness in the stated categories, the actual adjunction,
coherent scalar actions, exact sections, and finite-cell obstruction.
The review does not infer native maps from equal section groups.

## 1. Ordinary arithmetic, including a nonunit and negative numerator

Let A=Z[[t]], b>=2 and gcd(a,b)=1. Multiplication by a-bL on A^N is
injective: a^k x_n=b^k x_(n+k), and coefficientwise coprimality forces
each integer coefficient of x_n to be divisible by all b^k.

The weighted sum sum b^n a^(-n-1)y_n is legitimate in Z_b coefficient
by coefficient, including negative a and composite b; a is a unit in
every prime factor of Z_b. Telescoping gives x0 in that completion,
so the image vanishes modulo A. If the sum is h in A, the reconstructed
numerator

    a^n h - sum_(i<n) a^(n-1-i)b^i y_i

belongs simultaneously to A and b^n Z_b[[t]]. The equality
Z intersection b^n Z_b=b^n Z gives its coefficientwise integral
divisibility. This proves the converse without inverting a in A.

Digit recursion beta_(n+1)=(a beta_n-y_n)/b, with y_n a residue digit
of a beta_n, proves surjectivity. Grouping the digits for each
t-coefficient gives actual elements of A; no uniform archimedean size
or hidden interchange of completions is required. Multiplication by a
formal series is compatible because each coefficient uses a finite sum.

Consequently the cofiber's section complex is concentrated in degree
zero and equals (Z_b[[t]]/A)[1/t]. Localization at t is exact and
takes place after forming the all-coordinate module.

The infinite-rank argument is valid even though the quotient has some
integer torsion: choose arbitrarily many constants independent with 1
over Q in Q tensor Z_b. A C= A[1/t] linear relation, after clearing one
t-pole, gives a separate integral relation at every coefficient; every
coefficient vanishes. Thus it contains free C-submodules of every finite
rank. Compactness of the ACTUAL native cofiber Z in N then makes
QZ=0 impossible: an R-cellular compact object has perfect sections,
which have finite rank after localization to Frac(C). Section
nonconservativity is not used positively.

## 2. Native cotensor and the shift convention

The crucial construction is not the section calculation. The two-term
free abelian resolution

    Z[z] --(a-bz)--> Z[z] -> Z[1/b]

is exact. Bezout ra+sb=1 gives the inverse of b in its quotient as
rz+s; evaluation z=a/b supplies the inverse comparison. The polynomial
map is injective.

The actual algebraic category admits derived Z-cotensors. Applying one
to this free resolution replaces each free direct sum by the actual
product Y, and transposes multiplication by z to the coordinate LEFT
shift. Therefore its fiber is RHom_Z(Z[1/b],E), natively.

The same cotensor takes the filtered presentation of Z[1/b] with bonding
maps b to the derived inverse b-tower on E. Cofiber equals fiber[1].
Only after this identification is t localized. Nothing commutes
t-localization through an infinite product or an inverse limit.

I also reconstructed the displayed Bezout chain comparisons. Their
degree-zero composites substitute v+s d(v), where d is a-bv or 1-bv.
The difference of a polynomial under this substitution is divisible
by d with an INTEGRAL quotient; multiplying by d gives the degree-zero
homotopy identity, and injectivity of d gives the other identity.
Dualizing uses finite polynomials in each output coordinate, so it
produces actual row-finite product maps preserving common t-poles.
For a=5,b=6 this still works although 5 is not inverted on E.

Thus same-b Z objects are equivalent underneath their L-action.
The equivalence is not licensed to identify their original shifts.

## 3. Completion and the actual CRT residual

The diagram E --b^n--> E -> E/b^n has bonding map b on the left and
identity in the middle. Its inverse limit is a triangle from the
derived b-tower to E to Lambda_b E. This verifies

    Z_ab = cofib(E -> Lambda_b E)[1/t]

with the claimed shift and native objects.

Finite CRT coefficient isomorphisms Z/b^n -> directsum_p Z/p^(n v_p(b))
are compatible with reduction. Tensoring those genuine coefficient
maps with E precedes taking any limit. Finite products commute with
inverse limits and each prime-power subsequence is cofinal. This
proves the native completion decomposition, not just an isomorphism
between ordinary rings.

For r distinct prime divisors, factor E->product Lambda_p E through
the diagonal E->E^r. The cofiber-of-composite triangle has first term
cofib(diag)=E^(r-1), second term the b-completion cofiber, and third
term the sum of the prime-completion cofibers. After t-localization
its first term is R^(r-1), exactly as in the author's equation (15).
Q kills that term, giving the underlying W decomposition.

The ordinary kernel A^r/diagonal A explains why it would be wrong
to remove the first term before applying Q. For two primes, the
integral pair (1,0) is not in the diagonal lattice even though each
entry vanishes in its separate completion quotient. This is the
correct CRT hostile. No splitting in N or original-shift-equivariant
decomposition is inferred.

## 4. Prime reduction and genuine rationality

Finite colimits commute with products in a stable category because
finite colimits are finite limits. Derived reduction of Y modulo ell
is therefore the product of E/ell, with its actual F_ell action;
ordinary algebraicity excludes a spectral Moore-object substitution.

If ell divides b, a-bL reduces to the invertible scalar a. If ell does
not divide b, the map

    sequence -> (x0, (a x_n-b x_(n+1))_n)

is a native product equivalence: the inverse solves recursively using
b^(-1), with only finitely many inputs in any coordinate. This includes
ell dividing a. The native fiber is E/ell and the cofiber after
t-localization is (R/ell)[1].

Hence Z_ab/ell is either zero or finite R-cellular. Exact Q kills both,
so every prime acts invertibly on W_ab. The unit into ordinary derived
Q-rationalization is an equivalence, while the independent compact-rank
argument makes W nonzero. This proves native rationality, not a vacuous
statement about its zero sections.

The stronger claim for Z itself is correctly denied: at ell not
dividing b, its reduction is the nonzero (R/ell)[1]. Sections detect
the already supplied R/ell through F_ell((t)); they are not being used
to build Z. For (a,b)=(2,4), the operator mod2 is zero and its invisible
cofiber contains H/2, preserving the essential coprimality hostile.

The allowed central scalar extension is C tensor_Z Q. It does not
include arbitrary rational formal series: coefficients 2^(-n) have no
single integer denominator. This coefficient guard is necessary.

## 5. Coherent slopes versus all underlying maps

The resolution carries the actual Z[z] action through z=a/b on
Z[1/b]. Derived cotensor transfers that coherent action, with z acting
as the original coordinate shift. After localizing t this factors
through C[1/b]; equivalently the regular quotient
C[z]/(a-bz)=C[1/b] supplies the coherent module structure.
Applying the C-linear exact reflector Q preserves it.

For two distinct rational slopes, the central action of z on the
C[z]-equivariant mapping spectrum can be computed from either endpoint.
Their difference is therefore nullhomotopic on that spectrum, but is
also a nonzero rational scalar and hence an equivalence. The entire
mapping spectrum is contractible. Coherence is what justifies this
all-degree claim; it is not derived merely from a pi0 commutator test.

This has no consequence for arbitrary underlying morphisms. The
specific nonzero equivalence W_1,2 ≃ W_3,2 is a decisive hostile to
that enlargement. Likewise the prime-support decomposition has no
claim of preserving the original L eigenvalues. Equal prime support
is only a sufficient underlying-equivalence condition, not a full
classification.

## 6. Checks and limits of the review

The independent companion apoly/theory276_solid_review.py imports none
of the author code. It uses exact polynomial DIVISION to reconstruct
the homotopy, checks both identities for degrees 0–13 on seven signed
coprime pairs, checks integral recurrence recovery, and checks six
finite CRT levels: 510 exact checks pass. These are one algebraic
family, not 510 independent mathematical trajectories.

The author's 15 new unit tests also pass. Neither test set evaluates
a native solid category, certifies infinite limits, solves arbitrary
formal series or formally verifies these geometric/category arguments.
The all-index proofs above carry those obligations.

No revision is required for the scoped claims. Residuals remain:
noncoprime/higher-degree/t-dependent classification, possible further
underlying equivalences among prime-support sums, and the missing
specified geometric/perfectoid descent/ComparisonNerve adapter. All
standing hard gates and the inherited fixed-E exchange are unchanged.
Main alone may admit the reviewed results.
