# Equivariant normalized Hochschild port theorem

Status: proved over $\mathbb Z$. Date: 2026-09-06.

Let $A=\Lambda^*\mathbb Z^2$ in the ordered basis
$(1,\alpha,\beta,\omega)$. Every $g\in GL(2,\mathbb Z)$ extends to the
graded-algebra automorphism $\Lambda g$ of $A$. On normalized cochains set

$$
 \rho_n(g)F=(\Lambda g)\circ F\circ
 (\Lambda g^{-1})^{\otimes n}.
\tag{1461.1}
$$

This gives integral unimodular actions on the twelve $F_2$ ports and eight
$q_3$ ports. Since $\Lambda g$ preserves the exterior product, naturality of
the Hochschild differential gives, for every $g$,

$$
 \rho_3(g)\,\delta=\delta\,\rho_2(g).
\tag{1461.2}
$$

The symmetrization quotient is equivariant as well:

$$
 C(g)\,\mathrm{Sym}=\mathrm{Sym}\,\rho_3(g),
\tag{1461.3}
$$

where $C(g)$ is the determinant-twisted binary-cubic action already found
in Work 1445. Thus the exact port sequence is not merely basis covariant:
it is an exact sequence of integral $GL(2,\mathbb Z)$-modules.

Exact matrices are archived for reflection, coordinate swap, and shear.
Reflection acts by signed permutations; shear genuinely mixes ports. Forty
bounded unimodular probes and all nine ordered generator products verify
the implementation of the universal calculation. No equivariant splitting
or geometric coefficient is asserted yet.

Evidence:
[`evidence/equivariant-Hochschild-ports-v1.json`](evidence/equivariant-Hochschild-ports-v1.json).

> **Freeze evidence, not ontology.**
