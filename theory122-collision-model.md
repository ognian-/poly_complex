# Theory 122 collision model

Status: native local derivation with source-backed analytic normalization. Date: 2026-09-11.

## Construction 122.1

Let one binary factor have two moving roots `a+s,a-s`, and let the other
binary forms `F_j`, `1 <= j <= m`, remain squarefree. On the ordered root
cover, an affine coordinate `x` transverse to the collision gives

\[
 f_s=x^2U(x,s)+\sum_{j=1}^mF_j(y_j,z_j)-s^2V(s),\qquad U(0,0)V(0)\ne0.
\]

After an analytic coordinate and parameter change this is the germ

\[
 h=x^2+\sum_{j=1}^mF_j(y_j,z_j)=t,\qquad t=s^2.       \tag{122.1}
\]

Thus the ordered root parameter is `s`, while the coarse collision parameter
is `t`; confusing them erases the transposition loop. The fiber has complex
dimension `2m`. This is the smallest native model used below. Analytic
normalization does not assert an algebraic global trivialization or an SNC
model.

> **Freeze evidence, not ontology.**

