# Actual octic boundary cycles and monodromy

Candidate receiver-local proof, pending independent review. The operative map
and ideal companions are **v3**. Versions1–2 preserve useful rejected guards:
v1 mixed normalized and native elliptic coordinates; v2 fixed that but chose
the opposite d_t^4 sheet. Its t=-14 map is valid on that other sheet, not the
selected origin d_s=d_t. Here the selected first boundary is(s,t)=(2,14).
Theory296 relative existence and Theory422 smooth-family transport are inputs.

## The actual branch and the good elliptic limits

Use the inherited parameter ell, D1=ell²-3,D2=ell²+12ell+9. On the selected
component the origin d_s=d_t imposes the exact relation

    (d_t/d_s)^4 = D2²(ell+1)/(D1²(ell-3)(2ell+3)).                 (1)

Squaring(1) gives the quotient of the two prescribed eighth-power equations;
its right side equals1 at ell0=-1-sqrt(-2), fixing the sign. At ell=a=sqrt3
choose the place s=2. Put c=lim(d_s²/D1), so

    c²=1/(4(3+2a)), 48c^4+24c²-1=0,
    u_t=-7a/12, d_t^4=-8a, t=u_t d_t^4=14.

The sign in d_t^4 is essential: taking+8a would give t=-14. Write d=d_t²,
with d²=-8a. The normalized source elliptic map of Theory418 becomes native
after scaling its affine coordinates by d_s² and d_s³. Its equation is

    Y²=X³+8d_s²X²+8(d_s^4+s)X.

It has the smooth limit E:Y²=X³+16X. The target has the smooth limit

    E_t:Y²=X³+8dX²+(112-64a)X.

Let w=8c(a+1)², r=-64c(a+1), Lambda=-24c(1+a). The actual two-isogeny
limit is R2(X)=X+16/X, from E to Y²=X³-64X. Define

    tau=6w²-128, h=10w³-384w,
    R3(X)=X+tau/(X-w)+4(w³-64w)/(X-w)²,
    R6=R3∘R2, beta2=d/Lambda, gamma²=beta2³.

Retain gamma=lim(d_t/(lambda d_s))³, rather than selecting an arbitrary
square-root sign. Then the exact limiting degree6 isogeny is

    X_t=beta2(R6(X)-r), Y_t=gamma R6'(X)Y.

The companions verify both isogeny identities, coprime degree6/5 numerator
and denominator, target coefficients, and all branch algebra. These are
actual map limits of the moving construction. No argument from matching j
invariants is used. The source and target elliptic models have good reduction
on the normalized local base, so the relative isogeny extends; its degree
remains6 in characteristic0.

## The components that direct substitution misses

At s=2 the original source curve splits as

    C_+: z^4=x^4+y^4,   C_-: z^4=-(x^4+y^4).

Each is a smooth plane quartic. On C_sigma the limiting native source map is

    X=4sigma x²/y², Y=8sigma xz²/y³.                            (2)

The identity Y²=X³+16X is checked modulo the actual quartic. A generic
elliptic point has four preimages: two choices of x/y followed by two choices
of z/y, with the displayed y-coordinate retaining the right signs. Thus
each map has degree4. These two components account for only8 of the generic
degree16. Simply substituting s=2 loses genuine geometry.

At each P_eta=[eta:1:0], eta^4=-1, work in y=1 and write

    rho^8=(s²-4)/4, x^4+s/2=rho^4 H, z=rho Z.

The original curve equation becomes exactly

    H²=Z^8+1.                                                  (3)

This is the smooth genus3 tail of the A7 stable reduction. The local change
from x to x^4+s/2 is étale near eta. The inherited normalized cover already
has d_s=2^(1/4)rho after choosing the retained unit root. Casalaina-Martin–
Laza1007.0265, Example4.1 and§7.5, supplies the odd-An weighted blowup and
two conjugate attachments. Here the equation is obtained from the actual
receiver, so its modulus is specified rather than inferred from genus.
The two points at infinity attach to the two quartic branches. The central
fiber has two genus3 quartics and four genus3 tails, with eight attachments;
its arithmetic genus is6+12+(8-6+1)=21, as required. A regular refinement
may insert rational components; they have constant maps to an elliptic curve.

