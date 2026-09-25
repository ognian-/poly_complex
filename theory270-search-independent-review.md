# Theory270 search and Mellin — independent boundary review

The scoped search/lazy and Mellin packet passes after two local rational-input
guards were corrected. No mathematical correction to the specific Mellin
contour-transfer formula is required. This review does not adjudicate the
separately executed historical-source questions or measure their retrieval
quality.

## Scope and independence

The reviewer is the reused Theory269/270 AC attacker, now reading the main
author's new lazy lifecycle, native wrappers and Mellin construction. This is
independent of those implementations, but not independent review of the
reviewer's own AC theorem. The AC proof and experiment have a different
independent reviewer. A fresh agent owns the four source questions; this
reviewer neither authored them nor queried the source index.

The reviewed files and exact SHA-256 pins are in
`theory270-search-independent-review.json`, together with the full independent
check script. All runtime checks here explicitly pass the frozen Theory269
configuration. The not-yet-published Theory270 default configuration is not
silently credited as tested by this receipt.

## Mellin reconstruction

For `1<a<2`, the strip `-1/2<Re(s)<1/2` contains just the order-three pole
at zero of `Gamma(s)^3 Gamma(a-s)`. Both vertical contours avoid all poles.
The right contour is separating; the left is a shifted contour, not an
unchanged second separating Meijer-G definition. Substituting `s -> -s`
in the defining Mellin–Barnes integral gives the stated
`G_(1,3)^(3,1)(z | 1-a ; 0,0,0)` on the right contour. The parameter
restriction on colliding upper/lower pole families is satisfied.
[DLMF 16.17](https://dlmf.nist.gov/16.17)

For `s=sigma+iy`, the four gamma factors have magnitude bounded by a
polynomial in `|y|` times `exp(-2*pi*|y|)`, uniformly in the finite horizontal
strip and locally in the parameter. Real `log(z)` adds no vertical
exponential growth. Horizontal edges therefore vanish; uniform bounds also
justify differentiation in `a`, with at most added logarithmic growth. This
is a convergence argument for the supplied family, not an inference from
finite numerical quadrature. [DLMF 5.11.9 and 5.11.2](https://dlmf.nist.gov/5.11)

The positive rectangle's right edge goes upward. Thus right minus left is
the positive residue. Set `F(s)=Gamma(1+s)^3 Gamma(a-s) exp(-s log(z))`.
Then `F(0)=Gamma(a)`,

```
(log F)'(0)  = -(log(z)+3*gamma+psi(a)),
(log F)''(0) = pi^2/2+psi1(a).
```

The residue is `F''(0)/2`, reproducing exactly the main formula. I also
independently differentiated the regular gamma product at `a=3/2` in SymPy
and checked the receiver's symbolic coefficient after explicit symbol
binding. The regular second jet is genuinely needed. The local expansion
and positive trigamma series support the strict positivity for positive
real `a`. [DLMF 5.7.3](https://dlmf.nist.gov/5.7#E3),
[DLMF 5.15.1](https://dlmf.nist.gov/5.15#E1)

The formula supplies one common-family/coincident-pole/contour-transfer
instance. It neither proves equality of the two contour values nor fills
the general missing common-family obligation behind the historical source
question. A single jet does not identify arbitrary parameter families. The
finite receiver prints an exact symbolic coefficient with its addressed
parameters and guards; it does not evaluate arbitrary special functions or
check arbitrary analytic decay claims. The broader analytic justification
remains the explicitly reviewed proof, not an extra capability of the finite
checker.

## Native interfaces and malformed input

All three interfaces accept explicitly supplied raw objects only. Their
payload guards run on execution, not on a matching raw-sort name. Historical
cards do not become objects. The new raw input sorts are not output
certificate sorts, and no new catalogue population is implied.

The final independent run contains 32 native requests and nine additional
boundary checks, all passing. It spends 32 primitive checker calls: 31 on
the native deck and one on the inherited endpoint used to test lazy
execution. The AC callback separately reports 112 online native applications
and returns a three-atom certificate; one wrapper call is not one native
AC move. Zero primitive budget executes no receiver. Zero internal AC quota
is an inconclusive stop, while the zero-atom wrong-ordered-target control is
an actual bounded obstruction.

The native requests include:

- A valid Mellin coefficient, invalid/zero-denominator rationals, booleans,
  floats, missing fields, chamber endpoints, erased/reversed contours,
  changed branch, changed multiplicity and nonpositive `z`.
- Balanced, nonuniform invariant, rational invariant and noninvariant formal
  coarse cycles; malformed weight types, count and denominators. The missing
  tail has exactly four odd residual terms, coefficients `-1,-1,1,1`.
- A valid target-fixed AC search, nonfixed target, rank mismatch, malformed
  caps, missing quota, quota stop and the exact wrong-target bounded negative.

Invalid payloads are `rejected` receiver events, with outer status
`no-certificate`; they are not mathematical `obstructed` answers. The
noninvariant coarse cycle still constructs a finite observer certificate
whose `odd_cycle_zero` is false. It does not pretend to solve a Chow-group
problem, and this wrapper review does not adjudicate the separate geometry.

Before final validation, `a='1/0'` in Mellin and a weight `'1/0'` in the
coarse adapter raised an uncaught `ZeroDivisionError`. Main corrected those
locally into declared input guards. The hostiles remain in the final check
script and main's expanded deck. The initial independent script subsequently
needed its own SymPy symbol-binding repair (`gamma` had been interpreted as
the gamma function); no receiver inputs or expected results were changed.
That initial native-deck execution spent an additional 31 primitive checker
calls before the review-harness failure. These are review costs, not online
successes or independent mathematical examples.

## Lazy lifecycle and authority boundary

Native interface discovery, translation, planning and execution work with
`Eager` construction replaced by a hard failure. No source index is created
in the native-only path. The envelope says retrieval was not requested,
explicitly not a no-path claim. Direct retrieval or `include_source=True`
is the distinct materialization path; the real source-query path and its
results belong to main's one lifecycle experiment, not this review.

The independent checks simulate a changed configured registry hash and
verify rejection before both proposal and execution. They also reject a
mutated native registry, nonliteral source-inclusion flags, absent named
inputs, supplied output certificates and reuse after close. The eleven
author tests passed, including an altered envelope, a mismatched separately
supplied goal, zero checker budget and no-source-index execution. The stale
hash tests use mocks; no shared source file was rewritten for testing.

Pins cover the configured source artifacts, reviewed catalogue evidence and
the local Python import closure, checked before issuance/execution. This is
not a pin of the operating system, Python/SymPy binaries or every external
runtime dependency. Transitive atlas sources are checked through the
inherited materialization/handle machinery; this review does not claim that
all historical source bodies were reread before a lazy native proposal.
The same-process issued-envelope boundary and independent expected goal
remain intact. Arbitrary in-process Python tampering is outside this API's
data-validation model.

The measurement protocol is suitable for a bounded separate-process
lifecycle observation with preserved caches. It is not cold-cache throughput
or a population benchmark. Inherited eager `propose(req)` performs an extra
advisory lookup on the structured endpoint request before the four explicit
questions; native-only lazy planning does not. This is real lifecycle work,
but the arms do not perform equal numbers of source queries. Main was asked
to preserve runner/protocol/question pins and this distinction in its
aggregate receipt. Equal ranked outputs on the four questions can establish
preservation for that packet, not improved retrieval relevance or coverage.

## Verdict

Pass within the stated receiver and lifecycle scopes, after the documented
prevalidation guard repairs. Automatic promotions remain zero. Existing
source ranking is preserved, not promoted into a mathematical classifier;
there is no general historical-card-to-native-object cast, arbitrary Mellin
integral checker, Chow solver or finite-budget AC completeness claim. Main
retains responsibility for source adjudication, publication/default smoke
tests and the separately measured lifecycle evidence.
