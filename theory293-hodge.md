# Theory293 — a smooth exceptional fibre with an exhausted rational e-Hodge sector

Baseline `1b1ef28e29de58fc6d965c86274361dd31107352` (Theory292); receiver-local
mathematical proof and exact computational companion, submitted for main-agent
adjudication. `automatic_promotions=0`. The inherited rank24 rational e-sector,
actual rank2 cycle plane L, smooth-projective residue theorem and native
complete-intersection formula are inputs, not silently strengthened claims.

The outcome at T=0 is positive: the rational e-Hodge space has rank4, and four
actual signed rational cycles have Gram matrix 32 I4. The two new classes are
orthogonal to L. Every non-L marked rational Hodge class leaves type (2,2) at
first order along the original one-parameter family. Thus T=0 is an exhausted
special-fibre success, not a new generic flat-cycle family.

## 1. A genuinely regular residue chart at the smooth Fermat fibre

Write

    F_T = x0^8+x1^8+x3^8+x4^8-x2^8-x5^8
          +T(x0^4*x1^4-x3^4*x4^4).

At T=0 the six partials are 8 epsilon_j x_j^7, with signs
epsilon=(1,1,-1,1,1,-1). Their common affine zero is the origin, so X_0 is
smooth projective. Its Jacobian ring is C[x0,...,x5]/(x0^7,...,x5^7).

The e-selected primitive characters, in coordinate order x0,...,x5, are

    alpha=(u,v,2n,-n,-n,2n) mod8,
    1<=u,v<=7, n in {1,3,5,7}, sum(alpha)=0 mod8,              (1)

where each displayed residue is represented in {1,...,7}. There are exactly
24. Set k(alpha)=sum(alpha)/8 and

    c_alpha(T)=Res(x^(alpha-1) Omega_inherited/F_T^k(alpha)).   (2)

Order these by increasing k and lexicographic alpha. There are 6,12,6 entries
at k=2,3,4. At0 the monomials are a Jacobian basis, so the smooth residue
theorem makes (2) a basis; by holomorphic Nakayama it is a local frame. Its
first6 columns span F3, first18 span F2, all24 span F1. No evaluation of the
Theory290/292 T-denominator basis at0 occurs.

