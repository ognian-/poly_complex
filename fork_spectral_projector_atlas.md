# Fork spectral and projector atlas

Status: proved for live two-arm scalar forks. Date: 2026-09-07.

Put \(p=|a|^2\), \(q=|b|^2\), and \(s=p+q\).  For either flattened fork,

\[
 \chi_{K_{\rm flat}}(\lambda)=\lambda(\lambda^2-s^2),
 \qquad\operatorname{Spec}K_{\rm flat}=\{-s,0,s\}.           \tag{FSP.1}
\]

For a source fork with center separated from the two endpoints, the positive
endpoint block is

\[
 G=\begin{pmatrix}p&\bar a b\\\bar b a&q\end{pmatrix},
 \qquad G^2=sG,
\tag{FSP.2}
\]

so \(P_+=G/s\), \(P_-=P_{\rm center}\), and
\(P_0=I-P_+-P_-\).  The sink formulas exchange the signs.  These are
orthogonal spectral projectors.

By contrast, the source-incidence shadow has eigenvalues
\(\{p,q,-s\}\) at a source and \(\{-p,-q,s\}\) at a sink.  It agrees with
the full spectrum on the one-arm boundary, but not on the live-fork locus.
The hierarchy

\[
 K\longmapsto(\chi_K,\{P_\lambda\})\longmapsto\chi_K
 \longmapsto\operatorname{Newt}(\chi_K)                     \tag{FSP.3}
\]

therefore loses eigenspaces before it loses spectral values, and loses still
more under tropicalization.

> **Freeze evidence, not ontology.**
