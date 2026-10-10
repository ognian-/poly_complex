# The actual ruled fibre square: Chow, push–pull and ramification

This private independent reconstruction refines only the existing
local-ruled-divisor-cycle-comparison subtest. The skeptical scope was
frozen in skeptical-ruled-divisor-square-goal-v1.json. It is not a root
admission, native map, filtered-period comparison or standing Hodge
result. No Source/backend/index, query, owner, cache or global write is
used. Existing parent tests and all retained flat-line guards remain.

## Actual algebraic map and the line convention

Take precisely the algebraized degree-one line L over the retained
elliptic curve E, with the holomorphic factors and chosen divisor
p_ell in the pinned compact-carrier proof. The source is the space of
lines S=P_lines(O_E plus L). In a local trivialization a point is
[u:v], with u in the trivial summand and v in L. The target is
S'=P_lines(O_E plus L^2). Define

\[
 F:[u:v]\longmapsto[u^2:v^2]
\]

over the identity on E. Scaling [u:v] by t scales both output components
by t^2, so this is projectively well-defined. On an overlap with
v_j=g_{ij}v_i, the target component is multiplied by g_{ij}^2,
exactly the transition of L^2. The two coordinates cannot vanish
simultaneously. Thus this is an actual global algebraic morphism on
the named carriers, rather than a rational map or only an analytic
period witness.

In the finite chart w=v/u, its target coordinate is W=w^2.
In the infinity chart t=u/v, T=t^2. Both target charts have inverse
image their corresponding source charts. Over any affine base chart,
the ring extension A[W] into A[w], W=w^2, is free of rank two with
basis (1,w); the infinity chart is the same construction. Hence F is
finite flat of degree two, in characteristic zero. Its restrictions
to the zero and infinity sections are the identity on E.

Let O_S(-1) be the tautological line and
xi=c1(O_S(1)). Restricting the quadratic construction to each
tautological line identifies F^*O_S'(-1) with O_S(-2). Consequently
F^*xi'=2xi. All base line classes pull back unchanged. The same
convention gives xi|D0=0 and xi|D_infinity=-c1(L); changing to quotient
projectivization would change the displayed signs and cannot be done
silently.

The actual Hermitian source norm is rho=H|v|^2. Use H^2 for L^2;
then rho'=rho^2, the radius satisfies r'=r^2, and the logarithmic
radius is s'=2s. On the retained unit circles the phase is doubled,
so the marked central generator maps to its square. The normalized
connections satisfy F^*alpha'=2alpha, with
dalpha=-omega0 and dalpha'=-2omega0. This is compatible with the
pinned positive associated-line Chern convention, not a sign reversal.
The infinity coordinate uses the dual line and reciprocal Hermitian
norm; its normal degree is negative. Reciprocal charts are not a
global symmetry interchanging the two sections of the same L, since
L and its dual have unequal degrees. The genuine deck involution is
[u:v] -> [u:-v], and on the unit source circle it is c -> c+1/2.

## Full Chow ring; no collapse of Pic0

Write A=CH^*(E)=Z plus Pic(E) in degrees zero and one, with products
of degree-one base classes zero. Let l=c1(L) in CH^1(E)=Pic(E),
and eta=pi^*l. This eta retains the actual algebraic line, not just
its scalar numerical degree. In particular Pic(E) is not generated
by l: degree gives an exact sequence with kernel Pic0(E), whose
elements must be retained.

The rank-two projective-bundle decomposition is

\[
 CH^k(S)=\pi^*CH^k(E)\ \oplus\
       \xi\,\pi^*CH^{k-1}(E).
\]

For this split bundle it also follows directly from localization:
the complement of the infinity section is Tot(L), whose Chow groups
are the base groups by vector-bundle homotopy invariance. The infinity
section contributes xi times a base class. Uniqueness follows by
pushing to E, because pi_*xi=1 and pi_*pi^*=0 in the relevant
degree, and then pulling the remaining base class back to the zero
section. Thus

\[
 CH^0(S)=Z,\quad CH^1(S)=Z\,\xi\oplus Pic(E),\quad
 CH^2(S)=\xi\,\pi^*Pic(E).
\]

The projection of the tautological line to O_E is a section of
O_S(1), whose zero divisor is the infinity section. Projection to L
is a section of O_S(1) tensor pi^*L, whose zero divisor is the zero
section. Therefore these are actual effective Cartier divisors:

\[
 D_\infty=\xi,\qquad D_0=\xi+\eta.
\]

They are disjoint. Their zero intersection gives the exact full-Chow
relation xi(xi+eta)=0, and consequently

\[
 CH^*(S)=CH^*(E)[\xi]/(\xi^2+\xi\eta).
\]

For the target the same proof gives

