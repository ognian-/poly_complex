# Lattice index is the residual between toric strata and their face poset

Status: standard simplicial smoothness criterion with exact rank-two and
stacky witnesses at Work 2129.

For a simplicial cone `sigma` with primitive ray generators `v_1,...,v_d`,
put

\[
 L_\sigma=\sum_i\mathbb Z v_i,
 \qquad N_\sigma=N\cap\operatorname{span}_{\mathbb R}\sigma,
 \qquad G_\sigma=N_\sigma/L_\sigma.                                \tag{2129.1}
\]

The cone is smooth exactly when `G_sigma=0`, equivalently its primitive rays
extend to a lattice basis.  In the full-dimensional rank-two case,

\[
 |G_\sigma|=|\det(v_1,v_2)|.                                      \tag{2129.2}
\]

The smooth quadrant and `Q2` have identical abstract face posets.  Their
indices are respectively one and two.  Smith normal form gives
`G_Q2 ~= Z/2`; its affine chart is the normal singular quadric
`AC=B^2`.  Over characteristic not two it is the invariant ring for the sign
action of `mu_2` on `A2`.

The finite group in (2129.1) is a local quotient/uniformizing residual.  It
is not automatically the automorphism group of a point of the coarse toric
scheme.  A stacky fan can retain it as literal isotropy, but that is an
additional carrier.

## Stacky same-coarse control

Even the smooth ray fan admits the stacky ray map

\[
 \beta:\mathbb Z\to N=\mathbb Z,\qquad1\mapsto2.
\]

Its coarse fan and coarse affine variety are still the ray and `A1`, while
the stacky chart `[A1/mu_2]` retains order-two isotropy at the closed orbit.
Thus

\[
 \text{face poset}\;<\;\text{lattice fan}\;<\;\text{stacky fan}   \tag{2129.3}
\]

is an actual observer tower with nontrivial fibres.

## Consequence

Toric index supplies a concrete finite observer-isotropy coordinate and a
geometric model for the totalizer kernel.  It also warns against identifying
every residual group with stack inertia: one must specify whether it is a
lattice quotient, a deck group, an action groupoid, or stabilizer isotropy.

## Boundary

Only diagonal rank-one and full rank-two examples are executed.  General
stacky fans, Deligne--Mumford conditions, characteristic-dividing-group-order
phenomena, and derived inertia are not promoted.

> **Freeze evidence, not ontology.**  The quotient group survives even when
> the face poset and orbit counts agree.

