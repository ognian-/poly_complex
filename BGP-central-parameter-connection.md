# The BGP shift is a parameter cocycle

For endpoint reflection on the `(1,2,1)` source fork, let

\[
 P=a^*a,\quad p=\operatorname{tr}P,\quad K=pI-P,
 \quad C=-P-Q.
\]

The reflected middle curvature is

\[
 C'=K-Q=C+pI.
\]

Therefore reflection has an exact lift to the bundle of central parameters:

\[
 \boxed{(C,z)\longmapsto(C+pI,z-p)}.
\]

It preserves the middle moment operator literally:

\[
 (z-p)I+(C+pI)=zI+C.
\]

The reverse reflection carries the opposite shift, so the lifted map is an
involutive affine cocycle on the fixed-rank chart.  This is the missing
static transport anticipated by Theory 90.

It does not turn the flow into a fixed-parameter symmetry.  Along a live
source trajectory `p=p(t)` decreases, hence

\[
 \dot z'=-\dot p\ne0.
\]

A fixed-`z` autonomous path is sent to a path in a moving parameter fibre.
Moreover, matching the middle moment operator alone does not match endpoint
phase or complement-arrow response.  Those remain separate relative cells.

Evidence: [exact cocycle certificate](evidence/BGP-central-parameter-connection-v1.json).

> **Freeze evidence, not ontology.**
