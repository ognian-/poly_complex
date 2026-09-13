# Finite-index Frobenius--Shapiro relift

Claim 138.106. Put $G_2=\mathrm{SL}_2(\mathbf Z_2)$ and retain $P<G_2$.
Coefficient extraction along the closed subset $P$ defines

\[
E_P:\Lambda_{G_2}\longrightarrow\Lambda_P.
\]

For the four left-coset representatives $t_i$ already constructed modulo
four, exact multiplication gives

\[
E_P(t_i^{-1}t_j)=\delta_{ij}.
\]

Thus $(x,y)\mapsto E_P(xy)$ is a perfect finite-index Frobenius pairing and
the map

\[
\Lambda_{G_2}\longrightarrow
\operatorname{Hom}_{\Lambda_P}(\Lambda_{G_2},\Lambda_P),
\qquad x\longmapsto(y\mapsto E_P(yx))
\]

is an isomorphism with the recorded side actions.  Equivalently, induction
and coinduction agree on this finite-index regular module and

\[
\Lambda_{G_2}\cong\operatorname{Coind}_P^{G_2}\Lambda_P.
\]

Continuous Shapiro and Claim 138.105 now give the actual ambient coefficient
calculation

\[
H^q(G_2,\Lambda_{G_2})\cong H^q(P,\Lambda_P)
\cong
\begin{cases}
\mathbf Z_2,&q=3,\\
0,&q\ne3.
\end{cases}
\]

This does not imply $\operatorname{cd}_{\mathbf Z_2}G_2=3$: it computes one
special coefficient, whereas cohomological dimension quantifies over every
coefficient.

> **Freeze evidence, not ontology.**
