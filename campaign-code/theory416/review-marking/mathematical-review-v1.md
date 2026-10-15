# Theory416 independent marking review

This is an advisory review for root adjudication. `automatic_promotions = 0`.
Its exact input/output pins are in `advisory-packet-v1.json`. The campaign
baseline is commit `9f8c45d7229060f8a5b2d83d32fb60437cc2e61a`; review began at
repository HEAD `7c807857bdd7599e5dfa78b44e7c5b85667e61e2`. Inherited geometric
markings from Theory409–415 remain inputs, not results reproved here.

The 24 section constructions, exact132 relation-lattice equality, all96 family
specializations, group/Q8 algebra and the completed outer continuation pass
the bounded review below. The three finite-loop execution certificates are
still pending at this seal. Their absence prevents promoting their candidate
matrices, the full geometric group and genus49 cover. The v7 continuation
argument itself has no identified mathematical gap after the stated guards.

## Sections and the full restriction kernel

For a not in {0,1,-1}, the binary sextic
G_a=tz(t²-z²)(t²-a²z²) has six distinct projective roots. The branch plane
sextic u⁶-G_a is smooth: a singular point would have u=0 and a multiple
binary root. Thus the given surface is the smooth double cover of P²
branched in a sextic. The cover is finite, so H is ample and H²=2. Moreover
π_*O=O⊕O(-3), hence H¹(O_S)=0 and the canonical bundle is trivial. The
exponential sequence therefore makes Pic(S) -> H²(S,Z) injective.

The exact retained integral NS class relation D=C_i+C_j-C_k-C_l=0,
together with div(q_k)=C_k+C_k^opp and the analogous equality for l,
gives E=C_i+C_j+C_k^opp+C_l^opp linearly equivalent to 4H. This implication
uses the actual integral marking and Picard injectivity. Degrees or a
numerical period kernel alone would not give linear equivalence.

Projection formula gives

    H⁰(S,4H)=H⁰(P²,O(4)) ⊕ V H⁰(P²,O(1)),
    dim H⁰(S,4H)=15+3=18.

For the graph conic (u²+A,V-B), division by its monic u² relation after
V=B leaves a binary quartic plus u times a binary cubic. Thus exactly nine
coefficients describe restriction. On a smooth surface, vanishing on four
distinct prime curves is the same as belonging to O(4H-E), even when the
curves intersect. The complete36×18 restriction kernel consequently has
dimension h⁰(O(4H-E))=h⁰(O)=1.

The independent checker reconstructs all68 stored curve blocks from the
original ideal generators, verifies the complete18-monomial basis, and
matches every polynomial coefficient modulo its defining coefficient ideal.
It isolates each exact g root at the retained catalog rectangle; it retains
the specified principal cube root for model1 and the literal linear c
expression for model0. The constants are +i, positive sqrt(2), and the
positive-imaginary primitive cube root. Fresh768-bit intervals lie inside
the stored coefficient intervals. Independent interval discriminants exclude
zero for every used projection conic. Its graph is therefore a smooth prime
conic. Distinct NS classes and the selected support checks give four distinct
components for every E.

Using the stored row/column selections, with no new numerical QR selection,
fresh768-bit elimination proves all24 17×17 minors nonzero. These are
outward interval proofs at exact algebraic places. The full restriction
kernel is contained in the selected17-row kernel; the nonzero minor makes
both dimensions one, so the kernels agree. Hence the cofactor vector is a
nonzero exact section F. Its determinant DAG is a perfectly valid exact
algebraic expression without constructing a common primitive number field.

The divisor of F contains E. Both have H-degree8. Any additional effective
prime component has positive H-degree by ampleness; any extra multiplicity
also increases that degree. Hence div(F)=E exactly, including components at
infinity, with multiplicity one. Both F and q_k q_l have weight4, so their
ratio is a rational function and has precisely divisor D. The minor alone
would not prove any of these geometric statements.

## Integral relation lattices

`independent-checks-v4.json` compares actual embedded ZZ modules, rather
than merely their ranks. If A is the retained192×18 class matrix and L is
the old90 rows plus the24 new relation vectors, it verifies

    rank(L)=114,
    L = ker_Z(A restricted to the retained132 rows), embedded in Z^192,
    L = saturation_Z^192(L),
    rank ker_Z(A)=174,
    ker_Z(A)/L = Z^60.

