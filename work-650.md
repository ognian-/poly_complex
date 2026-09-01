# Work 650 — Profinite cylinder path integration

The finite fibre pushforward now extends to an actual infinite compact limit.
For \(p\in\{2,3\}\), consider

\[
\mathbb Z_p=\varprojlim_k\mathbb Z/p^k
\]

with every reduction map

\[
\pi_{k,j}:\mathbb Z/p^k\twoheadrightarrow\mathbb Z/p^j.
\]

Normalized counting measure is exactly compatible:

\[
(\pi_{k,j})_*\mu_k=\mu_j,
\qquad
\mu_k(x)=p^{-k}.
\]

Every fibre has \(p^{k-j}\) points, so the identity is an exact finite
calculation rather than a limiting heuristic.

For a cylinder function \(f\circ\pi_j\),

\[
\boxed{
\int_{\mathbb Z_p}f\circ\pi_j\,d\mu
=\frac1{p^j}\sum_{x\in\mathbb Z/p^j}f(x).}
\]

The value is unchanged when evaluated on any finer quotient.  Indicator
functions of every residue cylinder and affine test functions are checked on
all twenty bonding maps through depth five.

Continuous characters also stabilize at finite depth.  If \(\chi\) factors
through \(\mathbb Z/p^j\), then

\[
\int_{\mathbb Z_p}\chi\,d\mu
=
\begin{cases}
1,&\chi=1,\\
0,&\chi\ne1.
\end{cases}
\]

Thus the finite Fourier calculus is not merely analogous to an infinite
path integral: on the profinite tower it is literally the cylinder calculus
of normalized Haar probability.

This solves the measure-and-consistency part of the analytic frontier in a
restricted setting.  It does not construct an arbitrary oscillatory measure,
an infinite-dimensional field space, or convergence for an unbounded action.
Those require additional analytic input.

Inverse-limit constructions of Haar measure from normalized finite measures
are also used in current work on (p)-adic compact groups, for example
[Meckes–Onorati](https://arxiv.org/abs/2401.14298).  The present cyclic tower
is certified directly by
[`apoly/profinite_cylinder_integration.py`](apoly/profinite_cylinder_integration.py),
with evidence in
[`evidence/profinite-cylinder-integration-v1.json`](evidence/profinite-cylinder-integration-v1.json).

> **Freeze evidence, not ontology.**
