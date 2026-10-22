# Explicit moving cycles span the prescribed curved Hodge plane

Receiver: the actual Theory418 degree-six isogeny branch and its degree896
ruled surface S_D, with the central rigidification alpha=phi−[2] and phi²=[−2].
The retained smooth branch includes s=t=0. This argument uses the actual
Theory435 cylinder pairing and the original Theory293–294 rational marking.
It is submitted for independent review, not promoted by its finite companion.

## The two actual cones are linear sections

Write f_s=x0⁸+x1⁸−x2⁸+s x0⁴x1⁴, g_t=x3⁸+x4⁸−x5⁸+t x3⁴x4⁴, F=f_s+g_t.
The particular cones used in Theory435 satisfy literal global ideal equalities

    (x1,x0−x2,g_t)=(x1,x0−x2,F),
    (x4,x3−x5,f_s)=(x4,x3−x5,F).

Both are codimension-two linear sections of the smooth X=(F=0). Consequently
[K_s]=[K_t]=h² in CH²(X), not just equal-degree classes. The general warning
that an unspecified cone need not be ambient does not obstruct these explicit
cones. The exact companion checks both polynomial ideal equalities before any
specialization. Therefore the actual integral cycle Xi=S_D−96K_s−16K_t has

    [Xi]=[S_D]−112h² in CH²(X),   deg S_D=896,
    Xi²=24576,   S_D²=124928.

This resolves the earlier qualification for this receiver only. It does not
identify every cone on another geometry with an ambient class.

## Literal central differential and balanced character components

At the central fibre C:z⁸=x⁸+y⁸, use y=1, c⁴=−4. The actual unnormalized
elliptic quotient to J:Y²=X(X²+8cX+8c²) is

    X=2x²(2x⁴+c²)/z⁴,
    Y=4x(z⁴+cx²)(2x⁴+c²)/z⁶.

Direct differentiation using dz/dx=x⁷/z⁷ gives

    f*(dX/Y)=beta0−c beta1,
    beta0=dx/z², beta1=x²dx/z⁶.                         (1)

These are holomorphic differentials of distinct diagonal characters
(1,1,6) and (3,3,2); their conjugate lines have characters (7,7,2) and
(5,5,6). Equation(1) is checked by polynomial reduction, including a wrong
sign control. Normalizing J to E rescales both coefficients together and does
not alter this argument. The morphism f has degree16 by the actual quotient
construction of Theory295/418.

The two terms in (1) have equal Hermitian norm. Here is a geometric proof,
not an inferred numerical normalization. On the smooth genus-three quotient
B:W²=v⁸−4, the differentials are beta0=v²dv/W and beta1=dv/W. The actual
involution sigma(v,W)=(c/v,c²W/v⁴) satisfies

    sigma*beta0=−c beta1,   sigma*beta1=−beta0/c.

Thus their norms differ by |c|², and beta0 and c beta1 have equal norm.
The degree-eight map C→B scales both norms equally. Distinct unitary diagonal
characters are orthogonal. Hence the two orthogonal components of f*H10(E)
have equal weight. Their sum has weight16, by f_*f*=16; each has weight8.
The conjugate components have the same property. This uses the actual
polarization and map degree, not equality of Picard–Fuchs equations.

## The inherited finite projector retains exactly half the graph pairing

