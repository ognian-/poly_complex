# Mathematical prerequisites for the moving companion

The following derivations are bundled so that all substantive prerequisites
can be read in this package. Historical task-status paragraphs are omitted;
the later exact coefficient calculation in the companion resolves the earlier
coefficient ambiguity. The source pins preserve the unchanged parent texts.

## Appendix A. Central Betti characters and cycles

### 2. Rational Betti characters, not rational de Rham coefficients

For the Betti input, the primary source is [Looijenga,
arXiv:1005.1733v1, section2](https://arxiv.org/pdf/1005.1733v1): Corollary2.2
describes integral primitive homology by the diagonal-group-ring quotient;
the character/Griffiths comparison on p8 identifies its eigenlines with the
residue monomials and their filtration. The signed X_0 is carried to the
all-plus Fermat hypersurface by scaling x2,x5 by a chosen eighth root of -1;
this is an actual complex algebraic isomorphism and hence preserves integral
Betti cohomology. Diagonal actions commute with this adapter. The source's
module-action labels are inverse to our pullback labels, so we use the
directly verified rule g_j^*c_alpha=zeta8^alpha_j c_alpha. Global inversion
does not change the unit orbits or the middle-type test.

Here is the rationality argument, with the comparison boundary explicit.
Let H_Q be actual primitive Betti cohomology, G=(mu8)^6/mu8, and
K=Q(zeta8). Each geometric g induces an integral map on H_Q, even when its
coordinate formula is not defined over Q. The actual Betti character
idempotent is

    p_alpha = (1/|G|) sum_(g in G) chi_alpha(g)^-1 g^*.

It acts on H_Q tensor K and has rank1 for every permitted Fermat character.
Equivariant de Rham--Betti comparison sends its complexified image to the
line (2) at0. For sigma_u(zeta8)=zeta8^u, u=1,3,5,7, rationality of g^* gives

    sigma_u(p_alpha v)=p_(u alpha) v  for v in H_Q.            (5)

This is scalar Galois action on the actual BETTI representation. It is NOT
coefficient conjugation of a polynomial representative and does not assume
that the de Rham-to-Betti period scalars are algebraic.

Each rank1 character line is of Hodge type (5-k,k-1), from (2). All g^*
preserve Hodge type, so if rational v is (2,2), every nonzero p_alpha v is
(2,2). By (5) one nonzero projection forces nonzero projections throughout
its unit orbit. Thus an orbit can support a rational Hodge vector only if
all its k-values equal3. Conversely its orbit-sum idempotent is rational;
when every constituent is (2,2), its complete rational image is Hodge. This
proves the criterion, without presuming algebraicity.

The exhaustive e-sector orbit table is:

| orbit representative | k-values in lexicographic orbit order | rational H22 rank |
| --- | --- | --- |
| (1,1,6,1,1,6) | 2,2,4,4 | 0 |
| (1,1,6,5,5,6) | 3,3,3,3 | 4 |
| (1,5,2,3,3,2) | 2,3,3,4 | 0 |
| (1,5,2,7,7,2) | 3,4,2,3 | 0 |
| (2,4,2,3,3,2) | 2,3,3,4 | 0 |
| (4,2,2,3,3,2) | 2,3,3,4 | 0 |

The surviving orbit consists of

    alpha6 =(1,1,6,5,5,6), alpha9 =(3,3,2,7,7,2),
    alpha14=(5,5,6,1,1,6), alpha17=(7,7,2,3,3,2).            (6)

Subscripts are the zero-based indices of the regular frame. Consequently

    dim_Q(H_e,Q(X_0) intersect H22)=4.                       (7)

The complex F2 dimension18 and complex H22 dimension12 are NOT this answer.
Even testing only alpha and -alpha would retain all12 complex middle
characters and miss the eight false rational candidates. The comparison
above is a nonsingular equivariant Betti/residue identification; the actual
four cycle columns below fully calibrate its rational Hodge summand. A
complete normalized24-by24 integral period matrix is not claimed or needed
for (5)--(7).

### 3. Four actual saturated complete intersections and their e-classes

Choose a^4=-2 and zeta=zeta8 with zeta^2=i. The inherited native surface at
T=0,c=-2,b=a has ideal

    I_A=(x2²-a*x0*x3, x5²-a*x1*x4,
         W=x0^4+x3^4+i*(x4^4+x1^4)).                       (8)

Put q=x2², h=x5², p=a*x0*x3, r=a*x1*x4 and
U=x0^4+x3^4, V=x4^4+x1^4. Its explicit containment certificate is

    F_0=(q-p)*[-sum_(j=0)^3 q^(3-j)*p^j]
        +(h-r)*[-sum_(j=0)^3 h^(3-j)*r^j]+(U+iV)(U-iV).     (9)

Indeed p^4=-2*x0^4*x3^4 and r^4=-2*x1^4*x4^4. The two quadratics are monic
in unused variables x2,x5. Their quotient is free of rank4 over
C[x0,x1,x3,x4]; multiplication by the nonzero W is injective. Hence these
three polynomials form a regular sequence. Dividing by W (monic in x0)
then by the two quadratics exhibits the total quotient as a free rank16
module over C[x1,x3,x4]. The homogeneous ideal has height3, its quotient is
Cohen--Macaulay of dimension3 and positive irrelevant depth, hence it is
saturated. The projective scheme is a pure degree16 surface. No smoothness
of that surface is required by the CI class theorem. The inherited proof
also establishes integrality, but that extra fact is not needed here.

Let rho_q scale x2 by zeta and rho_0 scale x0 by zeta. Both preserve F_0 and
commute with the rational diagonal projector e. Define ACTUAL classes

    A=e[Z_A], B=rho_q^* A,
    C=rho_0^* A, D=rho_0^*rho_q^* A.                        (10)

For clarity, pullback means the actual inverse-image scheme with equations
f_j composed with rho: C is e[rho_0^-1(Z_A)], not the image convention. Its
new ideal is explicitly

    I_C=(x2²-a*zeta*x0*x3, x5²-a*x1*x4,
         -x0^4+x3^4+i*(x4^4+x1^4)).                        (11)

The B and D ideals are obtained by additionally substituting x2→zeta*x2.
The automorphisms preserve regularity, saturation, degree and containment;
(9) after the same substitutions independently certifies containment. Each
unprojected scheme is effective, but e is a signed rational group-algebra
correspondence: (10) are signed rational cycles, not claimed effective
cycles. All four classes are rational BETTI classes because they come from
actual algebraic cycles and a rational correspondence. Their complex field
of definition does not negate that rationality.

Let m_j=x^(alpha_j-1) for the four entries (6). Direct determinants of the
six-factor decomposition (9), projected by e in the Fermat Jacobian ring,
give

    P_A=2048*a²*i*(m6+m14)-4096*a²*i*(m9+m17),
    P_B=2048*a²  *(m6+m14)+4096*a²  *(m9+m17),
    P_C=2048*a²*zeta³*(m6-m14)+4096*a²*zeta *(m9-m17),
    P_D=2048*a²*zeta *(m6-m14)+4096*a²*zeta³*(m9-m17).        (12)

The pullback rule is P_(rho^*A)=det(rho)*P_A(rho x), including the volume
factor. Omitting det(rho) is a tested hostile and produces the wrong class.
With the inherited Omega equal to minus the CI source convention, the
actual class column is +(1/4)P in the pole3 residue frame. Thus (12)/4 are
an explicit de Rham realization of four marked rational Betti classes,
not invented rational coordinates. Their four-by-four matrix in rows
6,9,14,17 is invertible.

The source's intersection formula reduces here to

    (e[Z_i],e[Z_j])=-x0^6*...*x5^6 (formula reproduced in this package)/8^7.          (13)

There is no degree term because e kills the ambient class. The only
nonzero products between the four m_j at the socle are m6*m17 and m9*m14.
Using a^4=-2 and zeta^4=-1 in (12)--(13) gives exactly

    Gram(A,B,C,D)=32 I4.                                   (14)

This independently shows C,D in L-perp, both nonzero, and all four
independent. Together with (7), it proves that actual algebraic classes
exhaust the rational e-Hodge sector of this named smooth fibre. It does not
assert integral saturation, full cohomology Hodge generation, or generation
at any other special fibre. All15 diagonal paired-plane e-zero controls
remain true: the successful producers have degrees (2,2,4), not (1,1,1).


## Appendix B. Exact marked Hodge plane

### 1. Actual receiver, projector and regular connection

Write, in coordinate order `x0,...,x5`,

    F(s,t)=x0^8+x1^8-x2^8+x3^8+x4^8-x5^8
           +s*x0^4*x1^4+t*x3^4*x4^4.

The exact smooth base is `(s²-4)(t²-4) != 0`. Indeed, the derivatives in
`x2,x5` force those coordinates to vanish at a projective singular point.
For each remaining binary pair, the two derivative equations have a
nonzero solution exactly when its parameter is ±2. Such a solution gives
a singular point of the homogeneous hypersurface. Work locally in a small
simply connected neighbourhood of `(0,0)` within this base.

The inherited group has order 512 and acts diagonally on `(x3,x4,x2,x5)`
with exponents `(B,D,Q,H)` satisfying

    2(Q+H)-B-D = 0 mod 8.

Thus `B+D` is even and the second perturbation has trivial character
`4(B+D) mod 8`; the first perturbation is fixed coordinatewise.
`rho_q²:x2 -> i*x2` fixes both perturbations. Consequently the actual
rational correspondence

    e = (1-rho_q²)/2 * (1/512)*sum_g g*

is defined on this two-parameter family. Its idempotence uses that
`rho_q^4` belongs to the averaged group. The selected character space has
constant rank 24 near the origin. This is an actual geometric projector,
not a character selection imposed on an unrelated deformation.

Use exactly the 24 the preceding construction monomial residue forms

    c_alpha(s,t)=Res(x^(alpha-1) Omega/F(s,t)^k), k=sum(alpha)/8.

At the origin the Jacobian ideal is `(x0^7,...,x5^7)`; holomorphic Nakayama
gives a regular local basis. The first 6, 18 and 24 forms span F³, F² and
F¹. The companion constructs the two generic Griffiths--Dwork reductions
with the actual binary derivative certificates, changes to this frame,
and checks both chart identities before any substitution. The resulting
matrices `Ns,Nt` have denominators only in nonzero rational multiples of
`s²-4` and `t²-4`, respectively. They satisfy

    ∂s Nt - ∂t Ns + Ns Nt - Nt Ns = 0.

In fact `Ns` depends only on s, `Nt` only on t, and they commute. Each
origin matrix is reconstructed independently by signed-Fermat monomial
pole reduction. Restriction `t=-s` recovers the actual old connection.
Flat marked coordinates obey `∂s y=-Ns*y`, `∂t y=-Nt*y`.

### 2. Exact projective coordinate, not a finite-jet conjecture

The four actual initial cycle columns occupy two invariant four-dimensional
blocks, with zero-based regular-frame indices

    p=1: [0,6,14,20],       p=3: [3,9,17,23].

The middle two coordinates in each block have pole 3. Set
`D=diag(1,2,2,6)`, the factorial normalization `(k-1)!` of the forms.
Direct exact matrix identities give

    D^-1 Ns D = K_p(s) tensor I2,
    D^-1 Nt D = I2 tensor K_p(t),

    K_p(u) = [[0, p²/(16*(u²-4))],
              [-1, -(p+2)*u/(2*(u²-4))]].

Let `H_p'=-K_p H_p`, `H_p(0)=I2`, and write its lower row as
`(o_p(u),e_p(u))`. In a sufficiently small disk, `e_p` is a unit. Both
entries solve

    v'' - B_p*v' -(B_p'-A_p)*v = 0,
    A_p=p²/(16*(u²-4)), B_p=(p+2)*u/(2*(u²-4)).

