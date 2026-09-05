# Projective Y–Delta fold theorem

Status: proved for the three-boundary star and triangle.
Date: 2026-09-05.

Let a star have central conductances $a,b,c$ and put $s=a+b+c$.  When
$s\ne0$, eliminating the center gives the triangle

\[
g_{12}=\frac{ab}{s},\qquad
g_{13}=\frac{ac}{s},\qquad
g_{23}=\frac{bc}{s}.
\tag{1}
\]

Direct Schur reduction shows that the star and triangle response matrices are
equal.  More strongly, order the boundary grove coordinates by

\[
(1|2|3,\ 12|3,\ 13|2,\ 23|1,\ 123).
\]

Their packets are

\[
P_Y=(s,ab,ac,bc,abc),
\]

and

\[
P_\Delta=\left(1,\frac{ab}{s},\frac{ac}{s},\frac{bc}{s},
\frac{abc}{s}\right),
\tag{2}
\]

because the three spanning trees of the triangle sum to $abc/s$.  Hence

\[
P_Y=sP_\Delta.
\tag{3}
\]

The same local move is therefore simultaneously a coisotropic/Schur fold, a
factorization identity, and a projective grove-coordinate equality.

At $s=0$, the rational triangle chart is undefined, but the cleared packet can
remain nonzero.  For $(a,b,c)=(1,1,-2)$ it is
$(0,1,-2,-2,-2)$.  This point belongs to the cleared projective relation
chart, not to an ordinary response graph.  The theorem does not claim a full
electrical-Grassmannian atlas beyond this native cell.

> **Freeze evidence, not ontology.**
