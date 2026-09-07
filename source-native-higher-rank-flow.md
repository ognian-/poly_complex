# Source-native flow on the ((1,2,1)) fork

Status: exact balanced-gauge response equation. Date: 2026-09-07.

Let (P=a^*a), (Q=b^*b), and use a common (z=x+iy), (y>0).  The three
source moment blocks are

\[
 \Omega_1=z+\|a\|^2,qquad
 \Omega_2=zI-P-Q,qquad
 \Omega_3=z+\|b\|^2.                                      \tag{SNF.1}
\]

The upper-half-plane guard makes their principal arguments well-defined.
Write the endpoint arguments as scalars (	heta_1,	heta_3) and the middle
functional-calculus argument as the Hermitian matrix
(Theta_2=\arg\Omega_2).  In balanced orthonormal gauge the source metric
flow induces

\[
 \boxed{\dot a=\tfrac12(\theta_1a-a\Theta_2),\qquad
        \dot b=\tfrac12(\theta_3b-b\Theta_2).}              \tag{SNF.2}
\]

This is the matrix replacement for Theory 89's scalar equation
((\log\beta)'=B^T\theta).  Indeed, on a one-dimensional invariant channel,
(\dot a/a=(\theta_{\rm head}-\theta_{\rm tail})/2).

The Gram responses are the exact anticommutator equations

\[
 \dot P=\theta_1P-\tfrac12\{\Theta_2,P\},\qquad
 \dot Q=\theta_3Q-\tfrac12\{\Theta_2,Q\}.                  \tag{SNF.3}
\]

Unlike a flattened adjacency flow, (SNF.2--3) use only source moment blocks.
They are covariant under a change of orthonormal frame at the middle vertex:
(a\mapsto aU), (P\mapsto U^*PU), and
(Theta_2\mapsto U^*\Theta_2U).

An exact rational test substitutes a nondiagonal Hermitian (Theta_2),
computes both sides of (SNF.3) independently, and checks covariance under the
coordinate swap.  Nine checks pass.  The argument entries are treated as
formal local response data here; the next Work invokes their functional
dependence on (P+Q) to prove a Lyapunov law on the commuting stratum.

> **Freeze evidence, not ontology.**
