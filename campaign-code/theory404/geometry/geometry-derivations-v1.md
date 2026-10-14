# Theory404 geometry: explicit conics and retained deformation directions

This is an advisory research packet after the frozen blind/opening packets.
Root alone adjudicates claims. All original receiver, coefficient, full-class,
marking and source guards remain. Exact finite computations and written
geometric arguments are distinct from formal proofs and native composition.

## 1. The eight anti-divisors are signed conics

The actual K3 is S: V²=P(t,z)−u⁶, P=tz(t²−z²)(t²−4z²). It is smooth:
a branch singularity would have u=0 and a multiple zero of the binary sextic,
which has six distinct roots. The weighted ambient singular point is not on S.
Let h=O_S(1), with h²=2. For each of the eight literal ordered root sections,
write A=a t²+b tz+c z² and B=d t³+e t²z+f tz²+g z³, B²−A³=P.
The selected coefficient fields and their compatible Hensel branch labels are
inherited from Theory402, not selected again by a numerical approximation.

The new ideal I_i=(u²+A_i,V−B_i) is contained in S. Projection forgetting V
identifies it with the plane conic u²+A_i=0. The exact coefficient calculation
proves b²−4ac≠0 on all eight branches; hence each conic is smooth, geometrically
integral, reduced, and has genus zero. Its ideal is projectively saturated:
with lexicographic leading terms V,u², the displayed generators are a monic
Groebner basis by the coprime-leading-term criterion. The quotient is the free
module K[t,z]⊕uK[t,z]. Multiplication by z is injective, so I:z∞=I and therefore
I:m∞=I for the irrelevant ideal m. This is an explicit saturation certificate,
not a dense-chart containment assertion. The first draft attempted an external
Singular executable unavailable in this harness; the final v2 calculation uses
this exact monic division certificate and retains the failed draft separately.
Every R_i has R_i·h=2 and R_i²=−2. The opposite sheet R_i^- has V=−B_i and
R_i+R_i^-=2h. The symplectic involution (u,V)↦(−u,−V) exchanges the two sheets,
so e_i=[R_i]−h is integral and anti-invariant.

