# Theory296 — relative cycles, the actual degree-six branch, and a larger Tate receiver

Baseline `d4e7d57b680e3e63533b83b3830dd0bb9b1f069a`. Independent geometric
attacker packet for main-agent adjudication; `automatic_promotions=0`.
The native family, smooth base B, degree64 rational map Psi, and resolved
pushforward formula are those of Theory295. Rationality always means actual
Betti rationality, not rational coefficients of a residue polynomial.

Three conclusions are proved below. Marked algebraic Hodge curves acquire
actual relative signed rational cycles, with finite base change if desired.
The k=1 curved germ is exactly a cyclic degree-six elliptic-isogeny germ.
Finally, an actual family projector enlarges the pointwise algebraicity
receiver from rank24 to rank6300. None supplies integral cycle normalization
or an algorithm for equations of native fourfold cycles.

## 1. A relative spread theorem with all special fibres retained

Let f:X->S be smooth projective of relative dimension n, where S is a smooth
irreducible complex algebraic variety. Let v_1,...,v_m be global rational
sections of R^(2p)f_*Q. Assume every v_i(s) is the class of an algebraic
rational codimension-p cycle on X_s, for every complex s.

Then there is a projective surjective generically finite T->S and a finite
list of closed subschemes Z_ij in X_T, flat over T with fibres of dimension
n-p, and rational constants a_ij, such that

    v_i(t)=sum_j a_ij [Z_ij,t]                         (1)

for every complex t in T. A resolution of T may be taken if desired without
losing the flat families, by base change. Over a dense open of S the cover
is finite. If dim S=1, T can be a smooth curve and T->S is finite over ALL
of S, not just a punctured open. No bound on its degree or denominators is
asserted. Flat subschemes may be reducible, nonreduced, or have smaller
embedded components; their top-dimensional fundamental cycles occur in (1).

Here is the full spread argument. Fix a relatively very ample bundle.
Consider every finite tuple of degree-(n-p) Hilbert polynomials and rational
coefficients, and the associated fibre products of relative Hilbert schemes.
These are countably many projective finite-type S-schemes. Each has finitely
many connected components. Its universal subschemes are flat; their rational
cohomology cycle classes are locally constant in the pulled-back local system.
Thus on a connected component the equalities with the pulled-back v_i either
hold everywhere or nowhere. Retain precisely the components where they hold.
Their images are closed algebraic subsets of S, because the components are
proper over S. By the assumed pointwise algebraicity these countably many
images cover S(C). If all were proper, a small closed analytic ball in a
smooth chart would be a countable union of closed nowhere-dense sets, contrary
to Baire. One retained component therefore dominates S. An irreducible
component dominates as well. Choose a closed point of its generic fibre and
take its reduced closure T. Its residue field is finite over C(S), so T has
dimension dim S and is projective, dominant, and generically finite over S.
The universal families pulled to T give (1) everywhere, including its special
fibres. For dim S=1, normalize T. A proper nonconstant map of integral curves
has finite fibres and is finite; normal complex curves are smooth. This is
why the all-points finite-cover statement is valid for curves, but is not
claimed in higher base dimension.

The only moduli existence input here is projectivity and the universal flat
family of each fixed-polynomial Hilbert scheme: Grothendieck, Bourbaki221,
Theorem3.2 and its Hilbert specialization on pp.260/265 (internal pp.12/17),
with the published erratum checked. The modern Hilbert-functor definition
is also checked in Stacks tag0CZX. Constancy of the top cycle class can be
seen either by specialization of flat cycles or by the lowest nonzero
Chern-character component of the relative structure sheaf. It is not a
claim that a set-theoretic closure of arbitrarily chosen fibre cycles is flat.

There is a useful rational descent on a smooth curve S. Write (1) as cycles
on X_T, push them through the finite map X_T->X, and divide by deg(T/S).
Every top-dimensional component dominates S; its reduced image is integral
and dominates the smooth curve, hence is flat over S (torsion-free over each
DVR). The proper pushforward multiplicities give a finite signed rational
combination of these flat images. On the unramified generic locus its class
is v_i, because all sheets carry the SAME invariant marking. Constancy of
flat cycle classes extends this equality over all S. Thus a signed rational
relative cycle can in fact be descended to the already-marked smooth curve
itself. This does not choose a single effective representative or descend
an individual line bundle, and ramified fibres must retain multiplicities.