The actual native quotient formulas before taking the limit are

    X=2x²(2x^4+s+d_s^4)/z^4,
    Y=4x(z^4+d_s²x²)(2x^4+s+d_s^4)/z^6.

Substituting the above chart and taking rho→0 gives on the tail

    X=4eta²(H+1)/Z^4,
    Y=8sqrt2 eta³(H+1)/Z^6.                                   (4)

The exact identity with E is checked modulo H²-Z^8-1 and eta^4+1. This map
has degree2: quotient by Z↦-Z, set W=Z², and recover the quotient coordinates
from the elliptic coordinates by

    W=2sqrt2 eta X/Y, H=XW²/(4eta²)-1.

Thus the quotient is birational to E, not an assumed genus match. The four
tails contribute4·2=8, and (2)+(4) recover the whole degree16. This exhausts
all nonconstant component degrees; it also detects the naive degree8 error.

## Flat specialization and explicit equations

Let f_t:C_14→E_t be the actual target quotient of degree16, and let alpha
be the above degree6 isogeny. On a semistable source model the graph-pullback
divisor is the pullback of the zero section under alpha f_s-f_t. Every
nonconstant component supplies its actual generically reduced fiber product.
The target map is finite flat, so the divisor remains flat over the base.
Proper specialization and pushforward then give, on C_2×C_14,

    D_special = D_+ + D_- + 12 Σ_(eta^4=-1) {P_eta}×C_14.        (5)

Indeed D_sigma has projection degrees16 over C_sigma and24 over C_14.
For each tail, alpha f_tail has degree12. Its fiber product with f_t is
finite of degree12 over C_14 and its proper image is P_eta×C_14, with exactly
that pushforward multiplicity. It is not replaced by its reduced image.
Constant rational components, if present in a regular refinement, push to
dimension0 and add no divisor. This is a map-degree proof of(5), not merely
a matching total-degree argument. The second projection check is48+48=96.

The joining construction is defined by the same two line bundles as on the
smooth family. On each D_sigma its image S_sigma has generic multiplicity1
and degree4·16+8·24=256. On each vertical component it gives the cone T_eta
over C_14 with vertex P_eta, of degree8. Thus

    S_special = S_+ + S_- +12 Σ T_eta,
    degree(S_special)=256+256+4·12·8=896.                       (6)

The cone ideals are completely explicit:

    (X0-eta X1, X2, X5^8-X3^8-X4^8-14X3^4X4^4).

For the horizontal components, v3 expands four polynomial generators on
(x,y,z;U,V,W), with bidegrees(4,0),(0,8),(12,6),(23,9). There are respectively
3,4,17,46 terms. The first two are the actual quartic and C_14 equations.
Write R6=N/D and H=N'D-ND'. With the actual target numerator polynomials

    Xp=2U²(2U^4+(14-8a)V^4),
    Yp=4U(W^4+dU²V²)(2U^4+(14-8a)V^4),

the other two are the cleared native graph equations

    Xp D(Xsigma) - V²W^4 beta2(N(Xsigma)-rD(Xsigma)),
    Yp D(Xsigma)² - V³W^6 gamma H(Xsigma)Ysigma.

Take saturation by y V W D_h and then biprojective saturation. This is the
actual graph closure: every component dominates both curves and hence meets
the retained open chart. The same bihomogeneous equations describe the join
closure in P5. Exact containment in the native fourfold is checked as an
identity using the two curve equations. These are expanded generators plus
a specified saturation, not a claimed minimal Gröbner basis. The algebraic
field and gamma branch are retained explicitly.

