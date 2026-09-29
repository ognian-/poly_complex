# Theory324 — a native mixed relative pair and explicit filtered gauge homotopies

Baseline `2788d9a7daa350fe35cee007c260806c3a6a4238`. This fresh conditioned
native-relative/corpus role began after `theory324-blind-halo.json` was frozen
at SHA256 `45a6361cd862e7c69bd5304fdf7c5a7789d7962d4c2ca5cf564c244ba03acf56`.
The written calculations are receiver-local mathematics; the finite service
provides exact companions, not formal verification or automatic promotion.
Root alone adjudicates atlas/grammar authority. `automatic_promotions=0`.

## 1. Outcome and deliberate change of source

The new source is the algebraic pair `(X,A)=(P1_Q,{0,infinity})`, not a
refiltering, quotient identification, or algebraization of a real costar.
Its relative cohomology has two different degrees and weights:

    H1(X,A;Q)=Q(0),       H2(X,A;Q)=Q(-1).

We construct its rational/complex mixed Hodge cone, a bifiltered strong
deformation retraction to a four-generator finite cone, and a one-parameter
family of explicit bifiltered chain homotopies between Cech gauge choices.
The contractible diagonal pair in the finite model cannot be discarded by
a weight-filtered quasi-isomorphism: its differential is the nontrivial
weight-spectral-sequence differential. This guard is part of the result.

Theory323's obstruction survives unchanged: the old real-costar flux is
nonzero in inherited `Ftilde2`, whereas this algebraic pair also has
`F2 H2=0`. No old-filtered quasi-isomorphism is constructed. In fact the
full old one-flux complex and this new mixed pair have different cohomology
already in degree1. The construction solves a native algebraic pilot, not
the missing algebraization of arbitrary real gauge data.

## 2. Actual algebraic cone on the two standard charts

Use `U0=Spec Q[z]`, `Ui=Spec Q[w]`, `w=1/z`. On the overlap, all functions
are Laurent polynomials in z, and one-forms are Laurent polynomials times
dz. Let `f0[k],fi[k],g[k],a0[k],ai[k],b[k]` denote the usual Cech slots,
and `c0,ci` the two boundary point functions shifted into degree1. Ranges:

    f0[k],a0[k]: k>=0; fi[k]: k<=0; ai[k]: k<=-2;
    g[k],b[k]: any integer k.

The infinity one-form range uses `dw=-z^-2 dz`. We are now using the
ordinary structure sheaf of P1, so the infinity constant `fi[0]` must be
retained. It was excluded from Theory323's compact-support kernel.

The rational algebraic de Rham cone `C=Cone(RGamma(Omega_X)->Q^2)[-1]`
has degrees and differentials

    C0=(f0,fi),
    C1=(g,a0,ai,c0,ci),
    C2=b,
    D(f0,fi)=(fi-f0,df0,dfi,f0(0),fi(infinity)),
    D(g,a0,ai,c0,ci)=ai-a0-dg.                         (1)

Restrictions of positive-degree forms to the reduced points vanish. The
overlap misses A, so g has no boundary restriction. Formula(1) is therefore
the actual morphism of algebraic de Rham complexes, not a cone chosen from
Betti ranks. The minus sign on dg gives `D^2=0`.

Hodge F is the **unshifted form-degree filtration**: a0,ai,b have level1,
and f0,fi,g,c0,ci have level0. The complex-weight filtration is

    W_-2 C=0,
    W_-1 C=Q*c0 + Q*ci,
    W_0 C=C.                                         (2)

This is exactly `W_k Cone[-1]^n=W_k K^n + W_(k+1)L^(n-1)` for the
pure weight-zero complexes of the smooth proper X and A. F is unshifted
on the two summands, unlike the old real-depth Ftilde. A boundary class
in degree1 at complex W-level -1 has cohomological weight0, not weight-1.

For comparison, the kernel sheaf complex is

    Omega_X^bullet(log A)(-A)=[O_X(-2) -> Omega_X^1].   (3)

Both one-form sheaves in (3) equal Omega1 because the log divisor and twist
cancel. On U0 its functions are `z Q[z]`; on Ui they are `z^-1 Q[z^-1]`.
Its degree1 class is the overlap constant g[0], and its degree2 class is
b[-1]. Degreewise exactness of restriction gives a quasi-isomorphism of
(3) to (1), preserving F. But giving (3) the naively induced W from (2)
would set W_-1=0 and is **not** a weight-filtered comparison. The mixed
weight data belongs to the cone enhancement, not just the kernel sheaf.
Ordinary untwisted log forms instead compute Gm: their H1 is Q(-1), not
this compact-support/relative H1=Q(0).

