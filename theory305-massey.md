# Theory305 — ordered integral cochains and the Heisenberg Massey sign

Main-agent draft, pending independent review. This is a literal ordered
simplicial (group-nerve) receiver, not another commutative CE calculation.
It compares the named triple and its entire ambiguity, not every higher
operation or a strict multiplicative de Rham-to-cochain map.

Let Gamma have elements (x,y,z) in Z³ and law

    (x,y,z)(x',y',z')=(x+x',y+y',z+z'+xy').

Use Gamma times Z for the circle receiver, with last coordinate t. The
inhomogeneous normalized cochain differential is
delta f(g,h)=f(h)-f(gh)+f(g), and the ordered cup product of one-cochains is
(f cup g)(g1,g2)=f(g1)g(g2). Put A=x, B=y, T=t, C=-z. Then

    delta C=A cup B,
    U=-binom(x,2),       delta U=A cup A.

This second term is essential: a wedge square vanishes in CE, but the ordered
cup square does NOT vanish as a cochain. With dU=A²,dV=AB,V=C, the degree-one
Massey convention of Theory304 gives the INTEGRAL two-cocycle

    R=A cup C+U cup B
     =-x1 z2-binom(x1,2)y2.                              (1)

Leibniz gives delta R=-A²B+A²B=0. All expressions take integral values for
every integer coordinate, including negative x. The rational choice
U0=-x²/2 gives R0; R-R0=(A cup B)/2=delta(C/2), so it represents the same
rational class. Omitting U altogether produces the nonzero three-cochain
-x1 x2 y3 and is an explicit sign/order hostile control.

## Native comparison by four oriented periods

The integer Heisenberg lattice acts freely and cocompactly on the contractible
real Heisenberg group. Its quotient, and its circle product, are therefore
K(Gamma,1) receivers. On the latter take a=dx,b=dy,c=xdy-dz,t=dt, with dc=ab.
These are Theory304's differential forms with the same differential signs.
The ordered (X,Z) bar cycle here uses dx wedge dz, opposite to Theory304's
displayed detecting-torus orientation dz wedge dx. Thus the periods -1 here
and +1 there agree after the explicit orientation change.

Let X,Y,Z,T be the four coordinate generators. X commutes with Z and T;
Y commutes with Z and T. For commuting g,h the integral bar chain
[g|h]-[h|g] is a cycle: its boundary is [h]-[gh]+[g] minus the swapped
expression. Evaluate (1) on the four torus cycles in the order
(X,Z),(Y,Z),(X,T),(Y,T). Its periods are (-1,0,0,0).
The CE class a wedge c has precisely those oriented periods: on the first
torus c=-dz, on the other three its restriction is zero.

These periods detect H² over Q. Indeed the Heisenberg nilmanifold is the
oriented circle bundle over T² with primitive Euler class ±[a wedge b].
Its Gysin sequence gives H¹=Q²,H²=Q²; the two central-horizontal tori detect
the two H² classes. Kunneth after the extra circle gives H²=Q⁴, with the
other two tori detecting [at],[bt]. Thus (1) is the actual ordered cochain
realization of [ac], not just a cocycle with similar coefficients. The same
Gysin calculation has no torsion over Z; the period -1 also proves this
particular integral class primitive.

## Entire defining-system ambiguity

All one-cocycles are homomorphisms from the abelianization, hence span A,B
(and T for the circle). Changing U and V therefore changes R by
A cup H¹ + H¹ cup B. The square classes are exact using binomial cochains;
AB=delta C and BA=delta(z-xy). On Gamma the ambiguity is zero. On Gamma times
Z it is exactly span([A cup T],[T cup B]), rank2 by the (X,T),(Y,T) periods.
Neither affects the (X,Z) period. Hence the full Massey affine set excludes
zero and agrees, under the native cohomology comparison, with the full
Theory304 CE affine set. A nonzero selected representative alone is not used
as evidence of nontriviality.

## Naturality needs a cochain correction

For the actual diagonal lattice map (x,y,z,t)->(px,qy,pqz,rt),

    pullback(R)-p²q R = q(p-p²)/2 (A cup B)
                     = delta( q(p-p²)/2 C ).             (2)

The coefficient is integral. Thus ordered integral representatives are
natural UP TO the explicit coboundary in (2); their cohomology classes scale
by p²q exactly. The fixed-complex-structure condition from Theory304 still
requires p=q and r=pq. A lattice map or cochain identity is not by itself a
holomorphic map. This keeps ordered histories, higher ambiguity and geometric
guards together in an actual receiver.

The executable companion verifies polynomial cocycle/differential identities,
bar cycles, all four periods, integral negative-coordinate values and the
scaling coboundary. It does not construct a finite triangulation or claim a
strict DGA map from CE to ordered cochains. Independent review and any atlas
promotion remain pending. Automatic promotions are zero.
