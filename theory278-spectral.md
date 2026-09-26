# Theory278 — real weighted spectra and incidence-resolved torus folds

Proposed main proof for independent review. No analytic theorem is inferred
from a finite numerical fit. Ordinary chain degree and module trace rank remain
integer in the two-term receivers below; real weights are operator data.

## 1. Positive real A2 weights: an actual operator, not fractional cells

On the Haar probability torus T², write U=e^{ix}, V=e^{iy} and

    lambda_a,b,c = |1-U|^(2a)|1-V|^(2b)|1-UV|^(2c),   a,b,c>0.

Multiplication by sqrt(lambda) is a bounded positive N(Z²)-module map.
Use it as the boundary in degrees1 and0. Its Laplacian in either degree is
the actual multiplier lambda. Its zero set has measure zero, so the reduced
L² Betti numbers vanish, but its range is not closed. For integer weights
the old group-ring boundary has this same Laplacian; for arbitrary real
weights the new positive boundary need not have finite propagation or belong
to Z[Z²]. There is no fractional topological cell or chain degree here.

Put S=a+b+c, M=max(a,b,c), D=max(S,2M), alpha=1/D. The exact law is

    Z(s)=integral lambda^(-s)
      = Gamma(1-2as)Gamma(1-2bs)Gamma(1-2cs)Gamma(1-Ss)
        /[Gamma(1-as)Gamma(1-bs)Gamma(1-cs)
          Gamma(1-(a+b)s)Gamma(1-(b+c)s)Gamma(1-(a+c)s)]       (1)

for Re(s)<alpha. This extends the independently reviewed integer theorem,
not an interpolation from isolated complex values.

**Proof of extension.** If a=A/q,b=B/q,c=C/q are positive rational,
lambda_a,b,c=lambda_A,B,C^(1/q) pointwise. Apply the proved entire half-plane
formula at s/q; it is exactly(1). For arbitrary positive real weights first
take Re(s)<0. Rational approximations in a compact positive weight box give
uniformly bounded positive powers of lambda, including at its zero set.
Dominated convergence and continuity of the gamma ratio give(1) there.
Locally at a smooth zero circle, integrability requires2as<1 (or its other
weights). At their common intersection, one real blowup gives the additional
condition Ss<1; it is sufficient together with the three circle conditions.
These inequalities also provide uniform integrable majorants on compact
subsets of Re(s)<alpha. Hence the integral is holomorphic there, and the
identity theorem extends the equality from Re(s)<0. Sharp divergence at the
boundary follows from the corresponding positive local integral. This is
not a claim that irrational weights have a finite beta-product realization.

Thus the same Fox-H packet (numerator slopes2a,2b,2c,S; denominator
a,b,c,a+b,b+c,a+c; heat factorGamma(s)) is valid. Every denominator slope is
less than D. The first spectral pole is simple unless S=2M, when it is double
and M is unique. With nu its order and

    B = D^(-nu) product_(n<D)Gamma(1-n/D)
                    / product_d Gamma(1-d/D),

    heat(t) ~ Gamma(alpha) B t^(-alpha)(log t)^(nu-1)/(nu-1)! . (2)

The same vertical Stirling bound as in Theory277 applies: slope sums cancel,
Z has power decay|Im(s)|^-1, and the heat Gamma gives exponential decay.
A line past the first pole therefore justifies the leading residue and the
lower-order constant at a double pole. On the wall a=b+c,
B=1/(8 pi² a²), by the gamma reflection calculation, now for real b/a.
The Novikov–Shubin convention used here is2alpha, not alpha itself.
The log integral of lambda is zero, since the three circle log integrals
are zero and integrable; consequently the positive Fuglede–Kadison
determinant is1. This says nothing about independence of the three characters.

## 2. A resolved real rank-two arrangement

Let ell_1,...,ell_n be pairwise nonparallel primitive integer row vectors in
Z², n>=3, and let w_i>0. Define lambda=product|1-exp(i ell_i.x)|^(2w_i),
S=sum w_i, M=max w_i. This is again a bounded positive multiplier. Its
spectral measure has exponent

    alpha = min(1/S, 1/(2M)),                              (3)

and its heat trace has leading log degree1 exactly when S=2M, otherwise0.
This conclusion uses actual vanishing orders and the Haar measure Jacobian,
not only the ordinary incidence graph. It does NOT imply the A2 gamma law.

Here is a direct resolution proof. Intersections of distinct zero circles
are finite. At a point p let J_p be its vanishing characters and S_p their
total weight. Near that point their differentials are distinct real lines.
One real blowup resolves the product: radial variable r has order2S_p in
lambda and exponent1 in area measure; a strict-transform coordinate v for
line i has order2w_i and area exponent0. The nonvanishing factors are positive
analytic units. Integrating the local monomials requires S_p s<1 and
2w_i s<1. All lines pass through the identity, so max_p S_p=S. This proves
the sharp global threshold(3), including contributions along smooth circles.

For completeness, the leading pole assertion is elementary local integration:
integrals r^(1-2S_p s) v^(-2w_i s) times a positive analytic unit have first
denominators2-2S_p s and1-2w_i s. Taylor subtraction of that unit continues
the integral across its first pole; a simultaneous equality produces a double
pole. Positivity prevents cancellation of its leading coefficient. Smooth
charts have only the second denominator. A critical point for the global
radial exponent must have S_p=S, hence all characters zero. Since n>=3 and
all weights are positive, S=2M permits just one maximal weight. The first
pole is therefore of order at most two and has the asserted order. The same
leading heat law follows either by these monomial integrals after t-rescaling,
or by the Laplace transform of their positive small-sublevel asymptotics.
No statement about arbitrary arrangements or higher-dimensional resolution
is smuggled into this rank-two proof.

