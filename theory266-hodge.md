# Theory266 — resolved join and the coinvariant image test

Mathematical argument for main adjudication. Coefficients are
rational, the base is the selected finite cover of the split octic family,
and the puncture is either inherited collision. This is not a general Hodge
conjecture argument. Source-scoped foundations and executable linear checks
are distinguished below.

## The resolved join exists without resolving the entire fourfold

Let S be Theory265's projective regular semistable surface model, with its
proper maps to the two original plane-curve families. Pull their tautological
line bundles back to S and call them L and L'. Use the lines convention
for projectivization (dualize under the quotient convention). Then

\[
W=\mathbb P_S(L\oplus L')\xrightarrow{p}S,
\qquad j:W\longrightarrow\mathcal X
\]

is an actual projective map into the original octic family. The two line
bundles inject into disjoint three-coordinate blocks of the trivial rank-six
bundle. Their projectivized sum therefore defines j everywhere. If the two
degree-eight defining forms are f and g, its equation is verified by

\[
(f+g)(\lambda u,\mu v)=\lambda^8f(u)+\mu^8g(v)=0.
\]

The total space W is regular and its central fibre is reduced SNC, since it
is a projective-line bundle over S. Over the punctured smooth base, on the
open set with both coordinate blocks nonzero, the two projected curve
points and the joining line coordinate are recovered uniquely. At central
node pairs there are still exceptional fibres, even with both blocks nonzero.
The dense-open uniqueness suffices: W resolves the relative join
image. It is not a resolution of the entire octic: its generic fibre has
dimension three, whereas X has dimension four. Nor does the original octic
total space thereby become regular or semistable.

On the punctured base let D be the primitive divisor correspondence on the
plane product from Theory265 and set

\[
A=j_*p^*D\in CH^2(X)_{\mathbb Q},\qquad
\Xi_X=j_*p^*(D\cdot\{R\})=A\cdot\{R\}
\in CH^3(X,1)_{\mathbb Q}.
\]

The equality is the projection formula, with R pulled from the base. The
same actual generic cycle, not a numerically similar replacement, is used.
Homological higher-Chow localization and flat/proper functoriality give the
boundary construction

\[
\beta_X=j_{0*}p_0^*\beta_S\in CH_2(X_0)_{\mathbb Q}.
\]

This formula needs no fictitious flat map to the singular fourfold and no
equivariant resolution of S. By itself it does not prove nonvanishing of
the pushforward, so the image test is separate.

## Fibre injectivity is insufficient; a compatible retraction is enough

For linear maps J:V→H, T_V and T_H with T_HJ=JT_V, injectivity of J does
not imply injectivity on coinvariants. A fixed one-dimensional V can embed
as the image of T_H−1 in a two-dimensional unipotent Jordan block.

The sufficient extra datum is a retraction r satisfying

\[
rJ=1,\qquad rT_H=T_Vr.
\]

If Jv=(T_H−1)w then v=(T_V−1)rw. Thus the induced map on coinvariants is
injective. A supplied detector P with P(T_V−1)=0 transfers to Pr on H,
with PrJv=Pv. The same argument applies to compatible nilpotent operators
N when they are actually defined; ambient unipotence is not assumed merely
because the curve source is semistable.

There is a constructive pairing version. Suppose Q is a nondegenerate
T_H-invariant rational bilinear form and its restriction to im J is
nondegenerate. In bases, put

\[
G=J^\mathsf TQJ,\qquad
r=G^{-1}J^\mathsf TQ.
\]

Then rJ=1. The Q-orthogonal complement of im J is T_H-invariant, so r is
equivariant. Isotropic restriction, missing equivariance or an unverified
inverse invalidates this construction. Nondegeneracy of Q on all of H does
not imply nondegeneracy of G.

## Why the octic join supplies that datum

On the smooth punctured family, the algebraic join induces a rational
morphism of pure variations of Hodge structure

\[
J:(H^1(C)\otimes H^1(C'))(-1)\longrightarrow H^4_{\rm prim}(X).
\]

The equal-degree smooth-hypersurface join is injective by
[Ran, §4, Theorem4.8](https://www.numdam.org/item/CM_1980__42_1_121_0.pdf).
Its universal local-system construction also makes the family variance
explicit. Here both factors are smooth degree-eight plane curves; the
target is the smooth split degree-eight fourfold away from the puncture.
This use is not an injectivity assertion on a singular central fibre.

The primitive target carries its rational polarization. Its restriction to
the sub-Hodge structure im J is nondegenerate: otherwise a nonzero vector
orthogonal to im J would pair to zero with its Weil-transformed conjugate,
contradicting positive definiteness of the associated Hodge metric.
The complement is rational and flat because both J and the polarization
are flat. It therefore gives the required rational monodromy-equivariant
retraction, not merely a fibrewise choice of vector-space complement.

Theory265's class gamma_C lies in the indicated H1⊗H1 sector and is nonzero
in the source monodromy coinvariants. Its detector was the odd projector
after the degree-64 trace. Composing that detector with r proves

\[
[J\gamma_C]\ne0\quad\hbox{in}\quad
H^4(X_{\eta},\mathbb Q)/(T_X-1)H^4(X_{\eta},\mathbb Q).
\]

In particular, the octic image does not vanish in this nearby local-system
receiver. This uses a polarized split injection; a general proper
pushforward, or an unweighted descent to the smaller parameter base, need
not have this property.

## Regulator boundary and the dimension guard

In the positive Kummer normalization, the local regulator of
Xi_X=A·{R} has branch increment cl(A)=J gamma_C. The preceding detector
therefore proves a nonzero topological singularity class. The generalized
normal-function target is H4(X)(3), of weight−2, not the ordinary
intermediate Jacobian J2 of the fourfold.

Admissibility and the precise mixed-Hodge interpretation must be sourced
at the correct scope. Sasaki's primitive higher-cycle admissibility theorem
and its later singularity/support comparison are different statements.
The latter's p≥d guard used in Theory265 is false here: p=3,d=4,n=1.
It cannot be cited unchanged. The separate admissibility theorem labelled
`Zucker` in the pinned Sasaki source applies to a global primitive higher
cycle on a smooth projective family. Here the fibrewise generalized Hodge
class vanishes over Q by weight, so the primitive hypothesis holds. The
cycle is an actual global higher cycle over the punctured base, not just a
flat cohomology class. The n=1 decomposable regulator current in KLM is
log(R) times the cycle current of A. Thus its extension is the pushout of
the Kummer extension by the algebraic flat class cl(A), and its branch
increment is precisely cl(A). This identifies the topological singularity
without invoking the dimension-restricted residue proposition.

The source passages, hashes and the distinct scopes are retained in
[the exact-source review](theory266-hodge-source-review.md). Positive
orientation and log(R)/(2 pi i) fix the normalization. Replacing R by R^k
multiplies the increment by k; k=0 is zero and k nonzero retains detection.
Using N=log(T) requires a stated unipotent monodromy hypothesis; the
argument above only requires T-1. No unproved singular-central-fibre
cycle-class comparison is inferred from the finite linear pilot.

Three reusable linear statements are kernel-checked in
[Theory266Transport.lean](env-lean/EnvLean/Theory266Transport.lean): an
equivariant retraction preserves exclusion from an image, and transporting
a detector preserves annihilation and its value. These formalize only the
linear kernel, not the geometric join, source foundations or Python code.

The remaining geometric obligations are an explicitly controlled ambient
fourfold semistable model, its exceptional/weight-spectral coordinates,
and a coefficient-correct central support/nearby comparison. General
nonsplit deformation, the full rational Hodge span, integral saturation,
and regulator indecomposability remain outside this conclusion.
