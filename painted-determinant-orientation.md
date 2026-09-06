# Painted determinant-line orientation package

Status: ordinary coherent orientation fixed; reflection and gluing comparison
open. Date: 2026-09-06.

The global frame of $T^2$ gives $T^*T^2$ its standard symplectic
trivialization.  Each exact graph inherits:

- the orientation pulled back from $dx\wedge dy$;
- the small-graph grading transported from the zero section; and
- the spin structure determined by the ordered frame $(e_x,e_y)$.

For every pair of the four branes and each of its four generators, use the
negative-Hessian determinant line.  At $s=0$ the ordered frames are

$$
o_M=\langle e_x\wedge e_y\rangle,\quad
o_X=\langle e_y\rangle,\quad
o_Y=\langle e_x\rangle,\quad
o_m=\mathbb Z.
\tag{1478.1}
$$

They transport continuously through the no-crossing chamber and through a
sufficiently small chosen graph perturbation.  This supplies 24 oriented
generator lines with cohomological graph degrees $(0,1,1,2)$ per pair.

Fix

$$
\det D=\Lambda^{\max}\ker D\otimes
(\Lambda^{\max}\operatorname{coker}D)^\vee
\tag{1478.2}
$$

and order the fixed-domain asymptotic line as

$$
o(x_{03})\otimes o(x_{01})^\vee\otimes
o(x_{12})^\vee\otimes o(x_{23})^\vee.
\tag{1478.3}
$$

For a universal problem tensor this with $\det(TP)$, ordered by coupling,
translation, scale, and the oriented $J_3$ chart.  Every boundary uses the
outward-normal-first convention.  The standard relative-spin construction
then orients the ordinary positive-scale determinant family.  Cotangent
translation has identity derivative and returns literally after $2\pi$, so
its determinant monodromy is trivial.

Reflection acts on the raw frames in (1478.1) by

$$
(M,X,Y,m)\longmapsto(-,+,-,+).
\tag{1478.4}
$$

This is not yet the sign of a painted moduli point.  One must also choose and
square-check the lift to each brane spin structure, include the action on the
$J_3$ orientation and outward normal, and compare the product with the
normalized algebraic basis convention.  At a fixed solution the resulting
test is the induced character on
$\det(D_u^+)\otimes\det(D_u^-)$.  A mismatch at one fixed solution falsifies
a proposed equivariant orientation.

Thus orientability and the ordinary orientation are settled, while
reflection and boundary gluing remain typed sign factors.  No $q_3/F_2$
coefficient is inferred before those comparisons.

Evidence:
[`evidence/painted-determinant-orientation-v1.json`](evidence/painted-determinant-orientation-v1.json).

> **Freeze evidence, not ontology.**
