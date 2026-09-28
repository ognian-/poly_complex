# Theory305 — independent review of the native smooth Prym receiver

Advisory receiver/source-applicability review. No automatic promotion,
corpus mutation, source download, atlas edit or commit. The fresh blind
packet was verified frozen before the source was read. This review does not
claim to audit the full Fourier-duality paper or its imported theorems.

Verdict: accept the explicit smooth-family guard certificate and the bounded
nodal support change. No mathematical correction is required in the reviewed
packet. The actual relative Chow projector conclusion must retain the pinned
source theorem and its complex coefficient convention as separate authority.
The all-A1 singular compactified Prym has not been certified good.

## Pins and exact source scope

Baseline: `8feaa4480de8d777be641dea8927a838a231c082`.

| Reviewed input | SHA256 |
| --- | --- |
| theory305-blind-agent.json | 2c70e223646546c32970f447fd3aaa7fa6a145501337348b6119a66f52b212c8 |
| theory305-corpus-agent.md | ded899563b44014dda6bb3157c85a323787da15d186aeceb883e4c8c7a38183f |
| theory305-corpus-agent.json | 8db08951798cf43ff41e9506548232ef1663aa7383bb400a4e22bceefd6ba43e |
| ../poly-assist/sources/arxiv/2609.31604/source/main.tex | 24b4cc69754b913bd8d21679d640fd46b58e2a5d15abcc725835b3ea38c49df8 |

The source was read directly, read-only, at the complex correspondence
convention and compactified-Prym setup (lines1040–1179), the stated Fourier
correspondences and main theorem (lines1310–1363), the pullback/norm duality
discussion (lines1453–1478), the smooth Poincare route and constant-node
normalization setup (through lines1723–1728), and `prop: U exists`
(lines2026–2038). The source's other papers and the full proofs of its main
theorems were not independently reconstructed here.

## 1. The cover algebra is global and has the asserted compactification

Let C be the smooth completion of y²=x⁵-1, of genus2 with unique point
infinity. The coordinate x has pole divisor2 infinity. Hence x-a is a
regular global section of L² for L=O_C(infinity), and the algebra

    O_(C times B) direct-sum L^-1,
    L^-1 tensor L^-1 --(x-a)--> O

is well-defined on the whole projective curve, not just its affine chart.
Its relative Spec is finite locally free of rank2 over C times B. In
particular its projection to B is flat and projective.

For B=Spec C[a,(a⁵-1)^-1], the two points above x=a are distinct and unramified
for the hyperelliptic map C->P1. Thus x-a has two simple zeros. At infinity
it is a nonvanishing section of L², despite its pole as a rational function.
The double cover is smooth at its two simple branch points and etale away
from them; odd valuations exclude a square in the function field, proving
geometric connectedness and integrality. Riemann-Hurwitz gives genus4.

The affine equation y²=(z²+a)⁵-1 and its infinity chart

    w=1/z, v=y/z⁵, v²=(1+a w²)⁵-w^10

are compatible with that cover, not a separate ad hoc compactification.
For example the base-curve uniformizer x²/y pulls back near infinity as
w(1+a w²)²/v, with nonzero derivative at w=0,v=+/-1. This checks the
claimed unramified extension over the point infinity and identifies the
two disjoint global sections. The derivative with respect to v is+/-2.

