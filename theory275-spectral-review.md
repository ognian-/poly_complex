# Theory275 — independent review of the product-boundary spectral receiver

Disposition: supported in the stated two-term abelian group-ring receiver.
Reviewed `theory275-spectral.md`, SHA256
`fce11c5ccb0fba9e7ffc4954fc3d210a85c8104cbc1802e8ae6cf3304bd72dea`.
No substantive correction is required. This is independent manual mathematical
reconstruction with bounded exact matrix checks, not formal verification and
not a theorem delivered by the search ranker. Main alone adjudicates authority.

## Operator, measure, logarithm and domain

For the supplied boundary d=product(1-u_j), Fourier transformation gives the
complex multiplier product(1-exp(i theta_j)); its squared modulus is the
PRODUCT of the nonnegative circle symbols. The zero set has Haar measure zero,
so d and d* have trivial kernels and d has dense range. Positive measure occurs
arbitrarily near zero in the squared modulus, so a bounded inverse on the image
is impossible. Thus the two reduced Betti numbers vanish while the unreduced
degree-zero quotient is nonzero. This is not the full torus cellular complex.

The individual spectral density is the probability density
1/(pi sqrt(lambda(4-lambda))). In particular log lambda is absolutely integrable;
near zero this reduces to the integrable function lambda^(-1/2)|log lambda|.
The circle log moment is zero; independence and finite summation then yield
log det(Delta_r)=0 without a limiting determinant argument. The multiplication-
operator determinant convention was checked at Example2.15, and the Fourier
identification at Example2.3, in [Lueck's survey, arXiv2102.04549v2](https://him-lueck.uni-bonn.de/data/2102.04549.pdf).
Kernel-omitting finite pseudodeterminants are kept separate from ordinary
determinants throughout.

Substitution lambda=4x gives
Z_1(s)=4^(-s)B(1/2-s,1/2)/pi. The integral condition Re(s)<1/2 is exact:
the singularity at lambda=0 fails at the boundary, and the upper endpoint
imposes no further s restriction. The beta identity and its positive-real-part
conditions were checked directly at [DLMF5.12.1](https://dlmf.nist.gov/5.12.E1).
Product Haar integration gives Z_r=Z_1^r. For the heat Mellin transform, absolute
Fubini has norm Gamma(Re s)Z_r(Re s), precisely when 0<Re s<1/2. The lower
boundary comes from h(0)=1; the upper boundary is spectral, not an arbitrary
contour convention. Meromorphic continuation does not enlarge the integral's
convergence strip.

## Independently checked heat coefficient and alternate route

Put epsilon=1/2-s. Since Gamma(epsilon)=epsilon^(-1)+O(1),

    Z_r(s)=(2*pi)^(-r) epsilon^(-r)+O(epsilon^(1-r)).

Multiplication by Gamma(s) gives leading coefficient
A=sqrt(pi)/(2*pi)^r. There is no gamma-factor cancellation at s=1/2.

The draft's real-variable proof has the correct scaling: after X=lambda/4,
Y=-log X, one has g(y)=exp(-y/2)[1/pi+k(y)]. The bound
k(y)<=C exp(-y/2)y^(-1/2) holds both near zero and at infinity. Its convolution
powers are bounded by a beta-convolution constant times
exp(-y/2)y^(j/2-1). In the expansion of (1/pi+k)^{*r}, the all-constant term
is pi^(-r)y^(r-1)/(r-1)!, every mixed term is lower polynomial order, and the
all-k term decays. Changing from sum Y to Lambda=4^r exp(-sum Y) contributes
the factor 2^(-r), giving the density coefficient (2*pi)^(-r)/(r-1)!.
The logarithmic shift r log4 affects only lower powers.

For dominated convergence in the heat integral, split lambda>=epsilon>0 from
the near-zero part and set u=t lambda there. The normalized logarithmic powers
are bounded by C(1+|log u|^(r-1)); this is integrable against exp(-u)u^(-1/2).
The resulting leading coefficient is exactly

    sqrt(pi)/[(2*pi)^r (r-1)!]
      = 1/[2^r*pi^(r-1/2)*(r-1)!].

An alternate retained proof uses Mellin inversion on 0<c<1/2. The gamma-ratio
factor Z_r has polynomial vertical growth/decay, while Gamma(s) supplies
exponential vertical decay. Shift the upward contour to any d with 1/2<d<1.
The rectangle has clockwise orientation in the right-closing convention:
the old integral is the new integral MINUS the residue at s=1/2. The residue
of A(1/2-s)^(-r)t^(-s) has top logarithmic coefficient
-A t^(-1/2)(log t)^(r-1)/(r-1)!, so the final coefficient is positive.
The new vertical integral is O(t^(-d)), and lower Laurent coefficients produce
lower powers of log t. This independently checks the sign and normalization;
the draft's real-variable route avoids needing this alternate contour argument.

Integrating the density introduces factor2, giving the stated N_r asymptotic.
The Laplacian spectral exponent is1/2, hence the explicitly declared doubled
Theory200 Novikov-Shubin convention yields1 for every r. Using the singular-
value density or the sum Laplacian without adjusting conventions would be wrong.

## Exact finite checks, guards and first origin

The independent script builds actual integer shift matrices on (Z/N)^r, forms
d*d, and computes characteristic coefficients from integer traces by Newton
identities. It does not insert the claimed eigenvalues to manufacture its
pseudodeterminants. Nine cases pass: r=1 with N=2,3,4,5; r=2 with N=2,3,4;
and r=3 with N=2,3. Full results are in `theory275-spectral-matrix-review.json`.
They confirm nullity N^r-(N-1)^r and pdet=(N^2)^[r(N-1)^(r-1)], with ordinary
determinant zero in every case. The displayed proof of these laws is valid for
every N>=2 and fixed finite r; the finite panel is a check, not that proof.

The constant Laurent coefficient of the m-th circle power is binom(2m,m).
For N>m no nonzero exponent aliases to zero modulo N. At N=m>=2 the extra
two coefficients contribute 2(-1)^m before taking the r-th independent power;
every tested threshold hostile differs. All stated no-alias cases agree exactly.
Neither a finite-moment coincidence nor weak measure convergence alone proves
determinant convergence; here the explicit pseudodeterminant formula supplies it.

The search agent independently proposed the same product boundary AFTER the
search questions were frozen, while the main agent had independently reached
it. This is one mathematical family with two manual routes, not two discoveries
or a search-first result. The r=1 circle law is inherited from Theory200.
No nonabelian, tube-algebra, Jones, arbitrary determinant-approximation or full
torus cellular-homology claim is endorsed. Automatic promotions remain zero.