## 2. Applying spread to the native marked Hodge branches

An arbitrary analytic germ is not silently an algebraic base. Multiply the
finitely many desired rational classes by fixed integers to make them
integral modulo torsion. Apply Cattani--Deligne--Kaplan Theorem1.1 to the
primitive weight-four variation with Tate twist and its polarization. Its
bounded-norm integral Hodge-class space is algebraic and finite over B.
Take the fibre product for a chosen basis and the irreducible component
containing the specified marked germ, then normalize it. The tautological
classes are now globally marked sections; one has not assumed trivial
monodromy on the unmarked image in B. Source: CDK v1, Theorem1.1 and
Corollary1.2, p2. This use needs neither their proof nor a conjectural cycle
construction as a new premise.

For every finite nonzero rational k, the two classes spanning V_k in
Theory294 have the same smooth curved Hodge germ. The corresponding marked
component is an algebraic curve, and its normalization S->B is finite onto
that component's image. Theory295's full24 theorem gives the pointwise
algebraicity premise of section1 at every point of S. Therefore V_k has
two actual relative signed rational cycle representatives on S, or a finite
cover with explicit universal-Hilbert-family presentation. This resolves
the relative EXISTENCE obligation, including the origin. It does not resolve
equations, effectiveness, denominator minimization, or a chosen compact Pham
comparison. Isolated and zero Hodge germs have the corresponding dimension0
and vacuous specializations of the same statement.

## 3. What a relative Picard-and-resolution construction really requires

This alternate route explains where the divisors come from, while section1
is the cleaner all-special-fibre closure. Restrict to a dense open of a
smooth algebraic marked base S. Principalize the actual base ideal of Psi
over the generic field C(S), then spread the finite sequence of blowups and
the resolved map. After shrinking, every centre is smooth projective over S,
the resolved source is smooth over S, and p has fibre degree64. Equivalently,
resolve the total space and shrink by generic smoothness for its finitely
many centres. Neither argument asserts simultaneous smooth-centre resolution
over every special point without shrinking.

The relative blowup decomposition is induced by algebraic operations. Its
degree-four exceptional summands are R^2(Z/S)(-1) and R^0(Z/S)(-2), exactly
as in the pointwise proof; rational Hodge classes in them are divisors and
component classes. For the main factor C_s x C_t, the flat divisor classes
gamma_j obtained by contracting Gamma^*v with a fixed algebraic basis of M
are rational (1,1). Clear denominators. The relative Picard component for
this class is a torsor under Pic^0; choosing a closed point over C(S) and
spreading gives a section after finite extension and further shrinking.

A Picard-scheme point is not automatically a line bundle. In THIS main
product, both curves have the constant section [1:0:1], so the product has
a section. Rigidification there removes the universal-bundle obstruction:
Stacks tag0B9K, Lemma44.4.3 gives the split surjection from actual line bundles
to relative Picard points under the universally connected proper hypothesis.
For exceptional centres, first split their connected components and choose
generic closed points after finite extensions; these give sections after
shrinking, so the same rigidification applies. Alternatively, the Picard
gerbe's generic Brauer class must be split by a further finite extension;
it cannot simply be omitted. All these choices concern finitely many centres
and divisor classes and can be made after one compositum of finite extensions.

Choose meromorphic sections of the resulting line bundles. Their divisors
give signed rational representatives; twisting by sufficiently high ample
powers also expresses them as differences of effective divisors. Shrink to
make their finitely many horizontal components flat, remove vertical pieces,
and use the relative version of

    (1/64) p_* (q^*(sum_j E_j x D_j) + Z_exc).          (2)

Further generic flatness makes the pushed components flat as well. The
exceptional correction remains necessary: this is not the false shortcut
Gamma_*Gamma^*=64 id for an unresolved rational map. This supplies a genuine
generic relative construction. Its limitation at discarded special points
is repaired by the independent proper-Hilbert argument in section1, not by
pretending generic smoothness proves a global simultaneous resolution.

