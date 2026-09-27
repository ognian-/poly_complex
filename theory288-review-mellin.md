# Theory288 independent shifted-Mellin review

Reviewer: Hodge attacker, reassigned after its frontier proof. Baseline
`d1f3f9f7a3e9fc6a0ce5845c44e198d4af49c250`; advisory only;
`automatic_promotions=0`. Reviewed the written theorem, bounded executor,
generated receipt, and necessary parent paired-Gamma formula. No author
artifact was edited or regenerated.

Verdict: the all-positive-integer N,r theorem reconstructs on the stated
real-a, supplied-log, strict-sector receiver. The N,r<=3 executor correctly
implements the residue and finite differential operator, including all
interior removable points. No theorem or executor defect found.

## Analytic reconstruction and all-N,r guards

Set z=s+a. Recurrence gives
`Gamma(N-z)=prod_(j=1)^(N-1)(j-z) Gamma(1-z)` and reflection supplies
the sine factor. Thus formula (1) is exact, retaining the external
`exp(a ell)` and the full polynomial power. At each intermediate integer
1,...,N-1 the two original Gamma arguments are positive, so these apparent
sine poles genuinely cancel. At z=N, Gamma(z) is finite nonzero and
Gamma(N-z) has a simple pole, giving exactly order r. No other genuine pole
lies between the two specified vertical lines.

For x in [1/2,N+1/2], each |j-x|<=N, hence
`|q_N(x+iy)|^r<=(N+|y|)^D`, D=r(N-1). On both vertical lines the sine
modulus is cosh(pi y), whose exponential bound gives integrand magnitude
at most `(2pi)^r exp((a-c)u)(N+|y|)^D exp(-delta |y|)`.
Two tails and the normalization 1/(2pi) yield exactly the prefactor
`(2pi)^r/pi`. Translating y=T+v and expanding the degree-D polynomial
gives the complete sum in (2), with factorial k! and denominator delta^(k+1).

Both horizontal caps have length N. Their combined normalized length is
N/pi. For T>=1, the lower bound
`sinh(pi T)>=(1-exp(-2pi))exp(pi T)/2` gives exactly the denominator
`(1-exp(-2pi))^r` in (3). The real exponential takes its maximum at one
of the two x endpoints, and the supplied imaginary logarithm contributes
at most exp(|theta|T). Thus the exponent is precisely -delta T, and both
cap and tail bounds tend to zero. No hidden restriction on the sign of u
or a was needed. Uniformity on compact substrips justifies every finite
ell derivative, with its additional polynomial factor in z.

The positively oriented rectangle has RIGHT edge upward and LEFT edge
downward. Therefore the difference in (4) has the stated sign. At z=N+h,
the sine contributes `(-1)^(Nr) h^(-r)` and the residue takes the
(r-1)-coefficient of the remaining analytic product. The factor
q_N(N+h)^r is essential both to this jet and to the canceled lattice.

Since `(j+partial_ell) exp(-z ell)=(j-z)exp(-z ell)`, the finite product
operator in (5) is correct. Crucially its derivatives act on H_r BEFORE
multiplication by exp(a ell). Differentiating that external factor would
give a different shift. The r=1 specialization agrees with the beta
integral `(N-1)! exp(a ell)/(1+exp(ell))^N`.

The quoted H_r formula is the necessary parent theorem, whose numerator
P_(r-1) is defined by its explicit sine Taylor coefficient, not just the
three implemented polynomials. Hence bounded code does not limit the
written all-N,r argument. Conversely the native executor intentionally
rejects larger integers and is not advertised as implementing that full
theorem.

## Removable points and the exact series calculation

In the supplied strict strip, denominator zeros satisfy ell0=i*pi*j with
j integer, parity(j)=parity(r), and |j|<r. The parent holomorphic integral
shows their removability. In the bounded r=2,3 cases the numerator has a
simple zero there. Write h=ell-ell0. The denominator is exactly `1-exp(h)`.
The executor forms

    [P(ell0+h)/h] * [h/(1-exp(h))]

before taking derivatives. To apply an operator of degree D, the second
factor need only be retained through h^D: the first is a genuine polynomial
with no negative powers. Its implementation calls series through D+1
(exclusive), exactly supplying those coefficients. Multiplication by j!
converts Taylor coefficients to derivatives. This correctly avoids
evaluating or differentiating an undefined 0/0 value.

The strict type checks reject boolean N/r, rational parameters retain the
inherited bounded-string grammar, exact field keys are enforced, and
`abs(log_imag_pi)<r` rejects BOTH sector boundaries. Tail bounds are positive
by their construction even though stored as symbolic strings. The service
does not claim quadrature or a numerical radius of continuation.

## Independent finite reconstruction

The reviewer did not invoke author `build()`, which would overwrite its
receipt. Instead it expanded `Gamma(N+h)` and `h Gamma(-h)` directly to the
needed order, multiplied their rth powers with the exponential Taylor
series, and checked all nine pole polynomials for N,r in 1..3. All agree.
For instance the N=3,r=3 result is

    -4 ell^2+36 ell-66-4 pi^2,

including the recurrence-factor terms lost by a sine-only residue.

For removable values a separately implemented recurrence solved
`(1-exp(h)) sum a_n h^n=P(ell0+h)` coefficientwise:

    a_n=-[h^(n+1)]P(ell0+h)
           -sum_(k=2)^(n+1) a_(n+1-k)/k!.

This does not use the author's canceled quotient-times-series algorithm.
It agrees for ALL nine bounded removable cases: every N=1,2,3, r=2 at
ell=0, and r=3 at ell=+/-i*pi. With the test shift a=1/2, the N=3,r=3
continued values are both `-8pi/105`; N=2,r=3 gives respectively `+i/4`
at -i*pi and `-i/4` at +i*pi. These are branch-sensitive actual checks.
Five extra hostiles (N=4, boolean r, negative sector boundary, numeric rather
than string shift, and an extra field) were rejected.

The full probe output is `theory288-review-mellin.json`. All calls used the
audited absolute Python/runtime paths and completed with exit code zero.
No numerical integration or transcendental convergence test substitutes
for the written analytic bounds.

Reviewed digests:

* `theory288-mellin.md`: `668a420d8ca647e2e8fcbc54b5bfcb58570d0fc3e382390a2ac997e1efd02c48`
* `apoly/theory288_mellin.py`: `626b7dde48fdd5984127ca881ff393e206ec9c68b0bd7ca4973aec0127451fe8`
* `theory288-mellin.json`: `81b9f8bd1f9f4a444682f9c62620435b34c3b9dd8969ccfb94525afacf7a4906`

No claim extends to unequal powers, noninteger shifts, arbitrary slopes,
the strip boundary, or a branch erased modulo 2pi*i.
