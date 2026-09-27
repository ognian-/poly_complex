# Theory292 — mixed-factor foundry with actual schemes and a sharp obstruction

Receiver-local proof and exact companion; baseline
`396544ed7a16d16c1f3ea611f6314e70f5ce98fa`; automatic_promotions=0.
This lane attempted new mixed surfaces beyond the first native plane. The
answer is not a new complementary family: actual intersection tests keep the
expanded cross-pair family inside that plane, a tilted family fails literal
scheme containment for every allowed coefficient, and the independent
full-connection argument proves a stronger flat-family obstruction. Special
individual fibres remain outside that obstruction's scope.

## 1. All four cover phases and the other cross pairing

Retain the actual Theory291 equations on c²+T²=4, a⁴=b⁴=c != 0:

    f1=x2²−a*x0*x3, f2=x5²−b*x1*x4,
    U=x0⁴+(T/2)x1⁴−(c/2)x3⁴,
    V=x4⁴−(c/2)x1⁴−(T/2)x3⁴,
    f3=U+iV.

Their geometric-series complements give F=sum f_j g_j. Each b=xi*a,
xi in {1,i,−1,−i}, is an ACTUAL proper flat family of saturated integral
degree(2,2,4) complete intersections on a connected component of the cover.
The previously proved regularity and integrality guards remain applicable:
monic quadratics give a free rank4 algebra over the positive-coordinate ring,
the nonzero diagonal quartic is a nonzerodivisor, its smooth coordinate
sections distinguish the two quadratic square classes, and the graded
complete intersection has positive depth and is saturated. These are four
literal geometric choices, not four fitted period vectors.

Write A=A_1 and B=rho_q^*A. The independently reconstructed source determinant
and socle intersection calculation, at the valid smooth Fermat chart
T=0,c=−2,a⁴=−2, gives

    (A_1,A_i,A_-1,A_-i) = (A,−B,−A,B),
    Gram = 32 [[1,0,−1,0], [0,1,0,−1],
               [−1,0,1,0], [0,−1,0,1]].                    (1)

The companion derives (1) by substituting b=xi*a in the actual projected
Jacobian determinants and convolving their socle coefficients. It does not
infer the matrix from desired phase labels. Its rank is2; the orthogonal
complement rank contributed by these surfaces is0. Proper flat transport
identifies this matrix all along the connected cover components, with the
specified phase/basepoint identifications. The source's intersection factor
is −1/8^7 after det Hess(F_0)=56^6*(product x_j)^6.

The remaining cross matching couples x2² to x0*x4 and x5² to x1*x3. It is
the literal automorphic image under x3↔x4, which preserves F_T and the e
sector. Recomputing its six-factor determinant gives the NEGATIVE of the
first projected determinant: the coordinate transposition has determinant
−1, while the four surviving projected monomials are symmetric in x3,x4.
Thus this second cross matching has class −A, not an independent class.
The other assignments of x2 and x5 or fourth-root phases do not change this
rank conclusion. The inherited within-block and separated-factor e-zero
controls, and all15 paired-plane obstructions, are not erased.

There is also a native unprojected intersection check. For the actual
degree(2,2,4) surface Z in smooth X, its regular embedding normal bundle has

    c(N_(Z/X))=(1+2H)^2(1+4H)/(1+8H), c2=20H²,
    Z.Z=20*deg Z=320.                                       (2)

The surjection from the ambient complete-intersection normal bundle onto
O_Z(8) follows locally because the smooth ambient hypersurface has nonzero
gradient: at each point at least one coefficient g_j is a unit. Thus Z is
a codimension2 regular embedding in X even when Z itself is singular.
Formula(2) uses the self-intersection formula for a regular embedding; the
exact checker reconstructs the Chern coefficient20. It is deliberately
distinct from (eZ)^2=32.

## 2. A genuine tilted mixed ansatz and its exact containment obstruction

To leave monomial radicands, work on

    2a⁴=c, t⁴=1, c²+T²=4, c!=0,
    u=x0*x3, v=x1*x4, m=u*v,
    p=a(u+t*v), r=a(u−t*v).

Try the actual homogeneous ideals

    I_lambda=(x2²−p, x5²−r, U+iV+lambda*m),                  (3)

