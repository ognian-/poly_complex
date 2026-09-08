# The `A2` source/sink braid lifts are naturally related by `[2]`

Status: natural derived comparison established at Work 2106.

A morphism between arrow objects is a commutative square

\[
\begin{array}{ccc}
A&\xrightarrow f&B\\
\downarrow u&&\downarrow v\\
A'&\xrightarrow {f'}&B',
\end{array}
\qquad vf=f'u.                                           \tag{BN.1}
\]

In the block coordinates of Work 2105, cone and fibre functoriality sends
this square to diagonal block maps.  The comparison maps obey

\[
\begin{aligned}
u q_{2,f}&=q_{2,f'}\operatorname{diag}(u,v),\\
v q_{1,f}&=q_{1,f'}\operatorname{diag}(u,v,v),\\
\operatorname{diag}(v,u)s_{1,f}&=s_{1,f'}v,\\
\operatorname{diag}(v,u,u)s_{2,f}&=s_{2,f'}u.
\end{aligned}                                           \tag{BN.2}
\]

The only nontrivial entries in (BN.2) reduce to (BN.1).  Thus the
quasi-isomorphism zigzag is natural, and localization gives

\[
 \boxed{\mathbb L_{121}\ \cong\ \mathbb R_{212}[2]}     \tag{BN.3}
\]

on the derived arrow category.  Every bounded binary commutative square in
the size-two envelope passes all four naturality equations.

There is no unshifted comparison in `D^b`: already `S1` has cohomology in
degree `-1` on the left and `+1` on the right.  In the root category

\[
 D^b(A_2)/[2],                                           \tag{BN.4}
\]

the shift becomes identified with the identity, so (BN.3) descends to an
unshifted cell.

The conceptual correction is important.  Work 2084 used orientation-
insensitive Weyl reflections, where each generator is involutive.  Derived
source and sink reflections are inverse braid lifts, not the same
involution.  Their difference is the central shift residual exposed by
(BN.3).  This is a successful derived comparison and a sharp obstruction to
the previously imagined unshifted one.

Evidence: [naturality certificate](evidence/Derived-A2-shifted-braid-naturality-v1.json).

