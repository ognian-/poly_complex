# Corrected curvature is incidence flow, not a new metric

Status: exact finite result at Work 2233.

Orient the six radial edges of the positive-curvature fan toward its central
type-one vertex and orient the boundary cyclically.  Define

\[
\widetilde K(v)=K(v)+\frac{\operatorname{out}(v)-
\operatorname{in}(v)}6.
\]

The center has \(K=1\) and divergence \(-6\), so its corrected curvature is
zero.  Every boundary vertex receives the compensating \(+1/6\), and the
total correction vanishes:

\[
\sum_v(\operatorname{out}(v)-\operatorname{in}(v))=0.
\]

Thus corrected curvature redistributes defect without changing total
Gauss--Bonnet.  Reversing every orientation leaves all lengths and angles
unchanged but changes the center correction from zero to two.  The
correction is consequently attachment/orientation data on an ambient disk,
not an intrinsic global metric at the vertex.

This precisely respects the warning in Lamy's curvature argument and gives
the project a finite residual interpretation: the flow remembers how a
local patch is attached to a reduction disk.