with arbitrary scalar lambda on this parameter cover. These are not formal
cycle labels: for every lambda, the first two equations are monic quadratics
in unused x2,x5 and the third is monic quartic in x0. They form a homogeneous
regular sequence. Division in the order x0,x2,x5 makes their coordinate
algebra free of rank16 over the polynomial ring in x1,x3,x4 and the parameter
ring. Hence they define a flat degree16 projective scheme family with
Hilbert series (1−z²)^2(1−z⁴)/(1−z)^6. Their complete-intersection ideals are
saturated. No integrality or smoothness of these rejected schemes is assumed.

The tilted radicands genuinely mix the two cross products. Odd terms cancel,
but the even mixed term survives:

    p⁴+r⁴ = c*(u⁴+v⁴)+6c*t²*m²,
    F modulo (x2²−p,x5²−r) = U²+V²−6c*t²*m².                (4)

Modulo the monic quartic U+iV+lambda*m, the remaining ambient polynomial is

    m*(2i*lambda*V+(lambda²−6c*t²)*m).                       (5)

This is already a polynomial remainder of x0-degree at most2. Its coefficient
of x0 is 2i*lambda*x1*x3*x4*V, which forces lambda=0 if the remainder is to
vanish identically. At lambda=0 its x0² coefficient is
−6c*t²*x1²*x3²*x4², nonzero under the guard c*t != 0. Therefore no lambda
in this frozen tilted family gives a scheme contained in X_T. This is an
actual ideal-membership obstruction, not a zero cohomology fit or a failed
finite sample. The family supplies regular-sequence schemes, but they are
not algebraic cycles ON the receiver and have no authorized e-class there.
The conclusion is bounded to the displayed U+iV+lambda*m quartic ansatz;
it is not an irreducibility assertion for all quartic factors.

## 3. Why the flat-family foundry cannot fill the complement here

The separate proof in `theory292-hodge.md` differentiates the genuine F²
annihilator under the full rank24 Gauss–Manin connection. The resulting
maximal complex flat F² subsystem has rank10; inverse-character conjugation
in the actual Betti real structure leaves exactly the known rank2 plane.
Its exact rank minors and stable row-module identities are independent of
the factor determinant calculations above.

Any proper flat algebraic cycle on a finite cover supplies a real/rational
flat class of type(2,2) on an unramified open set. The result therefore forces
its e-projection into L and its L-perp component to zero. Unlike the tilted
obstruction, this theorem is not bounded to a factor presentation. It tells
the foundry where to reopen honestly: isolated special-fibre algebraic/Hodge
classes, a changed parameter family, or a genuinely different receiver.
It does not forbid additional scheme representatives of the SAME two classes,
classes killed by e, nontrivial Chow kernels, or special-fibre jumps. No
claim of all-fibre Hodge generation, integral saturation, effectivity of
the signed projector, or old-W algebraization is made.

## 4. Source pins, first origin, and exact controls

The projector, limiting-flag simplification, differentiated F² obstruction,
and tilted ansatz were receiver-derived. Only after root froze the fresh
blind benchmark packet did this lane reread the already mirrored primary
CI source through archive stdout, without modifying the corpus:

    ../poly-assist/sources/arxiv/1812.03964v5/source.tar
    SHA256 d914abad20b8cc5eb58fa736bbfb112556e1818b64b47408f9bf2397d855873e
    intro.tex SHA256 0ee429a8e0e35e562b9358bdd6cde953aca73957023396a6401be119f0083d66
    s4.tex SHA256 b12c67b81796fc049cfb43f52a09485a54988b097cc15c11ac6355022425f856

Read passages: intro.tex lines3–37 (CI class and period formulas), s4.tex
lines1–44 (additivity and intersection formula). The source scope still
requires actual homogeneous complete-intersection ideals on a smooth ambient
hypersurface; the tilted candidates FAIL that containment guard and are
explicitly not fed to the class formula. The inherited Omega is minus the
source standard volume, so the class coefficient remains +1/4 and the Gram
formula, quadratic in the class, is unchanged. The native self-intersection
uses the usual regular-embedding normal-bundle formula, with its local guard
explained above; no singular-surface smoothness shortcut is used.

Companion `apoly/theory292_hodge_cycles.py` reconstructs the phase Gram, the
other cross-pair determinant, the normal Chern coefficient, and the tilted
remainder. The first run caught an unreduced coefficient-relation comparison
in the tilted implementation; reducing by c²+T²−4 corrected that checker
comparison without changing (4)–(5). The test suite retains all exact
positives and explicit hostiles. Authority is receiver-local mathematical
proof plus computational companion, using the named source-scoped CI input;
there is no automatic promotion or new Lean theorem.
