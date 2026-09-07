# Noncommuting source stars are still Lyapunov

Status: proved for arbitrary source rank and one-dimensional sinks. Date:
2026-09-07.

Work 1748's commuting guard turns out not to be necessary.  Let a source
vertex of dimension (d) have rows (a_e:\mathbb C^d\to\mathbb C), put

\[
 P_e=a_e^*a_e,\qquad S=\sum_eP_e,                           \tag{NSL.1}
\]

and use a common (z=x+iy), (y>0).  The source and sink moment blocks are
(zI-S) and (z+p_e), where (p_e=\operatorname{tr}P_e).  Write

\[
 \Theta=\arg(zI-S),\quad\Gamma=\cos\Theta,
 \quad\theta_e=\arg(z+p_e),\quad\gamma_e=\cos\theta_e.     \tag{NSL.2}
\]

Work 1747 gives

\[
 \dot P_e=\theta_eP_e-\tfrac12\{\Theta,P_e\},qquad
 \dot p_e=\operatorname{tr}P_e(\theta_eI-\Theta).          \tag{NSL.3}
\]

Since (S\ge0) and argument is strictly decreasing along a horizontal line
in the upper half-plane,

\[
 \Theta\ge\arg(z)I>\theta_eI                               \tag{NSL.4}
\]

for every live edge.  Hence every (p_e) strictly decreases.

Differentiating (m=\sum_e|z+p_e|+\operatorname{tr}|zI-S|) and using cyclic
trace gives the exact noncommutative identity

\[
 \boxed{m'=\sum_e\operatorname{tr}
 P_e(\gamma_eI-\Gamma)(\theta_eI-\Theta)\le0.}             \tag{NSL.5}
\]

The two parenthesized matrices commute because both are functions of (S).
Moreover (gamma_eI-\Gamma>0) and
(	heta_eI-\Theta<0), so their product is negative definite for a live
edge.  Positivity of (P_e) then makes its trace contribution strictly
negative.  No commutation between (P_e) and (S), or between different
(P_e), is used.

Mass coercivity bounds all rows; the upper-half-plane functional calculus is
smooth, so the flow is forward complete.  Monotone arrow norms have limits;
(NSL.4) excludes any positive limit.  Thus every row converges to zero.

This strictly enlarges Theory 89 from scalar source forests to noncommuting
higher-rank source stars with scalar leaves.  The Gram commutator remains
valuable for reflection, factorization, and response data, but it is not a
Lyapunov obstruction.  Nine hostile numerical panels—including negative
real (z) and nonorthogonal rows—independently test the exact formula.

> **Freeze evidence, not ontology.**