For an exact overlap certificate, let b be that old row frame, M its actual
connection, and compute each c-column by its inherited polynomial reduction:

    c=b P,  det P=2^18/T^18,
    N=P^-1(M P+P'),  M P+P'=P N.                             (3)

Every entry of N has denominator a nonzero rational multiple of T²-4 (or
1). Thus N is holomorphic at0. Both P and N, and their exact identity, are
frozen in `theory293-hodge.json`; P's pole is a chart-change phenomenon, not
a geometric singularity. Because det P has no other zero and (2) is regular
at0, this frame in fact covers the whole smooth T-base, not just a disk.

An independent reconstruction of N(0) does not use P or M. Differentiating
(2) multiplies its numerator by -k(x0^4*x1^4-x3^4*x4^4) and raises the pole
by1. A monomial with exponent r_j>=7 at pole l reduces by

    x^r/F_0^l = (r_j-7)/(8 epsilon_j(l-1))
                 * x^(r-8e_j)/F_0^(l-1)  in cohomology.     (4)

If r_j=7 the coefficient is zero. Repeating (4) gives exactly N(0), entry
by entry. This checks signs of the two negative Fermat coordinates as well
as the regular-chart limit.

## 2. Rational Betti characters, not rational de Rham coefficients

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

## 3. Four actual saturated complete intersections and their e-classes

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

    (e[Z_i],e[Z_j])=-[x0^6*...*x5^6](P_i P_j)/8^7.          (13)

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

## 4. Full contact filtration and exact response jets of the marked classes

In the regular frame a flat class has coordinates y'=-N y. Let R0 select
rows18,...,23 (the pole4/F2 quotient), and set

    R_(j+1)=R_j'-R_j N.                                    (15)

Evaluating AFTER differentiating in the regular chart, the stacked ranks
of R0(0),...,Rj(0) for j=0,1,2,3,4 are

    6,12,14,14,14; complex kernels 18,12,10,10,10.            (16)

Restricting initial data to the complex H22 coordinate subspace gives
kernel dimensions12,6,6,6,6. Exact row/column pivot minors are retained in
the JSON. This reuses the full differential-annihilator construction at a
chart where it is legitimate, rather than substituting T=0 into its old
rational rows. The inherited maximal complex flat F2 subsystem has rank10
and extends through this ordinary connection point. Its fibre lies in
every kernel in (16), so equality of dimensions proves that order2 already
detects that particular complex flat subsystem at0. This special certified
closure is not a general assertion that a finite vanishing jet is flat,
rational, or algebraic.

For the actual four cycle columns Y0=(12)/4, write N=sum N_j T^j and
Y(T)=sum Y_j T^j. The exact recursion is

    Y_(n+1)=-(1/(n+1))*sum_(j=0)^n N_j Y_(n-j).              (17)

The companion freezes all24-by4 Taylor coefficients through degree4.
For Q(T)=R0 Y(T), columns A,B vanish through degree4 (and identically by
their inherited actual flat cycle families). Columns C,D vanish at0 and
have just the following nonzero rows through degree4:

    row20: a²*(3072*T-928*T³)*(zeta³,zeta)+O(T^5),
    row23: a²*(6144*T-2624*T³)*(zeta,zeta³)+O(T^5).           (18)

Rows18,19,21,22 vanish through degree4; all degree2 and degree4 response
coefficients vanish. The first-response two-by-two minor is

    det = 75497472*zeta² != 0.                             (19)

Therefore the tangent kernel on the ENTIRE rational Hodge space (7) is
exactly L_Q=span_Q(A,B). For any fixed rational marked class
v=uA+vB+wC+zD with (w,z)!=0, its F2 quotient has a nonzero linear coefficient.
It is real Betti, so F2 membership is equivalent to type(2,2). On a small
marked disk its Hodge-locus ideal contains T times a holomorphic unit and
all components vanish at0: the ideal is exactly (T). Thus this individual
marked Hodge locus has a reduced isolated germ at0. This claim is local
for each fixed marked class, not a uniform neighbourhood excluding all
other rational Hodge jumps.

The exact reason these producers do not contradict Theory292 is visible
before cohomology:

    rho_0^*F_T-F_T=-2*T*x0^4*x1^4.                          (20)

rho_0 is not an automorphism of the original nonzero-T fibres. In the
two-parameter family F_(s,t)=F_0+s*x0^4*x1^4+t*x3^4*x4^4, the old native
family lies on t=-s, whereas its rho_0 pullback lies on t=s (with source
parameter T=-s). This literal identity is a changed-receiver successor
hint, not a claim that C,D extend along the original line.

## 5. Validation, provenance, guards and successor

The receiver-generated discoveries were the single surviving four-character
orbit, the Fermat-only automorphic producer, the regular-frame replacement
and its response coefficients. Primary/corpus reading followed root's blind
freeze and corroborated the required comparison and CI authority, never
automatically promoted a class.

Source pins:

- Looijenga, `1005.1733v1`, Corollary2.2 (PDF p5) and character/Griffiths
  comparison (PDF p8); fetched read-only from the primary arXiv endpoint,
  SHA256 `ffa20ee655d4665c960e08babb2f7656843755e1c96ad76c16de177dadbed696`.
- Read-only mirror `../poly-assist/sources/arxiv/1812.03964v5/source.tar`,
  SHA256 `d914abad20b8cc5eb58fa736bbfb112556e1818b64b47408f9bf2397d855873e`;
  `intro.tex` lines3–37, SHA256
  `0ee429a8e0e35e562b9358bdd6cde953aca73957023396a6401be119f0083d66`;
  `s4.tex` lines1–44, SHA256
  `b12c67b81796fc049cfb43f52a09485a54988b097cc15c11ac6355022425f856`.
- Read-only mirror `../poly-assist/sources/arxiv/2007.13786/source/gauss.tex`,
  lines163–185, SHA256
  `3d3710c047c820138dbab1cabdd552b8c32cf082f367b4baecc51af1a7c04333`.

Companions: `apoly/theory293_hodge.py`, `tests/test_theory293_hodge.py` and
the complete matrices/polynomials/jet receipt `theory293-hodge.json`.
Controls reject the singular old chart, F2-only rationality, inverse-pair-only
rationality, omitted volume character, generic use of rho0, and invented
paired-plane classes. The proofs are receiver-local plus the named
source-scoped geometric theorems; no Lean kernel verification is claimed.

Unchanged clients/obligations: old marked W and T284/E11 have no new geometric
map and remain excluded; the rank2 very-general theorem and T=2 canonical
limit retain their original guards. No integral cycle lattice saturation,
Chow-generation, full Hodge conjecture or all-fibre theorem follows. At this
fibre the next meaningful targets are the integral lattice inside the newly
exhausted rank4 rational sector, or the two-parameter crossing of its two
actual cycle families. For the original curve, move the special-fibre search
away from T=0 rather than repeatedly looking for a fifth rational e-Hodge
class at this already exhausted point.
