# Theory274 — independent review of the continuous spectral receiver

Reviewer: the disjoint solid-construction agent, not the Mellin author.
Baseline `edbb7273ac0c3ef3e5a08277ed281c5ee6b76edc`; automatic promotions
remain zero. Read the entire Mellin proof and shared finite checker/tests.
No author proof, checker, source mirror, atlas or grammar was edited.

## Verdict and required wording correction

The distribution, operator, determinant, transform, collision and heat
asymptotic arguments reconstruct correctly under the positive-real-rate
and finite-rank-list guards. One statement must be corrected before an
unqualified admission: Section 2's phrase **“actual acyclic”** is false
for ordinary algebraic homology. The operator has dense nonclosed proper
image, so its unreduced degree-zero homology is nonzero. Replace that
phrase by **“actual reduced-L2-acyclic”** and explicitly distinguish the
unreduced quotient from the zero reduced homology.

Also specify that L2(A,tau) is a Hilbert space with its right A-action,
i.e. the standard finite Hilbert von Neumann module. It is not being
used as an A-valued Hilbert C*-module; products of arbitrary L2 elements
need only lie in L1. Bounded A-linear multiplication has the ordinary
Hilbert-space adjoint and supplies precisely the needed operator category.
These are scope/terminology corrections, not changes to the displayed
spectral or determinant formulas. Main was notified separately.

## 1. Positivity, operator and actual homology

The pushforward of independent exponentials is a positive probability law
without relying on signs in a partial-fraction expansion. For every
0<lambda<1 its density is positive, including colliding rates. For the
distinct-rate formula the residues have coefficients
prod(a_k)/prod_{k!=j}(a_k-a_j); the change of variables lambda=exp(-T)
supplies exactly the extra lambda^(-1) in the submitted density.

Multiplication by sqrt(lambda) is a bounded positive contraction on the
standard Hilbert von Neumann module, commutes with its right A-action,
and has trivial kernel. Its range is dense because its orthogonal
complement equals the kernel of its adjoint. The normalized vectors
supported below epsilon show it is not bounded below. An injective
bounded operator with closed range has bounded inverse onto its image,
so this proves nonclosed range.

An explicit unreduced-homology witness is also available. Let f_n be the
normalized indicator of the disjoint band
(4^(-(n+1)),4^(-n)), n>=1. All those bands have positive measure. Then
g=sum_n 2^(-n)f_n lies in L2, whereas

    ||lambda^(-1/2) g||_2^2 >= sum_n 4^(-n) 4^n = infinity.

Thus g is not in the range of d. The degree-zero algebraic quotient is
nonzero, while its separated/reduced quotient is zero. Both Laplacians
are indeed multiplication by lambda, so both reduced Betti numbers
vanish. Trace dimension one is the standard-module dimension, not the
ordinary Hilbert-space dimension.

## 2. Collision and determinant continuity

For Re(s)<min a_j, absolute integrability reduces to the product of
the real exponential moments at Re(s); independence gives the claimed
product a_j/(a_j-s). The finite log moment is the expectation of -sum T_j,
so its absolute value is integrable and the logarithmic determinants of
Delta and d are respectively -sum 1/a_j and half that value.

Under the common coupling T_j=U_j/a_j, any rate collision staying above
epsilon has the integrable dominator sum U_j/epsilon. This proves L1
convergence of the log eigenvalue and hence convergence of the determinant
values. Weak convergence by itself would not justify this step; the
submitted proof supplies exactly the additional uniform integrability.
No operator-norm convergence between changing von Neumann algebras is
required or proved.

At equal rates the sum is Gamma/Erlang distributed. Its pushforward is
a^r lambda^(a-1)(-log lambda)^(r-1)/(r-1)!, and its lower spectral
distribution is the submitted lambda^a times the truncated exponential.
Its logarithmic distribution exponent is a independently of r, whereas
the transform has a genuine order-r pole at a. There is no cancellation:
Gamma(a) and a^r are nonzero for a>0.

