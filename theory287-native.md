# Two new supplied receivers, with different authority

`paired-gamma-contour-exact` consumes PairedGammaContourInput and constructs
PairedGammaContourCertificate. It instantiates the written analytic theorem
for the opposing Gamma-pair family, r=1..4. Exact fields are r, log_real,
log_imag_pi, truncation, branch=`supplied-log`, coefficient=`Q`. Rationals
are strings with reduced |numerator|<=32 and denominator<=16; T>=1 and
|theta/pi|<r are hard guards. It retains removable branch values, ordered
contour orientation, multiplicity and explicit symbolic tail/cap bounds.
No numerical quadrature or general Fox-H receiver is constructed.

`path-algebra-defect-exact` consumes PathDefectInput and constructs
PathDefectCertificate. Its exact bounded schema is implemented in
apoly/theory287_search.py:1..4 vertices,0..6 arrows, nonnegative weights0..3,
acyclic zero-weight subquiver,0..8 monomial relations, cutoff0..6, declared
literal bound0..12, at most512 basis elements and8192 extension attempts.
It retains source/target, projective support, rational coefficient, monomial
quotient and opposite right action. Inner partial-receiver is not a zero
proof even if the outer diagnostic is constructed. Wrong right orientation
is a hard native guard. Arbitrary nonmonomial or completed actions are absent.

The two services bring supplied rules/interfaces to92/98, with the same54
catalogue objects. Explicit examples under search-examples/t287-* are not
silent catalogue additions or atlas-record bindings. The current backend
retains the existing retrieval, chart, source-role and provisional defaults.
Two calls, three hard guards and a visible partial were exercised. The
ten-question path workload is opt-in construction research, not a new ranker.

Policy families are explicitly split: contour belongs to mellin, path belongs
to search. This correct current mapping follows the append-only Theory286
policy clarification in theory286-policy-correction.json and
theory286-policy-clarification.md; old evidence and the old cross-edge are not rewritten.
automatic_promotions=0; new source-record-to-port bindings=0.
