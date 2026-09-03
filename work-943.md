# Work 943 — Catalan parenthesizations acquire an exact GKZ moment geometry

Status: complete. Date: 2026-09-03.

The executable construction is
[apoly/gkz_catalan_partition.py](apoly/gkz_catalan_partition.py), with
evidence in [evidence/GKZ-Catalan-partition-v1.json](evidence/GKZ-Catalan-partition-v1.json).

## Result

Triangulations of convex parabola polygons with five, six, and seven
vertices give 5, 14, and 42 Catalan states.  Each state receives its exact
GKZ vector and the positive harmonic-Catalan weight

\[
a_T=A_1(\operatorname{rootFanDegree}(T)).
\]

For the finite log-partition potential

\[
F(\theta)=\log\sum_T a_T e^{\langle\theta,g_T\rangle},
\]

the gradient at the origin is the weighted GKZ barycenter and the Hessian
is its covariance matrix.  All 221 principal minors in the three panels
are nonnegative.  The covariance and affine-span ranks are exactly `n-3`,
the dimension of the secondary associahedron.  The all-ones direction lies
in the kernel because every GKZ vector has the same coordinate sum.

This creates a concrete bridge:

\[
\text{Catalan states}\to\text{GKZ configuration}\to
\text{positive partition}\to\text{moment and metric tensors}.
\]

It is ordinary finite GKZ/toric geometry.  No amplituhedron positivity and
no categorical Kähler conjecture is inferred from it.

> **Freeze evidence, not ontology.**
