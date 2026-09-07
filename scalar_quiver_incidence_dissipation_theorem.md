# Scalar-quiver incidence dissipation theorem

Status: proved for every finite loop-free scalar quiver with a common
upper-half-plane central parameter. Date: 2026-09-07.

Let \(B\) be the incidence matrix of any finite directed multigraph without
loops, let \(\beta_e\ge0\), and let \(z=x+iy\), \(y>0\).  Put

\[
r=B\beta,\quad\theta_v=\arg(z+r_v),\quad
\gamma_v=\cos\theta_v,\quad m=\sum_v|z+r_v|.                 \tag{SQD.1}
\]

### Theorem 1 (arbitrary scalar-quiver dissipation)

Along the source flow \((\log\beta)'=B^T\theta\),

\[
 \boxed{m'=\sum_e\beta_e
 (\gamma_{h(e)}-\gamma_{t(e)})
 (\theta_{h(e)}-\theta_{t(e)})\le0.}                        \tag{SQD.2}
\]

Indeed \(\nabla_\beta m=B^T\gamma\), and cosine is strictly decreasing on
\((0,\pi)\).  Equality holds exactly when \(B\beta=0\).  To see the reverse
implication, equality makes \(r\), hence \(\theta\), constant on every
connected component of the positive-edge support; its component sum is zero,
so the constant is zero.

Unlike Theory 88's flattened-adjacency proof, this source-native theorem does
not require a partial shift.  It includes scalar branching, diamonds,
parallel arrows, and arbitrary orientations.  It proves monotonicity, not
global convergence modulo a nontrivial circulation cone and not higher-rank
matrix flow.

> **Freeze evidence, not ontology.**
