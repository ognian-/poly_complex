# A first actual singular native fiber

Candidate supplement to the smooth-branch result. The ell^2=3 boundary has
s^2=4, while the exact target parameter square is finite and different from4.
This follows by reduction of the explicit rational functions modulo ell^2-3.
At s=2 the source curve is

    z^8-(x^4+y^4)^2=(z^4-x^4-y^4)(z^4+x^4+y^4)=0.

Its two components are smooth plane quartics of genus3. They meet where
z=0 and x^4+y^4=0, at four distinct points. At any of these points
a=x^4+y^4 is an analytic local coordinate; the intersection ideal is
(z^4-a,z^4+a)=(a,z^4). Thus each intersection has length4. The total
curve has arithmetic genus3+3+16-1=21, as required for a plane octic.
The s=-2 case replaces y^4 by -y^4 and has the same conclusions.

For the native fourfold the other triple has smooth plane-octic polynomial
F_t=W^8-U^8-V^8-t*U^4*V^4. Its affine gradient vanishes only at the origin
when t^2!=4: W=0 follows first; if U,V are both nonzero the other equations
force (4-t^2)U^4=(4-t^2)V^4=0. Consequently the fourfold has precisely
the four singular points from the first coordinate plane. Near each, the
actual analytic equation, up to a nonzero scalar and signs, is

    a^2-z^8-F_t(U,V,W).

It is weighted homogeneous of degree8 with weights(4,1,1,1,1), and is
isolated by the preceding gradient argument. Its Jacobian algebra is the
tensor product of C[z]/(z^7) and the gradient algebra of the smooth ternary
degree8 polynomial. Those three degree7 gradients are a regular sequence,
so their algebra has length7^3. The total Jacobian length is7^4=2401.
The Milnor number equals this length, and the local Milnor fiber has reduced
homology Z^2401 in degree4 (Maxim, *Notes on vanishing cycles*, Proposition2.3
and formula(2), alternatively the weighted formula(3)). Exact changed
target parameters0,1,3 check the Jacobian length. At t=2 the Jacobian locus
has dimension1, correctly rejecting the isolated-singularity claim.

This describes an actual boundary, rather than just an excluded denominator.
It does not embed these local vanishing groups into global H4, compute their
intersection with the selected rank24 sector, establish global monodromy,
or specialize the equation-cycle ideals. Those are now concrete successor
tests; local Milnor rank must not be reported as global independent cycles.
