# Theory 132 normal Schur residual

Claim 132.19. Write an ambient Gram packet relative to wall plus normal line as

\[
 Q_q=\begin{pmatrix}\alpha_q&\beta_q^T\\\beta_q&G_W\end{pmatrix}.
\]

When \(G_W\) is nonsingular, the intrinsic squared norm on the orthogonal
normal quotient is

\[
  s_q=\alpha_q-\beta_q^TG_W^{-1}\beta_q.
\]

This quotient quantity removes branch-dependent shear but retains transverse
scale. In the trivalent fixture it is \((4,1,1)\); in the non-trivalent pair it
is \((1/4,1/9)\). If \(G_W\) is singular, this formula is not licensed: the
kernel and induced nondegenerate quotient must be stored instead. That is a
typed stopping condition, not a reason to invent an inverse.

The construction is local linear algebra and makes no unrestricted Hodge
claim.

