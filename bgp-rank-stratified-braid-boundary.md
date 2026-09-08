# BGP residuals extend in rank; adjacent braids require a new heart

Status: general linear theorem and complete bounded `A4` census at Work 2084.

Let a source vertex have outgoing map

\[
A:V\longrightarrow W=\bigoplus_{i\to j}V_j.
\]

Source reflection replaces `V` by `coker(A)`.  Reflecting back at the new
sink replaces it by

\[
\ker(W\to\operatorname{coker}A)=\operatorname{im}A.
\]

The natural comparison is therefore `A:V -> im(A)`.  It is a heart-level
involution exactly when `A` is injective.  At every rank the two-term derived
packet retains

\[
H^{-1}=\ker A,\qquad H^0=\operatorname{coker}A,
\]

and hence

\[
\dim H^0-\dim H^{-1}=\dim W-\dim V,
\tag{BG.84.1}
\]

which is the simple-root dimension formula.  All 46 strata with source and
target dimensions at most four pass; ten are injective heart involutions and
36 retain a kernel residual.

On the `A4` root lattice, 2,500 involution, 1,875 nonadjacent commutation,
and 1,875 adjacent braid checks are exact.  The heart story is sharper.
Sixteen nonadjacent relations have literal sink/source orientation squares.
No adjacent braid pair

\[
s_is_{i+1}s_i=s_{i+1}s_is_{i+1}
\]

has both sides admissible in one common evolving orientation chart.
Consequently `K0` sees the braid, while ordinary BGP heart charts do not
supply its comparison.  A derived/change-of-heart construction and a natural
transformation are genuinely additional data.

This is an obstruction to promotion, not an assertion that derived braid
relations do not exist.

Evidence: [rank-and-braid certificate](evidence/BGP-rank-stratified-braid-boundary-v1.json).
