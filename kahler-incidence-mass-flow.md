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

> **Freeze evidence, not ontology.**
