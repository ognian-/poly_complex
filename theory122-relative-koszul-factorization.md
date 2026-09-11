# Relative Koszul matrix factorizations

Status: native factorization and first-jet calculation. Date: 2026-09-11.

## Proposition 122.24

The collision summand factors in two ordered ways:

\[
 D_+=\begin{pmatrix}0&x+s\\x-s&0\end{pmatrix},\qquad
 D_-=\begin{pmatrix}0&x-s\\x+s&0\end{pmatrix},\qquad
 D_\pm^2=(x^2-s^2)I.                                   \tag{122.23}
\]

Tensoring with `(ell_j,F_j/ell_j)` gives the relative Koszul factorization
of each plane. At `s=0`, the two objects have the same matrix `D_0`, but

\[
 \dot D_+=\begin{pmatrix}0&1\\-1&0\end{pmatrix},\qquad
 \dot D_-=-\dot D_+.                                   \tag{122.24}
\]

Thus naive base change identifies the objects while their first jets retain
the anti-direction. This does not yet assert equality in a global Orlov
window.

> **Freeze evidence, not ontology.**

