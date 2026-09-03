# Work 938 — observer quotients form an atlas, not a hierarchy with one privileged scalar

Status: complete. Date: 2026-09-03.

The executable finite atlas is
[apoly/braid_observer_atlas.py](apoly/braid_observer_atlas.py), with frozen
evidence in [evidence/braid-observer-atlas-v1.json](evidence/braid-observer-atlas-v1.json).

## Result

A bounded `B_3` chart is quotiented by eight observers: scalar value,
endpoint permutation, writhe, branch phase, signed pair-crossing data,
graded phase, endpoint-plus-writhe, and the exact Artin action.  Their kernel
partitions and every witnessed refinement map are recorded explicitly.

The observers are neither equal nor totally ordered.  In particular,
endpoint-plus-writhe and graded phase are incomparable on the sample.  The
pure commutator

\[
[\sigma_1^2,\sigma_2^2]
\]

has identity endpoint and zero writhe, but a nonidentity Artin action.  A
repeated-color crossing similarly lies in the endpoint stabilizer without
being the identity braid.  Thus scalar evaluation, factor colors, branch
winding, cyclotomic phase, and exact topology are naturally different
quotients of one path object.

This gives the fold a precise role: it transports an exact relation path to
an observer quotient while the ComparisonNerve retains the residual fiber.
No observer is declared globally complete.

> **Freeze evidence, not ontology.**
