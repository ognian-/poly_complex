# Theory319 — a native hyperholomorphic line and an actual deformation receiver

This is a geometric construction on a named projective abelian surface, not
a new Hodge case. General hyperholomorphic deformation theorems remain
source-scoped. The finite checker verifies its constant tensors and supplied
matrix deformations; it does not solve an unspecified elliptic PDE.

## 1. Genuine charts, curvature and an algebraic bundle

Let X=R⁴/Z⁴ with coordinates(x1,y1,x2,y2), flat metric and the product
complex structure I for z_j=x_j+i y_j. Thus X=E_i×E_i is projective. Set
J(z1,z2)=(-conj(z2),conj(z1)), K=IJ. These constant tangent operations
descend through translation-chart overlaps, are parallel and orthogonal,
and satisfy I²=J²=K²=-1, IJ=-JI=K. Constant unit combinations give the
induced complex structures. Only the specified I-projective fibre is used
for the algebraic claim; projectivity of every induced fibre is not assumed.

Put alpha=dx1 wedge dy1-dx2 wedge dy2. For a lattice translation
m=(m1,n1,m2,n2), define the unitary fibre multiplier

 g_m(x)=exp(2 pi i(m1 y1-m2 y2)).                           (1)

Then g_m(x+n)g_n(x)=g_(m+n)(x), because the difference in the exponent is
an integer multiple of2pi i. This is an actual smooth line bundle L, not a
rank assignment. In the section-coordinate convention s(x+m)=g_m(x)s(x),
the connection

 A=-2 pi i(x1 dy1-x2 dy2)                                 (2)

satisfies A(x+m)=A(x)-g_m^-1 d g_m. Its curvature is
F_A=-2pi i alpha. We use c1(L)=[i F_A/(2pi)]=[alpha]; the curvature sign
and multiplier convention must be changed together.

Direct pullback gives I*alpha=J*alpha=K*alpha=alpha. Equivalently alpha
is anti-selfdual for the chosen orientation and metric. It is therefore
of type(1,1) for every induced complex structure. The unitary connection
defines an integrable holomorphic line bundle for each one, so it is
hyperholomorphic by definition. This is proved on the actual connection,
not deduced from an unconstructed bundle's Chern numbers.

For I it is, up to a flat factor fixed by the multiplier convention, the
external product of a degree-one line on the first elliptic curve and a
degree-minus-one line on the second. It is algebraic, as also follows from
the projective holomorphic/algebraic correspondence. With integral_X vol=1,

 alpha²=-2vol,  ch(L)=1+alpha-vol.                        (3)

These familiar divisor classes calibrate the producer. They are not a new
nondivisor Hodge class. A line is stable; its degree for the product Kähler
form is zero. Its End bundle is trivial, so its own deformation bracket
vanishes and its Ext dimensions are(1,2,1).

## 2. Nonzero obstruction on an actual polystable receiver

Let E=L tensor C²=L⊕L. Then End(E) is the trivial matrix bundle. Its
Dolbeault DGLA is A^{0,*}(X,M2(C)) with d=barpartial and graded commutator.
The cohomology is M2(C) tensor exterior(dbar z1,dbar z2); this follows by
Fourier modes on the flat torus (all nonzero modes are contractible).
Thus Ext dimensions are(4,8,4), and the degree2 classes are represented
by constant matrices times dbar z1 wedge dbar z2.

For literal constant matrices U,V put

 a=U dbar z1+V dbar z2,  barpartial a+a wedge a
       =[U,V] dbar z1 wedge dbar z2.                       (4)

If [U,V]=0, barpartial_E+a is an actual globally integrable Dolbeault
operator on the same smooth E. If [U,V]!=0, the first-order tangent a
cannot extend to a formal deformation with this leading coefficient:
the order-two equation is barpartial a2=-[U,V]dbar z1 dbar z2, and its
right side is nonzero harmonic, hence not exact. Integration against
dz1 wedge dz2 also proves this directly, entry by entry. This is a native
nonlinear obstruction, not a sampled curvature or a finite complex standing
in for an unknown manifold.

The U=E12,V=E21 hostile has commutator diag(1,-1). The commuting example
U=E12,V=2E12 passes (4) exactly. No theorem for stable hyperholomorphic
bundles is silently applied to the polystable E or all its deformations.
In particular, integrability of the Dolbeault operator is weaker than
hyperholomorphicity of its chosen Hermitian connection.

In the fixed metric the unitary correction is a-a*, with its(1,0) part
-U* dz1-V* dz2. Its added curvature vanishes exactly when all relevant
pairwise commutators of U,V,U*,V* vanish. The nilpotent commuting example
fails this stronger condition; real diagonal U,V pass. These are checks of
the declared connection, not a classification of possible replacement
metrics or a global moduli quotient.

## 3. Fixed topology is a useful separator

All integrable operators in section2 live on the same smooth E. Therefore

 ch(E)=2+2alpha-2vol                                      (5)

is unchanged. For a smooth connection path, the difference of each Chern
character form is the exterior derivative of its Chern–Simons transgression;
equivalently, the underlying bundle's characteristic class is topological.
Thus even a successful nontrivial deformation cannot supply a previously
missing rational cycle-class component on this fixed fibre. A new K-class,
an actual correspondence, or transport to another projective fibre is an
independent producer input. This is an exact separation, not a prohibition
on discovering new geometric representatives of the same class.

## 4. What transfers to the framework

Chart overlap, quaternionic law, curvature, Dolbeault differential, matrix
bracket and harmonic obstruction now coexist on one actual geometric object.
Object-per-dimension describes their interacting maps and products, with
Ext degree distinct from real dimension4 and chart degree. On compact X
elliptic closed-range solving differs materially from Theory318's diffuse
nonclosed weighted ranges. No von Neumann trace module is inferred merely
from the real dimension or SU(2) action.

The independent Chern producer in theory319-producer.md remains distinct
from this completely explicit calibration. Quaternionic structures,
harmonicity and an integrable bundle do not by themselves exhaust Hodge
classes. automatic_promotions=0.
