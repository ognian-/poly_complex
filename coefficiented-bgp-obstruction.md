# The coefficiented BGP obstruction

Status: established at Work 2165.

## 1. Lift fibre and two-term complex

For the outside arrow `h:V2->V3` and a requested outside value `w`, define

`Lift_h(w)={v in V2 | h(v)=w}`.

It is nonempty exactly when `[w]=0` in `coker h`; when nonempty it is an
affine torsor over `ker h`.  Both statements are carried simultaneously by
the two-term chain complex

`K_h=[V2 --h--> V3]`,

whose homology is `H1=ker h`, `H0=coker h`.  Its dual cochain complex has
`H^0=(coker h)^*` and `H^1=(ker h)^*`.  This is the finite cohomology shadow
used here, not an unqualified computation of Ext in every quiver category.

For `h=(1,1):Q^2->Q`, every target lifts and each lift fibre is a
one-dimensional affine line.  Over `F2` the four source points map onto the
two targets with two preimages each.

## 2. Isotropy coefficient

Let `mu_2` exchange the two coordinates of `V2` and act trivially on `V3`.
The map `(1,1)` is equivariant.  Its kernel, spanned by `(1,-1)`, carries the
sign representation.  Therefore the outside residual is not merely the
number one: it has a genuine coefficient representation.  The control map
`(1,0)` has the same rank but is not equivariant under coordinate exchange.

Flat coefficient extension `W tensor K_h` multiplies these rational
homology dimensions by `dim W`.  Nonflat base change is not inferred.

## 3. Orientation

Dualizing reverses the response map and moves the kernel class from chain
degree one to cochain degree one.  Reversing the outside quiver arrow also
changes which Kan comparison produces the complex.  Equal dimension vectors
and equal ranks therefore do not erase orientation, variance, or isotropy.