## 3. Literal bifiltered contraction, including its gauge freedom

Let B have generators

    generator     e      c0     ci      v
    degree        0       1      1      2
    F level       0       0      0      1
    complex W     0      -1     -1      0
    d(e)=c0+ci,  d(c0)=d(ci)=d(v)=0.                  (4)

The inclusion is

    I(e)=f0[0]+fi[0], I(c0)=c0, I(ci)=ci, I(v)=b[-1]. (5)

For any rational gauge parameter q define P_q by

    P_q(f0[0])=q e,      P_q(fi[0])=(1-q)e,
    P_q(g[0])=(1-q)c0-q ci,
    P_q(c0)=c0, P_q(ci)=ci, P_q(b[-1])=v,             (6)

and zero on the remaining basis elements. Define a degree-1 homotopy H_q:

    H_q(g[k])=-f0[k]                    if k>0,
    H_q(g[k])=fi[k]                     if k<0,
    H_q(g[0])=-(1-q)f0[0]+q fi[0],
    H_q(b[k])=-a0[k]                    if k>=0,
    H_q(b[k])=ai[k]                     if k<=-2,
    H_q(b[-1])=0,
    H_q=0 on all other slots.                        (7)

All expressions respect their chart ranges. For every Laurent monomial,

    P_q I=id,  P_q D=d P_q,  D I=I d,
    D H_q+H_q D=id-I P_q,
    H_q^2=0,  H_q I=0,  P_q H_q=0.                  (8)

Here is a full basis proof of the less automatic identity in (8).
For g[k], k>0, the two left terms are `g[k]-k a0[k-1]` and
`k a0[k-1]`; for k<0 they are `g[k]+k ai[k-1]` and `-k ai[k-1]`.
At k=0, their sum is `g[0]-(1-q)c0+q ci`, precisely the right side.
For f0[k], k>0, H_q D gives f0[k]; for fi[k], k<0, it gives fi[k].
At f0[0] it gives `(1-q)f0[0]-q fi[0]=f0[0]-q I(e)`;
at fi[0] it gives `-(1-q)f0[0]+q fi[0]=fi[0]-(1-q)I(e)`.
For a0[k], the contribution `H_q(-b[k])=a0[k]` is the identity; for
ai[k], `H_q(b[k])=ai[k]` is the identity. For b[k] other than -1,
D H_q is the identity; at b[-1] both sides are zero. For c0 and ci both
sides are zero. This exhausts the basis. The other identities follow
directly from (5)-(7); at g[0], for example,
`P_q H_q=-(1-q)q e+q(1-q)e=0`.

Every map in (5)-(8) preserves F and W. For H_q, the only nonzero weight-1
inputs are c0,ci and they map to zero. For P_q, g[0] may lower W0 to W-1,
which is allowed for an increasing filtration. No map raises weight.
Thus (8) is a literal **bifiltered** strong deformation retraction, not
only a cohomological identification.

The gauge changes themselves have a filtered chain homotopy. For p,q put

    T_(p,q)(g[0])=(p-q)e, T_(p,q)=0 elsewhere.
    P_q-P_p=d T_(p,q)+T_(p,q) D.                     (9)

On f0[0], the right side is `(q-p)e`; on fi[0] it is `(p-q)e`; on g[0]
it is `(p-q)(c0+ci)`. These are exactly the three differences in (6).
All other slots give zero. T preserves both filtrations and satisfies
`T_(p,r)=T_(p,q)+T_(q,r)`. On cocycles, (9) says that the two representatives
differ by an explicitly displayed boundary. These are algebraic/Cech
splitting gauges for this actual pair, not arbitrary real-carrier or
nonlinear gauge transformations.

## 4. Rational Betti comparison, periods and weight strictness

Topologically use a positively oriented sphere X(C), the two marked points,
and a relative path gamma directed from 0 to infinity. These give an actual
CW structure: vertices 0,infinity, the edge gamma, and the complement open
two-cell. Its attaching loop traverses gamma forwards and backwards, so
the edge has zero incidence with the two-cell. With v0,vi the vertex
cochains, l the edge cochain and s the oriented top cochain, the cellular
relative cone has

    D(v0)=-l+c0, D(vi)=l+ci, D(l)=D(s)=D(c0)=D(ci)=0.

