# A visible integral `d2` produces torsion

Status: exact bounded spectral-sequence result. Date: 2026-09-09.

Take generators `a,b,c,d` in bidegrees `(0,1),(1,0),(1,1),(2,0)` with

\[
 d_h a=2c=d_v b,\qquad d_hb=2d.
\]

The vertical-first spectral sequence has
`d_2:Z[a] --2--> Z[d]`.  The total degree-one boundary matrix is

\[
 \begin{pmatrix}2&-2\\0&2\end{pmatrix},
\]

whose Smith factors are `(2,2)`.  Hence total `H_2=(Z/2)^2` and `H_1=0`.
The horizontal-first filtration exposes the same two torsion survivors one
page earlier.  Intermediate pages differ while the abutment agrees.

Evidence: [certificate](evidence/Torsion-spectral-d2-v1.json).

