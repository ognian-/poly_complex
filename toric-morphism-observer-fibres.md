# Toric morphisms live above, not inside, fan-poset maps

Status: standard toric-morphism criterion with exact lattice laboratories at
Work 2127.

A lattice homomorphism `phi:N1->N2` induces a toric morphism
`X_Sigma1 -> X_Sigma2` when

\[
 \forall\sigma\in\Sigma_1\;\exists\sigma'\in\Sigma_2:
 \phi_{\mathbb R}(\sigma)\subseteq\sigma'.                         \tag{2127.1}
\]

On an affine chart the dual map `phi*:M2->M1` gives the monoid-algebra map in
the opposite direction.  This lattice map, dual character map, and
cone-by-cone witness are part of the morphism cell.

## Exact positive carriers

Multiplication by `d>0` on `Z` induces `A1->A1` and `P1->P1`; on the affine
coordinate ring it sends `y` to `x^d`.  All positive `d` induce the same map
of the two-element face poset, so that poset observer has an infinite fibre.

The matrix

\[
 \begin{pmatrix}1&1\\0&1\end{pmatrix}
\]

maps the first quadrant into itself and induces the transpose exponent map
on characters.  Composition of lattice matrices agrees exactly with
composition of the dual monomial maps.

## Two hostile controls

The abstract face posets of the smooth quadrant and the determinant-two
`Q2` cone are isomorphic.  Sending their primitive rays in order is induced
by a determinant-two lattice map, not a lattice isomorphism; the inverse
matrix has half-integral entries.  A poset isomorphism therefore does not
imply a toric isomorphism.

More sharply, on the `P2` face poset send the three rays `(r0,r1,r2)` to
`(r0,r1,r0)` and choose containing target cones monotonically.  This is an
order-preserving face map, but no linear lattice map induces it: the source
relation `r0+r1+r2=0` would have to map to `2r0+r1`, which is nonzero.

## Consequence for observer fibres

The observer from native toric morphisms to face-poset maps has fibres that
may be empty, non-singleton, or contain noninvertible maps above a poset
isomorphism.  Relative Kan/search operations must therefore run on the
native morphism fibre, not manufacture lifts in the coarse category.

## Boundary

The examples are toric varieties over a fixed field and integral lattices.
They do not settle logarithmic, stacky, derived, or adic toric morphisms.

> **Freeze evidence, not ontology.**  The bare poset map remains a useful
> search shadow, but its liftability is a theorem obligation.