Here is the global normalization argument. Fix explicitly
P_+=O_(E×E)(Delta−E×O−O×E), with its rigidifications, on E:y²=1−x³.
The pointed maps are phi_i=(-A_i/zeta²,B_i/zeta³) on C:zeta⁶=P(t,1),
q'=(r²,v) on D:v²=1−r⁶, and the quotient map has u=zeta r,V=zeta³v.
Remove the six branch-coordinate fibres from S, obtaining S°. Its inverse
image is a free degree-six cover; both elliptic maps avoid O. On that open,
(phi_i,q')^-1(Delta) is exactly the pullback of R_i, with multiplicity one.
Thus the descended normalized Poincare line and O(R_i) agree after pullback.
Transfer kills any residual degree-six character twist rationally. Since h
restricts trivially on S° (the divisor z=0 has been removed), d_i−e_i is a
rational linear combination of boundary curves. These boundary curves are
precisely the two components V=±i u³ over each of the six branch lines. Every
component is individually invariant under (u,V)↦(−u,−V). But d_i and e_i are
anti-invariant. In characteristic zero the invariant and anti-invariant rational
spaces intersect in zero, so d_i=e_i in Pic(S)_Q. Pic(S) is torsion-free, and
both classes are integral by the already proved pointed descent; equality is
therefore integral. This proves that no unexamined resolution-boundary correction
is being discarded: every possible correction has the wrong involution character.

The sign qualification is essential. Earlier prose specified a normalized
Poincare bundle without writing which identification E≅E^dual was used. The
positive diagonal convention above gives d_i=R_i−h. Replacing P_+ by its inverse
reverses all eight signs. Gram matrices cannot distinguish those conventions.
The new public input markings explicitly name diagonal-positive or its inverse;
both signed recipes are callable and tested. The service rejects the old
convention-ambiguous marking label. This is not the original
Pham/Betti comparison, which remains a separate receiver obligation.

An independent good-reduction calculation computes every R_i·R_j and obtains
(R_i−h)·(R_j−h)=−2H_ij for the retained ordered E8 height matrix H. The conics
are smooth at the split good prime and spread along the specified etale section
branches; line-bundle intersection specialization is legitimate. Every pairing
with an invariant divisor is zero by the involution, not guessed from dimensions.
The determinant of the eight anti-classes is 256. The already proved primitive
E8(−2) statement is preserved, not repeated as a new theorem.

## 2. All forty rational Hodge directions now have equations

The complete rational 40-dimensional Hodge class criterion on the literal
S×Eplus×Eomega is inherited from Theory403. It still requires exact input
coordinates in the supplied geometric marking: 2 factor, 36 divisor-product,
80 off-type, and 16 correspondence-matrix coordinates. Every off-type and matrix
residual is checked. For the previously missing sixteen outputs, replace

    d_i × F_j = R_i × F_j − D0 × F_j − D1 × F_j,

where h=D0+D1. These are actual signed rational cycles with explicit projective
ideals. Their product ideals are prime over the algebraic closure because the
conic and elliptic factors are geometrically integral; they are irrelevant-
saturated and have projective dimension two and generic multiplicity one.
The inherited two graph ideals remain their previously saturated reduced closures.
Field labels remain attached to each ideal. The section coefficient called c is
not the graph coefficient cube_root_3, and the constructor never merges them.

`reconstruction_service_v2.py` returns actual ideal generators, rational
coefficients, fields, dimensions and multiplicities for every valid input. The
new positive test has a nonzero formerly missing d0×F1 coefficient. The changed
test combines three formerly missing directions with both signs and nonintegral
rational coefficients. Old ambiguous marking, different schema, nonzero mixed
coordinate, matrix residual, float and Boolean controls are rejected. Extra field
or ambient substitutions and duplicate keys are rejected too. The inverse
convention returns the opposite signed anti-divisor recipe. This is a
full equation constructor on the declared rational marking. It does not accept
approximate periods, furnish the original marking adapter, prove integral NS
saturation, or solve general Hodge algebraicity.

## 3. A larger smooth family for the same nonzero kernel

Let N be the actual normal graph, nu:N→W0 its finite normalization, and
F=i_*nu_*O_N on X=S×A. The inherited rational-singularity argument and the
simultaneous quotient computation give h¹(O_N)=5. Pic^0(N) is a smooth
five-dimensional abelian variety: a resolution has the same Pic^0 because the
singularities are rational. For L in Pic^0(N), i_*nu_*L is an actual flat family
of coherent sheaves, hence perfect objects on smooth X, through F.

The derivative of this family is injective. A first-order extension of invertible
O_N modules that becomes trivial after finite pushforward would split as an
O_W module. Such a splitting is automatically O_N-linear: on the generic rank-
one module it commutes with multiplication in the normalization function field,
and torsion-freeness extends that equality. Thus Ext¹_N(O_N,O_N) injects into
Ext¹_W(nu_*O_N,nu_*O_N), and extension by the closed immersion remains injective
on Ext¹ (a splitting on X is a splitting on W). This supplies five independent
fixed-support tangent directions. Combining with the two A-translation directions
supplies seven independent directions: their support tangent is injective by the
finite stabilizer argument, whereas line twists have constant support. Consequently

    ext¹(F,F) ≥ 7,       ext²(F,F)=142+2 ext¹(F,F) ≥ 156.

The local product A×Pic^0(N) gives an actual smooth seven-parameter family through
F on fixed X with injective tangent. It need not be an entire moduli component.
The known nonconstant a-family extends it locally to eight parameters after the
same finite cover/shrink and a relative Pic^0 construction. Its parameter-obstruction
classes vanish because the family exists; this does not make the global obstruction
map injective or identify the original three marked Cech ambient directions.

All these twists have the same full rational cohomological Chern character, since
c1(L)=0 in cohomology. Their full Chow-valued character can change by algebraically
trivial classes. Translations likewise require that distinction. No fixed full
Chow-predicate is certified merely from this family. Full semiregularity into the
28-dimensional HH_-2 target fails even more strongly: its kernel has dimension
at least 128. This new family is compatible with, rather than a repair of, that
bounded same-object obstruction.

## 4. A degree-64 octic map now has an explicit global resolution

Use the literal Theory295 map from Y=C_s×C_t×T to the octic fourfold,

    [A w x:A w y:C z w:B z u:B z v:D z w],

where T is A^8+B^8=C^8+D^8, and C_s,C_t are the retained smooth plane
octics. On the smooth base (s²−4)(t²−4)≠0, the base ideal sheaf is exactly
I=(Aw,Bz,zw). Indeed x,y, respectively u,v, generate the unit ideal on the
opens where their missing third coordinate vanishes. The coordinates A,B,C,D
never vanish together, so (Aw,Bz,Czw,Dzw)=(Aw,Bz,zw) locally. The four Cartier
divisors A=0,B=0,z=0,w=0 meet with normal crossings; the finite intersections
on each curve and on T are transverse in characteristic zero.

Blow up z=w=0. This has 8·8=64 disjoint components isomorphic to T. Next blow
up the two disjoint strict transforms w=B=0 and z=A=0. Each has eight components
isomorphic to a product of two genus-21 plane octics. The first blowup restricts
to blowing up a Cartier divisor on either centre, so does not change its abstract
isomorphism type. Their directions in the first exceptional P¹ are opposite,
which proves disjointness. Finally blow up the residual smooth codimension-three
centre. Over each of the 8³=512 points A=B=z=w=0, this centre is the P¹ of first
exceptional directions. The endpoint modifications in the second stage are
Cartier blowups of this P¹ and do not alter it.

The complete local principalization is short enough to check directly. In the
first chart w=zv, I=z(Av,B,zv). The relevant second centre is (B,v). Its chart
v=Bq gives I=Bz(Aq,1,zq), already principal. Its other chart B=vβ gives
I=zv(A,β,z); the final blowup of (A,β,z) is covered by its three usual charts,
each leaving a unit residual generator. Interchange (A,z) with (B,w) for the
other four charts. These eight leaf charts cover the entire resolution.
They identify the residual centre globally and show that no hidden base chart
remains. The total base divisor is

    E1(strict)+E2a(strict)+E2b(strict)+2E3.

The coefficient two on E3 is essential: the last centre lies in the first
exceptional divisor as well as the remaining order-one base ideal. Thus the
resolved linear system is a morphism, still of generic degree 64. All centres
are relatively smooth on the stated base; their geometric labels may require
an etale cover, but the union centres are defined before choosing labels.

The blowup formula gives 19,328+28,256+1,024=48,608 new H⁴ dimensions: respectively
64 copies of H²(T)(−1), sixteen copies of H²(C×C)(−1), and 512 copies each of
H²(P¹)(−1) and H⁰(P¹)(−2). These dimensions are not the original twenty-four
marked class columns. The latter need their actual pullbacks and exceptional
coefficients, and remain pending. This construction advances effective equations
on the already established relative Hodge branches; it does not reopen existence.

The moving 2-then-3 quotient calculation uses the actual elliptic curve
y²=x³+8x²+8(1+u)x. Its manual degree-two quotient is
y²=x³−16x²+32(1−u)x, with x' = x+8+8(1+u)/x. If v is the retained order-three
kernel coordinate, w=v+8+8(1+u)/v is the image kernel coordinate. For a2=−16,
b2=32(1−u), write t=6w²+4a2w+2b2 and q=10w³+8a2w²+6b2w. Velu gives
a4=b2−5t, a6=−4a2t−7q. The exact root jet is extended to order eight and its
equation residual vanishes to order nine. The target j has j(0)=8000 and
j'(0)=(44800ω−22400)/3≠0. A coordinate mismatch in the first draft between
Sage's isomorphic quotient and this manual quotient is corrected in v2; the
old draft is retained, not cited as evidence. Target rigidification, full native
columns and field/Brauer descent remain separate.

## 5. Actual CM inertia on the original good A5 model

Let A5=J(y²=x⁵−1) over the unramified extension K=Q₃(ζ₅), with O_K acting on its
rank-one O_K Tate module. The two holomorphic characters are 1 and 2; Frobenius
orders the four embeddings as 1,3,4,2. Ozeki 2209.01811v2, Proposition 4 and the
following display, applies to this crystalline rank-one character. With arithmetic
Artin normalization its inertia action on units is

    u ↦ (u σ(u))⁻¹,                 σ(ζ₅)=ζ₅³.

Dualizing or reversing Artin convention changes the displayed orientation, not
the image, fixed subspace or orbit counts below. This qualification is retained.
The source's local crystalline hypothesis comes from the supplied good abelian
scheme over Z₃; it is not an assumption about the unrelated C11 crystal.

On residue units F₈₁× the map has exponent 1+3=4, hence image order 20. On
principal units, the convergent 3-adic logarithm identifies the action with
1+σ on 3O_K. The exact integral matrix in the basis 1,ζ,ζ²,ζ³ has Smith form
diag(1,1,1,0); its image is saturated of rank three. Therefore modulo 3ⁿ the
inertia image has order 20·3^{3(n−1)}. This is not inferred merely from a
Newton slope or dimension count.

An element of O_K/3ⁿ of exact additive order 3ᵐ is 3^{n−m} times a unit. Its
orbit has size 20·3^{3(m−1)}, while there are 80·3^{4(m−1)} such elements.
The number of primitive orbits is 4·3^{m−1}, and including zero the total is
1+sum_{m=1}^n4·3^{m−1}=2·3ⁿ−1. Independent enumeration in the actual finite
unramified rings gives five orbits for n=1 and seventeen for n=2, with tame
image twenty and wild image twenty-seven in the second case. Thus the actual
prime-to-three rational permutation nearby receiver at n=2 has invariant rank
seventeen, or sixteen after removing constants. This does not identify its
coefficient-three derived extension data, formal coordinates, original full95
filtered cup/recorder, or a solid/Witt comparison.

## 6. A proper node-to-cusp conductor family

Fix an elliptic curve E and a point p. Over a sufficiently small affine base B
parametrizing q near p, the Cartier divisor Z=p×B+graph(q) is finite flat of
degree two. Pinch E×B along Z→B. Ferrand's finite-pushout theorem supplies the
curve; Stacks 0ECH verifies the affine glue, separatedness and finite type.
The local conductor ring has normalization parameter t, collision parameter s,
and generators x=t(t−s), y=t²(t−s), with exact equation

    y²−sxy−x³=0.

The general fibre is nodal and the special fibre is cuspidal. Globally the
normalization is E; the curve has arithmetic genus two. Flatness here is direct,
not deduced from a general pushout slogan: O_C is the kernel of
nu_*O_E → O_Z/O_B, whose quotient is locally free of rank one over B.
The same exact description commutes with base change. After shrinking B, a
sufficiently positive line on E×B can be trivialized on finite Z and descended
through the pinch. Its pullback is ample, hence its descent is ample under the
finite normalization. The resulting family is projective.

There is also an actual universal rank-one torsion-free family on the usual
parabolic-module chart. Over Pic⁰(E) take the rank-two restriction of the
rigidified Poincare line to Z. On its projective bundle of lines, take the
preimage of the tautological line inside nu_* of the Poincare line. The quotient
is a line and the kernel is flat; it is the desired sheaf on the pinched curve.
Its determinant-of-cohomology contribution from the finite quotient is the
corresponding O(1) factor, with dual determined by determinant convention.
The fibres are integral, so rank-one torsion-free stability has no component
polarization walls. This removes a false wall in this actual local family; it
does not construct all global compactified-Jacobian charts, theta descent on the
original stack, or the historical universal15/6 localization and push maps.

## 7. A smooth Picard-jump fibre changes the reconstruction domain

For S_a: V²=t z(t²−z²)(t²−a²z²)−u⁶, the same quotient construction gives
Eplus as Z²=(T+2)(T³−3T+k), k=2(1+a²)/(a²−1). Binary quartic invariants give

    j(Eplus)=−6912(2k+5)³/((k−2)³(k+2)).

At a=2 this is −3472875/4. At a=1/3 the surface and donor curves are smooth,
but j=0 and Eplus becomes isomorphic to Eomega over an algebraic extension.
The actual correspondence remains nonzero on the holomorphic two-form, since
c³=a²−1 is nonzero. The K3 transcendental Hodge structure is simple; its nonzero
map into T(Eomega²), of rank two, is injective. Thus T(S) has rank two and
rho(S)=20. Now NS(Eomega²) has rank four and its transcendental endomorphism
algebra is Q(ω), of rational dimension two. Kunneth then gives

    dim Hdg⁴(S_(1/3)×Eomega²) = 2+20·4+2 = 84.

This is a smooth special-fibre guard, not a bad-reduction artefact. A generic
forty-direction portfolio is incomplete there, and an assertion excluding all
mixed divisor correspondences on the generic donor must be reconsidered there.
The effective eighty-four-generator portfolio, its original marking, and the
relative monodromy/specialization comparison are new pending constructions.

## 8. Actual global normal directions for the moment Lagrangian

The retained geometric L is globally S¹×S²×A. Write n=(x,y,z)∈S². In its first
three tangent directions the vector fields

    T_i = n_i ∂θ + (e_i−n_i n),        i=1,2,3,

form a global frame: they identify R³ with R⊕n⊥, so are independent even at
the poles. Add the four invariant translation fields of A. Push these seven
fields through the actual embedding and apply the ambient complex structure J;
because the immersion is Lagrangian this gives seven independent global normal
fields. This avoids the coordinate-pole singularity of an angular frame.

For the actual induced metric, set a=e₃−zn and k=e₃×n. The first block is
G=2I−z²nnᵗ+aaᵗ+nkᵗ+knᵗ, with det G=(3−z²)²; the A block is 2g_A.
The exact polynomial identity is checked modulo x²+y²+z²−1, and positive
definiteness is checked independently at four changed points including poles.
Geometric positivity follows from the immersion and the frame, not from those
four samples. The connection in the new frame is M⁻¹(dM+Γ_old M); discarding
the dM term would change continuation. Five prescribed scalar Fourier modes
do not canonically specify their seven-component normal coefficients. Their
7×5 physical adapter, the six response terms, disks/quilts and higher operations
remain pending; a global normal frame alone is not a Floer construction.

## 9. Bounded arithmetic and categorical candidate tests

The literal cubic329 receives two actual new Kuznetsov projection inputs: ideal
sheaves of one and two geometric points on its supplied scroll. Successive left
mutations through O(2),O(1),O are evaluation cones, hence actual perfect objects.
The Euler polynomial is binom(m+5,5)−binom(m+2,5); exact K-class calculations
verify all three Euler orthogonalities. Their ch₂ remains a multiple of h².
The different geometric bundle T_X has K-class 6O(1)−O−O(3), c₂=6h². Thus these
specific new categorical/geometric proposals still do not leave the existing V
span. This is not an exclusion of arbitrary bundles or all Kuznetsov objects.

For CM15, expected-codimension-five Schur degeneracy loci formed from sums or
extensions of actual divisor line bundles have class in the divisor algebra.
Each of the twelve retained exceptional supports has no opposite character pair,
so the ordered exceptional cup remains zero. A nondivisorial Chern class or
correspondence is the missing producer; a formal Hodge witness is not that bundle.
For CM19, three changed literal donors λ=4,5,11 at the good prime 191 have exact
first two point counts and nonsquare discriminants. Their trace²/determinant
test excludes the specified E=Q(zeta19)-linear rank-one CM factor of abelian dimension nine over every finite extension
for these three donors only. It says nothing universal about isolated donors.

The original Hermitian pair-map candidates M and N have trivial exact geometric
subgroup intersections G∩M⁻¹HM and G∩N⁻¹HN. Thus their maps to the product of
quotient curves are generically degree one; a hidden degree-two reduced-image
correction cannot divide these correspondences. Independently the generated
Gram matrix [[36,−6],[−6,60]] admits three denominator-two cosets with integral
pairings and odd norms 9,15,21. Lattice arithmetic therefore permits a possible
escape. To realize it one must prove that the actual Jacobian map vanishes on
source two-torsion and factor it through [2]. Neither the trivial intersections
nor admissible lattice halves proves saturation or an integral Hom basis.

For the actual CM11 norm difference D, the inherited bound 4D=0 and invariance
under ζ₁₁ imply that its theta-Albanese image vanishes: that image is killed by
4 and ζ−1, whose cyclotomic norm is 11. This is a genuine failed detector, not
D=0. The new exterior-character calculation finds nontrivial invariant H⁷
targets, so a higher two-primary Abel–Jacobi/Chow detector remains a live lead.
The finite C11 display gives new Smith profiles for F²,F³,F⁵, with F⁵ exponents
(1⁵,4⁵); these are unit-equivalent integral invariants, not an exact chosen gauge.
An attempted F-compatible map from the declared compact Work2 power-three H¹
action 3I₄ is zero because the actual C11 Weil polynomial evaluated at 3 is
nonzero. Topological multiplication by three is not automatically Frobenius.
Finally every Z₃-linear map from the newly constructed finite ordinary W₃
differential torsion module to the free C11 crystal is zero. Reverse, reduced
or derived maps need explicit constructions. None of these tests identifies the
ordinary singular Witt source, A5, Work2 or C11 with one another.

## 10. Original marking and the conic-pencil successor

Root independently constructs and certifies the original Pham path's exact
four-dimensional Gauss–Manin system, its Beta normalization and twenty/sixteen
period columns. We co-consume that result only at its stated analytic authority.
Its selected transported cycle comparison uses the actual differential identity
CᵗΩ_A=−12/c² Ω_S; it is not independent target integration. The rational 4×16
Betti correspondence, algebraic kernel and integral gluing remain pending.

The root pair d0,d4 is orthogonal. The actual divisor F=R0+R4 has square zero
and h-degree four. It is nef: intersection with its components is zero, and
with any other irreducible curve is nonnegative. Under the inherited primitive
E8(−2) anti-lattice theorem it is primitive; a possible half would give the
anti-integral class (d0+d4)/2 of square −2, impossible in E8(−2). A standard K3
nef-pencil theorem, independently source-checked by root, gives a genus-one
pencil. Our exact enumeration finds seven decompositions into root-conic pairs.
Branch lines give degree-two multisections. This is a new route to an elliptic
surface algorithm only after constructing a section or a Jacobian and its
comparison: a genus-one pencil need not have a section. The simpler rational
quotient y²=x³+P has constant j=0 and H²⁰=0, so it cannot substitute for S in
the elliptic-surface period source. No elliptic algorithm is declared executed.
