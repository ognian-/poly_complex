# Regular-Iwasawa Bockstein test

Claim 138.107. Apply continuous cohomology to the exact coefficient sequence

\[
0\longrightarrow\Lambda_G\xrightarrow{\,2\,}\Lambda_G
\longrightarrow\Lambda_G/2\longrightarrow0.
\]

By Claim 138.106 the only integral cohomology is the torsion-free copy of
$\mathbf Z_2$ in degree three.  Exactness consequently yields

\[
H^q(G,\Lambda_G/2)\cong
\begin{cases}
\mathbf F_2,&q=3,\\
0,&q\ne3.
\end{cases}
\]

The connecting map from the top mod-two class lands in
$H^4(G,\Lambda_G)=0$, so this Bockstein is zero.  There is also no hidden
degree-two class: it would map to the kernel of the injective multiplication
by two on $H^3(G,\Lambda_G)$.

This is a useful negative.  The regular Iwasawa algebra is genuinely distinct
from the coinduced cylinder and relocates cohomology from degree zero to degree
three, but its first coefficient Bockstein does not detect anything further.
A nonzero Hecke--Bockstein requires a different coefficient or extension and
remains a typed residual.

> **Freeze evidence, not ontology.**