The last conclusion follows both from saturation and from the all-one
nonzero Smith invariants in coordinates of the full kernel. Thus the old
functions and the24 new DAG functions construct every integral relation on
that132 subcatalog by products and integral powers. The additional60
directions in the full192 catalog remain uninstantiated functions. This
does not settle the original312 product witnesses or broader marking maps.

## Actual family and parameter change

`family-lattice-checks-v1.json` independently substitutes the exact retained
r,b,c,g expressions into every coefficient of all96 original q and V-B
equations, in their original coefficient algebras. It also checks r⁴=4,
c³=g², the depressed quartic and the scale equation. The original g
polynomials have nonzero constant term, c³=g² makes c nonzero, and r⁴=4
makes r nonzero. At these places r² is ±2, so L=(r²-1)²/r² is nonzero.
Thus the displayed denominators are legitimate at the retained fiber.

For the generic family, writing y=b-2 gives

    y⁴+6Ly²+16Ly-3L²=0,
    2e-3b=y³/L,
    h⁶=r³(r²-1)²/y³,   h=g/c,   c=h², g=h³.

The independent symbolic checker verifies these identities, the exact
quartic discriminant, and the cleared k polynomial. Since the quartic's
constant term is nonzero on the smooth locus, y is nonzero. Set

    u=h²y/r,  s=u²/(r²-1),  k=h/s.

Then u³=(r²-1)², s³=r²-1 and k²=r/y. Conversely s³=r²-1 and the degree8
k polynomial recover y=r/k², h=sk, c=h², g=h³. Its constant term r⁸ and
leading coefficient -3(r²-1)⁴ are nonzero on the smooth a-line. No spurious
zero or infinite k sheet is introduced. There are four r labels, eight k
labels over each r, and three s phases for each sign r²=±a: exactly96.

I read the pinned source2609.33491 monodromy section itself. Its reusable
input is the Kummer/radicand valuation and root-permutation method. Its
pair-valuation lemma explicitly assumes the symmetric root group and a
specific derivative-root extension; neither theorem may be imported into
this receiver. The quartic discriminant is square over complex constants,
so a genericS4 assertion is false here. The actual cubic resolvent operand
L²(L+4)=(r²-1)⁴(r²+1)²/r⁶ is supplied by the old tau cover, with the
explicit plus/minus alias exchange now recorded by root. Extra conic
degeneracies at smooth K3 parameters do not give extra branch points of the
coefficient cover; retain the whole effective divisor there.

## Continuation proof and completed outer loop

For each fixed choice of coefficient values inside the interval enclosure,
the utility's strict inequality

    |p'(c)|R > |p(c)| + sum_{j≥2}|p^(j)(c)/j!|R^j

applies Rouché to the linear polynomial p'(c)(z-c). It gives one simple
root in the disk uniformly over the entire parameter segment. The incoming
root box is strictly inside that disk. The endpoint isolating box is also
strictly inside the same disk, using radial containment rather than mere
containment in the rectangular hull. Thus the endpoint is the continuation
of the incoming root. Applying this first to r, next to k with the whole
r-path box, and independently to s preserves the required dependencies.
An interval hull may overestimate the coefficients; this only makes the
acceptance test harder and does not weaken the conclusion.

The exact initial/end common disks identify the retained roots; numeric
grouping, phases and Newton centers only propose claims. The exact algebra
above makes equality of r,k,s equivalent to equality of the original
curve coefficients. The finite binary mesh closes at a=2, and its coarse
piece endpoints are exactly the declared vertices. Dyadic subdivision
preserves their concatenation. All path segments avoid a=0,±1.

Seven cheap hostile cases test the actual utility: one valid uncertain
simple root passes; a branch collision, wrong retained root, point in a
square corner outside the disk, equality at the strict boundary, uncertain
zero derivative, and a separately valid wrong endpoint root are rejected.
These checks do not duplicate a full path execution.

The completed outer receipt has8904 accepted segments,288 exact initial
identity disks and288 final identity disks, with every stored96 endpoint
label checked. Its input/source pins validate. The utility and parameter
change audit support its stated computation. The receipt retains a
transcript digest and summary, not the complete sequence of individual
inequalities; reproducing those requires executing the pinned source. This
is a certified interval computation, not a portable formal proof object.

The outer square is counterclockwise around all finite punctures. Positive
local inertia at infinity is its inverse, because the local coordinate is
1/a. Its exact integral NS matrix has order6. The old tau cube roots give
the two positive cyclic shifts, and the branch labels t=0,±1,±a,∞ with
V=±iu³ are globally fixed. These24 labels together with the96 anti-conics
span the marked18-dimensional space, so the exact solved matrix is the
unique induced action there. This concerns the rank18 subsystem generated
by the retained marking; special smooth fibers may gain other classes.