\[
 CH^*(S')=CH^*(E)[\xi']/(\xi'^2+2\xi'\eta'),\qquad
 D_\infty'=\xi',\quad D_0'=\xi'+2\eta',
\]

where eta'=pi'^*l, retaining the same l rather than replacing it by
a different degree-one divisor.

At the numerical integral level eta is a fibre class of degree-one
base divisor. The source intersection matrix in order (xi,eta) is
((-1,1),(1,0)); the target matrix in order (xi',eta') is
((-2,1),(1,0)). Thus the source section squares are minus one and
plus one, and target section squares minus two and plus two.
These two numerical generators do not describe full CH^1 or CH^2.
For any nonzero D in Pic0(E), pi^*D is nonzero in CH^1(S):
zero-section pullback recovers D. Nevertheless its integral Betti
first Chern class is zero.

## Exact divisor pullback and pushforward

In the finite chart the target zero equation is W=0 and its pullback
is w^2=0. The infinity chart gives the same multiplicity two. Thus,
as Cartier divisors, not just numerical classes,

\[
 F^*D_0'=2D_0,\quad F^*D_\infty'=2D_\infty,\quad
 F^*\xi'=2\xi,\quad F^*\pi'^*D=\pi^*D
\]

for every D in Pic(E). The last equality is multiplicity one in the
base direction; pulling back a base fibre is not doubling it.

The restrictions to the two sections have degree one, whereas the
map on each base fibre is the degree-two square of P1. Proper cycle
pushforward consequently gives

\[
 F_*D_0=D_0',\quad F_*D_\infty=D_\infty',\quad
 F_*\xi=\xi',\quad F_*\pi^*D=2\pi'^*D.
\]

For codimension-two classes the infinity-section description gives
F_*(xi pi^*D)=xi' pi'^*D. In degree zero, F_*1=2.
These formulas also agree by the projection formula. They establish
F_*F^*=2 on every Chow group of S'. They give F^*F_*=2 on every
Chow group of S in this particular split situation as well: the
deck involution fixes the base and tautological classes, and acts
trivially on the full projective-bundle decomposition.

At the numerical lattice level the pullback matrix is diag(2,1)
and the pushforward matrix diag(1,2). The identity
M^t Q_source M=2 Q_target independently checks degree, orientation
and intersection multiplicities. These are algebraic cycle/Gysin
formulas; they are not a normalized-Haar conditional expectation
or a native marked chain adapter.

Pic0 makes integral non-invertibility concrete. The retained
p_ell is a nonzero two-torsion point, so
P=O_E(p_ell-0) is a nontrivial two-torsion line in Pic0(E).
Its pullback pi^*P is nonzero in source CH^1, while

\[
 F_*\pi^*P=2\pi'^*P=0,\qquad F^*\pi'^*P=\pi^*P\ne0.
\]

The identity push-pull=2 therefore cannot be divided by two to
recover integral flat choices. Tensoring with Q kills this torsion
example but does not kill all non-torsion Pic0 classes; the numerical
or Betti class forgets Pic0 more extensively. This is not a proof
that the specific Nielsen discrepancy equals P, nor that P equals
the deck-sign line.

## Ramification and canonical class

In the finite chart the vertical derivative is 2w; in the infinity
chart it is 2t. The base derivative is the identity. Hence the
ramification divisor is precisely
R=D0+D_infinity=2xi+eta, with simple multiplicity on each section
and no additional component. The target branch divisor is
D0'+D_infinity', whose pullback is 2R.

For the line convention the relative tangent is
Hom(O(-1), pi^*(O plus L)/O(-1)).
Its first Chern class is 2xi+eta. Since the elliptic base canonical
line is trivial,

\[
 K_S=-2\xi-\eta,\qquad K_{S'}=-2\xi'-2\eta'.
\]

Pulling back gives F^*K_S'=-4xi-2eta, and therefore

\[
 K_S=F^*K_{S'}+R
\]

as a full algebraic canonical-divisor class. This is the precise
Riemann–Hurwitz identity in the chosen convention. The source and
target canonical squares both vanish, in agreement with the
intersection matrices. In characteristic two the vertical derivative
would vanish identically; that inseparable situation is outside the
actual complex receiver.

Ramification also retains the previous hostile: pulling back any
smooth positive target Kahler form along F is vertically degenerate
at the two sections. It cannot equal a positive source Kahler form
globally. The unramified unit-circle cover is a separate restriction,
not a repair of this projective ramification.

## Preserved guards and successor tests

The actual algebraic map, full-Chow section/intersection portion,
degree-two push-pull and canonical/ramification calculation survive
independent reconstruction. Root may admit this literal local
portion after review. A native marked chain or cycle-class producer,
same-S filtered-period comparison, rational-Hodge receiver map,
arithmetic descent, higher-codimension Hodge span and all original
benchmark adapters have not been constructed here.

Keep the previously retained theta-versus-deck falsifier. A flat
line pulled from E has zero integral c1 because H2(E;Z) has no
torsion. The complex deck-sign line on N' has the nonzero two-torsion
Bockstein c1. They cannot be identified in that receiver, even
topologically, despite both having order two. Full Chow retaining
Pic0 does not erase this distinction.

Within the same existing fourth facet, the next actual probe is a
typed integral cycle/marked-chain implementation that retains a
symbolic Pic0 input, then its same-carrier cycle-class and filtered
period comparison. Test both the degree-one section push and
degree-two fibre push, and the explicit nonzero Pic0 two-torsion
input whose push vanishes. Any theta-line normalization, spin
extension, original81 adapter or changed-receiver map remains a
separate producer. No new facets/incidences or current runtime
changes are justified by this advisory.