The normalized odd/even initial conditions are
`o(0)=0,o'(0)=1,e(0)=1,e'(0)=0`. Put
`h(u)=(1-u²/4)^(1/4)` with `h(0)=1`. Its logarithmic derivative is
`g=u/(2*(u²-4))`. Exact identities

    B3-B1=2g,
    g'+g²-B3*g-(B3'-A3)+(B1'-A1)=0

show that multiplication by h takes the p=1 scalar equation to p=3.
Analytic ODE uniqueness, with the displayed initial conditions, proves
`o3=h*o1`, `e3=h*e1` identically. Therefore there is one exact coordinate

    r(u)=o1(u)/e1(u)=o3(u)/e3(u),
    r(0)=0, r'(0)=1, r''(0)=0,
    Schwarzian(r)=(u²+11)/(2*(u²-4)²).

Parity of the scalar equation makes r odd. In particular it is an odd
local biholomorphic coordinate. Independently checked Taylor coefficients
are

    r(u)=u+11*u³/192+15*u⁵/2048+1549*u⁷/1310720+O(u⁹).

The equal Schwarzians provide an alternative uniqueness proof. Neither
proof infers exact equality from a finite matching jet. The separate
the preceding construction Mellin lane may identify this same analytic coordinate by a
literal Euler/Fox-H integral; such an analytic identity does not itself
supply an integral compact-cycle comparison.

### 3. Complete classification of the marked rational germs

Use `a0` for the inherited root `a0^4=-2` and `z=zeta8`, `z^4=-1`.
For a fixed **rational Betti** vector

    v=a*A+b*B+c*C+d*D,        a,b,c,d in Q,

define

    L=i*a+b,       M=z³*c+z*d,
    L2=-i*a+b,     M2=z*c+z³*d.

The initial normalized coordinates are

    p=1: (0,256*a0²*(L+M), 256*a0²*(L-M),0),
    p=3: (0,512*a0²*(L2+M2),512*a0²*(L2-M2),0).

Tensor transport therefore gives the two possibly nonzero F²-quotient
coordinates, in rows 20 and 23,

    1536*a0²*e1(s)*e1(t) * [L*(r(s)+r(t))+M*(r(s)-r(t))],
    3072*a0²*e3(s)*e3(t) * [L2*(r(s)+r(t))+M2*(r(s)-r(t))].

All other quotient coordinates vanish identically by invariant blocks.
All displayed prefactors are units. Since v is real Betti, membership in
F² is equivalent to type `(2,2)`. Thus the two bracketed expressions
generate the **exact local analytic Hodge ideal**, with its scheme
structure in this marked local chart.

The actual first-response minor in the `(s,t)` coordinates is

    18874368*(z³-z)*[(a-b)*c+(a+b)*d].

This yields an exhaustive case distinction:

| Fixed rational vector | Exact marked germ |
| --- | --- |
| zero | the whole local base |
| nonzero in `span(A,B)` | reduced control line `t=-s` |
| nonzero in `span(C,D)` | reduced control line `t=s` |
| mixed, `(a-b)c+(a+b)d != 0` | reduced isolated origin `(s,t)` |
| mixed, `(a-b)c+(a+b)d = 0` | a new reduced smooth curved germ |

For the last case there is a unique nonzero rational k with

    c=k*(a+b), d=-k*(a-b).

Put `omega=z+z³`, so `omega²=-2`, and

    kappa_k=-(1+omega*k)/(1-omega*k).

The exact germ is

    r(t)=kappa_k*r(s).

Neither denominator nor the coefficient of `r(t)` vanishes: `Q(i)` and
`z*Q(i)` meet only in zero, and `1+2k²` is positive for rational k.
Consequently the implicit-function theorem applies. In ordinary parameters,

    t=kappa_k*s+(11/192)*kappa_k*(1-kappa_k²)*s³+O(s⁵).

For nonzero finite rational k, `kappa_k` is neither 0 nor ±1, so the cubic
coefficient is nonzero. These are genuinely nonlinear branches, not the
old lines relabelled, and not their straight tangent lines. For example
`A+C-D` gives `k=1`, `kappa=(1-2*omega)/3`.

More strongly, precisely the rank-two rational plane

    V_k=span_Q(A+k*C-k*D, B+k*C+k*D)

within the initial four-space remains Hodge identically on this branch.
Its inherited intersection matrix in that ordered basis is
`32*(1+2k²)*I2`; for k=1 it is `96*I2`. Distinct k give distinct tangent
slopes. This does not exclude unrelated pointwise rational Hodge jumps
near the origin, and does not produce algebraic cycles on these curves.


## Appendix C. Actual elliptic map and marked branch

### 4. An actual elliptic degree-two map and CM endomorphism

On the finite etale cover c^4=s^2-4 of the smooth s-line, the preceding construction supplies
the actual elliptic quotient E_s: Z^2=q^4-4c q^2+2c^2-2s. Choose its positive
point at infinity as origin. The literal birational map

    X=2(Z+q^2)-4c,  Y=2qX

identifies it with the smooth cubic

    J_s: Y^2=X(X^2+8cX+8(c^2+s)),    dX/Y=dq/Z.       (3)

The inverse is q=Y/(2X), Z=(X+4c)/2-q^2. The formula extends across the
displayed affine exceptional points as an isomorphism of smooth projective
curves; the chosen infinity goes to the cubic origin.

Fix omega=zeta8+zeta8^3, so omega^2=-2. Put A=8c, B0=8(c^2+s).
There is a literal degree-two isogeny

    phi_s:J_s -> J_-s,
    X_new=-(X+A+B0/X)/2,
    Y_new=Y(1-B0/X^2)/omega^3.                        (4)

Here J_-s uses the SAME c. Before scaling, X'=X+A+B0/X and
Y'=Y(1-B0/X^2) satisfy Y'^2=X'(X'^2-2AX'+A^2-4B0).
Scaling X'=omega^2 X_new, Y'=omega^3 Y_new gives (4). Its kernel is
{O,(0,0)}, and phi_s^*(dX_new/Y_new)=omega dX/Y. All identities are
checked by polynomial division, not inferred from equality of j-invariants.
At s=0, phi_0 is an endomorphism with phi_0^2=[-2]. Indeed the square has
differential -2, and characteristic-zero elliptic homomorphisms inject into
endomorphisms of their tangent space. Its dual is -phi_0.

Consequently alpha=phi_0-[2] is an ACTUAL endomorphism, and

    alpha^dual alpha=[6],    alpha^* on H^10 = omega-2. (5)

Its degree is six. Its kernel has squarefree order six, hence is cyclic.
This obtains the CM action and norm from an explicit curve map; j(0)=8000
alone was insufficient. Addition of elliptic homomorphisms in (5) is the
ordinary algebraic group law, so it also specifies an algebraic map.

### 5. Exact identification of the k=1 isogeny germ

One still must relate (5) to the marked parameter, rather than merely say
that an isogeny of degree six exists. The following independent de Rham
calculation supplies the adapter.

Put u=s/c^2. Locally rescale X=c*x and Y=c^(3/2)*y. Scalar twists do not
affect the projective Hodge line. The curve becomes

    y^2=x^3+8x^2+8(1+u)x.

For eta0=dx/y, eta1=x dx/y, differentiation and reduction modulo exact
d(R/y) give the explicit connection on periods

    d/du [period eta0] = [-1/(4(u-1))  -1/(8(u^2-1))] [period eta0]
         [period eta1]   [ 1/(u-1)      1/(4(u-1))  ] [period eta1].

The companion solves the polynomial identity for R in each row and checks
it before passing to cohomology. Eliminating eta1 gives

    p'' + 2u/(u^2-1) p' + 3/(16(u^2-1)) p=0.

Thus every projective period coordinate has Schwarzian

    Q_u=(3u^2+13)/(8(u^2-1)^2).

Using u=s/sqrt(s^2-4) and the Schwarzian chain rule gives exactly
Q_s=(s^2+11)/(2(s^2-4)^2), the inherited Schwarzian of r(s). No numerical
period approximation or finite-jet identification enters.

Trivialize H^1(J_s,Q) near0 by actual flat transport. At0 let e span F^1,
and let ebar be its complex conjugate. They are the omega and -omega
eigenvectors of the REAL integral map phi_0^*. Write the Hodge line as
span(e+z(s) ebar), so z(0)=0. Because the correspondence (4) is algebraic
over the disk, its cohomological map is flat and equals phi_0^* under these
markings. It follows directly that z(-s)=-z(s). The ratio z has the computed
Schwarzian. It is locally univalent: alternatively j(u)=
64(5-3u)^3/((1-u)(1+u)^2) has derivative -22400 at u=0, where j=8000 is
neither elliptic orbifold value0 nor1728. Two locally univalent functions
with equal Schwarzian differ by a constant Mobius transformation. A Mobius
transformation fixing0 and taking an odd local coordinate to an odd local
coordinate is multiplication by a nonzero scalar. Hence

    z(s)=a*r(s), a != 0.                              (6)

Deform K0=ker(alpha) inside the finite etale group scheme J[6]. After a
finite etale base change a cyclic subgroup K extending K0 exists. The
quotient J/K is an algebraic elliptic family; translation by K is free,
and the quotient exists by Stacks tag07S7. Locally it is isomorphic to J_t
for a unique small t, since the j-derivative is nonzero; adjoining an
isomorphism if necessary is a finite algebraic base change. At0 choose the
isomorphism that identifies the quotient isogeny with alpha, not an
unmarked isogeny with an arbitrary homology action. Its flat pullback is
therefore the actual map alpha^*. From (5), preservation of Hodge lines is

    z(t) = ((omega-2)/(-omega-2))*z(s)
         = ((1-2omega)/3)*z(s).

Together with (6), this is EXACTLY

    r(t)=kappa_1*r(s), kappa_1=(1-2omega)/3.            (7)

The degree-six isogeny germ is therefore the native k=1 marked Hodge germ
as an analytic subgerm of the actual (s,t)-base, not merely tangent to it.
An algebraic model is supplied by the finite subgroup cover and the
algebraic equality of quotient j with j(J_t). This proof calibrates the
elliptic cohomological action and the native PARAMETER germ. It does not
calibrate the pullback graph divisor's full24 native Betti/residue column,
nor assert that a graph pushforward alone equals A+C-D or B+C+D without
resolution corrections. Those stronger explicit-cycle tasks remain open.


## Appendix D. Cylinder pairing and boundary corrections

### The cylinder map and its pairing

Let C={f=0} and C'={g=0} be smooth plane curves of the same degree d over C.
The separated hypersurface X={f(x)+g(y)=0} in P5 is smooth: a singular point
would have both sets of partial derivatives zero, which smoothness of the
two plane curves and Euler's identity exclude. The two coordinate planes
meet X in disjoint copies of C and C'.

Blow up those curves in X, obtaining q:Xtilde->X. Transversality of X with
each coordinate plane identifies Xtilde with the inverse image of X in

    Bl_(P2 disjoint P2)(P5) = P_lines(O(-1,0) plus O(0,-1))
                          -> P2 x P2.

In local trivializations its equation is lambda^d f + mu^d g=0.
Let B=C x C' and let D be the full P1 bundle over B in this inverse image;
write pi:D->B and i:D->Xtilde. This D is a smooth divisor. The differential
in the two base normal directions has coefficients lambda^d,mu^d, which
never vanish together. With a,b the two hyperplane classes on B and
H=c1(O_P(1)), the normal sequence is therefore

    0 -> N_(D/Xtilde) -> pi*(O_B(d,0) plus O_B(0,d))
                       -> O_D(dH) -> 0,
    c1(N_(D/Xtilde)) = d(a+b-H),     pi_*c1(N_(D/Xtilde))=-d.

The proper cylinder correspondence defines

    J(alpha)=q_* i_* pi*alpha : H2(B,Q) -> H4(X,Q).

Restrict to M=H1(C,Q) tensor H1(C',Q). For alpha in M, i_*pi*alpha
is orthogonal to every exceptional H4 summand of q. Indeed the codimension
three blowup formula gives two such summands at each curve, represented by
j_*p*H2(C) and j_*(xi p*H0(C)), and likewise for C'. The intersection
of D with either exceptional divisor is a section B of pi. Restricting
the degree-two factors to this section gives a linear combination of a,b.
Its product with alpha is zero because a mixed H1 tensor class multiplied
by a divisor from either curve vanishes. These intersections are transverse:
in the chart mu=1, the two relevant local equations are f=0 and lambda=0.

The exceptional summands are orthogonal to q*H4(X), their pairing is
nondegenerate, and q has degree one. Consequently

    q*J(alpha)=i_*pi*alpha  for alpha in M.

Self-intersection and the projective-bundle formula now give, for alpha,beta
in M,

    integral_X J(alpha) J(beta)
      = integral_D pi*(alpha beta) c1(N_(D/Xtilde))
      = -d integral_B alpha beta.                       (1)

The mixed pairing on B is nondegenerate, so J is injective on M.
Also J(alpha)h²=integral_B alpha(a+b)=0. Since H6(X,Q) is generated
by h³ by weak Lefschetz and duality, J(alpha) is primitive.

This is a rational cohomology statement proved with actual correspondences.
It is not an equality of Chow endomorphisms, nor a claim that every Hodge
class of X lies in this cylinder image. The underlying algebraic cycle
pushforward is defined for divisors, so algebraic inputs give algebraic outputs.

### Application to the actual degree-896 construction

Use the smooth native octic curves

    C_s: x0^8+x1^8-x2^8+s x0^4 x1^4=0,
    C_t: x3^8+x4^8-x5^8+t x3^4 x4^4=0.

The the preceding construction base and its actual elliptic isogeny alpha:E_s->E_t have
degree six and the specified origin rigidification. The two actual maps
f_s:C_s->E_s and f_t:C_t->E_t have degree sixteen. The effective divisor

    Z={(p,q): alpha f_s(p)=f_t(q)} on C_s x C_t

is the pullback of the elliptic origin under a surjective morphism.
Thus Z²=0. Its projection degrees to C_s,C_t are respectively16,96.
Choose the actual parameter-independent points p_s=p_t=[1:0:1], and put

    A={p_s} x C_t, B=C_s x {p_t},
    gamma=[Z]-96[A]-16[B].

This is an integral divisor class with zero two factor components and

    gamma²=-2*96*16=-3072.

Let S_Z be the exact ruled image already given by saturated equations in
the preceding construction, and let K_s,K_t be the cones joining p_s to C_t and C_s to p_t.
Their actual ideals are respectively

    (x1,x0-x2,g_t(x3,x4,x5)),
    (x4,x3-x5,f_s(x0,x1,x2)).

Each cone has degree eight. Proper pushforward along the cylinder sends
Z to S_Z with multiplicity one on each component: away from the coordinate
planes, the target recovers the pair of source points. Therefore the explicit
signed integral cycle

    Xi = [S_Z]-96[K_s]-16[K_t]

has degree896-96*8-16*8=0, primitive class J(gamma), and by (1)

    [Xi]² = 24576 > 0.                                 (2)

This proves a nonzero algebraic primitive class for the actual moving
construction on its retained smooth base. It does not assert that S_Z itself
has this primitive part: the individual cone classes need not be multiples
of h². Nor does it identify Xi or its finite-group projections with the two
specified old rational classes. That sharper comparison remains the successor
test; known relative existence is retained.


## Appendix E. Projector and flat relative construction

### The two actual cones are linear sections

Write f_s=x0⁸+x1⁸−x2⁸+s x0⁴x1⁴, g_t=x3⁸+x4⁸−x5⁸+t x3⁴x4⁴, F=f_s+g_t.
The particular cones used in the preceding construction satisfy literal global ideal equalities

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

### Literal central differential and balanced character components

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
construction of §1.2–1.3 of the companion.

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

### The inherited finite projector retains exactly half the graph pairing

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
defines the specified rank24 sector. It is not an invented support filter.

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

These are the four Hodge characters supporting the specified rational classes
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

### A constructive basis for the known two-dimensional Hodge plane

The actual cycle

    Z=e[S_D],      Z'=rho_q*Z                            (4)

is explicitly specified by the the preceding construction saturated graph-and-join equations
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

By the exact the preceding construction branch identification, this branch is the native k=1
germ. At the origin the rational Hodge part of the rank24 sector is exactly
span_Q(A,B,C,D). the preceding construction proves that precisely

    V1=span_Q(A+C−D, B+C+D)

inside that space remains Hodge along this germ. Therefore the flat classes
of Z,Z' lie in V1, and their independence proves that they span V1.
This gives an explicit cycle-family basis of the previously specified Hodge
plane. It improves existence and unprojected nonvanishing to an actual
nonzero original-sector construction.

The companion §2.2 computes the individual coefficients by calibrated mixed pairings.


## Appendix F. Calibrated graph contraction

This derivation concerns the actual the preceding construction ruled image and the preceding construction
rational marking. Put zeta=exp(pi*i/4), omega=zeta+zeta³, and choose the
old complete-intersection parameter a with a²=omega. On the elliptic quotient
cover choose c=1+i at the origin. Other common c sheets are treated explicitly
below. The smooth retained the preceding construction isogeny component has central map
alpha=phi-[2], phi²=[-2], with differential omega-2.

Write v1=A+C-D and v2=B+C+D. The exact conclusion is

    Z=e[S_D]=-8v1+8v2,   Z'=rho_q^*Z=-8v1-8v2,
    v1=-(Z+Z')/16,      v2=(Z-Z')/16.                 (1)

These identities hold for the flat marked cohomology classes on the retained
smooth branch. They give rational cycle representatives by actual polynomial
ideals and rational coefficients. They assert no equality to unspecified Chow
representatives of v1,v2, no general Hodge conjecture and no minimal denominator.

### 1. Pulling the specified geometric representative through the cylinder

At the central fibre C:z⁸=x⁸+y⁸, use the actual degree-eight quotient

    h:C -> B,  v=z²/(xy), W=x⁴/y⁴-y⁴/x⁴, B:W²=v⁸-4.

The old class A is e of the complete intersection

    x2²=a x0 x3, x5²=a x1 x4,
    x0⁴+x3⁴+i(x1⁴+x4⁴)=0.                           (2)

Use the resolved cylinder of the preceding construction, with coordinates [lambda p:mu q]
and projection pi to C×C. On y=y'=1 set X=x⁴ and U=(x')⁴. The first two
equations of (2) determine the unique nonzero ratio lambda/mu and give
v v'=a²=omega. The remaining horizontal equation gives

    U=(1+iX)/(X+i),
    U+1/U=4/(X+1/X),
    U-1/U=2i(X-1/X)/(X+1/X).

Consequently the adjoint divisor is, on this dense open,

    (h×h)^* Gamma_tau,   tau(v,W)=(omega/v,2iW/v⁴).   (3)

The discarded component has a zero source coordinate. The horizontal solution
has multiplicity one: the ratio is unique, the remaining equation is linear
in U with nonzero generic coefficient, and the fourth-root extensions are
étale on this open. The rational map tau preserves B, has square the
hyperelliptic involution and extends to an automorphism of the smooth curve.

Boundary terms do not need guessed multiplicities. Delete finitely many points
from each C, including zero coordinates and the intersections of (2) with the
two blowup centers. Over the resulting product, the blowup is an isomorphism
along the intersection and neither endpoint lambda=0 or mu=0 occurs. Chow
localization shows that the difference between the global adjoint divisor and
the closure of (3) is supported on vertical/horizontal factor divisors.
Every such divisor has zero H¹(C) tensor H¹(C) component. Thus (3) identifies
the actual mixed adjoint class, including the needed exceptional qualification.
This is a proper-intersection and localization argument, not an assumption
that dense equations determine an arbitrary global intersection cycle.

### 2. The exact elliptic contraction

The degree-two quotient k:B->E has

    k*eta=beta0-c beta1,  beta0=v²dv/W, beta1=dv/W.

Its deck involution is (v,W)->(c/v,c²W/v⁴). The invariant and anti-invariant
lines are beta0-c beta1 and beta0+c beta1. Therefore k_* on the first line
multiplies by2, and annihilates the second. Literal differentiation of (3) gives

    tau*beta0=-i omega beta1,   tau*beta1=i omega beta0/2.

The actual source actions rho_q:z->zeta z and rho_x:x->zeta x induce

    rho_q* = diag(-i,i),  rho_x* = diag(zeta,zeta³)

on this ordered differential basis. Pullback of (2) by these actions gives
A,B,C,D in the precise old order. Multiplying these actual matrices and applying
k_* gives the four elliptic contraction multipliers

    k_* tau_A* k*=omega,  k_* tau_B* k*=-omega,
    k_* tau_C* k*=0,      k_* tau_D* k*=2.             (4)

The middle genus-three differential is orthogonal to k*H¹(E). On its two
relevant character lines, the tau matrices are off-diagonal. Thus the only
terms pairing with the mixed graph are exactly the four characters retained
by e. This verifies compatibility with the actual projector; it does not
replace e by an invented support condition.

### 3. Oriented graph degrees fix the marking

For a central CM endomorphism alpha=m+n phi, put N=m²+2n² and lambda=m+n omega.
Let gamma be the mixed part of (f×f)^*Gamma_alpha, f=k h. Restricting this
Cartier divisor to a graph tau_j computes the degree of k tau_j-alpha k.
Polarization gives

    degree(k tau_j-alpha k)=2+2N-Tr_CM(conjugate(lambda) kappa_j).

Subtracting the two factor components leaves minus that trace. Pullback by
h×h multiplies intersection by64. Projection formula for the proper cylinder
then gives the actual geometric pairings

    (J gamma,A_j)=-64 Tr_CM(conjugate(lambda) kappa_j). (5)

Here Tr_CM is the rank-two trace, not the degree-four trace of Q(zeta8).
This degree argument fixes graph sign and variance directly. The sign of a
chosen complex symplectic graph vector in a norm-only calculation is not used.
The class eJ gamma is a rational Hodge class in the actual specified rank24
sector. the preceding construction proves that its entire rational Hodge part at the origin is
span_Q(A,B,C,D). Thus the four pairings determine the whole class, rather than
only an orthogonal projection. Since A,B,C,D have Gram32 I4, equations (4)-(5) yield

    coordinates(e J gamma)=(-8n,8n,0,-8m).            (6)

Independently, its square is 2048(m²+2n²), agreeing with the cylinder/projector
calculation. This norm is a check on (6), not the evidence selecting its signs.
For m=-2,n=1, the result is (-8,8,0,16), which proves (1) on the central fibre.

For c=i^j(1+i), j=0,1,2,3, the four general coordinate vectors are respectively

    (-8n, 8n,    0,-8m), (-8n,-8n, 8m,   0),
    ( 8n,-8n,    0, 8m), ( 8n, 8n,-8m,   0).

They rotate by rho_q. For the actual moving alpha all four lie in V1. This
explicitly retains the sheet choice; it neither declares the individual cycles
sheet-independent nor mistakes CM of an unrelated elliptic curve for this map.

### 4. Equations for each prescribed class and for their rational span

the preceding construction already supplies the two native plane-octic equations, the explicit
homogeneous isogeny graph equations and the saturation denominators defining
S_D, with containment, dimension, generic multiplicity one and the retained
smooth base. the preceding construction proves that the two cones are linear sections and
vanish under e. It also proves flat continuation of these algebraic cycles.
Equality of their flat classes at the origin therefore proves (1) on the
connected retained smooth branch, using the chosen marking there.

The construction for delta=p v1+q v2, p,q rational, is exact:

    delta = ((q-p)/16) Z - ((p+q)/16) Z'.             (7)

Let G be the 512 tuples (B,D,Q,H) mod8 with 2(Q+H)-B-D=0. Each g acts by
x_j -> zeta^(w_j) x_j, w=(0,0,Q,B,D,H). If I_D is the actual saturated ideal
of S_D, use the translated ideals g*I_D and rho_q^k g*I_D, k=1,2,3, with
respective coefficients

    (q-p)/16384, -(p+q)/16384,
    -(q-p)/16384, (p+q)/16384.

This is a finite list of actual ideal specifications. Zero coefficients may
be omitted and identical ideals combined. Saturation and coordinate pullback
commute under an automorphism, so containment and dimensions persist; coefficients
are cycle coefficients and do not assert that a nonreduced scheme has been
silently replaced by its reduction. The primitive marked class is exactly (7).
The denominator bound16384 applies to each of the two basis targets; arbitrary
rational inputs retain their own denominators. No minimality is claimed.

Thus this is a constructive inverse on the specified marked rational plane
and retained family. It improves the known relative existence result by giving
its exact equations-and-coefficients recipe. It is not an inverse on arbitrary
Hodge classes, a full ambient integral basis, or an unrestricted inverse through
singular fibres. The older degree64 resolved inverse and its exceptional
corrections remain separate from this direct cylinder pushforward.

### Source mechanisms

Source mechanisms: Stacks Project [correspondences and projection formula](https://stacks.math.columbia.edu/tag/0FFZ),
[proper intersections](https://stacks.math.columbia.edu/tag/0AZL), and
[localization for an open](https://stacks.math.columbia.edu/tag/0B5Z).
The trace calculation also follows directly from the polarized degree of the
difference of the two actual curve maps, as derived in §3. No source supplied
the new literal CI-to-curve identification or its marked coefficients.

## Appendix G. Actual deck and arithmetic cycle descent

The receiver is the ruled surface (M4) on the chosen smooth marked branch. Write
zeta=exp(2pi i/8), i=zeta², omega=zeta+zeta³ and
v1=A+C-D, v2=B+C+D. The solved equalities remain

    E=e[S]=-8v1+8v2, R=rho_s^*E=-8v1-8v2,
    V1cycle=-(E+R)/16, V2cycle=(E-R)/16.

Here `V1cycle,V2cycle` denote the literal rational algebraic cycle recipes,
whose cohomology classes are v1,v2. Distinguish cycles from their classes.

### 1. Actual ambient periods of the whole plane

Use the signed central fourfold, the oriented Pham cycles and residue
normalization reconstructed in the preceding construction `ambient-pham-and-descent-proof-v1.md`.
Its all-plus transport is z2=eta*x2,z5=eta*x5, eta²=zeta. Write M for the
specified central `initial_residue_columns`; its four columns correspond
to A,B,C,D and its source-volume convention is opposite to the signed-source
volume. Exactly four characters occur. For each such alpha and phase
h=(h1,...,h5), the actual normalized period of its M coefficient is

    M_alpha * C_alpha * zeta^(-(alpha2+alpha5)/2)
      * product_{j=0}^5(1-zeta^(-alpha_j))
      * zeta^(sum_{j=1}^5 h_j alpha_j) / (2 i 8^6).

Here C_alpha is 4sqrt2 for multiset (1,1,5,5,6,6), and 2sqrt2 for
(3,3,7,7,2,2). These constants come from duplication and reflection of the
six Gamma factors, not from a fitted lattice. To compare signs and factors:
the preceding construction uses source Q=-P/4 and coefficient P/(i*8^7); here Q_source=-M,
so P=4M gives precisely the displayed formula. Reversing every orientation
would change all periods' signs, without altering the lattice conclusion.

The exact adapter evaluates the original M and all 8^5 affine phases. These
produce eight distinct character patterns. Its output records each actual
phase representative and every period. The Z-span of the column vectors of
the A,B,C,D period matrix is (1/8)Z^4. Restriction by the actual rows
(1,0,1,-1),(0,1,1,1) gives (1/8)Z^2 for (v1,v2).

This is a full integral test, not merely a necessary algebraic intersection
test. Degtyarev–Shimada, published Section2, exact sequence(2.1) and Theorem2.1,
identify affine homology as generated by the integral Pham translates and its
image as the kernel of the map to H2 of the smooth hyperplane section. By
Lefschetz H2 of that threefold is Z; its generator measures the degree of a
middle cycle. The actual plane

    x2=x0, x5=x3, x4=eta*x1

has degree one and therefore complements the affine image. Its complete-
intersection residue support has alpha0+alpha2=8; none of the four characters
of M or their complements has this property. The primitive plane pairing with
A,B,C,D is zero. Thus the recorded Pham periods together with this zero plane
column test every integral middle cycle. H4 is torsion free (Lefschetz and
universal coefficients), so integral evaluation on all these cycles is
equivalent to membership in integral cohomology.

Consequently

    span_Q(A,B,C,D) intersect H^4(X,Z) = 8Z A + 8Z B + 8Z C + 8Z D,
    V1 intersect H^4(X,Z) = 8Z v1 + 8Z v2.                       (1)

The latter Gram matrix is 6144 I2, because the inherited Gram on v1,v2 is
96 I2. The existing moving E,R have coefficient columns (-1,1),(-1,-1) in
this integral basis. Their lattice has Smith factors 1,2 and index2. The old
Smith8,16 computation remains correct for its different reference lattice
Zv1+Zv2; it did not supply (1).

Integral local systems and the already proved flat continuation of the two
actual cycle classes carry (1) along the same retained marked smooth branch.
No singular transport or unmarked monodromy identification is being added.

For delta=p v1+q v2, a common rational coefficient denominator N of **any**
algebraic cycle representative must make N delta integral. Hence

    lcm(denominator(p/8), denominator(q/8)) divides N.          (2)

In particular neither v1 nor v2 has an integral-cycle representative, and
8 divides every common denominator for one of them. The existing actual
recipe gives denominator at most16384 for each named basis target, and at
most2048 for 8v1 or8v2. We do not identify these upper bounds as optimal or
assert integral Chow representatives of every integral Betti class.

### 2. The hidden relation in the actual cover

Set D=ell²-3, A=ell²+12ell+9, M=(ell-3)(2ell+3), L=lambda²=-2A/D,
and let u,ut be the exact the preceding construction rational functions. Literal factorization
of those pinned rational functions gives

    d_s^8 = -D^4/[4(ell+1)^3 M],
    d_t^8 = -A^4/[4(ell+1) M^3],
    d_t^8 = L^4 d_s^24 ((ell+1)/D)^8.                          (3)

The original Kummer equations therefore split into eight components over
Q(zeta)(ell), distinguished by

    d_t = xi lambda d_s^3 (ell+1)/D,  xi^8=1.

At ell0=-1-omega, lambda0=omega-2, d_s=d_t and d_s²=1+i, substitution gives
xi=zeta, **not an unspecified independent sheet**. This selects the retained
component by the actual origin rigidification. The all-eight component list
alone does not identify the marked class on any other component.

Let q=d_s^4 and define the smaller native branch field

    F=Q(ell,q),  q²=4/(u²-1),
    s=u*q, t=ut*R0*q,
    R0=L²(ell+1)/(4M).

Equation(3) gives d_t^4=R0*q on the retained component. We are descending over
this parameter branch, not removing ell or the native q branch. At the origin
q0=2i; the expression F=Q(ell,s/u) is only a generic field description, and is
not used as a chart at u=0.

Over Q(zeta)(ell), adjoining d_s has degree8: the valuation of its eighth power
at ell=3 is -1. Lambda adds degree2: its square has a simple zero at a root
of A, where the d_s cover is unramified, so it is not a square in that extension.
These valuations work over algebraically closed constants, also showing the
covers have no unintended constant subextension. The retained component has
degree16. Over F(zeta), it has degree8 and deck group C4 x C2. Its actions are

    d_s -> i^a d_s, lambda -> (-1)^epsilon lambda,
    d_t -> i^b d_t,  b=3a+2epsilon mod4.                       (4)

The nominal 32 actions on three independent roots form a torsor action on the
union of components; precisely the eight in(4) preserve the retained component.

### 3. Equivariance of literal ideals, including saturation

Use the actual native quotient coordinates from the pinned seed:

    T=d*y*z²,
    X=2x²(2x⁴+(s+d⁴)y⁴),
    Y=4x(z⁴+d²x²y²)(2x⁴+(s+d⁴)y⁴).

If sigma sends d to i^a d and g sends z to zeta^(-a)z, literal polynomial
substitution gives

    g(T,X,Y)=((-1)^a sigma(T), sigma(X), (-1)^a sigma(Y)).

This is a weighted projective scalar, so f_{i^a d}=f_d rho_z^(-a), as actual
curve maps. The sign is checked on Y; the opposite phase fails.

The seed graph has the two pinned homogeneous equations

    Fx=(lambda² Xt+r Tt²) Dx(Xs,Ts)-Tt² Nx(Xs,Ts),
    Fy=lambda³ Yt Ts³ Dy(Xs,Ts)-Tt³ Ys Ny(Xs,Ts),

and saturation denominator H=Ts*Tt*Dx*Dy. The checker uses the **actual**
Nx,Dx,Ny,Dy coefficient lists from the preceding construction. For any nominal a,b,epsilon,
let g act by rho_s^(-a) rho_t^(-b-2epsilon). Then exactly

    g(Fx)=sigma(Fx),
    g(Fy)=(-1)^(a+b+epsilon) sigma(Fy),
    g(H) =(-1)^(a+b+epsilon) sigma(H).

The plane-octic equations are fixed. These invertible substitutions therefore
identify the saturated ideals, not just their dense zero sets. Projective
closure and direct ruled-image construction commute with them. All32 cases
are checked. On the retained component the pullback reduces, modulo the
rho_t^4 symmetry of the actual quotient, to

    S^sigma = (rho_s^(-a) rho_t^a)^* S.                        (5)

No expanded Groebner basis or component decomposition is required for this
ideal equality. The full finite ideal specifications remain literal inputs.

### 4. Descent of actual rational cycles and the two arithmetic characters

Let G consist of the actual512 diagonal phases (B,D,Q,H) with
2(Q+H)-B-D=0 mod8, and write

    e=(1/1024) sum_{g in G} g^* (1-rho_s^{2*}).

The phase in(5) lies in G. Thus E=e[S] and R=rho_s^*E are invariant as
**rational cycles**, not merely as cohomology classes, under the entire
retained deck group. They descend to F(zeta).

The residual arithmetic actions sigma_k(zeta)=zeta^k, k=1,3,5,7, can be taken
to fix ell,d_s,lambda. The retained relation then sends d_t to
 i^((k-1)/2)d_t. The native ideal calculation above supplies

    S^sigma_k = rho_t^(-(k-1)/2)* S.

Arithmetic conjugation also sends a diagonal phase g to g^k. It preserves e:
G is stable under odd multiplication, and rho_s^4 belongs to G. Moreover
 e rho_t=e rho_s and e rho_s²=-e. These are literal equalities of the finite
rational correspondence sums. Therefore, on the rational cycles V1cycle,V2cycle,

    sigma3: (-V1cycle, +V2cycle),
    sigma5: (-V1cycle, -V2cycle),
    sigma7: (+V1cycle, -V2cycle).                              (6)

The finite program separately reconstructs all2048 ideal terms for each basis
recipe and verifies every deck invariance and every character in(6) by exact
coefficient/phase dictionaries. This verifies the action before class passage
and avoids treating the four common central c sheets as arithmetic conjugates.

Galois-stable finite orbit supports descend (Stacks tag038B); in characteristic
zero their reduced structures remain reduced after these finite separable
extensions. Decomposing an invariant rational cycle into Galois orbits therefore
descends it without increasing coefficient denominators: the integral orbit
sum is the base change of an integral cycle downstairs. Alternatively, proper/
flat base change (Stacks02RF) gives the transfer formula and rational descent.
The support-orbit argument is what preserves the stronger coefficient bound.
It does not assert that an individual seed surface descends.

Consequently the explicit recipe for v1 descends to F(sqrt2), and that for v2
to F(sqrt(-2)). The common coefficient bound16384 survives descent. Both
nonzero coordinates are carried over F(zeta). There is no nonzero F-fixed
class in this **specified two-dimensional span under this geometric
conjugation action**, since sigma5 acts as -I. This is not an assertion about
all Chow groups, arbitrary fibres or unrelated Hodge classes.

### Domain and unresolved extensions

The formulas apply to the branch and exclusions of companion §1.1.
The sharp central coefficient bound8 follows from the actual integral witnesses;
the moving bound128 is an upper bound. Optimal moving denominators and extension
of those central integral cycles remain open, as do singular specialization and
the separate inverse-correspondence exceptional-cycle corrections. The direct
surface pushforward does not supply those inverse corrections.

## Appendix H. Central projected comparison

### Separate comparison with the specified regular24 chart

Let σ interchange x1 and x3. It preserves the signed F and has determinant
−1 on Ω. The full primitive source polynomial of σ* S is therefore
\(-Q_S(x_0,x_3,x_2,x_1,x_4,x_5)\). The specified regular residue
frame uses \(\Omega_{old}=-\Omega_{source}\), as explicitly recorded in
the initial residue-coordinate convention printed in Appendix A; its polynomial is consequently
\(+Q_S(x_0,x_3,x_2,x_1,x_4,x_5)\).

Apply the actual rational family projector e defined by the specified ANN
character condition. Exactly four of the eight terms remain in the specified
24-character frame. Computing all24 entries and solving against
`special_cycles()['initial_residue_columns']` gives

\[
 \boxed{e(\sigma^*[S])=4A},\qquad
 (e(\sigma^*[S]))^2=16\cdot32=512.
\]

The coordinates in the specified basis (A,B,C,D) are (4,0,0,0).
The four complementary terms remain nonzero and are retained in the
receipt. Omitting the permutation determinant gives −4A with the same
square512: a square would not certify this marking. The conclusion is
about this rational e-projection of the permuted S. It is not an rank24
identification for the entire unpermuted S or for the moving Xi family.

