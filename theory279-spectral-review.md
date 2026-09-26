# Theory279 — independent character-kernel and logarithmic-cover review

ADVISORY independent receiver-local reconstruction; `automatic_promotions=0`.
The reviewer did not author or modify the spectral proof or computational
receipt. Main alone admits claims. Verdict: accept the guarded statements;
no blocking mathematical defect was found.

The current proof is pinned at
`28cca3b338f5697e56d5d22368b55794040c111bf6d54fac4eadfed1aeb11501`.
The original finite receipt intentionally retains the earlier draft proof
hash `16355917935020cdf737dc5168d0a1e977cff2bf7898420b90de907b61fc1495`.
`theory279-spectral-proof-addendum.json` explains the intervening insertion
of the already-computed moments 18 and 16. The review targets the current
proof together with that original receipt and the addendum; it does not
silently rewrite the historical computation pin.

## 1. Kernel intersections and exact positive products

Let chi_1=u, chi_2=v and chi_3=uv. Membership in any two kernels forces
membership in the third, so every pairwise intersection is K_0. Ordinary
inclusion-exclusion gives nullity k_1+k_2+k_3-2k_0 and the stated rank.
The identity character value at the group identity ensures an actual zero
eigenvalue for every finite quotient, even when the support is nonempty.

For fixed i, chi_i has image order n_i and each image element has k_i
preimages. Thus its product on G minus K_i is n_i^(2k_i). Its restriction
to K_j, j!=i, has kernel K_0 and hence image order h_j=k_j/k_0, with
k_0 copies of every image element. The product on K_j minus K_i is
h_j^(2k_0). The two sets to remove are disjoint, since their intersection
is contained in K_i. Dividing these NONZERO products proves exactly

    P_i = n_i^(2k_i)/(h_j h_k)^(2k_0).

This is valid even when a character is trivial. For instance, if chi_i
is trivial, its own product is empty and the other two restrictions give
the cancelling numerator/denominator for the remaining factors. If three
proper kernels cover G (possible over Z/2), the same argument still gives
all P_i=1. There is no hidden division by a zero spectral factor.

For integral positive weights, the actual boundary is the product of the
integer translation operators (1-U_i)^w_i. Fourier diagonalization of
its Gram matrix gives precisely the displayed eigenvalues. Noninteger
positive weights define a continuous nonnegative multiplier, but not
this integral boundary. The proof maintains that distinction.

## 2. Why the singular logarithm is controlled

Every squared chord is (1-zeta^k)(1-zeta^-k), an algebraic integer in the
cyclotomic field. The support T is stable under g->ag for every unit a
modulo N. Such multiplication is precisely the permutation implementing
the corresponding Galois automorphism. Therefore each P_i is fixed by
the entire Galois group and is a rational algebraic integer. It is a
strictly positive real number, so it is a positive integer.

This step provides the essential lower bound: log P_i>=0. The explicit
denominator h_j h_k>=1 gives log P_i<=2k_i log n_i. With w_i>0 this proves

    0 <= N^-2 log pdet <= 2 sum_i w_i log(n_i)/n_i.

The union bound gives normalized nullity at most sum_i 1/n_i. Thus for
fixed weights and all three orders tending to infinity, normalized log
pdet tends to zero, the N^2-th root pdet tends to one, and normalized
nullity tends to zero. No weak-limit passage through log is used.

For a fixed nonsingular integer matrix all three row forms are nonzero:
the row sum cannot vanish without singularity. The exact character order
is N/gcd(N,ell_1,ell_2). The gcd is bounded by the fixed row content,
giving n_i comparable to N and the stated O(log N/N) bound. The weights
are fixed in the limit theorem; no uncontrolled growing-weight version
is inferred from this estimate.

