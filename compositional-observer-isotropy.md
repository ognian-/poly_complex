# Compositional observer isotropy

Status: general group theorem; exact cyclic controls at Work 2120.

For composable observers `C -F-> D -G-> E` and an object `x`, write

\[
 A=\operatorname{Aut}_C(x),\quad B=\operatorname{Aut}_D(Fx),\quad
 C'=\operatorname{Aut}_E(GFx)
\]

and let `f:A->B`, `g:B->C'` be the induced homomorphisms.  There is always a
short exact sequence

\[
 1\longrightarrow\ker f\longrightarrow\ker(gf)
 \mathrel{\mathop{\longrightarrow}^{f}}
 \operatorname{im}f\cap\ker g\longrightarrow1 .                    \tag{2120.1}
\]

Indeed the kernel of the restricted map is `ker f`, and its image is exactly
the displayed intersection.  In observer language, invisible symmetries of
the composite consist of symmetries already invisible to `F`, together with
those `G`-invisible symmetries that actually lift through `F`.

The tempting replacement of the right-hand term by all of `ker g` is valid
exactly when

\[
 \ker g\subseteq\operatorname{im}f.                                \tag{2120.2}
\]

This is the sharp isotropy-liftability gate.  Fullness of `F` on the relevant
automorphism group is sufficient, but stronger than necessary.

## Exact controls

For `Z/4 -> Z/2 -> 1`, with the first map reduction mod two, (2120.1) has
orders `2 -> 4 -> 2` and the whole outer kernel lifts.  Conversely, for
`1 -> Z/2 -> 1`, the composite kernel is trivial while the second observer's
kernel has order two.  Endpoint invisibility therefore cannot manufacture a
source symmetry.

This obstruction is structurally the same one later encountered for
source-native Work2 fillers and BGP extensions: existence after forgetting
does not imply liftability before forgetting.

## Boundary

The statement concerns isotropy groups at a fixed compatible object.  It is
not an exact sequence of whole fibre groupoids, nor a claim about derived or
higher automorphism spaces.

> **Freeze evidence, not ontology.**  The nonliftable quotient symmetry is
> retained as a residual rather than forced into a false exact sequence.