## 4. An actual elliptic degree-two map and CM endomorphism

On the finite etale cover c^4=s^2-4 of the smooth s-line, Theory295 supplies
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

## 5. Exact identification of the k=1 isogeny germ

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

## 6. A genuine rank6300 projector with Tate surface receiver

This enlargement uses a different fixed group, not an unauthorized extension
of the order512 group defining e. Let H=(mu8)^4/diagonal(mu8), acting on X by

    (lambdaA,lambdaB,lambdaC,lambdaD):
    (x0,x1,x2,x3,x4,x5) ->
    (lambdaA*x0,lambdaA*x1,lambdaC*x2,
     lambdaB*x3,lambdaB*x4,lambdaD*x5).

The two perturbations are invariant because lambdaA^8=lambdaB^8=1.
The group has order512, and it lifts to Y by acting ONLY on T's
(A,B,C,D). This lift is literally equivariant with Psi.

The fibre and continuation guards are explicit. The x2,x5 derivatives of
the native F force both coordinates to vanish at any singular point. In
either remaining binary pair the nonzero-coordinate derivative equations
force s^2=4 or t^2=4; conversely either equality supplies a singular point.
Thus exactly B={(s,t):(s^2-4)(t^2-4)!=0} is allowed. The same binary
derivative argument makes C_s and C_t smooth there, and T is fixed smooth.
The proper smooth families over connected B give local systems of rational
cohomology. Formula(9) is an idempotent endomorphism of those local systems,
so its image rank cannot jump. It is the ACTUAL geometric group action,
not merely constancy of a guessed residue basis, that extends the Fermat
rank computation to every fibre.

At the Fermat fibre, a native primitive character alpha restricts to

    beta=(alpha0+alpha1,alpha3+alpha4,alpha2,alpha5) mod8. (8)

Let T_Tate be the set of beta in {1,...,7}^4 with sum zero mod8 such that
sum of least-positive residues of u*beta is16 for EVERY u=1,3,5,7.
Define the actual rational projector

    P_Tate=sum_(beta in T_Tate) (1/512) sum_(h in H)
                         chi_beta(h)^-1 h^*.          (9)

The coefficient sums are rational because T_Tate is a union of Galois
orbits; each h is an actual algebraic graph correspondence. On the Fermat
surface, its image M in H^2(T,Q) is pure rational (1,1). Choose an algebraic
rational divisor basis once by Lefschetz (1,1). This is an existence basis,
not a claim that the previously displayed64 lines span every new summand.

Exact enumeration gives301 primitive surface characters, of which175 pass
the ALL-conjugates Tate test. Each fixed nonzero beta has six choices for
(alpha0,alpha1) and independently six for (alpha3,alpha4), hence36 native
characters. Thus rank(P_Tate)=175*36=6300. These ranks persist on all B
because the finite geometric action and the smooth proper family do.
An independent count over all14707 native primitive characters checks the
36-to-one rule directly, including the3871 with a zero pair sum that are
excluded from (9). This is not merely a product of assumed dimensions.

The source Kunneth argument is exact: T's H0,H4,ambient H2 have trivial H
character and are killed. T has no H1 or H3. If either curve contributes
H0 or H2, its corresponding deck action is trivial; deck invariance would
force beta0=0 or beta1=0, forbidden by the definition. Hence

    Gamma^* im(P_Tate) subset H^1(C_s) tensor H^1(C_t) tensor M. (10)

For v rational of type(2,2), contraction with a rational dual basis of M
gives rational (1,1) classes on C_s x C_t; divisor algebraicity gives the
source cycle. The exact SAME resolution/exception argument of Theory295
and formula(2) then give a native rational cycle for v. Consequently:

    Every rational (2,2) class in the actual rank6300 image of P_Tate
    is algebraic on EVERY smooth native X_s,t.         (11)

The two surface characters used previously define a rank72 subprojector
of (9), containing the old rank24 e-sector. Thus (11) is a genuine new
receiver extension, not a rewording of rank24. It does not assert that all
6300 flat classes are Hodge or algebraic classes in codimension2.

