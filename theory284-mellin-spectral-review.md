# Theory284 — independent Mellin, framed-moment and service review

ADVISORY independent reconstruction by the Hodge/cycle author, not the
Mellin/spectral/service author. This is a conditioned cross-review with
prior wave38 exposure, not a fresh blind role. `automatic_promotions=0`.
Reviewed file hashes and finite checks are in
`theory284-mellin-spectral-review.json`.

## Verdict

Accept the stated receiver-local Mellin comparison, all-m framed response
theorem, and bounded supplied service, subject to main admission. I found
no mathematical counterexample within their printed hypotheses. The
independent tests below are corroboration, not the analytic or all-m proof.

## Mellin reconstruction

The beta transform of (1+x)^(-a) on 0<Re s<a is exactly
Gamma(s)Gamma(a-s)/Gamma(a). Mellin convolution therefore introduces
Gamma(a)Gamma(b), and x=zu/(1-u) leaves beta exponents b-1,a-1.
The final coefficient is Gamma(a)^2 Gamma(b)^2/Gamma(a+b), not merely
Gamma(a)Gamma(b)/Gamma(a+b). The upward contour and 1/(2pi i) survive
the substitution s->-s because both the path and differential reverse.

I checked the exact primary source locally:
`2108.06873v2/source/20220503_MalmendierSchultz.tex:879-887,979-1011`.
For n=2 the zonotope is (-1,1), and tau1=Im(Log z)/(2pi) gives precisely
the strict strip |Im(Log z)|<2pi. The source assumptions on rational
parameters support that specialization; the separate convolution argument
establishes the wider real interval, including a=b. It does not borrow a
geometric K3 realization or an infinity basis at confluent parameters.

The double-pole residue coefficient of exp(-sL) is -L. The log-series
therefore changes by -2pi i*f under one positive argument winding. Direct
substitution of its coefficient and digamma-difference recurrences gives
theta^2-z(theta+a)(theta+b), with the stated order of terms. Abel's identity
then gives W(f,g)=-1/[z(1-z)^(a+b)], whose sign and constant follow from
g=-log z+O(1). A varying Wronskian does not obstruct a basis.

At z=1, g is D times the analytic local solution, while the other local
solution has exponent d=1-a-b. Solving the connection formula for f gives
f -> eta*f+(1-eta)A/D*g, exactly the printed M1. For based loops chosen
as in the manuscript this is compatible with M0. The lower-left entry
of M0*M1-M1*M0 is kappa*(1-eta), nonzero in the stated parameter interval;
it cannot be removed by rescaling the unspecified connection coefficient.
At a=b=1/8 specifically eta=-i, so a commuting-phase approximation fails.
The contour vector initially lies on g and is regular at1, but its M0
continuation acquires f. This verifies the claimed path-history effect.

The initial principal slit-plane equality and the continued logarithm-strip
equality are correctly distinguished. Parameter-pinch meromorphy is not
argument monodromy. No boundary value |Im L|=2pi, parameter a=0/b=0, or
global contour-preservation claim is covered.

## Framed-moment reconstruction

A matrix path from entry1 to entry2 has an odd number k of off-diagonal
transitions. Their U/U* factors alternate, leaving net exponent m and
phase alpha. Remaining L-degree is at most2n-k. Abelian x-exponent is only
a necessary vanishing test; the argument never replaces the free-group
trace by an abelianized trace.

At the first possible order N=floor(m/2)+1, k>=3 or a scalar c^2 diagonal
choice forces degree at most2N-3<m. The N surviving one-transition paths
all have trace alpha*c*tau(x^m L^(2N-1)) by cyclicity. In the odd case,
every letter must be -x^-1. In the even case exactly one factor must be4:
a single y cannot cancel, and a positive x loses two units of exponent,
which is impossible with only one spare position. This gives exactly the
printed -N and 4N(2N-1) coefficients, including m=0,N=1.

The different magnitudes identify parity as well as N when c is known.
For m>=2d both signs of U have identical FULL matrix moments through d,
not just identical diagonal moments; at the first later response they
differ. Thus no universal bounded prefix detects phase on the unbounded
family. The proof does not establish reconstruction of arbitrary unitaries.
Heat and resolvent coefficients follow from norm-convergent functional
calculus on the inherited bounded operator. Their asserted coefficients
and phase covariance are correct; no new edge or determinant computation
is inferred from finite words.

## Independent finite checks and supplied-service boundary

`apoly/theory284_cross_review.py` independently implements free reduction,
group-ring multiplication and unpruned 2x2 multiplication; it imports NONE
of the author's spectral helpers, pruning, or first-response formula.
It reconstructs m=0..5 and orders0..3 at c=3, both phase signs, and checks
all diagonal trace agreements and off-diagonal sign reversals. c=3 is
outside the author's c=1,2 arithmetic grid but inside the supplied service.
All six first nonzero responses match the actual service outputs.

The service rejects 18 literal/malformed hostiles: Boolean, floating and
string m; negative/out-of-range m; Boolean, zero, out-of-range and Fraction
c; Boolean/float/zero phase; wrong coefficient; extra/missing fields; and
non-dictionaries. m7,c2,phase-1 returns order4/value8. The bounded input
cap is operational, while the written theorem has its stated all-m scope.
The service deliberately excludes general complex phases, despite the
theorem allowing them; this is an honest narrower native interface.

The same script independently checks36 rational logarithmic recurrences
and three Wronskian-coefficient identities, including equal parameters.
No numerical quadrature or author-generated Mellin receipt is substituted
for analytic continuation. The full source-slot envelope was not audited
here; parent inheritance and CLI validation remain the root's separate
checks. No source-card binding or automatic promotion is created.

The first launch lacked SymPy through the inherited service import chain;
that environment-only failure is retained in
`theory284-cross-review-attempt-001.json`. Supplying the existing environment's
pure-Python module directory via PYTHONPATH made all tests pass on the
available host Python. No production service code was changed by this review.
