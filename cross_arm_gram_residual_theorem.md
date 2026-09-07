# Cross-arm Gram residual theorem

Status: proved for simple scalar quivers. Date: 2026-09-07.

For arrow blocks \(R_e=x_eE_{t(e),h(e)}\), expansion gives

\[
[({\textstyle\sum_e}R_e)^*,{\textstyle\sum_e}R_e]
=\sum_e[R_e^*,R_e]
 +\sum_{e\ne f}(R_e^*R_f-R_eR_f^*).                         \tag{CGR.1}
\]

For distinct arrows in a simple loop-free scalar quiver,
\(R_e^*R_f\ne0\) precisely when they share a tail, while
\(R_eR_f^*\ne0\) precisely when they share a head.  Hence the residual is a
positive cross-arm Gram block at a source and a negative cross-arm Gram block
at a sink.

For a two-arm live fork its nonzero block is

\[
 \begin{pmatrix}0&u\\\bar u&0\end{pmatrix},\qquad
 u=\bar a b,qquad
 \|R_{\rm cross}\|_F^2=2|a|^2|b|^2,                         \tag{CGR.2}
\]

so it has rank two and eigenvalues \(\pm|ab|\).  It vanishes exactly when an
arm vanishes.  The pair \((K_{\rm src},R_{\rm cross})\) reconstructs
\(K_{\rm flat}\) by addition; the source shadow alone cannot.

Parallel arrows and higher vertex ranks require a finer arrow-idempotent
decomposition and are not included in this statement.

> **Freeze evidence, not ontology.**
