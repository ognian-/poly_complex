# Theory286 Mellin — independent signed-collision review

Reviewer: the native-solid agent, not the Mellin author. Advisory guarded
acceptance; main alone admits and `automatic_promotions=0`. Reviewed
proof/code/design hashes and the pre-calculation review design are retained
in the companion JSON. No author artifact was changed.

## Mathematical reconstruction

I independently reconstructed both signed recurrence cases, including the
factor d in the leading pole coefficient. For k=-n, removing the explicit
h pole leaves 1/[d product_(j=1)^n(dh-j)] times Gamma(1+dh); its value at
zero is (-1)^n/(d n!). Negative d must retain its sign. Reciprocal factors
reverse the pole order and invert this nonzero leading coefficient.

The positive-k logarithmic correction is the sum of log(1+dh/j), hence
alternates by degree. The nonpositive-k correction is minus the sum of
log(1-dh/j), hence has no alternating degree sign beyond d^r. This verifies
the printed harmonic corrections and every signed exponent. The named
constant presentation need not assume algebraic independence.

The primary [Gamma recurrence](https://dlmf.nist.gov/5.5.E1) and
[digamma Taylor series](https://dlmf.nist.gov/5.7.E4) were directly checked
after the blind release. The latter gives the stated log-Gamma expansion
by termwise integration near zero with log Gamma(1)=0. Thus the citation
is sound, though its literal displayed formula is for digamma.

Differentiating the formal exponential gives the stated finite recurrence
for b_n. Multiplication by exp(-s ell) contributes exp(-p ell) and changes
only the first logarithmic coefficient by -ell. If m<=0, the product is
regular, including net-zero and negative signed-order cases; its residue
is zero. If m>0, the (m-1) coefficient is exactly the residue after the
prefactor is restored. The required jet is a sufficient generic order,
not a claim that special packets can never cancel lower terms.

The finite-contour statement retains the needed meromorphic-region,
orientation and no-boundary-pole assumptions. It is an application of the
residue theorem to the actual integrand F(s)exp(-s ell), not a license for
moving infinite Mellin-Barnes lines or dropping end contributions.

## Independent exact execution

The reviewer did not call the author's logarithmic coefficient calculation
or exponential recurrence as the expected-value algorithm. Instead I
expanded Gamma(1+h) directly through degree seven with SymPy, scaled its
Taylor coefficients for each signed slope, multiplied the finite rational
Gamma-recurrence factors, inverted truncated regular series for reciprocal
occurrences, and convolved the resulting jets with exp(-h ell).

All eight packets agreed exactly after interpreting the formal named
constants as their actual values. The packets use nonzero rational points
1/3, -1/2, 2/3, 1/2, 1/4, -1/3 and 2/5; shifted poles, negative and
nonunit slopes, reciprocal factors, positive regular factors, net zero and
negative order, a fourfold pole, and the maximal eightfold pole requiring
the degree-seven jet. Leading coefficients, signed orders and exp(-p ell)
were independently checked too. All form one mathematical family.

The first reviewer run exposed a defect in the REVIEWER'S control: an
empty product produced Python float division. Replacing its numerator by
an exact SymPy Integer made all comparisons exact. The author code was
not changed. This failed control is preserved in the JSON instead of
being misreported as an author failure.

Twenty-two malformed/boundary packets were rejected: wrong coefficient or
branch, non-string or out-of-bound rational values, zero denominator,
empty/excess/non-list factors, Boolean/zero/out-of-bound/noninteger slopes,
Boolean/invalid exponents, unsupported local arguments, and unknown fields.
The eight-factor maximum yields at most jet seven, matching the supplied
named-zeta range. At p=1/2 a double pole separately verified that replacing
ell by ell+2pi*i changes the residue polynomial while retaining the
nontrivial exponential prefactor; it cannot be treated as just a floating
residual or just a polynomial shift at a nonzero point.

## Disposition

No mathematical or strict-receiver defect found within the printed bounds.
Recommend admission of the local signed-collision jet/residue constructor
and guarded finite-contour transfer. This review does not execute a contour,
certify infinite-line convergence, choose a branch, or bind a literature
object to a supplied input. Reopen for a changed slope/local-argument
domain, larger packet/jet bounds, branch policy, or native contour claim.
