# Theory290 independent Mellin review by the Hodge lane

Advisory review of root's `theory290-mellin.md` and
`apoly/theory290_mellin.py`; no edits made to either author's artifact.
Outcome: PASS on the stated integer multiwall receiver, with a requested
expository expansion of the beta comparison anchors. This is not approval
of general Fox-H contours or individual closed contour values.

## Independent reconstruction

At wall n, write h=z-n. Recurrence gives
`Gamma(n+h)=Gamma(1+h)*prod_(k=1)^(n-1)(k+h)` and
`Gamma(1-n-h)=(-1)^n Gamma(1-h)/(h*prod_(k=1)^(n-1)(k+h))`.
Thus the wall sign is (-1)^(nq), the factorial power is (p-q), and the
logarithmic coefficients have exactly the manuscript's harmonic terms.
I checked the sign independently at p=q=1,n=2, where the polynomial is
+1, not the first-wall -1; p=3,q=1,n=3 yields -4, not -1.

For vertical lines z=j+1/2+iy, the recurrence numerator and denominator
moduli have the same half-integer factors, leaving their power p-q.
For |y|>=T>=1 a negative power is <=1; a positive one is bounded by
`(j+1+|y|)^(j max(p-q,0))`. The exponential factor is
`exp((a-j-1/2)u+y theta)`. Combining the two tails gives the strict
delta-decay and the printed binomial/factorial tail integral, including
the normalization C/pi. No sector endpoint has been admitted.

Here is the cap proof in explicit form, sent to root as a clarification.
Euler's beta identity implies for 0<x<y

    |Gamma(x+iT)| <= Gamma(x)/Gamma(y) * |Gamma(y+iT)|.

Use y=M+1/2 for x in[1/2,M+1/2]. Log-convexity bounds Gamma(x) by
the larger endpoint. Since Gamma(M+1/2)>=Gamma(3/2)=Gamma(1/2)/2,
the ratio is <=2. At x=y take the identity directly; the beta integral
with its second argument0 is not invoked. Half-integer recurrence gives
M factors and the manuscript's first cap bound.

Next shift Gamma(1-x-iT) by M+1. The new real part r=M+2-x lies in
[3/2,M+3/2], and every denominator has modulus>=T>=1. Compare to
y=M+3/2. Both endpoint Gamma values are <=Gamma(y), so log-convexity
gives ratio<=1; recurrence contributes M+1 factors. This proves the
second cap bound, including the lower endpoint and upper comparison
endpoint. Multiplying, taking the maximum of exp(-xu), and dividing
the two length-M caps by2pi gives exactly the stated cap constant.
Both bounds vanish because delta>0 and the remaining factor is polynomial.

The positive rectangle has its right edge upward and left edge downward.
Consequently right-upward minus left-upward equals the residue sum once
the caps vanish. Adjacent strip boundaries cancel with these orientations;
their cancellation is not an unsigned wall-count heuristic.

The beta and half-line identities were additionally checked against
[DLMF5.12.E1](https://dlmf.nist.gov/5.12.E1) and
[DLMF5.4.E4](https://dlmf.nist.gov/5.4.E4). The comparison estimates above
are this reviewer's deductions with all real-part hypotheses enforced.

## Exact service audit and nonclaims

The read-only `apoly/theory290_hodge_review.py` supplies16 independent
paired-sine jet checks,16 simple-pole factorial/sign checks,13 adversarial
parser/sector checks, and one positive native service packet. All pass
under the audited absolute glibc-local-run Python launcher. It imports the
service but never calls its artifact-writing build function. No author's
evidence files were rewritten during review.

Hostiles include both decay endpoints, T<1, boolean and string wall counts,
out-of-range integer walls, boolean p, q=0, wrong branch/coefficient,
nonrational expression, numeric rather than bounded-string shift, and an
extra field. The exact-field check also rejects omissions. The service
scope1..4 and broader all-positive-integer theorem are correctly separated.
The supplied logarithm is retained; no principal branch is inferred.
This packet does not construct either individual contour value or promote
the result to general slopes, nonintegral shifts, or arbitrary collisions.
`automatic_promotions=0`; root remains the adjudicator.
