# Symmetric-cubic q3 obstruction theorem

Status: exact integral quotient theorem. Date: 2026-09-05.

Write the eight normalized coefficients as $q_{ijk}$ for
$i,j,k\in\{\alpha,\beta\}$, with output $\omega$. Define

$$
\begin{aligned}
c_{300}&=q_{\alpha\alpha\alpha},\\
c_{210}&=q_{\alpha\alpha\beta}+q_{\alpha\beta\alpha}+q_{\beta\alpha\alpha},\\
c_{120}&=q_{\alpha\beta\beta}+q_{\beta\alpha\beta}+q_{\beta\beta\alpha},\\
c_{030}&=q_{\beta\beta\beta}.
\end{aligned}
$$

The symmetrization matrix is surjective over $\mathbb Z$, annihilates the
entire Hochschild boundary matrix, and has the same saturated rank-four
kernel as the image of that boundary. Therefore

$$
\operatorname{coker}(\delta:C^2_{-1}\to C^3_{-1})
\cong\operatorname{Hom}(\operatorname{Sym}^3H^1,H^2)
\cong\mathbb Z^4.
$$

Equivalently the complete obstruction is the binary cubic

$$
\mathcal C_{q_3}(U,V)
=c_{300}U^3+c_{210}U^2V+c_{120}UV^2+c_{030}V^3.
$$

A normalized integer $q_3$ can be absorbed by an integer $F_2$ exactly when
this cubic vanishes. This converts eight order-sensitive coefficients into
four basis-covariant obstruction coordinates without computing away the
remaining affine family of $F_2$ choices.

> **Freeze evidence, not ontology.**
