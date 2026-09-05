# Coupled torus critical-chamber theorem

Status: native exact theorem. Date: 2026-09-05.

Let

\[
 f_s(x,y)=\cos x+\cos y+s\sin x\sin y.
\]

Its critical equations imply

\[
 |\sin x|\le |s|\,|\sin y|,
 \qquad |\sin y|\le |s|\,|\sin x|.
\]

If (|s|<1), composition forces (sin x=sin y=0). Thus the only
critical points are the four corners (M,X,Y,m). Their critical values remain
((2,0,0,-2)).

At a corner with (c_x=\cos x) and (c_y=\cos y),

\[
 \operatorname{Hess}f_s=
 \begin{pmatrix}
 -c_x&s c_xc_y\\
 s c_xc_y&-c_y
 \end{pmatrix}.
\]

At (M,m) its determinant is (1-s^2); at (X,Y) it is
(-1-s^2). Consequently the indices throughout (|s|<1) are
((2,1,1,0)).

The walls (s=\pm1) are genuine: an extremal eigenvalue vanishes at both
(M) and (m). For (|s|>1), four additional noncorner critical points
appear, with (|\cos x|=|\cos y|=1/|s|). Their critical-value magnitudes are
(|s|+|s|^{-1}). Hence the wall records a change from four to eight critical
points rather than a conservative proof cutoff.

> **Freeze evidence, not ontology.**
