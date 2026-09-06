# Nonlinear graph metrics and moment correspondence

Status: developing bounded-theorem notebook. Date: 2026-09-06.

## 1. The length-two Tietze graph has an exact two-jet

For composable representation matrices \(a\colon V_1\to V_2\) and
\(b\colon V_2\to V_3\), put

\[
 F(a,b)=(a,b,ba),\qquad r(a,b,c)=c-ba.
\tag{NMC.1}
\]

The graph \(r=0\) is the nonlinear presentation obtained by adjoining the
arrow \(c=ba\). Its exact derivatives are

\[
 DF_{(a,b)}(\alpha,\beta)
  =(\alpha,\beta,\beta a+b\alpha),
\tag{NMC.2}
\]

\[
 D^2F((\alpha,\beta),(\alpha',\beta'))
  =(0,0,\beta\alpha'+\beta'\alpha),
\qquad D^kF=0\quad(k\geq3).
\tag{NMC.3}
\]

Likewise

\[
 Dr(\alpha,\beta,\gamma)=
 \gamma-\beta a-b\alpha,
\qquad
 D^2r=-(\beta\alpha'+\beta'\alpha).
\tag{NMC.4}
\]

Because the first two components of \(DF\) are identities, \(DF\) is
injective at every point. Thus the nonlinear graph has no Jacobian
rank-drop locus, although its curvature (NMC.3) is nonzero. The old moment
residual \([ba,(ba)^*]\) is therefore not caused by singularity of the graph;
it is caused by applying the ambient identity metric to a curved redundant
coordinate.

Equations (NMC.2)--(NMC.4) are an exact EML/ETP jet macro for composition.
They also expose a factorization divisor: the normal coordinate is the
relation \(r\), while the second jet records how the two input attachments
interact.

> **Freeze evidence, not ontology.**

## 2. Penalizing the relation gives a canonical graph metric

The graph calculation has a general solution. Let \(X,Y\) be finite
Hermitian representation spaces for a compact unitary group \(G\), and let
\(f\colon X\to Y\) be a \(G\)-equivariant holomorphic map. For \(\tau>0\)
put

\[
 \boxed{
 \Phi_{f,\tau}(x,y)=\|x\|^2+\tau\|y-f(x)\|^2.}
\tag{NMC.5}
\]

Its Levi form on a tangent vector \((u,v)\) is

\[
 \mathcal L_{f,\tau}(u,v)
 =\|u\|^2+\tau\|v-Df_xu\|^2>0
\tag{NMC.6}
\]

unless \((u,v)=0\). Thus (NMC.5) is a globally strictly
plurisubharmonic, \(G\)-invariant potential. The graph embedding
\(F(x)=(x,f(x))\) satisfies

\[
 F^*\Phi_{f,\tau}=\|x\|^2,
 \qquad F^*\omega_{f,\tau}=\omega_X.
\tag{NMC.7}
\]

### Theorem 4 (equivariant graph Kähler repair)

Every equivariant holomorphic generator stabilization has a positive
state-dependent ambient Kähler metric for which its graph is an equivariant
Kähler embedding. The construction is canonical after choosing \(\tau\)
and the Hermitian norms, works at every point, and composes at the level of
relation penalties.

For \(f(a,b)=ba\), the tangent norm is

\[
 \|\alpha\|^2+\|\beta\|^2+
 \tau\|\gamma-\beta a-b\alpha\|^2.
\tag{NMC.8}
\]

On graph tangents \(\gamma=\beta a+b\alpha\), it is exactly the original
norm. Normal directions have positive cost rather than being assigned zero
weight. This is a genuine nonlinear analogue of the linear rank-skip repair,
but it is a relation-adapted metric and not the source's canonical identity
metric on all three arrows.

> **Freeze evidence, not ontology.**