Applying the old line actions and signed projectors commutes with proper
specialization, but their cancellations among these supports and the original
24-column integral comparison have not been computed here. Formula(6) is a
specialization of the actual direct cycle, not an unrestricted Chow inverse.

There is a precise ambient comparison that can already be made. On a smooth
degree8 fourfold, H^6 is one dimensional and H^4 has ambient line Q H²;
the primitive projection of a surface class of degree d0 is
[Z]-(d0/8)H². Thus the actual smooth ruled surface has ambient coefficient112,
whereas a degree16(2,2,4) surface has coefficient2. They are not interchangeable
representatives merely because both supply Hodge classes. Specialization of
the actual corrected ruled cycle, as an additive cycle expression, is

    S_+ + S_- -64H² +12 Σ(T_eta-H²).

The coefficients32 for each horizontal support and1 for each cone are fixed
by their degrees256 and8. This is a controlled ambient subtraction for this
producer; on the singular fiber it is a specialized degree-zero expression,
not an assertion of an undeclared smooth primitive decomposition. It does not
resolve Theory294's quartic ambiguity, identify its marked primitive class,
or prove the unrestricted total/strict-transform Chow correction.

## Local spectrum and a genuine global comparison

For a transverse native smoothing at(s,t)=(2,t0), t0²≠4, the total projective
family is smooth: at each of its four singular fiber points the derivative
with respect to s is nonzero. The local equation is the accepted422 model

    a0²-z^8-(W^8-U^8-V^8-t0 U^4V^4).

Its normalized weights are(1/2,1/8,1/8,1/8,1/8), and it is isolated. Applying
the weighted-homogeneous spectral formula in2609.12849§2.5.2 gives

    lambda=1/2+(j1+j2+j3+j4)/8, 1≤ji≤7,

with eigenvalue exp(-2πi lambda). The exact polynomial/count calculation has
2401 terms: eigen1 has multiplicity300, eigen-1 has301, and the other six
eighth roots have300 each. The source's spectral convention is
4-p<lambda≤5-p for Gr^p_F; the local nonunit Hodge dimensions are
(0,325,1451,325,0), listed by p=0,...,4.

The vanishing-cycle exact sequence, equivariant for monodromy, has trivial
monodromy on H*(X0). Therefore its nonunit generalized eigenspaces give an
actual isomorphism

    H4(X_infinity)_(not1) ≅ directsum_(fourpoints) H4(Milnor)_(not1).

This proves a global nonunit dimension8404, with Hodge graded dimensions
(0,1300,5804,1300,0). It is stronger than adding local Milnor ranks without
a comparison map. The smooth degree8 fourfold has b4=14708, leaving a
generalized unit part of dimension6304. Its extension data are not determined
by the local unit dimension1200. Exactness only gives (T-I)^2=0 on that part
and rank(T^8-I)≤1200; the nonunit part is semisimple of order dividing8.
Thus (T^8-I)(T-I)=0 globally in degree4. No exact rank of the nilpotent
operator or integral vanishing matrix is claimed.

At D1=0, the actual normalized ell-cover has local ramification2, while
s²-4 vanishes to order4 in D1. Its native smoothing parameter therefore
has order8. The family monodromy there is T^8: the local finite monodromy
is killed, but a global unipotent extension may remain. The transported V1
sections are invariant for this chosen-cover monodromy. They need not lie
in the native T-eigen1 part, so no false projection of the marked classes is
inferred. The original24/Pham lattice, limiting marking and global unit
extension remain persistent frontier questions.

Only the general spectral and exact-sequence mechanisms of2609.12849 are
used. The degree8 fourfold is not Calabi–Yau; that paper's BCOV and smooth-
filling conclusions are not transferred. Equations(5)–(6), the two native
coordinate choices, and the branch sign in(1) require independent review
before atlas admission. No formal or native-constructor authority is claimed.
