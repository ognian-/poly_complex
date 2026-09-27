# Theory291 — native mixed surfaces with a nonzero rational e-plane

Advisory receiver-local proof, baseline
`ea4475e799e78a4e906df8e032092e1474295438`; automatic_promotions=0.
This constructs actual integral degree16 surfaces on the literal smooth
octic and computes their rational e-projection. It is not an alternative
presentation of the eta-invariant separated cycles from Theory290.

## 1. A native regular sequence on the actual family

Retain

    F_T=x0^8+x1^8+T*x0^4*x1^4+x3^8+x4^8
                        -T*x3^4*x4^4-x2^8-x5^8.

Work over C on the finite cover

    c^2+T^2=4, a^4=b^4=c!=0.                      (1)

The ambient fourfold is smooth because T^2!=4. Put

    p=a*x0*x3, q=x2^2, r=b*x1*x4, h=x5^2,
    U=x0^4+(T/2)*x1^4-(c/2)*x3^4,
    V=x4^4-(c/2)*x1^4-(T/2)*x3^4,
    f1=q-p,       g1=-(q^3+q^2*p+q*p^2+p^3),
    f2=h-r,       g2=-(h^3+h^2*r+h*r^2+r^3),
    f3=U+i*V,     g3=U-i*V.                       (2)

The identity U^2+V^2 equals the sum of the four positive eighth powers,
plus T*x0^4*x1^4-T*x3^4*x4^4-c*x0^4*x3^4-c*x1^4*x4^4.
Since a^4=b^4=c, the geometric-series factors therefore prove literally

    F_T=f1*g1+f2*g2+f3*g3.                        (3)

The equations f1,f2 are successively monic quadratics in the unused
variables x2,x5. Their quotient is free of rank4 over
A=C[x0,x1,x3,x4], with basis (1,x2,x5,x2*x5). The nonzero f3 lies in A,
so multiplication by f3 is injective on this free module. Thus these
three equations are a homogeneous regular sequence, of degrees(2,2,4).
The surface Z=V(f1,f2,f3) has Hilbert series
(1-t^2)^2(1-t^4)/(1-t)^6 and degree16. Equation(3) supplies scheme
containment in X_T, not just a vanishing cohomological label.

There are no unrecorded multiplicities or saturation components. The
quartic Y={f3=0} in P3_(x0,x1,x3,x4) is diagonal with coefficients
1,(T-i*c)/2,-(c+i*T)/2,i, all nonzero by T^2+c^2=4. Hence Y is smooth
and integral. The projection Z->Y is finite: the omitted base locus
x0=x1=x3=x4=0 would force x2=x5=0. In its function field, the two
square roots have radicands a*x0*x3/L^2 and b*x1*x4/L^2. Valuation at
the integral divisor Y intersect{x0=0} is odd for the first and even
for the second; valuation at Y intersect{x1=0} has the reverse parity.
Each coordinate section is a smooth diagonal plane quartic. Consequently
the two square classes are independent, and the biquadratic extension
has degree4. The free rank4 coordinate algebra injects into this generic
field, so it is a domain. Its homogeneous complete-intersection ideal
is saturated (its Cohen--Macaulay quotient has depth3, in particular
no irrelevant-ideal torsion). Thus Z is integral, reduced, degree16.
Smoothness of Z itself is neither needed nor asserted.

Over the base ring of(1), the same monic argument makes the quotient
free of rank16 over the polynomial ring in x1,x3,x4: first divide by
f3, monic in x0, then by f1,f2 in x2,x5. It is therefore flat over the
base and has constant Hilbert polynomial. We have an actual proper flat
family of integral surfaces inside a smooth proper family of fourfolds.

## 2. The literal e projector, including the volume character

As in Theory288--290, the group acts by fixing x0,x1 and multiplying
(x3,x4,x2,x5) by (zeta8^B,zeta8^D,zeta8^Q,zeta8^H). Set

    G={2(Q+H)-B-D=0 mod8}, |G|=512,
    tau=(0,0,2,0), eta=(0,0,1,1),
    e=(1-tau)*avg_G/2.                            (4)

This action preserves the actual F_T; B+D is even. Tau has order2 on
G-invariants because tau^2 belongs to G. Hence e is a rational
idempotent and is self-adjoint for intersection pairing: group averages
are inverse-invariant, and tau^-1 equals tau modulo G. It acts on Chow
cycles as an explicit rational signed sum of actual automorphic images.

The monomial numerator x^m of a projective residue has character

    (m3+1,m4+1,m2+1,m5+1) mod8,                  (5)

