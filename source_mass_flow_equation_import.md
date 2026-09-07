# Source mass and metric-flow import

Status: source-normalized. Date: 2026-09-07.

The controlling source is version 1 of
[*Towards Categorical Kähler Geometry*](https://arxiv.org/abs/2609.00978v1).
For degree-zero quiver representations its equation (5.2) is

\[
 \Omega=\sum_{a\in Q_1}[\rho(a)^*,\rho(a)]
       +\sum_{i\in Q_0}z_i\rho(e_i),\qquad\operatorname{Im}z_i>0.\tag{SMF.1}
\]

Its equation (5.15) defines

\[
 m=\operatorname{tr}|\Omega|,\qquad h^{-1}\dot h=-\arg\Omega,\tag{SMF.2}
\]

and Question 5.18 asks whether this mass decreases under this flow.  The
source notes that \(\Omega\) is normal because the commutator sum is
self-adjoint and the central term is central.

For scalar vertex spaces, a common \(z\), and the norm convention of Work
1680, these equations reduce exactly to

\[
 \Omega_v=z+(B\beta)_v,quad m=\sum_v|\Omega_v|,quad
 (\log\beta)'=B^T\arg(z\mathbf1+B\beta).                     \tag{SMF.3}
\]

Equation (SMF.3) is source-native because the sum of arrow commutators is
taken before any adjacency flattening.  The flattened mass introduced later
is an additional observer along this source flow, not a substitute for
(SMF.2).

> **Freeze evidence, not ontology.**
