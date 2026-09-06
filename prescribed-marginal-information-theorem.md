# Prescribed-marginal information theorem

Status: proved for positive finite receivers. Date: 2026-09-06.

Let (W(x,y)) be a joint receiver with positive marginals (a,b).  Conditional
expectation defines

\[
 T:L^2(a)\longrightarrow L^2(b),\qquad
 Tf(y)=\sum_x\frac{W(x,y)}{b_y}f(x).
\]

Its adjoint is conditional expectation in the other direction.  Put

\[
 R_W=I-T^*T.
\tag{1496.1}
\]

Then

\[
 \langle f,R_Wf\rangle_{L^2(a)}
 =\mathbb E\!\left[\operatorname{Var}(f(X)\mid Y)\right]\geq0.
\tag{1496.2}
\]

If the active bipartite support of (W) has (c) components, equality in
(1496.2) holds exactly when (f) is constant on the (X)-vertices of each
component.  Consequently

\[
 \boxed{\operatorname{rank}R_W=|X|-c.}
\tag{1496.3}
\]

This extends Theory 78's square bistochastic diffusion law to rectangular,
nonuniform prescribed marginals.

For a parented chain (X\to Y\to Z), write (T_{XY},T_{YZ}) for the two
conditional expectations.  Since (T_{XZ}=T_{YZ}T_{XY}),

\[
 \boxed{R_{XZ}=R_{XY}+T_{XY}^*R_{YZ}T_{XY}.}
\tag{1496.4}
\]

Thus information loss composes as a positive pulled-back residual while the
joint law retains its parentage.  Ranks need not add because the two positive
ranges can overlap.  For parameter-dependent receivers, the transition-score
correction of Theory 75 remains necessary.

> **Freeze evidence, not ontology.**