The boundary is equally concrete. The other126 nonzero surface characters
account for native rank4536, and include the orbit of (1,1,1,5), with
surface Hodge types (2,0),(1,1),(1,1),(0,2). Its character (3,3,3,7) is
individually(1,1), but its rational orbit is NOT Tate. The divisor reduction
cannot be applied to that rational projector. The remaining native rank3871
has a zero pair sum and is not adjudicated by the present Kunneth exclusion.
These are limits of this argument, not counterexamples to algebraicity.

## 7. Provenance, tests, hostile controls, and remaining debt

The manual derivations of spread, the cubic/isogeny adapter, and the larger
projector preceded external intake. Root authorized source lookup only after
the frozen `theory296-blind-halo.md/json` packet. No `../poly-assist` corpus
file was changed or downloaded. Source versions checked after that freeze:

- CDK, *On the locus of Hodge classes*, arXiv:alg-geom/9402009v1,
  1994-02-10, Theorem1.1 and Corollary1.2, pp1--2;
  [author-hosted primary PDF](https://publications.ias.edu/sites/default/files/70_LocusHodgeClasses.pdf).
  Its introduction also describes the Baire/Chow argument, agreeing with the
  independent preliminary spread argument; it does not prove our native
  pointwise premise or the all-fibre Hilbert formulation automatically.
- Grothendieck, Bourbaki221, May1961, Theorem3.2, internal pp12/17;
  [primary scan](https://www.numdam.org/item/SB_1960-1961__6__249_0.pdf),
  with the [1962 erratum](https://www.numdam.org/item/SB_1961-1962__7__302_1.pdf)
  checked. The fixed-Hilbert-polynomial projectivity assertion is retained.
- Stacks [tag0CZX](https://stacks.math.columbia.edu/tag/0CZX),
  [tag0B9K](https://stacks.math.columbia.edu/tag/0B9K) Lemma44.4.3, and
  [tag07S7](https://stacks.math.columbia.edu/tag/07S7), read 2026-09-28,
  respectively pin universal flat families, section-rigidification, and the
  finite free quotient. These are named standard premises, not native claims.

External source files are version/tag pinned, not falsely assigned byte
digests: a separate direct Python byte-fetch was denied HTTP403 at the first
IAS URL, while the browsing tool supplied the primary text. Inherited local
evidence SHA256 values are `2a50bb5b67e09a63a503b1f8666c1b3e7117c1e2b95a55107a7a30d7dd4e1a82`
for theory295-correspondence.md,
`b4be23a7668a00f1fbaf5d22fe391774719ceae85fea73ba31f57e2cc3b3f0ee`
for its JSON, `ac3a8e19a194557b808f51761105b42be9fde6e945f7cf8607676fcaaeed0b86`
for theory294-hodge.md, and
`dea4a1a03432a68b884b980994e2ea0a2d3eeb19b627d2d14e1a16a6e19d3d8b`
for theory293-hodge.md.

Five unittest cases pass under the absolute-path audited Python command
recorded in the JSON. They reconstruct the elliptic de Rham reductions,
verify both literal curve maps, compare the exact Schwarzians, enumerate
all native characters independently of the36 factor, and reject a single
(1,1)-character falsely treated as rational Tate. Scope guards reject a
nonalgebraic base, missing invariant marking, missing pointwise premise,
and a promised globally finite cover in higher dimension. These guards
are type/scope checks; the program does not independently verify callers'
geometric premises. One first test invocation failed because `expand` did
not cancel an exact rational reduction identity; replacing it by exact
`cancel` fixed that checker normalization, with no mathematical change.

Main-agent integration alone can promote these proofs. No atlas, grammar,
benchmark, or roadmap file is edited by this advisory lane. The recurring
campaign lanes and independent review are owned by the parent. Remaining
native debt is explicit equations and native class calibration of the
isogeny-graph construction, integral saturation/Pham comparison, effectivity,
and primitive sectors outside the proved projector. The strongest next
construction is to compute the degree-six graph's actual native class through
the resolved correspondence and calibrate it against V_1, including every
exceptional contribution. There is no universal-Hodge conclusion.
