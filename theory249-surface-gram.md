# Theory 249 — first integral Gram block for the nonline octic curves

The [Theory 248 nonline curves](theory248-nonline.md) permit an exact
integral intersection calculation before any attempt at the full Fermat
surface Smith problem. Let $S\subset\mathbf P^3$ be the smooth degree-eight
Fermat surface with hyperplane class $h$, and let $C_+$ be the integral curve
cut out by the quadric and quartic equations from Theory 248. It is a
complete intersection of type $(2,4)$ in $\mathbf P^3$. Consequently

\[
 h^2=8,\qquad h\cdot C_+=8,\qquad
 p_a(C_+)=1+\frac{2\cdot4(2+4-4)}2=9.
\]

Adjunction on the smooth surface uses $K_S=(8-4)h=4h$ and the
*arithmetic* genus, regardless of whether the curve is smooth:

\[
 C_+^2=2p_a(C_+)-2-K_S\cdot C_+=16-32=-16.
\]

The old quadric splitting $C_++C_-=2h$ then gives
$C_+\cdot C_-=32$. Thus the presented rank-two span of $h,C_+$
has Gram matrix and Smith diagonal

\[
 \begin{pmatrix}8&8\\8&-16\end{pmatrix},\qquad (8,24),
\]

with determinant $-192$. The integral class $D=C_+-h$ satisfies
$h\cdot D=0$ and $D^2=-24$. The
[exact arithmetic receipt](theory249-surface-gram.json) has ten checks.

This is the Smith form of the **presented two-generator Gram block**,
not the saturation index of $\langle h,C_+\rangle$ inside the full
Néron–Severi lattice. In particular, $D$ has not been proved primitive
there, the 127 line classes have not been assembled into one full
intersection matrix, and no integral Hodge basis follows. The result
does give a concrete integral input to that larger computation and a
hostile check against replacing new curves by rational character counts.
Automatic promotions: zero.
