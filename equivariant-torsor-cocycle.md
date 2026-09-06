# Equivariant sections and the gauge cocycle

Status: classified over $\mathbb Z$. Date: 2026-09-06.

The mixed-degree section $S_0$ of Work 1464 is not the only equivariant
section. The integral equivariant differences have the exact basis

$$
 \lambda(y)x,\qquad \lambda(x)y
\tag{1465.1}
$$

applied independently to each of the two $H^\vee$ copies in the $q_3$
panel. Consequently the complete lattice of integral equivariant sections is

$$
 \boxed{S_0+\operatorname{Mat}_{2\times2}(\mathbb Z).}
\tag{1465.2}
$$

This is an integral classification, not just a rational dimension count:
the four natural maps span the rational solution space and possess a unit
minor, so their lattice is saturated.

For a section $s$, define its raw symmetry defect by

$$
 c_s(g)=\rho_2(g)s-s\rho_Q(g).
\tag{1465.3}
$$

It obeys

$$
 c_s(gh)=\rho_2(g)c_s(h)+c_s(g)\rho_Q(h).
\tag{1465.4}
$$

The old sparse section has zero reflection defect and rank-two swap and
shear defects. All lie in $\ker\delta$, hence are bilinear laws. More
importantly, they are exactly the coboundary of $s_{\rm sparse}-S_0$.
There is therefore no nonzero algebraic symmetry-anomaly class: the apparent
defect came from gauge choice.

Symmetry has reduced the problem from arbitrary fibrewise rank-eight gauge
freedom to an explicit $\operatorname{Mat}_2(\mathbb Z)$ family of natural
sections. It has not told geometry which matrix to choose.

Evidence:
[`evidence/equivariant-torsor-cocycle-v1.json`](evidence/equivariant-torsor-cocycle-v1.json).

> **Freeze evidence, not ontology.**
