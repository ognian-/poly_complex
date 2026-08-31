# Work 527 — Nested redundant-presentation carrier

Status: complete. Date: 2026-08-31.

The frozen open carrier has cell counts `(3,4,2,0)`:

- forest edges `f:u->m` and `g:m->r`;
- alternate invertible edge `h:u->r`;
- root loop `x`;
- faces `A` and `B` attached along the tree conjugates of `x`;
- no attached 3-cell.

Collapsing the tree makes `h` the residual loop `z` and gives

\[
P=\langle x,z\mid A:x,\ B:x\rangle.
\]

The candidate

\[
\Sigma=A({}^{f}B)^{-1}
\]

has freely trivial based edge boundary and face linearization `(1,-1)`.
The integral source matrices have ranks `(2,1)`, so the open carrier has
rational profile

\[
(H_2,H_1,H_0)=(1,1,1).
\]

The two directions already separate: `Sigma` spans the relation kernel,
while `h` spans the residual ordinary cycle.  Neither face uses `h`, which
will make its deck action on translates visible without changing the
relator boundary.

The directed nonunit `n:m->r` is frozen as an adjacent control and is not a
CW edge or groupoid generator.  Inverting it would be a different theory.

> **Freeze evidence, not ontology.**