The three finite loops remain pending execution at this seal. Their exact
candidate matrices have orders3,2,3; the group is SmallGroup(144,157), not
A4×A4. The outer product is M_minus1 M_0 M_plus1 in the stored convention.
These algebraic facts alone do not certify those finite paths.

## Q8 module, variance, and independent H1 proof

`q8-global-cocycles-v2.json` independently enumerates the full candidate
matrix group and its rank10 kernel, checks the supplied words for the Q8
generators, and verifies its central action -I on E8(-2). The group has
order144 and the kernel order16; the nonabelian kernel is not the abelian
index16 discriminant-gluing group. All64 products of the original Q8
quotient labels agree exactly with the supplied matrices.

For a row right module x·g=xR(g), the associated left module, expressed
in column coordinates, has L(g)=R(g)^(-T). The literal left dual
Hom_Z(M,Z) instead has matrix R(g). Here the two are integrally isomorphic:
T=G/(-2) is the unimodular E8 Gram matrix and R(g)T=T L(g). The audit checks
this exact intertwiner. Thus either properly specified module has the same
H1, but the two coordinate conventions must not be silently identified.

The independent computation builds f(g) from its two generator values,
using fixed words for all eight group elements. It then imposes all64
equations f(ab)=f(a)+L(a)f(b), giving512 scalar integral equations. Its
integral kernel equals the supplied Fox cocycle lattice exactly. The
coboundary coordinate Smith invariants are1,1,1,1,2,2,2,2. This proves

    H⁰(Q8,M)=0,   H¹(Q8,M)=(Z/2)^4.

There is a separate conceptual verification. For central z acting by -I,
the cocycle equality at zg=gz yields 2f(g)=(1-L(g))f(z). Conversely any
v whose mod2 class is fixed defines f(g)=(v-L(g)v)/2. Coboundaries change
v by2M, so H¹(Q8,M) is exactly (M/2M)^Q8. Its independently computed
dimension is4. The audit verifies the central identity on every integral
cocycle basis vector and all eight elements.

The root Fox script obtains QQ matrices from inverse transpose. In this
instance its echelon kernel basis is integral with a leading8×8 identity,
so it is the full integral kernel; no error in the current H1 result follows.
The independent512-equation reconstruction explicitly uses ZZ and confirms
that saturation. A reusable service should coerce to ZZ or verify this
lattice condition before integer serialization.

The representation inflates to the preimage of Q8 in the original extension,
where N22 acts trivially. It does not yet extend to the entire120 quotient.
The1408 inherited edge certificates are inputs, not new face fillings.
There is no resulting H2, totalH6, cup-product, geometric cellular/bar, or
de Rham comparison. The geometric origin of the Q8 matrices remains
conditional on the finite paths, although the module/cohomology algebra is
already exact.

## Conditional cover and remaining obligations

Once the finite loop certificates and their topological generating convention
are established, ker(ρ) defines the minimal connected cover trivializing
this retained rank18 marking. Its degree is the faithful image order144.
Compactifying over P¹ with inertia3,2,3,6 gives

    2g-2=144*(-2+2/3+1/2+2/3+5/6)=96,  g=49.

An independent relative check uses the inherited degree9 genus1 tau cover.
The degree16 kernel cover has relative inertia2 at the nine points over0
and the three points over infinity, and is unramified over±1. Thus its
relative Riemann–Hurwitz term is16*(9+3)*(1-1/2)=96 again. This conditional
cover trivializes the retained NS subsystem, not the transcendental local
system or every possible special-fiber algebraic class.

Required follow-up: inspect the final finite-loop execution artifacts; review
any new principal114 compiler separately; keep the60 unconstructed functions,
original312 products, larger original marking/cochain comparisons and Q8
extension face/transgression problems under their existing guards. No global
atlas, grammar, commitment, source mirror, or commit was modified by this
review. Root remains the sole promotion authority.

The retained failed review attempts are implementation/budget evidence only:
the historical all-roots sort was stopped as unnecessary expense; a pure
imaginary interval parser omission, ETuple-versus-tuple hash comparison, and
QQ-versus-ZZ module comparison were corrected in fresh bounded versions.
None is a mathematical obstruction. Final successful invocations use
`./campaign-code/theory361/run-python.sh` on the named review scripts.
