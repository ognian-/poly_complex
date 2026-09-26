# Theory283 supplied pole geometry — independent receiver review

Advisory verdict: accept the exact bounded pole-side receiver and supplied
search interface, with analytic debt retained. `automatic_promotions=0`.
The independent design SHA256 is
`75fad3f8c46b1fff934809c44734a37dd05f284c4c600fcb32658fd75a317302`;
the first run passed with receipt SHA256
`f261861c10f364a54bc0301dc174a88aace3d82def74839d4c824c0e5b714e69`.

The left poles are exactly alpha_i-n and the right poles beta_j+m.
Equality is equivalent to `n+m=alpha_i-beta_j`, with n,m nonnegative
integers. Every pair therefore has either no collision or a finite list.
The rational guards imply every alpha,beta belongs to [-32,32], so any
colliding indices satisfy n,m<=64. This proves exhaustion in the deployed
bounded domain, not exhaustion of infinitely many same-side coincidences.

The independent oracle does NOT reuse the author's difference solver. It
builds all actual left and right occurrence sets through index64 and
intersects their rational positions, retaining each ordered occurrence.
It compares every position, both occurrence lists, multiplicity, exact
strip bounds and supplied-contour strict validity with the submitted
receiver. The 555 frozen cases include empty sides, repeated factors,
half-integer offsets, extreme shifts +/-32, both strict-boundary failures,
maximum eightfold multiplicity and same-side-only input.

All comparisons passed. Fourteen malformed payloads and one raw-certificate
injection were rejected. These cover booleans, floats, wrong coefficient,
extra fields, invalid denominator/sign/bounds, empty total input, excess
factors and tuple-for-JSON-array input. The exact oracle imports only
standard-library rational arithmetic. Submitted receiver/search code is
imported solely as the subject of interface comparisons, not to calculate
expected geometry.

I checked the inherited Fox-H specialization directly: lower numerator
shift -alpha gives Gamma(s-alpha), upper parameter 1-beta gives
Gamma(beta-s), with positive unit slopes and the displayed upward
orientation. No denominator cancellation occurs in this specialization.
The inherited finite-depth pole registry is not mistaken for the new
complete opposed-collision computation. Ordered occurrence addresses and
the supplied branch integer remain provenance.

The actual search service accepted a named `UnitPoleSeparationInput` and
constructed its certificate using exactly one checker call. Under zero
calls it returned a budget stop. The registered counts were 86 rules and
92 interfaces, with inherited rules retained. A raw purported output
certificate could not be introduced as a trusted input type.

An invalid vertical separator is reported as geometry, not as a failed
analytic theorem. In particular alpha=1/2,beta=0 has no vertical strip and
no coincident opposed poles. The output appropriately leaves arbitrary
curved-contour existence and parameter singularity order unknown, and
does not certify convergence, continuation, source-record binding or a
native analytic filler. These false/unknown fields were checked in every
comparison. The Barnes cancellation example explains why those omissions
are mathematical guards, not missing implementation features.

No correction is required within this supplied unit-slope rational scope.
Nonunit slopes, denominator gamma factors, arbitrary contour topology,
convergence sectors, analytic evaluation and source-to-input realization
remain outside the receiver and require separate reviewed constructions.
