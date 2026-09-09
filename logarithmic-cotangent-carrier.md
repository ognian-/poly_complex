# Logarithmic cotangent carrier for monomial maps

Status: established at Work 2172.

## 1. Two-term presentation

For the monomial map `f_A:(G_m)^n->(G_m)^m` with exponent matrix `A`,

`f_A^*(dlog y_i)=sum_j A_(ij) dlog x_j`.

On the smooth-torus/lci chart, the relative logarithmic cotangent carrier is
the two-term complex

`L_A^log=[O_X^m --A^T--> O_X^n]`

in cohomological degrees `(-1,0)`.  Its integral lattice shadow has
`H^-1=ker A^T` and `H^0=coker A^T`.  For a rectangular full-row-rank matrix
this gives no degree-minus-one class, a free degree-zero part of rank `n-m`,
and the Smith torsion.

For Work 2171's `A`, `H^0=Z`; for `B`, `H^0=Z plus Z/6`.  The common free
class is the cotangent direction along their one-dimensional kernel torus,
while the torsion distinguishes their finite component response.

## 2. Transitivity as a cone

Let `C=(1,1)` follow either three-to-two map.  The composite exponent is
`C A`, and `(C A)^T=A^T C^T`.  The map

`L_C^log -> L_(C A)^log`

is identity in degree `-1` and `A^T` in degree zero.  Its cofiber is the
three-term cone

`Z -> Z plus Z^2 -> Z^3`.

The first identity component contracts, leaving a complex quasi-isomorphic
to `L_A^log`.  This is the finite matrix form of the cotangent transitivity
triangle.  Replacing `C A` by an arbitrary row makes the cone differential
square to the explicit composition defect.

## 3. Boundary

The complex represents the declared logarithmic smooth-torus/lci
presentation.  It is not a global ordinary cotangent complex on every toric
compactification.  Ordinary boundary ramification, Fitting loci, and
characteristic-dependent Tor are additional coordinates.

