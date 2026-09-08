# The shifted `A2` cell embeds parabolically, not globally

Status: guarded derived embedding theorem established at Work 2107.

Let `I={i,i+1}` be an adjacent full subquiver of an oriented type-`A` quiver.
Extension by zero

\[
 i_*:\operatorname{rep}(A_2)\longrightarrow\operatorname{rep}(Q) \tag{PE.1}
\]

is exact and fully faithful.  Its image is extension-closed: if both ends of
a short exact sequence vanish outside `I`, exactness forces its middle term
to vanish there too.  Since the path algebras are hereditary, the same map
is fully faithful on bounded derived categories.

Consequently the natural shifted cell of Work 2106 embeds on the supported
sector:

\[
 i_*\mathbb L_{121}
 \cong i_*\mathbb R_{212}[2].                            \tag{PE.2}
\]

The bounded audit verifies equality of every tested `Hom` and `Ext^1`
dimension for all adjacent edges of all `A3/A4` orientations.

This does not promote (PE.2) to an ambient BGP braid.  Every embedded edge
has at least one outside incident edge, and the middle edge of `A4` has two.
The complete orientation audit again finds no chart in which both opposite
triple lifts are globally admissible.  The missing residual is now exact:

\[
 \boxed{\text{outside incidence and its nonzero components}.} \tag{PE.3}
\]

Thus support acts as a relative address.  On the zero-supported Serre
subcategory, the parabolic `A2` cell is native.  Extending it to the full
ambient category requires a base-change or mutation rule for the outside
neighbours; vocabulary or `K0` equality cannot supply that rule.

Evidence: [parabolic embedding certificate](evidence/Parabolic-A2-braid-embedding-v1.json).

