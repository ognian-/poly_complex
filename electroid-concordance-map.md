# The electroid concordance map

Status: constructive literature adapter, with exact finite combinatorial
verification. Date: 2026-09-05.

Fix cyclically ordered boundary labels (0,ldots,n-1), interlaced with dual
labels as

\[
0,\bar0,1,\bar1,\ldots,n-1,\overline{n-1}.
\]

For a noncrossing partition (sigma), its Kreweras dual (sigma^*) is the
unique partition of the barred labels such that
(sigma\sqcup\sigma^*) is noncrossing and

\[
 |\sigma|+|\sigma^*|=n+1.
\]

A subset (I\subset[2n]) of size (n-1) is *concordant* with (sigma) when
each block of (sigma\sqcup\sigma^*) contains exactly one label outside
(I).  Lam's grove-to-boundary-measurement map is

\[
 \Delta_I=\sum_{\sigma\dashv I}L_\sigma.
\tag{1}
\]

Here (L_sigma) is the grove partition coordinate.  Equation (1) is a
linear map from the Catalan-dimensional noncrossing grove packet into the
Plücker coordinates of (operatorname{Gr}(n-1,2n)).  It must not be confused
with the graph chart ([I\mid\Lambda]), which lies in a different ambient
Grassmannian before electrical gauge and cyclic-coordinate comparison.

The executable adapter constructs the dual by its defining noncrossing
property rather than by a memorized index formula.  For (n=3,4,5), all
`5`, `14`, and `42` duals are unique.  The concordance matrices have full
Catalan column rank.  Thus the grove packet is recoverable from its Lam
coordinates on these panels; this is combinatorial verification of the map's
injective coordinate system, not a new proof of the full electroid
compactification theorem.

Primary references:

- Thomas Lam, *Electroid varieties and a compactification of the space of
  electrical networks*, arXiv:1402.6261, especially Theorem 5.10.
- Sunita Chepuri, Terrence George, and David Speyer, *Electrical networks and
  Lagrangian Grassmannians*, arXiv:2106.15418.

> **Freeze evidence, not ontology.**
