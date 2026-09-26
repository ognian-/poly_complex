# Theory282 — supplied free-group matrix moments

The new `free-matrix-trace-exact` rule consumes `FreeMatrixTraceInput` with
exactly `c`, `moment_order`, `coefficient`. Integers c=1..4, p=0..4 and
coefficient `Z` are required; booleans, extras and out-of-range values fail.
It returns `FreeMatrixTraceCertificate` for the literal F2 matrix boundary
of theory282-spectral.md, with its normalized rational moment. At c=2,p=2
the moment is836. This is not a supplied arbitrary group or matrix parser.

The executor uses exact polynomial matrix multiplication and radial free-tree
walk recurrence. Its companion independently checks reduced group words.
It does not execute infinite analytic limits, a finite-cover tower, native
Hodge constructions, or source-to-object binding. The independent source
record and executable packet remain distinct.

The inherited catalogue has54 literal objects; the current supplied engine
has85 rules and91 interfaces. Five explicit probes retain three successful
constructions and two hard rejections after independent review. Their origin
is manual mathematics, not a route discovered by metadata search. Default
query/chart modes stay unchanged, and `automatic_promotions=0`.
