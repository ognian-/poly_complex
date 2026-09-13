# Three-variable Iwasawa Koszul model

Claim 138.104. For the commutative reference group
$U_0=\mathbf Z_2^3$, put

\[
A=\mathbf Z_2[[U_0]]\cong\mathbf Z_2[[T_1,T_2,T_3]],\qquad
\mathbf Z_2=A/(T_1,T_2,T_3).
\]

The sequence $(T_1,T_2,T_3)$ is regular.  The Koszul resolution has ranks

\[
1,3,3,1.
\]

For one variable, dualizing the injective complex
$0\to A\xrightarrow{T_i}A$ leaves the quotient and shifts it by one.
Iterating through the successive quotients

\[
A,\quad \mathbf Z_2[[T_2,T_3]],\quad
\mathbf Z_2[[T_3]],\quad \mathbf Z_2
\]

therefore proves, rather than samples,

\[
\operatorname{Ext}_A^q(\mathbf Z_2,A)=
\begin{cases}
\mathbf Z_2,&q=3,\\
0,&q\ne3.
\end{cases}
\]

This supplies an exact three-dimensional reference for the Iwasawa degree
shift.  It is deliberately not promoted to an isomorphism
$\Lambda_P\cong A$: $P$ is noncommutative, and its filtered/Lazard passage
requires its own theorem.

> **Freeze evidence, not ontology.**
