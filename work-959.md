# Work 959 — Work2 enters as a native provenance-preserving section

Status: complete. Date: 2026-09-03.

The adapter is
[apoly/work2_residual_segal_section.py](apoly/work2_residual_segal_section.py),
with frozen evidence in
[evidence/work2-residual-Segal-section-v1.json](evidence/work2-residual-Segal-section-v1.json).

## Result

The full frozen Work2 incidence archive maps natively to the residual Segal
fibration without altering its shape.  Its 900 witness objects and 508
directed history arrows form 392 components.  Every arrow retains its history
digest and literal parent address, preserves its Work2 family, and strictly
decreases generation.  It is a semantic-transport arrow in the residual
fibre, not an invertible associahedral rotation or braid.

The result exposes an essential limitation: the 900-object graph is a
height-one directed forest.  No target is also a source, so it contains no
composable pair and supplies no native degree-two filler.  Its five families
can be routed toward square, pentagon, directed-comparison, unit, or curvature
boundary roles, but a role is not a filled cell.

A separately frozen Work2/HDAG three-event history has actual common-parent
provenance.  That event maps all four relative degrees with dimensions

\[
(4,6,4,1),
\]

and boundary ranks `(1,3,3,1)`.  Its simplex is contractible over the tested
primes 2, 3, and 5.  The same formal shell without the common source parent is
rejected.

Thus Work2 has gained a native section with an honest split boundary:

\[
\boxed{
\text{global archive: degrees }0,1;
\qquad
\text{supplied parented event: degrees }0,1,2,3.}
\]

The adapter preserves proof provenance and tells the next campaign exactly
where new semantic cells must be constructed.

> **Freeze evidence, not ontology.**
