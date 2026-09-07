# Involutive fork rank-one ideal

Status: proved over any coefficient field. Date: 2026-09-07.

Begin with independent algebraic variables \(a,A,b,B\) and add

\[
 p=aA,\quad q=bB,\quad u=Ab,\quad v=Ba.                     \tag{IFR.1}
\]

The graph ideal

\[
 J=(p-aA,q-bB,u-Ab,v-Ba)                                   \tag{IFR.2}
\]

in \(k[a,A,b,B,p,q,u,v]\) is prime: eliminating the four output variables
identifies its quotient with the polynomial ring \(k[a,A,b,B]\).  It implies

\[
 uv-pq=0,                                                   \tag{IFR.3}
\]

the determinant equation of the endpoint Gram block
\(\left(\begin{smallmatrix}p&u\\v&q\end{smallmatrix}\right)\).

Only after imposing the analytic involution \(A=\bar a\), \(B=\bar b\) does
this become Hermitian positive semidefinite with \(v=\bar u\).  Algebraic
primality, involution, positivity, and phase are four separately typed
properties.

> **Freeze evidence, not ontology.**
