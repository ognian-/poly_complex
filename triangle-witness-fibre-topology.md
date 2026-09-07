# Triangle witnesses form a ramified two-sheet geometry

Fix positive input radii and an output radius.  The representative-witness
space is

\[
 W_{r,s}^t=\{(z,w):|z|=r,\ |w|=s,\ |z+w|=t\}.
\]

After quotienting by simultaneous phase rotation, a strict triangle has two
points, corresponding to the two orientations of its relative phase.  Before
that quotient each point sweeps out a circle:

\[
 W_{r,s}^t\cong U(1)\times S^0
 \quad (|r-s|<t<r+s).
\]

At either endpoint the two orientations merge and the fibre is one circle,
with a point after diagonal quotient.  The merger is detected intrinsically
by

\[
 D=((r+s)^2-t^2)(t^2-(r-s)^2).
\]

Thus `D>0` is the two-sheet locus and `D=0` is the ramification divisor.
This is a literal collision model: coarse hyperaddition remembers only the
interval, while its witness fibration remembers phase orientation and its
branch merger.

The strict interior orbit fibre has nonzero reduced `H_0`; the raw fibre has
`H_1` of rank two.  These are semantic moduli, not shrinkable noise.

Evidence: [classified panels](evidence/triangle-witness-fibre-topology-v1.json).

> **Freeze evidence, not ontology.**
