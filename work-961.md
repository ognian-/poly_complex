# Work 961 — raw EML is non-horizontal before it is curved

Status: complete. Date: 2026-09-03.

The connection audit is
[apoly/eml_residual_connection.py](apoly/eml_residual_connection.py), with
frozen evidence in
[evidence/EML-residual-connection-v1.json](evidence/EML-residual-connection-v1.json).

## Correction to the initial hypothesis

Putting raw EML values on the associahedron does not yet construct a curved
connection.  For a vertex field `F`, the edge residual

\[
r(u,v)=F(v)-F(u)
\]

is the exact cochain `dF`.  Its sum around every face is identically zero.
On the four-input pentagon all five safe-real EML edge residuals and all five
first-jet residuals are nonzero, yet the cycle sum vanishes.  The section is
non-horizontal for the trivial flat connection; the connection curvature is
still zero.

Addition on the identical carrier is horizontal: all five values and first
jets agree.  Thus the carrier does distinguish semantic behavior, but the
distinction is

\[
\boxed{\nabla F=0\quad\text{versus}\quad\nabla F\ne0,}
\]

not flat versus curved connection.

## Where genuine curvature can enter

Face curvature requires transport not reconstructed merely as endpoint
difference: a proof comparison, nonlinear adapter, braid action, or branch
local system.  Perturbing one edge transport independently produces nonzero
pentagon holonomy, while no longer being endpoint-derived.  The frozen EML
branch experiment supplies a promising occurrence-sensitive local action,
but principal-branch samples do not yet give its global analytic
continuation.

This is a stronger result than the planned label.  It prevents the framework
from calling every semantic reassociation defect curvature and gives Work 962
three separate predicates to classify: horizontal section, flat connection,
and coherently curved transport.

> **Freeze evidence, not ontology.**
