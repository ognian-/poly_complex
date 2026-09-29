# Theory324 independent RDIC proof and certificate review

Reviewer: `/root/t324_blind_geometry`, not the RDIC constructor. Scope is
the current actual-domain trial/response/heat delta, with only necessary
inherited domain interfaces inspected. No unrelated historical replay or
external theorem intake. Advisory review; `automatic_promotions=0`.

Reviewed SHA256 pins:

- `theory324-rdic.md`:
  `5adc9c8e34289175da178be6bfd28aa81164c9055488da225f453beec0e84206`.
- `apoly/theory324_rdic.py`:
  `7ffc64f14edc2d4529e1cb6fae04e72dd8561ace0dc259c575c7b3fbeb024599`.
- `tests/test_theory324_rdic.py`:
  `2b21cc3e362d48bd69e67a42d19397bfe7fc2d34ac97f62eb918d3539f92ff3a`.

## Domain and variational certificates

The singular trial `t^(2i)-(2i+1)/(2i+3)t^(2i+2)` vanishes to second
order and has derivative-plus-value zero at1. Its factor-domain expression
`v'+v/t` is a polynomial vanishing at both endpoints. The regular basis
has both Dirichlet values zero. Thus integration with the actual operator,
including the inverse-square term, is legitimate; the argument does not
replace the singular factor domain with a merely formal endpoint condition.

Positive definiteness of `U G-K(a_hi)` controls the entire n-dimensional
trial subspace. Min--max gives an upper bound for the true nth eigenvalue,
not an identification with a Ritz root. The production LDL criterion and
the tests' independent Sylvester-determinant criterion agree on all
displayed prefixes. Exact inverse iteration with rounded rational
coordinates only chooses another legal trial. Its convergence is not used
as proof; actual norms, means and variances are recomputed.

Temple's lower bound at a_lo is transported to the actual parameter by
monotonicity. The `36` separator is safely below the inherited second
eigenvalue bound. The retained old vector prevents an unhelpful iteration
from removing the prior certificate. Every acceptance condition needed
for Temple or the response estimate is checked separately.

## Response and concavity

The excited mass estimate `eta<=V/(g-M)^2` follows directly by expanding
the operator-domain trial in the true eigenbasis. The rank-one projector
trace-norm bound gives the safe expectation error `2 sqrt(eta)`.
The variance polynomial is convex in the bounded potential parameter,
so its maximum on the enclosing interval occurs at an endpoint. Using
the larger mean in the denominator is conservative. Outward rational
square-root rounding and clipping to [0,1] preserve the derivative interval.

For the simple ground state, the reduced-resolvent formula has the stated
negative sign. Since `0<=X<=I`, its eigenstate variance is at most1/4.
The uniform ground upper bound U<36 on the entire radius interval gives
`-1/(2(36-U))<=lambda''<=0`. Integrating this twice yields the negative
quadratic remainder with coefficient `1/(4(36-U))`, including negative
steps. Positivity of the entire parameter interval and uniform separation
are genuine gates, not inferred from center data. Unit potential, physical
kappa derivative and physical squared eigenvalue scaling remain distinct.

## Rational heat enclosures and omitted tails

For n=N+1+k, the required square inequality reduces to `k(k-1)>=0` for
integer k>=0. Thus the geometric tail dominates every omitted term.
The production exponential bound uses an alternating series only after
scaling into [0,1], preserves outward bounds through positive squaring,
and uses `[0,2^-bits]` at its underflow cutoff rather than reporting an
exact zero. A rounded geometric ratio equal to1 is rejected. Precision
and prefix length are consequently independent controls.

The heat derivative lower interval endpoint uses the upper positive
weighted sum before multiplying by the negative factor; the upper endpoint
uses the certified ground contribution only. All omitted derivatives are
bounded by the same heat tail times h/ell^2. The whole selected-pair trace
has the retained zero multiplicity m and the factor2m for signed positive
Dirac eigenvalues. Normalized coefficient trace is not used in place of
ordinary complex-Hilbert multiplicity.

## Checks, integration finding and conclusion

Command `PYTHONPATH=apoly python -m unittest discover -s tests -p
'test_theory324_rdic.py' -v` passed all 11 tests. These include independent
polynomial integrations, actual residuals, Sylvester minors, long-series
exponential bounds, old dimension-one recovery, trace/dilation guards and
invalid domain, coefficient, precision and analytic-separation requests.

The separate runtime review found that the first service draft imported
`receive_packet`, while this reviewed mathematical module exposes `analysis`.
Root corrected the service to call `analysis`; no mathematical module or
historical source was changed. The narrow dispatch smoke test then matched
the native result exactly.

No mathematical defect was found in this bounded review. This does not
formalize the inherited selfadjoint-domain theory or replace its authority,
extend the selected receiver to other singular extensions, or discharge
Lie/condensed standing obligations. Main-agent adjudication remains required.
