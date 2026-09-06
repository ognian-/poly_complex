# An intrinsic equivariant $F_2$ section

Status: proved over $\mathbb Z$; geometric selection open. Date: 2026-09-06.

The four mixed-degree normalized ports form an intrinsic submodule

$$
 M=\operatorname{Hom}(H\otimes\det H,\det H)
 \oplus\operatorname{Hom}(\det H\otimes H,\det H)
 \cong H^\vee\oplus H^\vee.
\tag{1464.1}
$$

The Hochschild boundary restricts to an integral equivariant isomorphism

$$
 \delta|_M:M\xrightarrow{\sim}\ker(\mathrm{Sym}).
\tag{1464.2}
$$

It follows that

$$
 C^2_{-1}=\ker\delta\oplus M
\tag{1464.3}
$$

over $\mathbb Z$, equivariantly. The inverse gives a distinguished section
whose only nonzero formulas are

$$
\begin{aligned}
 F_2(\alpha,\omega)_\omega&=u,&
 F_2(\beta,\omega)_\omega&=w+z,\\
 F_2(\omega,\alpha)_\omega&=-u-v,&
 F_2(\omega,\beta)_\omega&=-w.
\end{aligned}
\tag{1464.4}
$$

This section is integral and $GL(2,\mathbb Z)$-equivariant. It is unique
among sections supported on the intrinsic mixed-degree summand, although all
equivariant sections form a rational affine family of dimension four.

In the two-copy coordinates of Work 1462, $\delta|_M$ acts on multiplicity by

$$
 L=\begin{pmatrix}0&-1\\1&1\end{pmatrix},
 \qquad L^3=-I,\quad L^6=I.
\tag{1464.5}
$$

This is an order-six hexagonal lattice automorphism. Its resonance with the
six $J_3$ facets is a promising algebraic echo, not yet an identification of
the coefficient module with the painted domain hexagon.

The older sparse section is reflection-equivariant but fails swap and shear
equivariance; its difference from (1464.4) is an explicit bilinear-law gauge
cycle. The new section is therefore a much stronger algebraic candidate for
geometry, but no polygon count is claimed to select it.

Evidence:
[`evidence/equivariant-F2-section-v1.json`](evidence/equivariant-F2-section-v1.json).

> **Freeze evidence, not ontology.**