The reviewer independently checked, with exact SymPy arithmetic in the
audited environment,

    disc_z((z²+a)⁵-1)=10^10(1-a⁵),
    ((z²+1)⁵-1)/z²=z⁸+5z⁶+10z⁴+10z²+5,
    gcd(h,h')=1, h(0)=5.

Polynomial identities were compared after expansion, not by syntactic
equality of factored expressions. These checks validate equations and
singularity controls, not the Jacobian or source theorems.

## 2. Pullback injectivity and the connected norm kernel

The projection-formula argument is correct with pullback distinguished
from direct image. For a nontrivial degree-zero line bundle gamma on C,

    H0(X_a,c_a^*gamma)
      = H0(C,gamma) direct-sum H0(C,gamma(-infinity))=0.

The first vanishing follows from degree0 and nontriviality, and the second
from negative degree. A trivial pullback would instead have one-dimensional
H0 because X_a is connected and projective. Thus c_a^*:J(C)->J(X_a) has no
nonzero geometric kernel point. Its kernel is contained in J(C)[2] since
Nm composed with c_a^*=[2]; in characteristic0 that subgroup is etale, so
there is no missed infinitesimal kernel.

The norm is surjective because its composition with pullback is surjective.
Its differential is surjective by the same identity. The standard duality
of norm and pullback identifies the norm-kernel component group with the
dual of the pullback kernel. That is a genuine standard Jacobian input,
also explicitly invoked by the pinned source in `prop: Prym has correct
dual`; it is not a conclusion of the H0 calculation alone. With that input,
the relative norm kernel is proper, smooth, and fiberwise connected, hence
an abelian scheme M/B of relative dimension4-2=2.

The16 points of J(C)[2] pull back injectively to M[2]. Their translation
action is free on M. Thus the quotient stack [M/Gamma] is represented by
the abelian quotient scheme M/Gamma; there is no nonidentity inertia over
this smooth base. This would fail without pullback injectivity, so that
step must not be omitted when adapting the receiver.

## 3. Every good-family clause is actually paid

The source requires a fixed smooth projective curve of genus at least2,
a finite flat cover over a smooth quasiprojective base, and projective
integral locally planar fibers before imposing its three good-family
clauses. The preceding construction pays those preliminary conditions.

| Source condition | Receiver-local verification |
| --- | --- |
| M and IB smooth | M is an abelian scheme over smooth B; only B_1=B is nonempty. |
| IM^vee -> IB flat | IM^vee=M/Gamma is an abelian scheme over B. |
| Characterwise full supports | Every translation acts trivially on fiber cohomology; all nontrivial character complexes vanish, while the identity complex is proper smooth pushforward with local-system cohomology and no proper-support perverse summands. |
| delta(B_gamma)>=codim(B_gamma) | The only nonempty sector is B itself, where both sides are0. |
| Generic curves over each support at worst nodal | Every curve over B is smooth. |

Empty sectors are absent/vacuous, not assigned a spurious finite dimension
or codimension. The triviality of character complexes follows from the
finite-character idempotents and their vanishing cohomology sheaves; it
does not require a globally chosen homotopy for all translations.

Here smooth curves have compactified Jacobian equal to ordinary Jacobian,
so the source's compactified norm-kernel receiver is exactly M. Its k=0
normalization data are also valid: normalization is the identity; the
infinity sections are available; and both determinant Hodge line bundles
are trivial because the base coordinate ring is a localization of the PID
C[a]. The smooth Poincare route does not even require constructing node
labels or singular normalization covers.

These checks justify applying the *stated* good-family theorem to this
receiver. Its definition of relative Chow correspondences uses complex
coefficients. The Q appearing later in a homological-realization formula
does not establish rational descent of the actual correspondences. The
packet correctly preserves that distinction. No multiplicative splitting,
octic correspondence, or standing Hodge-family span follows.

## 4. The nodal two-torsion action is genuine

At a=ζ with ζ⁵=1, the polynomial has exactly one double zero at z=0 and
eight other simple zeros. The node has two distinct tangent directions
because h_ζ(0)=5ζ⁴ is nonzero. There are no additional points at infinity
to normalize. Thus the singular fiber is integral of arithmetic genus4,
with one node and normalization of genus3.

The divisor identity div_C(x-ζ)=2P_ζ-2 infinity implies that
eta=O_C(P_ζ-infinity) is2-torsion. It is nontrivial: a principal degree-zero
divisor P_ζ-infinity would give a degree-one map C->P1. The extension by
sqrt(x-ζ) is consequently connected, and all function-field valuations of
x-ζ are even. In characteristic0 this shows that its smooth normalization
is the connected etale double cover associated to eta. The normalized
cover has algebra O_C direct-sum eta^-1; the H0 argument then gives
pullback kernel precisely{O_C,eta}. The five eta classes are distinct by
the same degree-one-map obstruction.

There is a direct additional verification of the claimed fixed locus,
without using the source endoscopic criterion as a black box. The original
finite-flat algebra O_C direct-sum O_C(-infinity) still holds for the
singular curve X_ζ. The H0 proof therefore shows that c^*eta is NONTRIVIAL
on X_ζ, even though nu^*c^*eta is trivial on its normalization. In the
normalization sequence

    1 -> Gm -> Pic0(X_ζ) -> Pic0(normalization) -> 1,

the class c^*eta is the unique nontrivial order-two gluing class, represented
by-1. Its translation has no fixed point on the locally free Picard locus.
This is why killing a line bundle after normalization must not be confused
with triviality on the nodal curve itself.

Nevertheless it has actual fixed points on the compactified boundary.
Choose any line bundle A of degree-1 on the normalization and put F=nu_*A.
This is a rank-one torsion-free sheaf on X_ζ, not locally free at the node.
Its degree is0: by Euler characteristic, deg(nu_*A)=deg(A)+delta=-1+1.
Projection formula gives

    F tensor c^*eta = nu_*(A tensor nu^*c^*eta) = F.

The norm of F is a degree-zero line bundle on C. Since[2]:J(C)->J(C) is
surjective, choose lambda with lambda²=Nm(F)^-1 and replace F by
F tensor c^*lambda. The determinant definition of norm gives

    Nm(F tensor c^*lambda)=Nm(F) tensor lambda²=O_C.

The new sheaf remains eta-fixed and now lies in the actual compactified
Prym fiber. Thus its nonidentity fixed locus is genuinely nonempty at
a=ζ, independently confirming the source's normalization-based support
criterion. This construction is a bounded single-fiber fact, not a claim
about smoothness or the support decomposition of the total compactified
Prym over allA1.

## 5. Remaining singular and source authority boundaries

The genus jump4->3 prevents a smooth proper fiberwise-normalization family
over a connected base containing both the smooth and normalized nodal
fibers. The source's `prop: U exists` only supplies the required data after
shrinking to a constant-node part of an endoscopic support and taking
etale covers. The packet correctly does not globalize that assertion.

The all-A1 cover itself still exists as a finite-flat integral locally
planar curve family. But the smooth-open proof of good compactified Prym
no longer applies verbatim: nonidentity supports and compactified-boundary
fixed points have appeared. Total-space smoothness, inertia flatness, and
characterwise support must be proved separately. The numerical equality
delta=1=codimension at the five candidate supports supplies only one guard.
It neither proves nor disproves all-A1 goodness.

The review accepts the smooth native receiver and this honest reopening
condition. Deep Fourier vanishing, Todd/inertia-normalized Chow projectors,
and their realization remain source-authorized consequences of the pinned
paper, not new proofs in this repository. Main-agent adjudication owns
any publication or atlas/grammar integration of these conclusions.
