# Valuated Fisher-flag theorem

Status: proved for finite positive exponential families with integral
valuation levels. Date: 2026-09-05.

Let

\[
 Z_t(\theta)=\sum_{a\in A}w_a\,t^{\lambda_a}e^{\langle a,\theta\rangle},
 \qquad w_a>0,
 \tag{1}
\]

and normalize \(\min\lambda_a=0\). Write
\(A_{\leq j}=\{a:\lambda_a\leq\lambda_j\}\),
\(V_j=\operatorname{span}(A_{\leq j}-A_{\leq j})\), and
\(K_j=V_j^\perp\).

The ordinary limit of the Fisher metric is the covariance metric of the
minimum layer \(A_0\); its rank is \(\dim V_0\). The apparent lost directions
carry a canonical filtration. On \(K_{j-1}\), rescale the Fisher metric by
\(t^{-\lambda_j}\). Its first nonzero coefficient is

\[
 h_j(v,w)=
 \frac{1}{Z_0}
 \sum_{\lambda_a=\lambda_j}
 w_a\,
 \langle v,a-a_0\rangle
 \langle w,a-a_0\rangle ,
 \tag{2}
\]

where \(a_0\in A_0\). It is positive semidefinite, has kernel \(K_j\), and
therefore becomes positive definite on \(K_{j-1}/K_j\). Levels that add no
affine rank contribute the zero quotient form. The ranks satisfy

\[
 \operatorname{rank}h_j=\dim V_j-\dim V_{j-1}.
 \tag{3}
\]

Thus the valuation does not merely produce one degenerate limiting metric.
It produces a graded Fisher flag recovering every affine statistic direction
at the first scale where that direction becomes visible.

For
\[
 Z_t=1+e^{\theta_1}+t e^{\theta_2}+t^2e^{\theta_3},
\tag{4}
\]
the ordinary limit has rank one, the first normal quotient appears at order
\(t\), and the last at order \(t^2\). This is a positive stratumwise result.
Signed cancellation has no Fisher interpretation, and changing support or
valuation ordering changes the flag rather than extending one smooth metric
across every boundary.

> **Freeze evidence, not ontology.**
