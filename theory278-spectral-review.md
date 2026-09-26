# Theory278 — independent review of real spectral weights and torus folds

ADVISORY independent reconstruction. Baseline
`56c4207159f7116aa81ad7d44ff27d1cbebd8709`; reviewer did not author or
modify the spectral proof or its constructor. `automatic_promotions=0`.
Verdict: no blocking defect found in the stated positive-weight rank-two
receiver. Main admission remains external; finite checks do not prove the
analytic theorem.

## Analytic reconstruction

The rational extension is an equality of actual multipliers:
lambda_(A/q,B/q,C/q)=lambda_(A,B,C)^(1/q). This gives the full transform
on its half-plane from the already reviewed integer law, not interpolation
of a discrete sequence. For arbitrary real weights, compact positive boxes
and Re(s)<0 give a bounded integrand majorant. Near a zero, the bound for
positive Re(s) instead uses each strict-transform exponent2w_i s<1 and
the exceptional exponent S_p s<1. Both are essential. They yield locally
uniform domination and holomorphy, permitting the identity theorem.

The initial gamma pole cannot cancel: every denominator slope is strictly
less than D=max(S,2M). Its order is two only on S=2M, whose maximum is
unique because all three weights are positive. The numerator and denominator
slope sums are both3S; their Stirling powers differ by-1. Heat Gamma
supplies exponential vertical decay, justifying the contour shift. At a
double pole the constant t^-alpha term is not part of the smaller remainder.
On a=b+c, setting x=b/(2a) and y=c/(2a), x+y=1/2, reflection gives the
remaining gamma ratio1/(2pi^2). Multiplication by D^-2=(2a)^-2 gives
the claimed1/(8pi^2 a^2) coefficient for arbitrary real positive b,c.

For primitive pairwise nonparallel rank-two characters, all intersections
are finite and the identity is a common zero. One blowup at an intersection
has multiplier order2S_p and area order1 radially; each strict transform
has multiplier order2w_i and area order0. The threshold is therefore
min(1/S,1/(2M)). A leading double pole is present exactly when the maximal
strict transform and exceptional divisor reach that threshold together.
Positive local densities exclude cancellation. This is not an arbitrary
arrangement theorem, and does not give the A2 gamma law.

I independently checked the constants. In the balanced case, radial
integration of exp(-t r^(2S) A(omega))r dr is
Gamma(1/S) A(omega)^(-1/S)t^(-1/S)/(2S); the angular integrability
condition is exactly2M<S. In the dominant case, signed normal integration
is Gamma(1/(2M)) A^(-1/(2M))t^(-1/(2M))/M. The other-factor integral
on the heavy circle is integrable since its total order is less than M.

On the wall, along the heavy line near a common zero, the leading symbol
is A|zy|^(2M). In the cone |z|<<|y|, transverse integration gives the
preceding factor divided by M. The two signs of y, from cutoff scale
t^(-1/(4M)) to a fixed small radius, give (log t)/(2M). The radial core
and other angular cones give O(t^-alpha), not an additional logarithm.
After Haar normalization(2pi)^-2, the coefficient is

    kappa Gamma(alpha)/(8pi^2 M^2)
      times product_(j!=h)|det(ell_h,ell_j)|^(-w_j/M).

Here the normal/tangent metric factors cancel only because the lighter
weights sum to M. The common-zero multiplicity kappa is the index of the
row lattice, the gcd of its2x2 minors. For the two triples with weights
(1,2,1), the determinant products give ratio1/sqrt(2), agreeing with the
independent balanced-Fourier first moments16 and24. Neither angles nor
torsion multiplicity can be replaced by the unweighted incidence graph.

## Actual finite characters, independent of author matrix code

The Haar-fold proof is correct: injectivity of A^T on the character lattice
shows pushforward Haar is Haar. On a finite quotient only the literal image
of A mod N remains. Coprimality of det(A) and N is sufficient for a full
permutation; equal determinant alone is insufficient.

For a diagonal fold, each w in mu_(N/g) has g preimages. Nonunit w removes
exactly u=1,w^-1 from the u choices, giving (N-g)(N-2) positive entries.
Their root-of-unity chord products give precisely the printed pdet. The
empty-spectrum convention gives1, including M_N=1 and N=2. Real-weight
products are spectral quantities, not automatically integer determinants.

The new no-import companion `apoly/theory278_spectral_review.py` computes
exact squared-chord spectra on N=2,3,4,6, weights1..3 and d=1..8.
All864 diagonal cases agree with the printed rank/product formula;
297 additional coprime matrix cases preserve the entire spectrum.
Balanced Fourier coefficients independently give the two group moments.
As an additional labelled-image hostile, diag(1,2) and diag(2,1) both
have determinant2, but at N=4 and weights(1,2,1) their pdets are
2^24 and2^20. Thus the determinant-only replacement really loses data.

The author's seven tests also pass under the audited Sympy interpreter,
using `--check` without rewriting any packet. These executions validate
finite companions, not real continuity, Mellin inversion or asymptotics.
All retained bounds, real-versus-integral distinctions, nonabelian exclusions
and unchanged standing benchmark gates are appropriate. No new source
download, mirror mutation or author-artifact edit occurred in this review.