It contracts to B by the literal constant-sector formulas (5)-(8), with
f0[0],fi[0],g[0],b[-1] replaced by v0,vi,l,s. Thus there are constructed
rational chain maps from the actual cellular pair, not only a cohomology
dimension calculation. In the dual-cone
chain convention `Gamma=(gamma,-boundary(gamma))`, c0 evaluates +1 and
ci evaluates -1. Hence `[c0]=-[ci]` is the path-normalized relative
degree1 generator. The constant restriction is the diagonal `(1,1)`;
this constructs the rational relative cone B_B of H0(X), H2(X) and H0(A).

Let v_B integrate to 1 over the positively oriented sphere. The de Rham
generator is the Cech overlap form `v_dR=b[-1]=dz/z`; its sphere period
is the residue period `2*pi*i`. Constants and point restrictions have
period1. Thus the comparison of rational Betti and rational de Rham
structures over C is the explicit chain isomorphism of finite models

    e_B -> e_dR, c0_B -> c0_dR, ci_B -> ci_dR,
    v_B -> (2*pi*i)^(-1) v_dR.                       (10)

This agrees with the actual relative long exact sequence: the quotient
of H0(A) by diagonal H0(X) gives H1, and H2 maps isomorphically to H2(X).
It respects the orientation/normalization of the two geometrically
specified generators. No factor 2*pi*i is claimed rational or replaced
by 1; the finite arithmetic records it symbolically.

The MHC axioms can be checked here without a black-box purity claim for
the full cone. GrW_-1 B consists of the two degree1 point classes with
zero differential, F-level0 and real rational structure, hence type(0,0)
of weight `-1+1=0`. GrW_0 B consists of e in degree0, type(0,0), and v
in degree2, type(1,1) with comparison(10), hence weights0 and2. Their
differentials are zero and thus strictly F-compatible. Cohomology is
finite-dimensional. Equation(8) transports these facts to the full
Laurent cone. Consequently the induced relative MHS has

    H1=Q*[c0], complex W=-1, cohomological W=0, F0=C,F1=0;
    H2=Q*v_B,  complex W= 0, cohomological W=2, F1=C,F2=0. (11)

This is mixed across cohomological degrees; no nontrivial extension inside
a single cohomology group is asserted.

There is an important obstruction to a tempting extra contraction. The
unfiltered cohomology skeleton has one degree1 and one degree2 generator.
With their induced W-levels, `H0(GrW_0 skeleton)=0`. But
`H0(GrW_0 B)=Q*e`. Thus no W-filtered quasi-isomorphism (or zigzag thereof)
can identify B with this cohomology skeleton. Equivalently, contracting
the diagonal boundary pair would send a W-1 degree1 vector to e at W0,
violating filtration preservation. The nonzero weight d1 carries e to
c0+ci. Keeping the diagonal pair is mathematically necessary, not an
implementation preference.

## 5. Exact service, hostility and remaining receiver debt

`apoly/theory324_fold.py` exposes `fixture()`, `receive_packet()`, and
`evidence()` with stdlib exact rational arithmetic. Only the named native
pair, rational Betti/de Rham structures compared over C, unshifted F,
shifted W, retained diagonal pair, and explicit periods are accepted.
Unknown fields, booleans masquerading as integers, rational-only period
labels, old-real algebraization, and erased diagonal pairs are rejected.
The exponent window is1..64 and a canonical rational gauge has numerator
absolute value and denominator at most64. The proof of (8)-(9) is not
window-bound; the service checks finite companions, including hostile
extreme exponents separately in tests. No cache is used.

Hostiles retained: wrong Cech sign; wrong endpoint evaluation; deletion of
the infinity constant; boundary-shifted F instead of unshifted F;
unshifted W instead of the boundary W-1; cohomological/complex-weight
confusion; losing the diagonal pair; replacing the compact-support twist
by ordinary log forms; suppressed transcendental period; a chain SDR
called multiplicative; or a native pilot called algebraization of a real
carrier. The old Ftilde obstruction is not repaired or renamed.

Remaining obligations are precise. Constructing a mixed Hodge complex
from **given** algebraic pair data is now explicit in this pilot. Producing
that data functorially from a real-costar complex, or transporting its
inherited gauge/filtration structure, remains missing and is obstructed
for the old named flux. Multiplicative DGA/AW compatibility, arbitrary
geometric gauge homotopies and any native categorical-Kahler arrow are
not claimed. No standing benchmark is discharged by (11).

The fresh exact-source/orthogonal packet in
`theory324-corpus-comparison.md/json` independently challenges the cone
conventions and the actual local Kodaira geometry. Its uniform-isolation
obstruction is a different mathematical family, not another training
example for this relative-cone construction.
