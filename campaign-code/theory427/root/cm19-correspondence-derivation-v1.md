# An actual real-multiplication correspondence on the new CM19 quotient

The discovery question was frozen before this constructor. The corpus search
returned2609.32065, whose Smith correspondence mechanism explicitly requires a
rank check. Reading its cited primary source, Smith0909.5406, Sections2–3 and
Example5.2, supplied curve pull/push, differential trace and transposed Rosati
correspondence. Example5.2 already contains the real-multiplication family;
this is a verified application to our literal quotient, not a novelty claim.
Its displayed involution has the opposite hyperelliptic sign from ours, so we
compute our actual map and basis rather than importing its conclusion.

Write m=19 and g=(m−1)/2. The existing donor z^m=x(1+x)/(1−x) is birational to

    C: w²=z^(2m)+6z^m+1,  w=2x+1+z^m.

Its involution is iota(z,w)=(z^−1,−w/z^m). The actual quotient D has

    W²=(Z−2)(D_m(Z)+6),
    pi(z,w)=(z+z^−1, (z−1)w/z^(g+1)).

Here D_m(z+z^−1)=z^m+z^−m. The code verifies this map identity exactly.
Squarefreeness and generic degree2 were independently established in the
geometry packet. Both maps extend to the smooth projective models.
The deck rho(z,w)=(zeta_m z,w) satisfies iota rho iota=rho^−1.
The finite maps pi and pi rho give an actual curve correspondence and hence
an algebraic endomorphism T=norm_pi rho^* pull_pi of J(D). Reversing rho if
one chooses the opposite pullback convention gives the same T below.

Use the actual holomorphic basis b_i=Z^i dZ/W, 0<=i<g. Pullback is

    pi^*b_i=(z+z^−1)^i (z+1)z^(g−1) dz/w.

These g independent polynomials are invariant under the actual iota action on
the2g basis forms z^j dz/w. That action reverses j to2g−1−j with positive sign.
The trace identity pi^* norm_pi=1+iota^* therefore gives

    pi^* T=(rho^*+rho^−1*) pi^*.

On the invariant pair z^(j−1)dz/w+z^(m−j−1)dz/w the eigenvalue is
zeta_m^j+zeta_m^−j, for1<=j<=g. The code computes the whole matrix in the
literal b_i basis, checks the pull/push square, and expresses every entry in
F=Q(zeta_m+zeta_m^−1). Its characteristic and minimal polynomials for m19 are

    q(t)=t9+t8−8t7−7t6+21t5+15t4−20t3−10t2+5t+1.

The differential representation of homomorphisms of abelian varieties in
characteristic zero is faithful: a homomorphism with zero derivative has
zero-dimensional connected image, hence is zero. Thus q(T)=0 as an actual
endomorphism and no lower-degree polynomial vanishes. This embeds F into
End^0(J(D)). Moreover q has constant coefficient1, so −(q(T)−1)/T is a
polynomial with integer coefficients giving T^−1. T is an unpolarized
automorphism of the Jacobian. Its existence does not make it a curve
automorphism or an automorphism of the principal polarization.

Rosati adjunction exchanges pullback and norm and replaces rho by rho^−1.
The involution relation, pi iota=pi and invariance of pullback give
T^dagger=norm_pi rho^−1* pull_pi=T. This is a genuine Rosati-selfadjoint
real-multiplication operator, not an imaginary-CM operator.

The correspondence is defined over F. On the dense affine chart it satisfies

    Z'²−a Z Z'+Z²+a²−4=0,
    A_m(Z)W=A_m(Z')W',

where a=zeta_m+zeta_m^−1 and
D_m(Z)−2=(Z−2)A_m(Z)². The first polynomial divides D_m(Z')−D_m(Z)
exactly; these are equations for the image on the chart where A_m is nonzero.
The actual global cycle is the pushforward of C under(pi,pi rho), including
the closure at excluded points. We do not call the unsaturated displayed
affine ideal a complete scheme presentation. In particular, the auxiliary
model Y²=(D_m−2)(D_m+6) is singular, so Smith's squarefree-model theorem is
not applied directly to that auxiliary equation.

Changed m5/7 use the same actual quotient mechanism and basis comparison.
The code rejects unsupported composite m9, verifies that rho alone does not
descend, and rejects averaging the norm by1/2. The computation is a separately
callable exact script, not a native atlas port or a new registered service.

The next CM19 question has therefore narrowed: this quotient and its real
multiplication are actual inputs. Full imaginary CM, the prescribed CM type,
original marked H1/CH2 correspondence, rational descent, and integral period
and polarization matrices remain. The completed lambda−1 rank1E obstruction
on the original genus18 donor is not revoked by a genus9 real-multiplication
factor. All other CM19 donor routes remain in scope.
