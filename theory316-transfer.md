# Theory316 — differential endpoint transfer and a formal geometric companion

Baseline `09d57415f6b1b75cc084197b85fd40bf785db37b`; fresh blind packets were
frozen in `1c6328f87` before this bounded adapter work. Coefficients are Q
unless the real geometric companion is explicitly named. The construction
is separate from the noncommutative S,T Hom receiver. Automatic promotions
remain zero. Source scope and first-origin chronology are recorded in
`theory316-corpus-transfer.md`.

## 1. Nonzero differential and actual endpoint subalgebras

Set

    A=Q[x]/(x^3) tensor Lambda(y), |x|=2, |y|=1, dy=x, dx=0;
    B=Q[x]/(x^3) subset A.

The differential descends because d(x^3)=0 and the odd relation y²=0
satisfies d(y²)=xy-yx=0. Its nonzero arrows are y→x and xy→x²;
x²y is closed. Thus H(A)=Q·1 ⊕ Q·[x²y] in degrees 0 and5. In particular
B→A is **not** a quasi-isomorphism: it kills [x] and [x²]. This already
rejects treating these endpoint inclusions as the comparison maps of an
unspecified mixed-Hodge diagram.

For coefficient monomials x^j y^e, give W-index 2(j+e) and F-index j+e.
W is increasing and F decreasing. Every nonzero product adds the indices;
the two nonzero differential arrows preserve both exactly. Scalar extension
A_Q→A_C is literal. The same coefficient object and same B occur on both
sides of the following comparison:

    P={f(t)+g(t)dt in A[t,dt] : f(0),f(1) belong to B},
    C=B e0 ⊕ B e1 ⊕ A u, |e0|=|e1|=0, |u|=1.

The product on P is the coefficient-first graded tensor product:
(a omega)(b nu)=(-1)^(|omega||b|)ab omega nu. Its differential is
D(a omega)=d_A(a)omega+(-1)^|a|a d_I(omega).
Both endpoint evaluation maps are actual algebra maps and B is a sub-CDGA,
so P is a CDGA, not just an arbitrary vector subspace. Odd coefficient
zero-forms must vanish at both endpoints; equivalently each such polynomial
is divisible by t(1-t).

On C use the tensor differential, with d_I e0=-u,d_I e1=u,d_I u=0.
The twelve basis vectors, in executable order, are

    e0,e1,u, xe0,xe1,xu, x²e0,x²e1,x²u, yu,xyu,x²yu.

In particular D(yu)=xu and D(xyu)=x²u. Filtrations use the coefficient,
not interval degree. No integral-coefficient claim is made.

## 2. A signed contraction on these endpoint-constrained objects

For a rational polynomial phi with phi(0)=0,phi(1)=1, set

    i_phi(a e0)=a(1-phi), i_phi(a e1)=a phi,
    i_phi(a u)=a phi' dt;
    p(a f(t))=a f(0)e0+a f(1)e1,
    p(a g(t)dt)=a integral_0^1 g;
    H_phi(a g(t)dt)=(-1)^|a| a (integral_0^t g-phi integral_0^1 g),
    H_phi(a f(t))=0.                                           (1)

Endpoint zero-forms in (1) automatically have their endpoint coefficients in
B. The primitive defining H vanishes at both endpoints, so H stays in P even
when a contains y. All maps preserve both filtrations. Direct differentiation
and the fundamental theorem of polynomial integration give

    pi=id, DH+HD=id-ip, H²=pH=Hi=0.                            (2)

The new point compared with the even, zero-differential Theory315 receiver is
the tensor sign in H. In DH+HD the d_A terms have coefficients
(-1)^|a| and (-1)^(|a|+1), so they cancel. The interval terms give (2).
This proves the identity for every polynomial, not just a degree cutoff.
Omitting the sign fails exactly on a=y t dt. Meanwhile p(t dt)=1/2 prevents
claiming that this is an integral contraction.

All identities restrict to W,F and descend to their associated gradeds.
They establish a filtered same-object homotopy equivalence P↔C.

## 3. Higher laws with active coefficient differential

Use |sz|=|z|-1, b1=-D, and shifted path multiplication
b2(sv,sw)=(-1)^|v|s(vw). For native homogeneous input words define

    I1=i_phi,
    Vn=sum_(r+s=n) (-1)^|I_r| I_r I_s,
    In=H_phi Vn,  bn=p Vn, n>=2.                              (3)