not the unshifted numerator character: Omega contributes one in each
scaled coordinate. The projector retains exactly
n*(-1,-1,2,2), n=1,3,5,7. The independent checker averages all512
group elements and the tau term in Q[zeta8], then compares with this
annihilator test on every determinant monomial.

Z is not eta-fixed: eta scales both quadratic left sides by i, changing
a,b in their ideals. A point with x0*x3 and x1*x4 nonzero, which exists
on the integral quartic Y, witnesses the changed support. More strongly,
the following exact e-projection is nonzero in cohomology.

## 3. Exact projected class and native intersection witness

Let P=det Jac(f1,g1,f2,g2,f3,g3), using coordinate order(x0,...,x5).
It is a homogeneous degree18 polynomial. Direct symbolic differentiation
gives36 monomials before collection by the projector. Define

    m1=x0^6*x1^6*x2*x3^2*x4^2*x5,
    m2=x0^4*x1^4*x2^5*x5^5,
    m3=x0^2*x1^2*x2*x3^6*x4^6*x5,
    m4=x2^5*x3^4*x4^4*x5^5.

The complete projected polynomial is

    P_e=-1024*i*c*(a^3*b^3*(m1+m3)+a*b*(m2+m4)).  (6)

The source-scoped complete-intersection theorem is applicable to this
actual saturated integral regular sequence: for n=4,d=8 it gives

    [Z]=2*theta^2+(1/4)Res(P Omega/F_T^3)^(2,2).   (7)

Here and below Omega is the INHERITED Theory288--290 form, minus the
standard homogeneous projective form used in the source. The source's
coefficient is -1/4 with Omega_std; since Omega_std=-Omega, it becomes
+1/4 in(7). The determinant still uses the ordinary coordinate order
(x0,...,x5). This orientation adapter is essential for the signed class
and period, although it does not change their intersection Gram matrix.

The following nonzero test uses the smooth Fermat point T=0,c=-2,
a^4=b^4=-2, not the invalid T=0 chart of the inherited GM basis.
Its Jacobian ideal is (x0^7,...,x5^7). Every monomial in(6) has all
exponents<=6, so none vanishes in the Jacobian quotient. At this point
(6) is 2048*i times the indicated two sums, with coefficients
a^3*b^3 and a*b. It represents a genuine nonzero e-projected primitive
(2,2) class by(7), not merely a formal Jacobian label.

There are two additional exact native numerical witnesses. The socle
is s=(x0*x1*x2*x3*x4*x5)^6 and det Hess(F_0)=56^6*s (the two negative
eighth powers contribute cancelling signs). Since m1*m4=m2*m3=s,
while the other products do not contribute the socle,

    coefficient_s(P_e^2)=-2^26.                  (8)

The source intersection formula for rational sums of CI cycles is
delta.mu=deg(delta)deg(mu)/8-coefficient_s(P_delta P_mu)/8^7 here.
The projected degree is zero because tau preserves degree. Hence

    (e[Z])^2=32.                                 (9)

Rho_q:x2->zeta8*x2 acts by i on m1,m3 and by -i on m2,m4. Equation(8)
then gives the full native Gram matrix

    Gram(e[Z],rho_q^*e[Z]) = diag(32,32).         (10)

Here pullback can equivalently be written as the inverse automorphism
on geometric cycles. This fixes the sign convention: the displayed
second class is the cohomological pullback rho_q^*. The literal rational
automorphic cycle provides it. Thus this is a rank2 rational algebraic
plane, not a rank inferred from a count of equations.

For an actual period witness take Q=m2. The complete-intersection period
formula gives at this Fermat point

    integral_(eZ) Res(Q Omega/F_0^3)
                    =-(2*pi*i)^2 * i*a^3*b^3/256 !=0. (11)

Indeed Q is itself in the e-sector, and the coefficient of the socle
in QP is 2048*i*a^3*b^3. The formula divides it by 2*8^6 after the
Hessian and 7^6 factors cancel, and Omega=-Omega_std supplies the minus
sign. This records a normalized native
period, not only a nonzero polynomial or an ordinary degree.

## 4. Flat transport and identification inside the full GM receiver

Each component of(1) has b=xi*a, xi^4=1 and a^8=4-T^2. This is a
connected smooth complex curve with T=±2 removed: its affine equation
T^2+a^8=4 is irreducible, since 4-a^8 is not a square in C(a), and
its gradient cannot vanish on the equation. Every component contains
the Fermat point used above and points above sufficiently small
punctured neighborhoods of T=2. For the actual cover one can take
c=2R^4, a=2^(1/4)R, b=xi*a. This is the same literal family, not an
extension from a special fibre inferred from a matching dimension.

