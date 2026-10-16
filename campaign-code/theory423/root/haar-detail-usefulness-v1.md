# Quantitative usefulness of retained detail on the actual geometric path

Use the actual C49 closed six-turn lift and its pulled-back differential
omega=dv/w. On one base turn, write omega=f(theta)dtheta, with the two fixed
right-half-plane square-root branches in the reviewed analytic construction.
Normalize the parameter measure to dtheta/(2pi). The binary digit map
theta=2pi sum_j b_j 2^(-j) pushes the Bernoulli product measure to this measure
and its length-n cylinders to the dyadic arcs, up to a null set of endpoints.
This identifies averaging/detail operations; it makes no identification of
the quarter-Cantor metric or Gamma-Haar generator with geometric dynamics.

Let E_n be conditional averaging on the 2^n dyadic arcs. The eight certified
cell means in `../analytic/period-haar-output-v1.json` are the actual values
of E_3 f. Pairing adjacent means gives E_2 f and details
d_j=(a_(2j)-a_(2j+1))/2, for j=0,...,3. These are genuine integrals of the
geometric differential, not an invented spectral input. The continuous
bounded f is in L2. Orthogonality of conditional expectations gives

    ||f-E2 f||² - ||f-E3 f||²
      = ||(E3-E2)f||² = (1/4) sum_j |d_j|².

The independent rational-interval calculation reads the displayed certified
real and imaginary enclosures, subtracts them with outward exact rational
arithmetic, and squares the resulting rectangles. It proves the strict bounds

    5597/1000000 < ||(E3-E2)f||² < 5769/1000000.

Thus retaining this level of detail strictly improves the L2 approximation
of this actual geometric integrand by a quantified amount. Dropping the detail
loses precisely that approximation improvement. This is the useful local
adapter required by the geometric-period discussion lead. Independently, the
reviewed dyadic midpoint rule has explicit absolute period error bounds from
N=16 through128. These two facts must not be confused: the total exact period
depends only on the constant average, so detail does not improve an already
known exact average. It improves reconstruction of the integrand.

The result has a proved narrow domain: this differential on this closed lift,
with these branches, normalized measure and dyadic arcs. It does not compute
the full49-by98 period matrix, a Prym period, an original K3/octic marking,
or a commuting geometric Gamma-Haar dynamics. Those broader commitments
remain pending and consume this now completed local adapter.