The infinite torus endomorphism associated to a nonsingular A preserves
Haar pushforward. Indeed every nonzero Fourier character pulls back along
the injective integer map A^T to another nonzero character. Each individual
nonzero row character therefore pushes Haar to circle Haar. The function
log|1-e^(it)| is integrable (its only local singularity is logarithmic),
and its circle integral is zero. An elementary verification uses
I=integral_0^(pi/2) log sin(t) dt, equality of the sine and cosine integrals,
and sin(2t)=2sin(t)cos(t), giving I=-(pi/2)log 2. Summing the three weighted
integrals yields zero. The infinite multiplier is positive almost everywhere,
so its positive Fuglede–Kadison determinant is one in the stated scalar
abelian receiver. This is not the ordinary finite determinant, which is zero.

## 3. Exact Fourier escape scope and the dynamic obstruction

For uniform x in (Z/N)^2 the h-th Fourier coefficient of the image Ax is
the normalized sum of exp(2pi i(A^T h).x/N). This sum is exactly 1 if
A^T h=0 modulo N and exactly 0 otherwise. Weak convergence of image
measures to Haar therefore forces eventual vanishing for each fixed
nonzero h. Conversely that condition, applied to finite trigonometric
polynomials and then uniform approximation, implies weak convergence.

The criterion is an iff for the ENTIRE IMAGE MEASURE approaching Haar.
For a fixed continuous spectral multiplier it is consequently sufficient
for convergence of bounded continuous spectral observers. The proof does
not claim it is necessary for every possible single spectral pushforward;
different image measures can in principle share an observer's law.

For A_N with rows (1,0),(2,N), the fixed nonzero mode h=(-2,1) satisfies
A_N^T h=(0,N)=0 modulo N. The finite image is the circle v=u^2. Along
N coprime to 6, all three addressed orders equal N, K_i=K_0 has size N,
rank=N^2-N and pdet=N^(2N(w_1+w_2+w_3)). Thus the logarithmic theorem
does apply, while Haar image convergence fails. Uniform roots on the circle
converge to circle Haar, giving the specified limiting circle spectral law.

For weights (1,2,1), independently expand the boundary polynomials

    B_circle=(1-z)(1-z^2)^2(1-z^3),
    B_torus=(1-x)(1-y)^2(1-xy).

Their squared coefficient norms, hence their first Gram moments, are
18 and 16. In the circle case the coefficient sequence is
(1,-1,-2,1,2,1,-2,-1,1), whose squared sum is 18. The torus polynomial
has eight coefficients of absolute value one and two of absolute value
two, giving 16. Since the multiplier has a fixed compact range, the first
moment is a bounded continuous observer on that range and really separates
the limiting laws. This does not just assert that the supporting subtori differ.

For diag(1,N), the second finite character is trivial, so every finite
eigenvalue is zero and pdet is the empty product one. The order guard
fails (n_2=1), normalized nullity is one, and infinite Haar preservation
does not repair that finite degeneration.

## 4. Independent exact companions and authority

`apoly/theory279_spectral_review.py` constructs each squared chord as a
polynomial modulo the cyclotomic polynomial and multiplies over directly
enumerated support. It uses no author helper for this reference. Forty-two
cases (six integral matrices and N=2..8) verify the individual factor
products, pairwise kernels, rank and positive-integer bounds. Six additional
Gram reconstructions use an independently binomial-expanded integer boundary
and its exact characteristic polynomial. The moments and four dynamic
prime-sized quotients are separately checked. All pass with actual SymPy
1.14.0 through the audit wrapper and PYTHONDONTWRITEBYTECODE=1.

The current author's six spectral tests and four native tests also pass
(ten tests in one read-only run). Their code was imported in test mode;
the receipt-writing build entry point was not executed. The independent
mathematical reference imports none of those helpers; only the native
receiver tests deliberately call the public implementation under review.

These computations do not prove the analytic limits, evaluate nonabelian
approximations, or discharge standing benchmark obligations. The proofs
above supply the all-index and limiting statements. No source mirror,
author artifact, atlas, grammar or maintained default was changed. General
nonabelian determinant approximation, arbitrary singular-log limits and
global benchmark discharges remain outside this result.
