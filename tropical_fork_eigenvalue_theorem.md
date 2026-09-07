# Tropical fork-eigenvalue theorem

Status: proved under a no-leading-cancellation guard. Date: 2026-09-07.

Let \(P=\nu(p)\), \(Q=\nu(q)\), and
\(S=\nu(p+q)=\min(P,Q)\).  The equality for \(S\) is automatic for positive
norm parameters over an ordered valued field and otherwise requires a
noncancellation guard.

The flattened fork has eigenvalue valuations

\[
 (S,S,+\infty),                                              \tag{TFE.1}
\]

because its characteristic polynomial has an exact \(\lambda\) factor.  The
source shadow has

\[
 (S,P,Q).                                                    \tag{TFE.2}
\]

The Newton polygon of \(\chi_{\rm flat}\) has one segment of horizontal
length two and slope \(-S\), plus the exact zero root.  The source polygon
adds a final length-one segment of slope \(-\max(P,Q)\) (or one collinear
length-three segment when \(P=Q\)).

Thus tropical spectral data still distinguishes full from source curvature,
but it cannot recover the cross phase or eigenprojector.  On a cancellation
wall, \(\nu(p+q)>\min(P,Q)\) and the formulas must be recomputed from residue
data.

> **Freeze evidence, not ontology.**
