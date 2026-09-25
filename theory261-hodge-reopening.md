# Theory261 — native higher-Chow boundary and source-specific Hodge reopening

Baseline: `0892c7c5d55f4c2e04677e3a7822fe7ebecee14d`.
Advisory receiver-local mathematics; `automatic_promotions=0`.
The fixed-fibre perfect objects and split relative cycles below already exist.
This record adds a boundary construction and a scoped semiregularity
obstruction, not a new construction of those inherited objects. Source pins,
roles and finite checks are in `theory261-corpus-review.json`.

## 1. Source contract and the reopened question

Markman v2, [§§1.4–1.5, 7.3–7.4 and 9.3](https://arxiv.org/html/2502.03415v2),
starts with a nonhyperelliptic genus-three Jacobian and theta-twisted ideals
of \(d+1\) generic translates of its Abel–Jacobi curve and its negative,
\(d\ge3\). The transformed rank-\(8d\) reflexive sheaf is initially
**not semiregular**. Cyclic \(G_1,G_2\), each of order \(d+1\), with trivial
intersection, general position, and isogeny descent supply the semiregular
replacement. The coprimality step uses even \(d\); replacing odd \(d\) by
\(4d\) preserves the quadratic field. Rank-normalized
\(\kappa=\exp(-c_1/r)\operatorname{ch}\) requires \(r\ne0\).
The general twisted deformation statement is Conjecture 7.3.9; §7.4 proves
the abelian-family case, more generally the extending-projective-Brauer-class
case. All relevant Chern components must remain horizontal Hodge classes.
Theorem 1.5.1 gives algebraicity of Weil classes on polarized Weil-type
abelian sixfolds of discriminant \(-1\); Corollary 1.6.1 concerns abelian
fourfolds. These are source-scoped results, not octic statements.

The native question is consequently not “does a perfect object exist?”
Theory125 constructed \(\mathcal F_{\rm alt}\), Theory130 constructed
the nonsplit \(E_{11}\), and Theory248 constructed a relative graph–join
cycle on a specified split octic family. The question is whether a named
source mechanism changes their actual native obstruction or supplies a new
same-family cycle.

## 2. A definite semiregularity obstruction for the split object

Let \(E=\bigoplus_i E_i\) be a split finite sum of perfect objects on a smooth
variety. For each summand write \(e_i\) for its degree-zero projector.
Naturality of the Atiyah class gives
\[
 e_i\operatorname{At}(E)=\operatorname{At}(E)e_i.
\]
Thus every power of the Atiyah class is block diagonal. If
\(u\in\operatorname{Ext}^2(E_j,E_i)\), \(i\ne j\), regarded as an
endomorphism of \(E\), then \(u=e_iue_j\), and graded trace cyclicity gives
\[
 \operatorname{Tr}\bigl(u\operatorname{At}(E)^q\bigr)
 =\operatorname{Tr}\bigl(e_je_i u\operatorname{At}(E)^q\bigr)=0.
\]
There is no sign ambiguity in moving the degree-zero projectors. The same
argument applies to \(\exp(\operatorname{At})\) or
\(\exp(-\operatorname{At})\) and to shifted summands: a shift changes the
diagonal supertrace sign, not the vanishing of an off-diagonal trace.

Apply this to the genuine Theory125 object
\[
 \mathcal F_{\rm alt}
 =\bigoplus_{|e|\ {\rm even}}\mathcal O_{P_e}
 \ \oplus\!\bigoplus_{|e|\ {\rm odd}}\mathcal O_{P_e}[1].
\]
The Theory127 ordered-pair Ext table has diagonal dimension \(216\);
the nonzero off-diagonal degree-two dimensions are \(36\), \(24\), and
\(24\), for the two directed edge sectors and distance-two sector.
These are direct summands of \(\operatorname{Ext}^2\), so
\[
 \dim\ker\sigma_{\mathcal F_{\rm alt}}\ \ge\ 36+24+24=84.
\]
Therefore this particular split perfect object is **not semiregular**.
The bound is a corollary of the actual old Ext groups and the projector
argument, not a numerical proxy for an unconstructed trace matrix.
No exact rank on its remaining diagonal sector is asserted.

This also excludes two cheap repairs. A common line-bundle twist preserves
the block decomposition, and adding a split vector bundle, for example
\(\mathcal O_X\), leaves the same off-diagonal subspace in the trace kernel.
In particular making the rank positive by
\(\mathcal O_X\oplus\mathcal F_{\rm alt}\) does not make it semiregular.
This is a new explicit obstruction to that source-inspired repair, not a
reproof of the older plane-obstruction calculations.

The argument **does not apply** to Theory130's
\(E_{11}=\operatorname{Tot}(A_{11},q)\): the nonsplit differential changes
the endomorphism complex and the displayed summand projectors need not be
closed. Its \(564\)-dimensional Ext2 receiver and source-bounded rank-\(543\)
composition do not determine its semiregularity kernel. Theory131's
residual \(0\) through \(21\) and chain-cocycle/Atiyah obligations remain
unchanged. Both \(\mathcal F_{\rm alt}\) and \(E_{11}\) have rank zero on
the octic, because they are supported on codimension-two planes;
substituting either directly into a formula dividing by rank is undefined.

There is a separate native-map obstruction. A smooth octic fourfold
\(X\subset\mathbf P^5\) has \(H^1(X,\mathbf Q)=0\) by weak Lefschetz,
hence \(\operatorname{Alb}(X)=0\). Every morphism from \(X\) to an abelian
variety is constant. Pullback along such a morphism cannot yield a
positive-codimension cycle class from the abelian source. This excludes a
direct-morphism transfer, not an independently constructed correspondence,
derived kernel, or a different geometric receiver.

## 3. Higher Chow in the new mixed-Tate source: corrected target

Theorem `strong property` in
[Hlavinka, 2609.19744v1](https://arxiv.org/abs/2609.19744v1), mirrored
`main.tex` lines 357–364, says that for a mixed-Tate variety over a
number field, with an embedding into \(\mathbf C\), the realization
\[
 \operatorname{Hom}\bigl(\mathbf Q(i)[2i+1],M^c(X)\bigr)
 = CH_i(X,1)_{\mathbf Q}
 \longrightarrow
 \operatorname{Gr}^W_{-2i}H^{BM}_{2i+1}(X(\mathbf C),\mathbf Q)
\]
is surjective. Here \(CH_i(X,1)\) uses homological indexing; if \(X\) is
smooth of pure dimension \(d\), it is \(CH^{d-i}(X,1)\).
This does not assert injectivity or surjectivity onto all Deligne cohomology.
The adjacent degree-zero theorem is a different cycle-class isomorphism.

The wave-34 sweep's “ordinary only/no higher Chow” summary is thus too narrow.
The read-only mirror is untouched; this packet records the corrected intake.
No assertion that an octic, its total family, or a curve of positive genus
is mixed Tate is made.

### Native \( \mathbf G_m \) calibration

Take \(U=\mathbf P^1_k\setminus\{0,\infty\}\), \(k\) a number field.
Localization, or the divisor presentation of \(CH^1(-,1)\), gives
\[
 CH_0(U,1)=CH^1(U,1)=k[t,t^{-1}]^\times
          \cong k^\times\oplus\mathbf Z\{t\},
 \qquad
 \partial\{ct^n\}=n([0]-[\infty]).
\]
The boundary is written with the cubical \(0-\infty\) convention. It is
a divisor boundary on the compactification, not the internal cycle
differential of a class on \(U\), which vanishes. The two boundary points
have equal classes in \(CH_0(\mathbf P^1)\), so their difference is
precisely the kernel in the localization sequence.

Topological Borel–Moore localization gives
\[
 H^{BM}_1(U,\mathbf Q)
 \cong\ker\bigl(H_0(\{0,\infty\},\mathbf Q)
                \longrightarrow H_0(\mathbf P^1,\mathbf Q)\bigr)
 =\mathbf Q([0]-[\infty]).
\]
It has weight zero. Thus \(\{t\}\) explicitly maps to its generator and
realizes the Strong Property target for \(i=0\).
Constants map to zero in this weight-graded Betti target.
In particular \(\{2\}\ne0\) in \(k^\times\otimes\mathbf Q\) but has zero
image here: the surjection is not an isomorphism. This does not say the
Deligne regulator of \(\{2\}\) vanishes.

For distinct rational \(a_1,\ldots,a_r\), the same calculation on
\(\mathbf P^1\setminus\{a_1,\ldots,a_r,\infty\}\) constructs
\(c\prod_j(t-a_j)^{n_j}\), with boundary
\(\sum_j n_j[a_j]-(\sum_j n_j)[\infty]\). The \(r\) unit classes
\(\{t-a_j\}\) span the weight-zero \(H^{BM}_1\) target. This is an
explicit native open-boundary construction, not just an invocation of
mixed-Tate existence.

## 4. A new nonzero-boundary class on the existing octic family

Use exactly the Theory248 cover and cycle:
\[
 T=\mathbf A^1_{\mathbf C}\setminus\{2,-2\},\quad
 S=\{(t,a):a^4(1-t^2/4)=1\},\quad b=ia^2.
\]
Let \(\pi:\mathcal X\to S\) be its smooth split octic family
\[
 x_0^8+x_1^8+t x_0^4x_1^4-x_2^8+
 x_3^8+x_4^8-t x_3^4x_4^4-x_5^8=0.
\]
The inherited actual relative class
\[
 \mathcal A_S
 = j_*\pi_W^*\left[
      \frac{1-\tau_1^*}{2}
      (\phi_t\times\phi_{-t})^*\Gamma_{j_t}
   \right]\in CH^2(\mathcal X)_{\mathbf Q}
\]
uses the degree-eight quotient curves, reciprocal graph over \(S\), the
surviving involution, and the relative \(\mathbf P^1\)-join bundle.
Those are already constructed. Representatives are horizontal and specialize
to the fibrewise cycle. In particular its class on \(p_0=(0,1)\) has a
nonzero primitive cohomological component.

Put \(D=\pi^{-1}(\{t=0\})\) and \(U=\mathcal X\setminus D\). The
regular function \(t\) is invertible on \(U\). Define
\[
 \Xi=\mathcal A_S|_U\cdot\{t\}\in CH^3(U,1)_{\mathbf Q}.
 \tag{4.1}
\]
This can be represented directly: for every horizontal codimension-two
component of a representative of \(\mathcal A_S\), take the graph of its
invertible function \(t\) in the cubical coordinate. The graph has
codimension three in \(U\times(\mathbf P^1\setminus\{1\})\) and has no
\(0\)- or \(\infty\)-face on \(U\). Proper pushforward of the original
join representative commutes with this product. Thus this is an actual
higher-Chow cycle, not an unspecified regulator preimage.

At \(t=0\), \(a^4=1\). There are four distinct points
\(p_j=(0,i^j)\); \(\partial(a^4(1-t^2/4)-1)/\partial a=4a^3\ne0\).
Consequently \(t\) is a local parameter at **each** \(p_j\), of
valuation one. There is no multiplicity four at the chosen point.
Closing the graph over \(\mathcal X\), its \(0-\infty\) boundary is
\[
 \partial\Xi=
 \bigl(\mathcal A_{p_0},\mathcal A_{p_1},
       \mathcal A_{p_2},\mathcal A_{p_3}\bigr)
 \in CH^2(D)_{\mathbf Q}
 =\bigoplus_{j=0}^3CH^2(X_{p_j})_{\mathbf Q}.
 \tag{4.2}
\]
This is equivalently the product rule in higher-Chow localization.
The boundary is nonzero because its \(p_0\) component has nonzero
cohomology. Hence \(\Xi\ne0\).
The four fibre cycles are not identified or summed after forgetting the
cover; their parameter-branch labels are retained.

For \(ct^m\), \(c\ne0\), the boundary is \(m\) times (4.2); an inverse
unit reverses its sign. A constant unit such as \(\{2\}\) has zero
boundary. After a genuinely ramified local substitution \(t=r^e\), the
boundary gains the factor \(e\); the degree-four étale cover above does
not do that. These are exact falsifiers of coefficient and base-cover
confusion.

The total dimension is five. Thus the source of (4.1) is
\(CH^3(U,1)=CH_2(U,1)\), not \(CH_1\) or \(CH^2(U,1)\), and the
localization target on the dimension-four fibres is \(CH^2=CH_2\).
The corresponding BM degrees are \(5\to4\), with the possible
weight-\(-4\) interface. This grading identifies the target; it does
not assert mixed Tateness or Strong Property for \(\mathcal X\).

The class is decomposable and the boundary lies over an artificially
punctured **smooth** central fibre. It is not an indecomposable class,
a solution of the \(t=\pm2\) collision, or a nonsplit algebraic spread.
On a fibre with \(t=s\ne0\) it restricts to
\(\mathcal A_s\cdot\{s\}\). The product-compatible regulator has the
usual logarithmic unit factor with its \(2\pi i\), branch, and period
quotient retained; the finite checker does not construct a full relative
Deligne or Gauss–Manin comparison.

The previously proved Theory249 nonsplit obstruction is unchanged:
a flat continuation of this particular labelled class across its named
mixed perturbation fails the same-family period test. Changing
semiregularity technology cannot remove that necessary Hodge condition.
Neither that result nor (4.2) excludes other classes, other directions,
or a new source of correspondences.

## 5. Same-family curve check: zero normal function and a producer mismatch

The quotient curve in this actual family is
\[
 D_t:\quad Y^2=1-tX^4+(t^2/4-1)X^8,\qquad t^2\ne4.
\]
On \(S\) its two points at infinity are labelled by
\(Y/X^4=\pm1/b\). Put \(z=1/X\) and \(v=Yz^4\).
Then
\[
 dX/Y=-z^2\,dz/v,\qquad v(0)=\pm1/b\ne0.
\]
There are no other zeros or poles: at a finite simple branch point,
the local square-root parameter cancels the apparent \(Y\) denominator.
Therefore
\[
 \operatorname{div}(dX/Y)=2p_++2p_-=K_{D_t}.
 \tag{5.1}
\]
For the two markings with \(m_+=m_-=1\), the normal function of
2609.22901 is exactly
\[
 \nu=4(p_++p_-)-2K_{D_t}=0
\]
in the relative Picard group. Its pullback to this family and all its
derivatives vanish. The source theorem's ambient codimension \(g-1=2\)
on the Abelian stratum is a rank statement in an étale chart of
\(\mathcal M_{3,2}\), not rank two on this special one-dimensional
base. This is a concrete same-family hostile to using that normal
function as a detector of the octic graph cycle.

The canonical basis \(dX/Y,X\,dX/Y,X^2dX/Y\) maps \(D_t\) to the conic
\([1:X:X^2]\); it factors through the degree-two hyperelliptic quotient.
Hence every \(D_t\) violates the nonhyperelliptic input condition of the
explicit secant-sheaf producer in §1. Its broader source theorem is not
refuted. A new nonhyperelliptic curve changes the receiver and requires
an actual same-family correspondence back to the octic; it may not
replace \(D_t\) silently.

## 6. Authority, alternate routes and successor

New receiver-local mathematics comprises the split trace-kernel obstruction,
the explicit open-curve unit realization, the variable-unit class (4.1) with
nonzero labelled boundary (4.2), and the marked-curve calculation (5.1).
The Markman and mixed-Tate general theorems remain source-scoped. The finite
Python functions check valuations, branch multiplicities, homological
indices, inherited Ext-sector arithmetic, and canonical-divisor orders.
Thirteen tests pass; they do not verify geometric existence by computation.

The direct cubical graph and localization-product proofs of (4.2) are both
retained. The direct unit/divisor proof of the mixed-Tate calibration avoids
assuming the general source theorem, while matching its exact target.

Strong successors are: compute the actual chain Atiyah map for nonsplit
\(E_{11}\); construct a genuinely source-compatible changed object rather
than rank stabilization; or construct a boundary cycle at a genuine
semistable collision with component and regulator controls. A same-family
correspondence from a source-compatible abelian construction is a separate
open producer obligation. None of the fifteen standing hard benchmark
obligations is discharged here.

