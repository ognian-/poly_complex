# A first higher-rank source Lyapunov theorem

Status: proved on the commuting rank-one Gram stratum of the
((1,2,1)) source fork. Date: 2026-09-07.

Let (P=a^*a), (Q=b^*b) and assume

\[
 [P,Q]=0.                                                   \tag{CCL.1}
\]

Because (P,Q) are positive semidefinite of rank at most one on
(\mathbb C^2), (CCL.1) says their nonzero ranges are either the same or
orthogonal.  A unitary basis simultaneously diagonalizes them.  In that
basis Work 1747's flow preserves each common eigenchannel.

If the ranges are orthogonal, the system is two independent scalar edges.
If they coincide, it is one scalar two-arm source fork plus one unused middle
channel contributing the constant (|z|).  In either case Theory 89's
edgewise identity applies channel by channel:

\[
 m'=\sum_e\beta_e
  (\gamma_{h(e)}-\gamma_{t(e)})
  (\theta_{h(e)}-\theta_{t(e)})\le0,                       \tag{CCL.2}
\]

because (gamma=\cos\theta) is strictly decreasing for the upper-half-plane
arguments.  The source mass here is

\[
 m=|z+\|a\|^2|+|z+\|b\|^2|
    +\operatorname{tr}|zI-P-Q|.                            \tag{CCL.3}
\]

Equality in (CCL.2) forces every live edge weight to vanish.  The common
eigenchannel graph is a forest, so the scalar forest theorem further gives
forward completeness and convergence

\[
 (a(t),b(t))\longrightarrow(0,0).                          \tag{CCL.4}
\]

This is a genuine non-scalar result: the middle moment and argument are
(2\times2) matrices and both orthogonal and parallel multi-arrow
configurations occur.  It is not the full higher-rank theorem.  The overlap
chart with ([P,Q]\ne0) is excluded and retained as the sharp next residual.

Six numerical witnesses cover three scales in each commuting stratum; their
role is regression and hostile-range testing.  The theorem itself follows
from simultaneous diagonalization and the already-proved exact scalar
identity, not from the decimal signs.

> **Freeze evidence, not ontology.**
