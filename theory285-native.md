# Theory285 — literal Gamma quotient receiver

New supplied rule `gamma-ratio-normalize-exact`:
`GammaRatioInput -> GammaRatioCertificate`. It implements the meromorphic
normalization and requested finite signed-pole orders in theory285-mellin.md.

Exact input fields: `factors`, `points`, `coefficient` (literal `Q`).
There are1..16 factors, each with exactly `id`, `direction`, `exponent`,
`shift`. IDs are nonempty distinct strings of at most80 characters;
direction/exponent are literal integers+/-1. Rationals are integer pairs
[n,d] with |n|<=128,1<=d<=16; factor shifts additionally satisfy |n/d|<=8.
There are0..64 requested points. Booleans and extra fields are rejected.

The certificate retains EVERY factor occurrence, the collected bases, linear
factors with multiplicities, scalar sign and signed orders. Zero order means
regular nonzero locally, not a zero function. A constructed certificate is
not an analytic contour or source-to-native binding. Existing numerator pole
diagnostics and all parent supplied constructors are retained.

The new interface can be called only with explicit supplied data and an
independent named goal, reviewer/evidence and checker budget. Atlas records
and literature cards do not become arguments merely by acquiring a score.
