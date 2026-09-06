# Hall--Farkas receiver theorem

Status: proved for finite rational prescribed marginals. Date: 2026-09-06.

Let (G\subseteq X\times Y), let (a_x,b_y\geq0), and assume
(\sum_xa_x=\sum_yb_y).  There is a nonnegative transport (w_e) supported
on (G) with marginals (a,b) exactly when

\[
 a(A)\leq b(N(A))\qquad(A\subseteq X).
\tag{1493.1}
\]

Necessity follows by summing the weights leaving (A).  For sufficiency,
form a network with source capacities (a_x), support edges of capacity the
total mass, and sink capacities (b_y).  A cut has capacity below total mass
exactly when one of (1493.1) fails.  Rational max-flow/min-cut therefore
supplies a rational receiver whenever all cuts pass.

A violated set (A), its neighborhood, and the negative slack
(b(N(A))-a(A)) form a finite Farkas certificate.  This is not the same as
the component-balance cokernel of Work 1492.  On

\[
 E=\{(0,0),(1,0),(1,1)\},\quad
 a=(2/3,1/3),\quad b=(1/3,2/3),
\]

the support is connected, so the marginal pair is linearly compatible.
Nevertheless (A=\{0\}) has slack (-1/3), and no nonnegative receiver
exists.  Positivity contributes a genuine cone residual beyond homology.

The exact runner independently compares every Hall subset with rational
max-flow on all twenty-four frozen supports and recovers every feasible
marginal pair coefficientwise.

> **Freeze evidence, not ontology.**
