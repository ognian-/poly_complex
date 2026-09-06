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