## 3. Heat transform, contour and remainder

The heat function is entire by uniform domination exp(|t|) on each compact
t-set. Absolute Mellin integration is precisely
Gamma(sigma) E(lambda^(-sigma)), finite for
0<sigma<min a_j. This independently derives the asserted strip and formula.
The upward contour, t^(-s) normalization and inverse factor 1/(2 pi i)
match [DLMF 2.5.1–2](https://dlmf.nist.gov/2.5); the Gamma integral
matches [DLMF 5.9](https://dlmf.nist.gov/5.9). The source pages were
opened directly after main's blind-freeze authorization. These are
normalization checks; they do not supply the family-specific probability
or operator construction.

For c in the strip, g(x)=exp(cx)h(exp(x)) is smooth and integrable.
Its Fourier transform has the Gamma vertical exponential decay times
the rational product. It is integrable, giving pointwise Fourier/Mellin
inversion. On compact subsectors of |arg t|<pi/2 the decay remains
uniformly exponential, proving a holomorphic integral there. The entire
heat function extends this germ; no broader vertical-contour claim is
needed.

The unusually strong remainder O(exp(-t)t^(-r)) in equation (4) is
correct, not merely an O(exp(-t)/t) estimate. The difference between the
finite-u integral and its whole positive-axis polynomial integral is

    -a^r/(r-1)! * t^(-a)
      * integral_t^infinity exp(-u) u^(a-1)
          (log t-log u)^(r-1) du.

With u=t+v, t>=1, its absolute integrand apart from the constant is bounded by

    exp(-t) t^(-r) exp(-v)
      * v^(r-1) (1+v)^max(a-1,0).

This is integrable independently of t for fixed a>0 and integer r>=1.
It proves the submitted remainder in all the claimed cases, including
0<a<1 and r=1. Expanding the whole-axis polynomial yields exactly
(-1)^j binom(r-1,j) Gamma^(j)(a), so the signs are correct. No contour
orientation or formal residue closure is used in this proof.

## 4. Finite observer hostile and independent arithmetic

Shifted Rodrigues gives

    L_m(lambda)=1/m! * d^m/dlambda^m [lambda^m(lambda-1)^m].

Integration by parts m times proves every lower moment vanishes and gives
the first nonzero one as (m!)^2/(2m+1)!. Thus the densities differ at
exactly the claimed next heat coefficient. Positivity follows from
|P_m(x)|<=1 on [-1,1]; for instance its standard elementary integral
representation averages (x+i sqrt(1-x^2) cos(theta))^m, whose modulus
is at most one. The bound 0<|epsilon|<1 then gives strict positivity.

Independent standard-library rational arithmetic, importing no author
module, checked 90 shifted-Legendre integrals through degree 12, 60
partial-fraction moment identities for three distinct-rate families,
and their three log-moment identities. These finite shadows do not prove
the all-positive-rate analytic statements.

The submitted shared suite also passed all four tests under the repository's
audit runtime. Its 84 rational repeated-rate moments compare closed
formulas, not quadrature; its two collision identities are symbolic
rational identities. The Hodge checks executed as part of that shared
suite are outside this review's mathematical adjudication. Two earlier
invocations failed only at environment setup: system Python lacked SymPy,
and the audit wrapper required an absolute script path. Neither failure
reached a mathematical assertion; both are retained in the JSON ledger.

## 5. Admission boundary

Subject to the reduced-acyclicity correction above, there is no remaining
blocking mathematical error in this receiver. The evidence does not
identify A with a prescribed group von Neumann algebra or a subfactor
standard invariant, produce group-Laplacian coefficients, or assign a
torsion sign convention. It is an actual commutative finite-von-Neumann
spectral/Hilbert-complex receiver, not only a distribution label; the
standing benchmark adapters remain open. No Lean or all-index numerical
verification is claimed. Main alone owns final admission.
