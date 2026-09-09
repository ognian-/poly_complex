# Monomial ramification and Fitting strata

Status: established at Work 2173.

## 1. Ordinary versus logarithmic response

For a square monomial map `f_i=product_j x_j^(a_ij)`, on the torus

`J_f = diag(f_i) A diag(x_j^(-1))`.

Hence, when every column has positive total exponent,

`det J_f = det(A) product_j x_j^(sum_i a_ij-1)`.

The logarithmic response remembers the constant matrix `A`; the ordinary
Jacobian adds the boundary vanishing factors.  Their difference is not an
error: it is the ramification information carried by the boundary strata.

For `f(x,y)=(x^2 y,y^3)`, the exponent matrix has determinant six and

`det J_f=6 x y^3`.

For `x|->x^d`, this becomes `d x^(d-1)`, giving ramification divisor
`(d-1)[0]` in characteristic zero.

## 2. Rectangular maximal-minor laboratory

For Work 2171's map

`(x,y,z)|->(x^2 z^2,y^3 z^3)`,

the ordinary Jacobian has maximal minors

`6 x y^2 z^5`, `6 x y^3 z^4`, `-6 x^2 y^2 z^4`.

They generate the maximal Fitting/rank ideal of the displayed finite
cotangent presentation.  In characteristic zero the derivative has rank two
on the dense torus and drops on each coordinate boundary.  The powers in the
minors retain multiplicity information that the dense Smith factors do not.

## 3. Characteristic and presentation guards

In characteristics two or three all three displayed minors vanish
identically, so inseparable rank loss appears in addition to the geometric
boundary divisor.  More generally, the Fitting interpretation belongs to
the explicitly presented cotangent module (or to a justified lci model).
Taking a radical, passing to a divisor, or base-changing nonflatly loses
information and must be recorded as a separate observer.

