# Coefficiented residual transfer theorem

Status: proved in the scoped finite-chain setting at Work 2175.

## 1. Cone transfer

Let `C --f-> D --g-> E` be maps of bounded chain complexes in an abelian
category, and define a residual by the mapping cone.  There are chain maps

`alpha:Cone(f)->Cone(gf)`,  `alpha(d,c)=(g d,c)`,

`beta:Cone(gf)->Cone(g)`,  `beta(e,c)=(e,f c)`.

Their composite is null-homotopic by

`H(d,c)=(0,d)`,

because `dH+Hd=(g d,f c)`.  These maps form the standard distinguished
triangle

`Cone(f) -> Cone(gf) -> Cone(g) -> Cone(f)[1]`.

Thus the residual of a composite is controlled by the residuals of both
stages and their connecting map.  It is generally not their direct sum.

## 2. Native-lift exact sequence

For finite-dimensional vector spaces the triangle gives the exact sequence

`0 -> ker f -> ker(gf) -> ker g -> coker f -> coker(gf) -> coker g -> 0`.

This transfers both native-lift coordinates: obstruction cokernels and
choice kernels.  In the exact laboratory

`f=diag(1,0):Q^2->Q^2`,  `g=(0,1):Q^2->Q`,

the composite is zero.  All six maps are explicit, consecutive maps compose
to zero, and at every intermediate term incoming rank plus outgoing rank
equals its dimension.

## 3. Coefficients and the nonflat control

Flat coefficient extension preserves this finite exact sequence and its cone
triangle.  Nonflat tensoring need not.  The free resolution

`P=[Z --2--> Z] -> Z/2`

is a quasi-isomorphism, but after naive tensoring with `Z/2`, `P` acquires a
new degree-one `Z/2` class while the target does not.  Therefore
coefficiented residual transfer requires derived tensor or an explicit
flatness/Tor hypothesis.

The theorem is universal for mapping-cone residuals in the declared chain
setting.  It does not assert that every geometric, stacky, metric, or
nonabelian residual has already been represented by such a cone.