The degree in (3) is the actual ordinary degree of the left lift. Both the
interval/odd-coefficient multiplication sign and the tensor-homotopy sign
are present. Every planar binary tree is retained.

The usual tree cancellation is local here: apply D, use its graded Leibniz
law, replace each DH+HD by id-ip, and pair the internal-edge contractions.
The id terms cancel the neighbouring binary-vertex terms; the ip terms are
exactly the composed b-terms. The unary input terms include d_A and cannot
be dropped. This proves B_C²=0 and B_P I=I B_C at all finite arities.
Graded commutativity makes the same trees annihilate shifted shuffles, so
the receiver is C-infinity. Each map preserves the multiplicative W/F tensor
filtrations. The source mechanism is imported with its actual contraction
premises, not its incorrect printed Bernoulli scalar formula.

A concrete witness is

    b3(yu,e0,u)=yu/6 in W2 intersect F1.                        (4)

In the arity-three square equation on this word, the outer unary term is
-xu/6, the terms with an inserted unary operation sum to +xu/6, and the two
binary-composition terms sum to0. Thus the nonzero coefficient differential
is essential even though the total defect vanishes. This is not a scalar
interval calculation with unused odd labels.

For q_phi:t↦phi,dt↦phi'dt, identity on A, the endpoints remain B. Polynomial
substitution and the fundamental theorem imply

    i_phi=q_phi i_t, p q_phi=p, H_phi q_phi=q_phi H_t.

q_phi commutes with D, products and both filtrations. Induction in (3) gives
I_n^phi=q_phi I_n^t and b_n^phi=b_n^t at every arity. The cone identity is a
strict comparison of the transferred C-infinity structures. This only
concerns the supplied reparametrization family, not arbitrary contractions;
phi=t² is allowed and need not be a polynomial automorphism.

## 4. Endpoint cohomology and an actual formality zigzag

The image of D_C is span{u,xu,x²u}, rank3. In degree0 its kernel is generated
by e0+e1; in degree2 it is generated by r=xe0+yu and s=xe1-yu; in degree4 by
R=x²e0+xyu and S=x²e1-xyu; in degree6 by z=x²yu. These six classes are not
boundaries. There are no other classes because ker D has dimension9 and
im D dimension3. The induced product has

    r²=R, s²=S, rs=0, rR=z, sS=-z, rS=sR=0.

Consequently

    H(C)=Q[r,s]/(rs,r³+s³), |r|=|s|=2,                       (5)

with dimensions (1,2,2,1) in degrees (0,2,4,6). This differs from unrestricted
A[t,dt], whose cohomology is H(A) in degrees0,5: endpoint constraints change
the receiver's mathematics.

The stronger statement is an explicit filtered CDGA zigzag, not only an
observed ring match. Let

    K=Q[X,Cc] tensor Lambda(a,b),
    |X|=|Cc|=2, |a|=5, |b|=3,
    da=X³, db=Cc²-X Cc, dX=dCc=0.

Give X,Cc indices(W,F)=(2,1), a=(6,3), b=(4,2). The two polynomials X³ and
Cc²-XCc form a regular sequence: X³ is nonzero in the polynomial domain,
and the second polynomial is monic in Cc over Q[X]/X³, hence a non-zero-
divisor there. The elementary two-step Koszul argument therefore gives

    H(K)=R0=Q[X,Cc]/(X³,Cc²-XCc),

and the projection K→R0, a,b↦0, is a quasi-isomorphism. R0 has basis
1,X,X²,Cc,XCc,X²Cc.

Here is the other **literal** CDGA map, K→P for phi=t:

    X ↦ x,
    Cc ↦ x(1-t)+y dt,
    a ↦ 0,
    b ↦ -xy t(1-t).                                         (6)

Its generator differential check is
D(-xy t(1-t))=-x²t(1-t)+xy(1-2t)dt=(x(1-t)+ydt)²-x(x(1-t)+ydt).
The a-equation uses x³=0. Odd endpoints vanish. On cohomology X↦r+s,Cc↦r;
these identify the six bases, so (6) is a quasi-isomorphism. All constructions
split by the displayed weights, with F=W/2 on each homogeneous summand;
the quasi-isomorphisms therefore also hold on each W/F associated graded.
This proves the native filtered formality zigzag

    P ← K → R0.

