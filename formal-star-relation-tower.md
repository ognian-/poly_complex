# Formal star relation tower

Status: exact finite tower constructed through order 12.
Date: 2026-09-05.

For the two-leg star

\[
a=t,\qquad b=t+t^k,
\]

the response conductance is

\[
c_k(t)=\frac{t(1+t^{k-1})}{2+t^{k-1}}
=\frac t2+\sum_{r\ge0}\frac{(-1)^r}{2^{r+2}}
t^{k+r(k-1)}.
\tag{1}
\]

At level $N$, the formal relation is the graph of the response matrix

\[
\begin{pmatrix}c_k&-c_k\\-c_k&c_k\end{pmatrix}
\quad\text{over }\mathbb Q[t]/(t^{N+1}).
\tag{2}
\]

The bonding map deletes the coefficient of degree $N$; all 96 adjacent
squares commute.  Against the balanced family $c_\infty=t/2$, the first
difference occurs in degree $k$ with coefficient $1/4$.  Thus the tower does
not merely list jets: its maps retain their compatibility as one pro-object.

This construction is still finite evidence through level 12.  Completeness
and the inverse-limit theorem are established separately in Work 1336.

> **Freeze evidence, not ontology.**
