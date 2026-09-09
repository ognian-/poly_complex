# Genuine inertia versus lattice index

Status: established at Work 2158.

## 1. Two index-two stacky cones

Consider the two ray matrices

`B_diag=[[1,1],[1,-1]]`,  `B_axis=[[1,0],[0,2]]`.

Both have Smith factors `(1,2)`, hence the same order-two lattice cokernel.
Their kernel actions on the Cox chart are different:

- `B_diag` gives diagonal `mu_2`: `(x,y)|->(-x,-y)`;
- `B_axis` gives axial `mu_2`: `(x,y)|->(x,-y)`.

Both have trivial generic stabilizer.  The diagonal action has nontrivial
inertia only at the origin, whereas the axial action has nontrivial inertia
along the divisor `y=0`.  The integer index therefore does not determine the
inertia stratification.

## 2. Coarse rings retain another distinction

For the diagonal action,

`k[x,y]^mu2 = k[a,b,c]/(a c-b^2)`, with `(a,b,c)=(x^2,xy,y^2)`.

This is the determinant-two affine toric cone.  For the axial action,

`k[x,y]^mu2 = k[x,y^2]`,

which is a polynomial ring.  Thus equal index and equal generic stabilizer do
not even force the same coarse singularity.

## 3. Four distinct coordinates

The residual packet consequently keeps separate:

1. `|coker beta|`, a lattice coordinate;
2. the generic stabilizer representation;
3. inertia groups and representations on every stratum;
4. the ineffective kernel of the action.

An index becomes literal inertia only through a displayed kernel action and
at a specified stratum.  In the diagonal determinant-two chart it becomes
the origin stabilizer; it is not a globally constant stack order.