Put M=H1(C,Q) tensor H1(C,Q). The cylinder J:M→H4(X,Q) is equivariant for
all actual diagonal coordinate actions, and satisfies (Jv,Jw)=−8(v,w).
On the central fibre its source-character tensor (beta,beta') has target
character alpha=(beta,beta'). This follows from equivariance of the actual
projective-line bundle and proper pushforward; no missing normal-volume
character is inserted or removed.

Use the original family projector

    e=(1−rho_q²)/2 * (1/512) sum_(B,D,Q,H) g*,
    2(Q+H)−B−D=0 mod8,

where g acts on coordinates (x3,x4,x2,x5) by the indicated eighth roots,
and rho_q:x2→zeta8 x2. This is the same rational algebraic projector that
defines the original rank24 sector. It is not an invented support filter.

Let gamma=[D]−96[{p}×C]−16[C×{p}] be the actual mixed graph class.
The isogeny alpha has holomorphic differential lambda=−2+sqrt(−2),
anti-holomorphic differential conjugate(lambda), norm6. Its graph mixed
class on E×E has square−12. Pullback by f×f multiplies this pairing by256,
so gamma²=−3072. In its character expansion there are eight nonzero terms:
four in H10⊗H01 and their four conjugates. The equal weights proved above
make their four conjugate-pair contributions equal.

The literal 512-element average and minus factor retain precisely

    (1,1,6,5,5,6), (3,3,2,7,7,2),
    (7,7,2,3,3,2), (5,5,6,1,1,6).                      (2)

These are the four Hodge characters supporting the original rational classes
A,B,C,D. Two of four conjugate pairs remain. Because inverse characters alone
pair, this orthogonal projector has

    (e gamma)²=−1536,       (e Xi)²=12288.              (3)

The finite checker independently constructs a symplectic character basis and
all 512 average coefficients. It verifies idempotence, self-adjointness, the
four surviving supports, and (3). It does not claim that its normalized
complex basis is the original rational Betti/residue basis.

For a checkable normalization, choose dual character bases h0,h1,l0,l1 with
(h_i,l_j)=delta_ij. Choose c=1+i and zeta=(1+i)/sqrt2. The pullbacks of dual
elliptic classes can be written 2sqrt2(h0−zeta h1) and
2sqrt2(l0−zeta^−1 l1); their pairing is16. The mixed graph vector is
conjugate(lambda) v_plus⊗v_minus − lambda v_minus⊗v_plus.
The tensor-product pairing has its Koszul minus sign. These choices follow
from (1), the balanced norms and the degree normalization; they are not an
extra period comparison. Changing the left diagonal phase preserves all squares.

## A constructive basis for the known two-dimensional Hodge plane

The actual cycle

    Z=e[S_D],      Z'=rho_q*Z                            (4)

is explicitly specified by the Theory418 saturated graph-and-join equations
and finite signed diagonal translates. Its rational coefficients have denominator
dividing1024. The cones vanish under e already in Chow, because each is h².
Thus its class is e Xi. Pullback of ideals by each diagonal automorphism gives
literal equations for all components of (4); repeated supports may be combined.

At the origin rho_q² acts as−1 on all four characters (2). Isometry then gives

    Gram(Z,Z') = 12288 I2.                              (5)

In particular both are nonzero and independent over Q. The projector and
rho_q are defined over the whole smooth two-parameter family. The finite
isogeny, its graph pullback and the associated projective bundle give relative
cycles on the retained branch: the graph pullback is a relative effective
Cartier divisor with constant finite degrees, hence flat after restricting to
the smooth branch containing the central fibre. Its proper cycle image and
all fixed diagonal translates have flat cohomology classes. Thus (4) supplies
two actual relative rational cycles, not just two abstract Hodge vectors.

By the exact Theory296 branch identification, this branch is the native k=1
germ. At the origin the rational Hodge part of the rank24 sector is exactly
span_Q(A,B,C,D). Theory294 proves that precisely

    V1=span_Q(A+C−D, B+C+D)

inside that space remains Hodge along this germ. Therefore the flat classes
of Z,Z' lie in V1, and their independence proves that they span V1.
This gives an explicit cycle-family basis of the previously specified Hodge
plane. It improves existence and unprojected nonvanishing to an actual
nonzero original-sector construction.

Exact individual marking remains open. If Z=a(A+C−D)+b(B+C+D), then
Z'=−b(A+C−D)+a(B+C+D), with rational a,b and a²+b²=128, using the
inherited Gram32I4 and rho_q action. A norm and plane identity do not select
(a,b). Accordingly we have not yet supplied exact coefficients producing
A+C−D or B+C+D separately from (4). Computing one calibrated mixed pairing
or the full residue columns remains a precise successor task. Primitive
integral saturation and field descent remain separate.

## Sources, execution and authority

The geometry and normalization above use the actual quotient maps in
Theory295 §6, the actual central CM map and branch in Theory296 §§4–5,
Theory418's exact graph, and Theory435's proved cylinder pairing. These are
new necessary inputs, not ritual replays. The primary surrounding mechanism
is Shioda–Katsura, On Fermat varieties, Theorem1.7 and Remark1.10; the latter
explicitly extends the blowup/quotient construction to separated smooth
hypersurfaces. We use it as comparison context, not as a substitute for our
specific cylinder proof. The four-character projector is computed on the
actual representation.

Public finite adapter: projector_checker_v1.py --input requests/original.json,
under the repository Sage launcher. Changed inputs use an actual central CM
endomorphism m+n phi, norm m²+2n², or an actual diagonal phase; only the original
m=−2,n=1 with its rigidification selects the already-constructed moving k=1
branch. The checker alone proves neither relative geometry nor an exact
marking. Wrong receiver, missing volume-character convention, invalid degree,
and extra promotion fields are rejected. automatic_promotions=0.
