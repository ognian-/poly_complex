# An actual local moment symplectic groupoid

Keep precisely Theory359's *intrinsic* logarithmic carrier, with shifted
`s_j=log|q_j|-log(epsilon)` on a chosen annular neighborhood:
`Y=(-d,d)^3_s x T^3_theta`, with `omega=sum ds_j wedge dtheta_j` and
Hamiltonian phase action `g.y=(s,theta+g)`. Its moment is `mu(y)=-s`.
This is a chosen exact symplectic form, distinct from the ambient SNC Gram
or the physical normalized-energy receiver. The torus angle convention here
is radians, modulo2pi. The native359 phase coordinate is `t=theta/(2pi)`.
Our exact test fixtures use rational turns t and g_turn, so the physical
forms are `omega=2pi sum ds_j wedge dt_j` and
`omega_X=2pi(sum dxi_j wedge dg_turn_j-ds_yj wedge dt_yj
+ds_zj wedge dt_zj)`. Multiplicativity has the same common2pi factor;
it is retained rather than silently identifying the two angle conventions.

Let `X=T^*T^3 x Y^- x Y`, with
`omega_X=sum dxi_j wedge dg_j-omega_y+omega_z` and base `M=T^3 x Y`.
An arrow is `(g,xi,y,z)`. Define

`source(g,xi,y,z)=(g,g^-1.z)`, `target(g,xi,y,z)=(g,y)`.

Two arrows a=(g,xi1,y1,z1), b=(g,xi2,y2,z2) are composable exactly when
`z1=g.y2`. Their product is `(g,xi1+xi2+s2,y1,z2)`. The unit at (g,y) is
`(g,-s_y,y,g.y)`, exactly the previous moment Lagrangian. The inverse is
`(g,-s_z-s_y-xi,g^-1.z,g.y)`. Direct substitution proves both unit laws,
both inverse laws, the source/target identities and inverse squared=identity.
For a composable triple the xi-coordinate from either association is
`xi1+xi2+xi3+s2+s3`. Thus associativity retains the intermediate moment
offsets; replacing the product by bare xi1+xi2 would already violate units.

The source and target are submersions because y,z are free variables. For
multiplicativity write composability as `s_z1=s2` and
`theta_z1=theta2+g`. The sum of the two arrow forms pulls back to

`d(xi1+xi2) wedge dg - ds1 wedge dtheta1 + ds3 wedge dtheta3
 + ds2 wedge (dtheta2+dg)-ds2 wedge dtheta2`,

which equals
`d(xi1+xi2+s2) wedge dg - ds1 wedge dtheta1+ds3 wedge dtheta3`,
the pullback of the product arrow form. This calculation is coordinatewise
and descends to the torus, so omega_X is multiplicative. It is nondegenerate
as a product symplectic form. Consequently these are an actual symplectic
groupoid and its actual unit Lagrangian on this local intrinsic carrier.
The dimension is18, with9-dimensional base/unit.

On the unit, `xi=-s` and `theta_z=theta_y+g`; the form restriction cancels.
The chosen primitive `lambda_X=sum xi dg-s_y dtheta_y+s_z dtheta_z` also
restricts to zero, so the unit is exact. These identities retain all three
signs and the moment offset. Source2609.12033 supplies the general Hamiltonian
version; this local abelian realization is independently reconstructed here.
The numeric fixtures check actual three-coordinate arrows and exact torus
moduli, not the general nonabelian theorem.

No Floer multiplication, closed cyclic trimodule, holomorphic disk count,
Novikov completion, closed ambient carrier, global response, or map to the
ambient SNC metric is constructed. Those are the named missing producer
obligations. The groupoid gives a stronger chosen geometric intermediate for
categorical-Kahler/compiler/retained-law questions without closing them.
