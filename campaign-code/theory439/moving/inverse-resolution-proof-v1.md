# Explicit smooth resolution of the distinct degree64 map

This is the Theory295 map, not the direct ruled-surface construction:

    Y=C_s x C_t x T,
    Psi=[A*w*x:A*w*y:C*z*w:B*z*u:B*z*v:D*z*w],
    T: A^8+B^8-C^8-D^8=0.

Assume s²,t² are different from4 and work over complex numbers. Let D_s and
D_t denote the eight simple zeroes of z and w on the two plane octics.
The complete set-theoretic base locus is the union

    Z0=D_s x D_t x T,
    Zs=D_s x C_t x T_A,     T_A=T intersect(A=0),
    Zt=C_s x D_t x T_B,     T_B=T intersect(B=0).

Indeed, if z,w are nonzero, vanishing of all six coordinates would force
A=B=C=D=0. If only z vanishes, x,y are units and precisely A must vanish;
the case with only w zero is symmetric. If both vanish, all coordinates
vanish. Near the crossing z=w=0, the branch points have x,y,u,v nonzero.
Where A=B=0, at least one of C,D is a unit, and the **scheme** base ideal is

    I=(A*w,B*z,z*w).                                  (1)

Here A,B are regular coordinates on the smooth Fermat surface: at those
points C,D are nonzero, so the Fermat equation can eliminate one of them.
If A or B is a unit, the analogous ideals are(z,w) or(Aw,z) and(w,Bz).
Away from the crossing they are the smooth-center ideals(z,A) and(w,B).
These cases cover the entire base locus, not just a torus chart.

First blow up Z0, which is64 disjoint copies of T. In the chart z=w*r,
remove the common exceptional factor w from the pulled-back ideal(1):

    I/w=(A,B*r,w*r).

The strict transform of Zs has ideal(A,r); the strict transform of Zt lies
in the other blowup chart. In particular the two strict-transform families
are disjoint. Each is isomorphic to its original surface family: its
intersection with Z0 is an effective Cartier divisor, and blowing up that
divisor changes nothing. Thus these are eight copies of C_t x T_A and eight
copies of C_s x T_B. Both T_A and T_B are smooth plane octics.

Blow up these16 smooth surface centers. In the chart r=A*v the remaining
ideal is the unit ideal after removing A. In the other chart A=r*a,
remove r and obtain

    (a,B,w).                                         (2)

This residual center is smooth of codimension3. The symmetric original
chart w=z*r' yields(B=r'*b) and residual ideal(b,A,z). On overlap r'=1/r,
the loci in(2) glue to one P1 over each point of

    D_s x D_t x(T intersect A=B=0).

There are8*8*8=512 such points, so the residual centers are512 disjoint
smooth rational curves. The transition has r invertible and sends
(a,B,w) to unit multiples of(A,B*r,r*w); hence these are the same residual
ideal, not merely the same point set. Blow up these curves. The three
standard charts for(a,B,w) all make that ideal principal, with unit residual.
The exact checker verifies both first charts, both second charts, and all
three final charts. Omitting this last blowup leaves genuine base points.

Stacks Project31.33, Lemmas31.33.2 and31.33.5, supplies the affine-chart and
universal-property mechanism used here. Since the entire pulled-back base
ideal is now invertible, the six sections define a morphism p:Ytilde->X.
The smooth source remains projective, and the map agrees with Psi on its
original domain; its generic degree is consequently64. This is an explicit
principalization, rather than an appeal to unspecified resolution centers.
The same centers can be viewed as finite etale families over the original
smooth parameter base; no singular-parameter assertion is made.

By the standard blowup decomposition (Nie, formula1.19 and Proposition3.8),
the exceptional degree-four summands are now explicitly

    64 H2(T)(-1),
    8 H2(C_t x T_A)(-1),
    8 H2(C_s x T_B)(-1),
    512 [H2(P1)(-1) + H0(P1)(-2)].                    (3)

The final line is1024 Tate summands Q(-2); the other lines are **not** all
asserted Tate. Their rational(2,2) parts are divisor classes on the stated
smooth surfaces. The exceptional Gysin maps and powers of the exceptional
hyperplane class give actual algebraic operations.

For a specified marked target delta, the missing calculation is still the
coefficients of p*delta in decomposition(3), including the divisors on the
listed surfaces. We have not evaluated these coefficients and have not
constructed an integral inverse image of8v1 or8v2. The formula
p_*p*=64id for this proper generically finite morphism is legitimate; the
unresolved-map shortcut Gamma_*Gamma*=64id remains unjustified. This new
explicit resolution supplies the centers needed for that separate comparison.