A proper flat algebraic family of codimension-two cycles in a smooth
proper family has locally constant Betti cycle class. For clarity, the
reason is the relative fundamental cycle: on a small path in the base,
its total fundamental chain has boundary the difference of the fibre
cycles, with the scheme multiplicities supplied by flatness. A smooth
ambient trivialization identifies these boundaries in a common fibre.
Thus both e[Z] and its rho_q transform are flat, and their intersection
matrix(10) remains the same throughout each component. In particular
their nonvanishing holds on the prescribed punctured R-neighborhood,
not just at Fermat. No variational-Hodge conjecture is used: the family
of algebraic representatives has actually been constructed.

There is also an exact algebraic bridge to the full connection. Define
the actual residue classes

    v_plus=Res((m1+m3)Omega/F_T^3),
    v_minus=Res((m2+m4)Omega/F_T^3).

Griffiths--Dwork reduction in the actual Theory290 producer gives

    v_plus=(2/T)(b8-b9), v_minus=(2/T)(b12-b13),
    Dv_plus=-5T/(2(T^2-4))*v_plus,
    Dv_minus=-3T/(2(T^2-4))*v_minus.               (12)

Therefore h_plus=a^10 v_plus and h_minus=a^6 v_minus are full flat
de Rham sections. They extend through T=0 using their original residue
forms, even though the displayed b-coordinate chart does not.
At the Fermat point the degree18 Jacobian forms are pure(2,2). Thus
(6)--(7) and b=xi*a give there

    e[Z]=-256*i*(xi^3*h_plus+xi*h_minus).          (13)

Both sides of(13) are flat, by geometry and by the actual matrix
identities respectively. Equality therefore holds throughout the
connected component. This step matters: it removes any unjustified
replacement of the source's (2,2) projection by a full de Rham class
at general T. Equations(10),(12),(13) identify an actual rational
algebraic sub-local-system in the rank24 receiver. They do not identify
the inherited excluded plane W with this new algebraic plane.

## 5. Hostile controls and exact scope

The original within-block quadratic-square variant, coupling x2^2 to
x0*x1 and x5^2 to x3*x4, has zero projected determinant at Fermat.
Merely escaping eta as a support is therefore not a nonvanishing test.
All15 diagonal pairings of Fermat coordinates also have zero e-class:
a linear paired plane supports a residue character only if each paired
sum is8. In an e-character, the x2,x5 characters are equal2 or6, while
the x3,x4 characters are equal odd numbers. Thus x2,x5 cannot pair
with each other or with x3,x4; they must pair with x0,x1. The remaining
equal odd characters cannot sum to8. The finite checker reconstructs
all15 pairings and all12 degree18 e-characters. This bounded obstruction
does not rule out nonlinear cycles; (2)--(13) explicitly defeat it.

The new cycles are integral surfaces with rational signed e-projection.
No effectivity of eZ, descent of a single branch to Q(T), full rational
Hodge generation, integral saturation, all-cycle classification, or
limiting-Hodge identification is asserted. The actual W exclusion is
unchanged. Equations(12) and the compact-chart computation in
`theory291-hodge.md` additionally supply nonzero actual periods for the
two named lines, but do not evaluate all22 previously missing directions.

## 6. Primary source and authority ledger

Root released read-only source intake only after the fresh blind halo
was frozen. The algebraic ansatz and its first exact nonzero projected
determinant were derived before this source reading. We then verified
Villaflor Loyola, *Periods of complete intersection algebraic cycles*,
arXiv1812.03964v5, directly from the already mirrored archive:

    ../poly-assist/sources/arxiv/1812.03964v5/source.tar
    SHA256 d914abad20b8cc5eb58fa736bbfb112556e1818b64b47408f9bf2397d855873e
    intro.tex SHA256 0ee429a8e0e35e562b9358bdd6cde953aca73957023396a6401be119f0083d66
    s4.tex SHA256 b12c67b81796fc049cfb43f52a09485a54988b097cc15c11ac6355022425f856

Exact imported passages: intro.tex lines3--22 (CI class formula),
26--37 (period formula), and s4.tex lines1--44 (additivity and
intersection formula). The source explicitly requires the actual
homogeneous ideal of a complete intersection inside a smooth even
dimensional hypersurface. Section1 above supplies those guards, including
reducedness and saturation; no generic smoothness of Z is smuggled in.
The source formulas are the source-scoped inputs. All factors, group
actions, projections, socle products, flat lines and transport arguments
are the receiver-local proof with exact reconstructible companions.
The mirror was read through archive stdout and was not modified.
