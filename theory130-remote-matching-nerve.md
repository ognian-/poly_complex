# Theory 130 remote matching nerve

Status: complete exact incidence theorem. Date: 2026-09-12. Claim 130.64.

Let (N) be the support nerve of the fifteen matching packets: a set of
vertices spans a simplex when the corresponding character packets have
nonempty intersection.  Two matchings sharing one edge intersect in 36
characters; disjoint matchings intersect in six.  There are respectively 45
and 60 such unordered pairs.

The complete exact chain complex of (N) has

\[
f(N)=(15,105,200,150,60,10),
\]

boundary ranks

\[
(14,91,100,50,10),
\]

and hence

\[
H_*(N;\mathbf Q)=(\mathbf Q,0,\mathbf Q^9,0,0,0).       \tag{130.64}
\]

This nine-dimensional class is not merely a count.  The graph joining two
matchings when they share an edge is strongly regular with parameters
((15,6,1,3)) and spectrum

\[
6^1,\quad1^9,\quad(-3)^5.
\]

For representatives of every conjugacy class of (S_6), exact oriented
simplex traces and the rational projector

\[
P_1=(18I+3A-A^2)/20
\]

give the same character after the ambient sign twist.  Maschke semisimplicity
therefore yields the scoped representation theorem

\[
H_2(N;\mathbf Q)\cong\operatorname{sgn}\otimes\ker(A-I)
\quad\text{as }\mathbf Q[S_6]\text{-modules}.             \tag{130.65}
\]

Its dimension equals the nine-dimensional central
(H^1(\mathbf P^1,\mathcal O(-10))) used by the twisted object, but no typed
map between those differently acted-on objects has been constructed.  That
equality remains a retained partial similarity, not an identification.
The theorem is only about this finite Fermat matching-support nerve.

Evidence: [receipt](evidence/Theory130-remote-matching-nerve-v1.json).

> **Freeze evidence, not ontology.**