## 3. The constants remember angles and torsion

Let kappa be the number of common zeros of all characters, equivalently the
index of their rank-two row lattice in Z² (the gcd of its2x2 minors).
At these points the local analytic units have the same leading value1.
If2M<S, polar integration gives

    C_bal = kappa Gamma(1/S)/(2S(2pi)²)
            integral_(unit circle) product_i|ell_i.omega|^(-2w_i/S) d omega,
    heat(t) ~ C_bal t^(-1/S).                              (4)

The angular integral is finite exactly by2w_i<S. Noncommon intersections
and smooth strata have strictly larger exponents and are lower order.

If2M>S, let h be the unique heaviest line, and H_h its zero circle. With
arc length d sigma and Euclidean norm on the row vector,

    C_dom = Gamma(alpha)/(M(2pi)²||ell_h||)
       integral_(H_h) product_(j!=h)|1-exp(i ell_j.x)|^(-w_j/M) d sigma,
    heat(t) ~ C_dom t^(-alpha).                            (5)

The integral is finite: at every intersection its total other weight is
at most S-M<M. Transverse integration uses
integral_R exp(-t A|z|^(2M)) dz = Gamma(alpha)A^(-alpha)t^(-alpha)/M.
Cut off small neighborhoods of intersections and then use their integrable
majorants to justify the limiting integral. These are metric data, not labels.

On the critical wall S=2M, the logarithmic coefficient is especially simple:

    C_log = kappa Gamma(alpha)/(8pi² M²)
              product_(j!=h)|det(ell_h,ell_j)|^(-w_j/M),
    heat(t) ~ C_log t^(-alpha) log t.                      (6)

To check the factor, use orthonormal normal/tangent coordinates z,y at a
common zero. The leading local multiplier is A|zy|^(2M), with
A=||ell_h||^(2M) product_(j!=h)|ell_j.e_t|^(2w_j).
Transverse integration contributes Gamma(alpha)A^(-alpha)t^(-alpha)/M.
Both signs of y integrated from scale t^(-1/(4M)) to a fixed cutoff contribute
(log t)/(2M). Division by(2pi)² gives the displayed factor. The complementary
radial region contributes O(t^(-alpha)), without the leading logarithm.
Since sum_(j!=h)w_j=M and |ell_j.e_t|=|det(ell_h,ell_j)|/||ell_h||,
the norm factors cancel, yielding(6). Partial intersections contribute only
the lower-order t^(-alpha) term. This is an independent geometric explanation
of the A2 wall coefficient, with its measure normalization explicit.

For the two triples of forms

    ((1,0),(0,1),(1,1)),  ((1,0),(0,1),(2,1)),

with weights(1,2,1), both have kappa1, alpha1/4 and a leading logarithm.
Their coefficients differ by1/sqrt(2) by(6). Their group-trace first moments
are respectively16 and24, as direct Laurent expansion checks. Same line
incidence and threshold therefore do not determine the full trace law or
its leading constant. The extra divisor/measure data proposed for Theory121
have an actual mathematical role, without claiming its old carrier already
contained this analytic theorem.

## 4. Infinite torus folds preserve more than finite quotients

Let A be an integral2x2 matrix with nonzero determinant. Its torus map
x->A x is surjective and sends Haar probability to Haar probability: each
nonconstant Fourier character pulls back to a nonconstant character because
A^T is injective on Z². Consequently every positive-weight A2 spectral law,
heat trace, norm, log determinant and threshold is unchanged under this
pullback. This is an exact trace-law fold, not an isomorphism of the original
finite-propagation chain carriers or a preservation of all geometric metrics.

On the finite N-quotient the image is instead the literal image of A mod N.
Uniform measure pushes to uniform measure on that image, not necessarily on
the whole quotient. If gcd(det A,N)=1, it is a permutation and the entire
finite spectrum is preserved. In general the matrix/image must be retained;
its determinant alone is not an adequate replacement.

For A=diag(1,d), d>=1, let g=gcd(d,N), M_N=N/g. The actual characters are
u,w=v^d,uw, and every w in mu_(M_N) has g preimages. Omitting the zero set,

    rank = (N-g)(N-2),
    pdet = N^[2(a+c)(N-g)]
                M_N^[2g(b(N-2)-a-c)].                    (7)

**Proof.** For every nonunit w, the N choices of u exclude exactly1 and w^-1,
so there are N-2; multiply by g(M_N-1). For fixed w the product of nonzero
u-factors, excluding w^-1, is N²/|1-w|², and the same holds for uw.
The product over nonunit w is M_N². Keeping all g occurrences gives(7).
For M_N=1 there is no positive spectrum and the product is1; N=2 is also
consistent. Ordinary determinant stays zero. Formula(7) is positive-real
spectral data for real weights and an integer matrix pseudodeterminant for
integer weights, not the same authority class.

At d=N=3 the finite boundary is zero, although the infinite Haar law is
unchanged. At d=1 the old rank(N-1)(N-2) and pdet N^[2S(N-2)] return.
This is an explicit arithmetic alias residual for a trace-preserving fold.
It is not a theorem for general nonabelian covers or a determinant-approximation
tower without further hypotheses.

## Scope and evidence obligations

Independent finite companions must check group coefficients, actual quotient
matrices, ranks/products and the non-A2 hostile. The real-weight and local
asymptotic statements require this argument plus independent analytic review;
finite samples alone never certify them. No ambient Chow class, geometric
perfectoid realization, arbitrary root system, or nonabelian rigidity receiver
is produced. Main alone admits results after review. `automatic_promotions=0`.