An alternate retained route sets v=-b, w=a-3Xv, r=Cc,s=X-Cc. Then
dv=rs,dw=r³+s³. Their path images are xy t(1-t) and -3x²y t(1-t), and direct
differentiation proves both equations. Composing (6) with q_phi supplies the
same comparison for every admitted phi. Nonzero (4) is thus **not** an
intrinsic nonformality or Massey obstruction: it belongs to this nonminimal
transferred presentation.

## 5. Geometric companion, with a sharply smaller claim than geometric DB

This paragraph was added after the endpoint ring was discovered, following
the root agent's geometric-reopening question. It is not a prospective-search
success. Take the actual smooth projective threefold

    Z=P_quot(O ⊕ O(1)) over CP²,

where projectivization parametrizes line quotients, x is the pulled-back
hyperplane class, and c=c1(O_Z(1)) is the tautological **quotient** class.
The rank-two projective bundle formula gives c²-xc=0 and x³=0, so its rational
cohomology/Chow presentation is R0. The normalization is integral_Z x²c=1;
under r=c,s=x-c it gives integral_Z r³=1 and integral_Z s³=-1. No orientation
of a guessed connected sum is being inferred. See the primary
[projective-bundle formula](https://stacks.math.columbia.edu/tag/02TV) and
[Chern-relation convention](https://stacks.math.columbia.edu/tag/0FI4).

There is also a source-backed **real, unfiltered de Rham comparison**, not
just the same Betti numbers. Let omega be the pullback of a normalized real
curvature form on CP², eta a real curvature representative of c on Z, and
choose a smooth Riemannian metric. Then omega³=0 pointwise and
theta=eta²-omega eta is exact. With the Green operator G, beta=d*G(theta)
satisfies d beta=theta. Sending X,Cc,a,b to omega,eta,0,beta defines an actual
CDGA map K_R→Omega*(Z;R); it is a quasi-isomorphism because x,c generate
the projective-bundle cohomology ring. The exact-form identity used for beta
is the Hodge decomposition identity (5.13), p266, in
[Deligne–Griffiths–Morgan–Sullivan](https://www.math.stonybrook.edu/~dennis/publications/PDF/DS-pub-0024.pdf).

Thus P_R and the de Rham CDGA of this named projective bundle have a specified
intermediate CDGA K_R with quasi-isomorphisms. The Green-operator arrow is a
written geometric construction, not a finite executable or kernel-checked
analytic proof. It is not claimed to preserve the native W/F filtrations,
the rational/complex comparison square, or absolute-Hodge/DB endpoint data.
No rational geometric cochain map, geometric filtered DB producer, or
benchmark-wide categorical-Kähler result is supplied. The Hopf-pushout and
connected-sum interpretations are not needed and are not asserted here.

## 6. Executable bounds, validation and residuals

`apoly/theory316_transfer.py` constructs the literal native receiver. For each
phi=t,t²,2t-t², the receipt checks60 spanning admissible path monomials,
all1884 native words through arity3,3600 operation/inclusion shuffle tests,
and660 selected arity4/5 words retaining active odd-coefficient differential
inputs. It does not enumerate all12^5 words. It also checks the twelve
inclusion/projection identities and an independently coded cone differential.
All-arity authority comes from (1)–(3), not from bounded testing.

`receive_packet` requires exact receiver/coefficient/endpoint IDs and literal
phi/word data, rejects additional asserted certificates, floats, Booleans,
symbolic expressions, invalid endpoints and invalid basis words, and copies
its input into the returned packet. Operational bounds: phi degree≤6,
128-bit rational numerator/denominator, arity≤5. The mathematical statements
have no polynomial-degree or finite-arity cutoff. The geometric companion
is not exposed as a boolean theorem-construction service.

Remaining debt: a genuinely supplied geometric filtered DB diagram with
rational comparison, the full DB/relative-cyclic d,b,B comparison, and any
claim on the distinct noncommutative S,T receiver. No standing broad gate is
closed by this local construction. A concrete successor is to make the
projective-bundle comparison filtration-compatible at chain level, preserving
the actual rational structure and endpoint maps, rather than naming it DB.
