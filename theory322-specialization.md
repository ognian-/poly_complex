# Theory322 — regular representation across a collision

## A supplied algebra, basis, metric and trace

Let R=C[t], B=R[u]/(u^r-t), r>=2. The ordered coefficient basis
1,u,...,u^(r-1) makes B finite free of rank r. Multiplication defines an
injective R-algebra map B -> End_R(B)=M_r(R). In this basis u acts by
C(t)e_j=e_(j+1) for j<r-1 and C(t)e_(r-1)=t e_0. Thus C(t)^r=t I.
For every scalar a, specialization of this representation is exactly the
regular representation of C[u]/(u^r-a). It is a commuting square of actual
algebras and linear maps, not an identification from equal dimensions.

For a!=0 the fibre has r distinct complex points. At zero it is the length-r
scheme supported at 0; the specialization cycle is r[0]. No choice of branch
labels is needed for this statement. The representation at zero is the shift
J_r used in Theory321. The geometric model here is the supplied finite-flat
map A1_u -> A1_t, not a claim to be the entire elliptic-fourfold flat family.

Now supply the coefficient basis with its Euclidean Hermitian metric and
M_r(C) with tau=alpha Tr, alpha>0. These are extra analytic inputs. The local
nonreduced algebra is not itself a von Neumann algebra. Its action on the
right regular M_r module gives a two-term differential d=L_(C(t)^k).

Write k=q r+s with 0<=s<r. Weighted cyclic permutation gives directly

  spec_trace(d*d) = alpha(r-s) delta_(|t|^(2q))
                    + alpha s delta_(|t|^(2(q+1))).

Terms of zero multiplicity are omitted; at t=0 use 0^0=1. Both degree
Laplacians have the same distribution. For 1<=k<=r, this simplifies to
alpha(r-k) delta_1 + alpha k delta_(|t|^2). Its zero-fibre kernel dimension
is alpha min(k,r), while it is zero for t!=0. The measures converge weakly
and all nonnegative integer moments converge, but kernel dimension does not.
The assertion follows from an explicit fixed-space matrix family; it is not
an arbitrary spectral approximation theorem.

The actual algebraic specialization and this fixed-metric spectral limit
therefore recover the old atomic operator, including its length filtration.
They do not determine alpha, and do not identify scheme length with a
point-set real dimension or with the trace of an unrelated geometric module.

## A collapsing diffuse family with an explicit measure

Fix 1<=k<=r and eps>0. On L-infinity((0,eps),M_r), choose the finite trace

  tau_eps(f) = alpha/eps integral_0^eps Tr(f(t)) dt.

The trace spectral distribution of d*d is

  nu_eps = alpha(r-k) delta_1
           + alpha k/(2 eps) lambda^(-1/2) 1_(0,eps^2) d lambda.

This is a pushforward computation with the stated normalized parameter
measure. It is not an atom inferred from the original unnormalized diffuse
trace. At every eps>0 the kernel is zero; nevertheless nu_eps converges weakly
to alpha(r-k) delta_1+alpha k delta_0. The limiting measure equals the actual
special-fibre measure of the regular representation. This explicit change of
receiver and measure supplies the comparison missing from a bare analogy.

Its heat trace (time h>0) and spectral zeta are

  H_eps(h)=alpha(r-k)e^(-h)
      +alpha k sqrt(pi)/(2 eps sqrt(h)) erf(eps sqrt(h)),
  Z_eps(z)=alpha(r-k)+alpha k eps^(-2z)/(1-2z), Re z<1/2.

The Mellin relation integral_0^infinity h^(z-1)H_eps(h)dh/Gamma(z)=Z_eps(z)
holds initially for 0<Re z<1/2. The formula on the larger half-plane comes
from the spectral integral, not from an unjustified heat interchange.
The near-zero distribution is alpha k sqrt(lambda)/eps below both 1 and
eps^2. The positive spectrum has no gap; the image is dense and nonclosed.
Multiplication is injective and its reduced cohomology vanishes in both
degrees, despite the nonzero limiting Betti dimension.

The logarithmic moment of the Laplacian is
2 alpha k(log eps-1), finite at each eps. Its full Fuglede--Kadison determinant
is exp(2 alpha k(log eps-1)), tending to zero. At eps=0 the full determinant
is zero because of the kernel, whereas the reduced determinant (kernel
removed) is 1. Weak spectral convergence alone cannot justify passing to
kernel dimensions or to a kernel-removed logarithmic integral. The bounded
checker gives exact rational moments and these analytic formulas; it does
not numerically certify an arbitrary Fox H contour or infinite determinant.

## Why the metric cannot be suppressed by the fold

For real t>0 let S(t)=diag(1,t^(1/r),...,t^((r-1)/r)). Then
S C(t) S^-1=t^(1/r) P, where P is the cyclic unitary permutation. Equivalently,
the evaluation map at the r roots, divided by sqrt(r), has Gram matrix
G(t)=diag(1,t^(2/r),...,t^(2(r-1)/r)). With this varying metric all squared
singular values are t^(2/r). With the fixed coefficient metric there are r-1
unit singular values and one t^2. These are not contradictory spectra.

As t->0 the evaluation metric degenerates: cond(G)=t^(-2(r-1)/r) for t<=1.
It does not extend to a positive definite metric at zero. Forgetting this
residual would identify the zero operator limit of the conjugated family
with the nonzero nilpotent J_r in the fixed coefficient metric.

There is even a star-closure jump unrelated to algebraic rank. For |t|!=1,
C*C differs from I in exactly one diagonal place, so its spectral projection
and the shifts C,C* generate all matrix units; at t=0 the same holds for J.
For |t|=1, C is unitary with distinct eigenvalues, and its generated star
algebra is commutative of dimension r. Algebraic regular representation
commutes with specialization; generated star-algebras need not. The trace,
metric, algebraic dimension, spectral measure and closure operation must
remain distinct typed data.

## Authority and scope

The formulas follow from finite free algebra and weighted permutation
matrices, change of variables, elementary integrability and dominated
convergence for bounded continuous test functions. Exact matrix powers and
rational moments are independently reconstructed by the tests. Original
inputs: Theory321 atomic receiver and its explicit missing comparison.
This is a new explicit comparison in a named model, not a general nearby-cycle
functor, a new Hodge cycle, or a general approximation theorem.
