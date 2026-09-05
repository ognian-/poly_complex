# Deletion, contraction, and natural grove correspondences

Status: proved on the guarded local-correspondence domain. Date: 2026-09-05.

Let (W_mu) be the canonical matching-barycenter correspondence of Work
1355.  Deleting an original edge (e) retains precisely the fibres with
(mu_e=0).  Projection removing that zero coordinate is an isomorphism of
their typed local-switch graphs.  Naturality of the perfect-matching
barycenter therefore gives

\[
 W^{G\setminus e}_{\bar\mu}
 = (\operatorname{drop}_e)_*W^G_\mu.
\tag{1}
\]

Uncoloured formal contraction is differentiation.  On one coefficient fibre
it multiplies both pushforwards by the common integer (mu_e).  Hence it also
commutes with (W_mu):

\[
 \partial_e (p_L)_*W = (p_L)_*\partial_e W,
 \qquad
 \partial_e (p_R)_*W = (p_R)_*\partial_e W.
\tag{2}
\]

Layer-coloured contraction is different.  Write (h^L_e) and (h^R_e) for
the indicator that edge (e) occurs in the first direct or staged layer.  If
a unit-bimarginal coupling were supported on (h^L_e=h^R_e), its two
expectations would agree.  Thus

\[
 \frac1{|L_\mu|}\sum_{\ell\in L_\mu}h^L_e(\ell)
 \ne
 \frac1{|R_\mu|}\sum_{r\in R_\mu}h^R_e(r)
\tag{3}
\]

is an absolute obstruction independent of how the coupling is chosen.
Such mismatches occur in 383 native fibre/edge panels, including a singleton
diamond fibre.  No natural correspondence can erase this parent-history
residual.

Equations (1)--(2) concern edge occurrences.  Contracting an edge joining two
distinct boundary ports changes the boundary partition type and requires an
explicit quotient map; it is not covered by the unmodified address.

> **Freeze evidence, not ontology.**
