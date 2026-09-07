# Incidence mass and coupled metric flow

Status: active notebook. Date: 2026-09-07.

Fix \(z=x+iy\) with \(y>0\). For an oriented incidence matrix \(B\),
positive edge weights \(\beta\), and vertex curvature \(r=B\beta\), put

\[
 \Omega_v=z+r_v,\qquad
 \theta_v=\arg\Omega_v\in(0,\pi),\qquad
 \gamma_v=\frac{x+r_v}{|\Omega_v|}=\cos\theta_v,
\tag{ILF.1}
\]

\[
 m(\beta)=\sum_v|\Omega_v|,\qquad
 (\log\beta)'=B^T\theta.
\tag{ILF.2}
\]

For \(A_3\),

\[
 B=\begin{pmatrix}-1&0\\1&-1\\0&1\end{pmatrix},
\quad
 r=(-\beta_1,\beta_1-\beta_2,\beta_2).
\tag{ILF.3}
\]

## 1. A global mass law survives both coordinate sign walls

### Theorem 1 (incidence Dirichlet dissipation)

Along every positive solution of (ILF.2),

\[
 \boxed{\quad
 \frac{dm}{dt}
 =\sum_e\beta_e
 (\gamma_{h(e)}-\gamma_{t(e)})
 (\theta_{h(e)}-\theta_{t(e)})
 \le0.
 \quad}
\tag{ILF.4}
\]

Proof. Since \(d|z+r|/dr=(x+r)/|z+r|=\gamma\),

\[
 \nabla_\beta m=B^T\gamma,\qquad
 \beta'=\operatorname{diag}(\beta)B^T\theta.
\]

Their pairing gives the equality in (ILF.4). On the upper half-plane,
\(\gamma=\cos\theta\), and cosine is strictly decreasing on \((0,\pi)\).
Every edge summand is therefore nonpositive and is zero exactly when its
weight vanishes or its endpoint phases agree. \(\square\)

For the \(A_3\) chain, the two coordinate logarithmic rates satisfy

\[
 \begin{aligned}
 (\log\beta_1)'&=\theta_2-\theta_1
 \begin{cases}>0&\beta_2>2\beta_1,\\=0&\beta_2=2\beta_1,\\<0&\beta_2<2\beta_1,\end{cases}\\
 (\log\beta_2)'&=\theta_3-\theta_2
 \begin{cases}>0&\beta_1>2\beta_2,\\=0&\beta_1=2\beta_2,\\<0&\beta_1<2\beta_2.\end{cases}
\end{aligned}
\tag{ILF.5}
\]

Thus either coordinate can grow, and both sign walls are genuine. Yet
(ILF.4) remains strict at every nonzero point of the closed positive
quadrant. Indeed equality on all active edges forces all incident
\(\theta_v\), hence all \(r_v\), to agree. Since \(\sum r_v=0\) and the
path incidence has trivial kernel, this forces \(\beta=0\).

The Lyapunov function is therefore the full vertex mass, not either
coordinate and not their sum. This is the first exact mechanism in the
campaign that controls growth across both coordinate sign changes.

## 2. Positive \(A_3\) flow is global and converges

### Theorem 2 (global convergence to the split metric)

Every initial condition \(\beta(0)\in[0,\infty)^2\) has a unique forward
solution for all \(t\ge0\), and

\[
 \lim_{t\to\infty}\beta(t)=0.
\tag{ILF.6}
\]

If a coordinate is initially positive it stays positive at every finite
time; a zero coordinate remains zero.

Proof. Each phase lies in \((0,\pi)\), so every logarithmic rate is bounded
in absolute value by \(\pi\). Positivity is therefore preserved and no
positive coordinate reaches zero in finite time. The mass is coercive on
the closed quadrant:

\[
 m(\beta)\ge \|B\beta\|_1-3|x|
 =\beta_1+\beta_2+|\beta_1-\beta_2|-3|x|
 \ge\beta_1+\beta_2-3|x|.
\tag{ILF.7}
\]

The decreasing mass confines the trajectory to a compact sublevel set, on
which the smooth vector field extends across the coordinate axes. Hence
the solution is global.

By Theorem 1, the zero set of \(m'\) in the closed quadrant is only the
origin. LaSalle's invariance principle puts every nonempty compact
omega-limit set in that zero set. Consequently the omega-limit set is
\(\{0\}\), which proves (ILF.6). \(\square\)

This is stronger than coordinate monotonicity: trajectories may cross a
sign wall while remaining in one compact mass sublevel. The split metric
is a global attractor for the source's \(A_3\) model, not merely a locally
stable fixed point.

> **Freeze evidence, not ontology.**
