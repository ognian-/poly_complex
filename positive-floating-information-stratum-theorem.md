# Positive floating-information stratum theorem

Status: proved on fixed finite graph-support strata. Date: 2026-09-05.

Let a nonnegative weighted graph have ordered nonempty boundary \(B\), and
fix the support of its positive edges. Every connected component is either
boundary-touching or floating. For its Laplacian block,

\[
 M=B^T\ker A=0,
\qquad
 \dim H=\#\{\text{floating components}\}.
 \tag{1}
\]

Thus the boundary behaviour is always the graph of a positive semidefinite
response on this stratum. Removing floating components does not change that
relation. The silent gauge \(H\) records their constant potentials.

If each floating component is supplied one auxiliary vacuum root, the
completed forest partition function factors as

\[
 Z_G^{\rm vac}
 =Z_{G_{\rm touch}}\prod_F\tau_F.
 \tag{2}
\]

With positive edge-log parameters, this is a Cartesian product exponential
family. Therefore its Fisher metric and every cumulant split:

\[
 g_G=g_{\rm touch}\oplus\bigoplus_F g_F.
 \tag{3}
\]

The boundary response observer forgets every \(g_F\). This loss is positive
semidefinite but need not have rank \(\dim H\): a floating triangle has one
constant gauge and a rank-two tree-information block, while a single floating
edge has one constant gauge and rank-zero tree information. Gauge dimension,
determinant factor, and information rank are distinct.

When an edge weight reaches zero, support components can split or merge, so
\(H\), the vacuum factors, and Fisher rank may jump. Equations (1)--(3) are
stratumwise laws; they do not define a smooth metric across the support
boundary. Signed cancellation is outside this positive theorem and can
produce boundary-visible multivalue instead of silent gauge.

> **Freeze evidence, not ontology.**
