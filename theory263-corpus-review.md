# Theory 263: exact-source challenge of four Wave 35 docks

Baseline `c8c47569e3a0f4c495f30f99e07b3e9d25bd68f9`; fresh blind packet
was frozen before this conditioned read. Mirror access was read-only. Source
identity is the archive and TeX byte digest in the companion JSON; the mirror
metadata gives retrieval date `2026-09-25` but no version suffix, so none is
invented. `automatic_promotions = 0`.

Outcome: a new native ramified graph-boundary compatibility proof; a usable
deck-quotient contract and explicit multiplicity control; a corrected
classifying-space obstruction; and an exact counterexample to an advertised
projective-braid factorization. Scout `PROVED` labels are not promotion input.

## 1. 2609.26239: fixed-pole base change is not degeneration transport

Read the main theorem `thm:introduction-fixed-pole-dm-family` (TeX 274–328),
the scope disclaimer (234–245), definition
`ass:fixed-pole-orders-dm-family` (2280–2333), perfect-complex lemma
(1209–1283), and the Katz–Oda exactness theorem/proof (2011–2264).

The source supplies filtered algebraic vector bundles for a proper smooth
tame DM family over a smooth connected finite-type complex base, with labelled
relative SNC boundary, fixed polar multiplicities on every geometric fibre,
and projective coarse fibres. Derived direct-image base change is arbitrary
finite-type; bundle-level base change follows from local freeness. The
connection is asserted functorial under **smooth** base change. These are
different clauses and must not be merged.

The inspected proof's portable core is concrete: an integrable connection
makes the coherent total cohomology locally free; finite-support transition
cones and fibrewise injectivity give a finite sum of upper-semicontinuous
nonnegative dimensions with constant sum. Every summand is then locally
constant. Perfectness over a reduced base turns constant fibre cohomology into
locally free cohomology and base change. Source dependencies are retained,
not independently reproved here.

Valid contract: `PerfectFiniteSupportFilteredSystem + FibrewiseInjectiveMaps
+ LocallyFreeTotalCohomology + ReducedBase` gives locally free level/cone
cohomology and strict base-change-compatible inclusions, under the displayed
derived-fibre comparisons. A finite FilteredSPC matrix with kernel stability
does not supply these geometric inputs; conversely the bundle theorem does
not certify a prescribed matrix operator preserves a quotient kernel.

For the T249/T262 collision, `R=za` is not a smooth relative map at its nodes;
the product remains singular. There is no supplied potential, Yu lattice,
singular regulator, or comparison to the required fourfold periods. Arbitrary
base change of a smooth family cannot add a fibre outside that family's base.
The source itself explicitly excludes degenerate central fibres. The proposed
solid-base-change/X1 dock also changes category and is not a fill.

Positive native response: `theory263-hodge-bridge.md` independently resolves
`zs=R²`, extends the reciprocal through the rational bridges, proves their
odd graph differences principal, and obtains
`∂f_U^*Ξ=2β_tilde`, `f_0*β_tilde=β≠0`. This is a genuine same-family
prerequisite on the quotient model, **not** an application of the source
theorem and not a fourfold hard-gate discharge.

## 2. 2609.25140: quotient the labelled presentations, not only their images

Theorems `thm:introquotient` (138–145) and `thm:mapquotient` (449–467)
require a compact connected **two-sided weakly special square complex**.
Product objects are equivalence classes of local isometries from products of
graphs with embedded coordinate fibres. Common-factor diagrams retain the
actual factorization maps, repeated vertex classes, face incidences and
stabilizer permutations. The completion lemma (316–327) and orbit argument
(329–344) feed the quotient proof. The completion step cites earlier work;
it has not been independently reproved in this packet.

Source-scoped contract: such a native square complex and its compatible
elevations yield the labelled intersection complex as its universal-cover
deck quotient. Barycentric subdivision removes inversions and supplies
embedded closed simplex cells. The un-subdivided quotient need not be regular.
Full simplex stabilizers equal downstairs product-base groups under the
additional simplicity hypothesis, not unconditionally. An arbitrary five-point
metric fixture is not a square complex or a CAT(0) universal-cover pilot.

A directly reconstructed positive control is the source's diagonal torus
(696–712): `(C6×C6)/<(3,3)>` has 18 vertices; the product presentation has
36 vertices and is two-to-one. Each coordinate fibre nevertheless embeds,
because the nontrivial diagonal translation changes both coordinates. The
deck lattice is `L=<(6,0),(3,3)>`, whereas the product presentation contributes
`6Z×6Z`, of index two in `L` (determinants 18 and 36). Thus source image,
presentation multiplicity and full stabilizer really are distinct data.
This gives a small native presentation/isotropy hostile without pretending it
is a Lie-building globalization theorem. It is a source-inspired independent
finite argument, not validation of every theorem in the paper.

## 3. 2609.26260: a proof gap in the advertised gluing counterexample

Inspected the P1-localization construction (139–164), the `Gm` example
(399–405), and `Failure of Gluing` (488–515). The gluing theorem is **not
verified by this read**.

The source defines `h_S(X,t)(Y)=*` if `Y_Z` is empty. It takes
`S=Spec k[x]`, `Z=(x)`, `X=A1_S`, and the zero partial section. For `Y=S`,
the sections are `x k[x]`, including `0` and `x`. For `Y=U=Spec k[x,x^-1]`,
the sections are a **singleton**, not `x k[x,x^-1]`. The proof then
identifies the functor with `aR` without preserving that case distinction and
proposes multiplication `r↦rb` as a map to the affine-line local object.

With `b=1`, the proposed images of `0,x` restrict to different elements of
`k[x,x^-1]`, although both sections restrict to the same element of `h(U)`.
This violates naturality. Allowing an arbitrary section `b∈R` without a
compatible global choice also does not define a natural transformation.
Consequently the displayed noncontractibility proof does not establish the
claimed failure of the localization square. This is a precise proof-gap
finding, **not a proof that gluing holds**, nor a verdict on the whole paper.
Reopening requires a valid local target and an actual natural transformation,
or an independent argument for that square.

A valid, separately reconstructed obstruction survives: `Gm` is P1-invariant
(units on `P1_T` are units on `T`), but `B_nis Gm` is not P1-local, since
`Pic(Spec k)=0` and `Pic(P1_k)=Z`. Thus object invariance does not survive this
classifying-space construction automatically. The source prints
`Pic(P1_S)=Pic(S)⊕Pic(S)`, false already for a field; the relevant projective
bundle formula adds the integer degree summand. This corrected obstruction
is useful for testing proposed derived/localization adapters, but cannot be
relabelled as the missing six-functor gluing proof. No condensed/perfectoid
claim is changed by a statement in this different localization category.

## 4. 2609.29058: exact falsification of the scalar Alexander-factor claim

The source attributes the lift description to prior work (324–326):
`pcl(β)` lifts to `cl(β Δ_n^{-1} β Δ_n)`. We did not recheck the figures or
the cited topological proof. Its subsequent Corollary 2.15 (370–380) asserts,
for **all** `n≥2`, an Alexander expression with factor
`f(t^(n/2)) f(-t^(n/2))`, `f∈Z[t,t^-1]`.

The intervening matrix identity is valid; the stated scalar substitution is
false. For `n=3`, `β=σ1`, take the standard reduced Burau matrices

\[
S_1=\begin{pmatrix}-t&1\\0&1\end{pmatrix},\quad
S_2=\begin{pmatrix}1&0\\t&-t\end{pmatrix},\quad
D=S_1S_2S_1=\begin{pmatrix}0&-t\\-t^2&0\end{pmatrix}.
\]

They satisfy the braid relation and `D²=t³I`. With
`U=S1 D=[[-t²,t²],[-t²,0]]`, direct multiplication gives

\[
\det(I-t^{-3}U^2)=1+t+t^2.
\]

But `f(y)f(-y)` has only even powers of `y`; substituting `y=t^(3/2)`
therefore has exponents only in `3Z`. It cannot equal `1+t+t²`. Even allowing
an Alexander monomial unit leaves three exponent residues, so cannot rescue
the claimed sparse form. Here `βτ(β)=σ1σ2`, whose standard closure is an
unknot, and the displayed Alexander prefactor cancels `1+t+t²` to one.

The exact test in `tests/test_theory263_hodge_bridge.py` independently
multiplies both braid words, verifies the central-square identity and computes
this determinant with rational Laurent arithmetic. The **correct portable
identity** is

\[
\det(I-t^{-n}U(t)^2)=
\det(I+t^{-n/2}U(t))\det(I-t^{-n/2}U(t)),
\]

over the extension adjoining `t^(1/2)` if needed. The coefficients still
depend on `t`; they cannot be silently replaced by a fixed one-variable `f`.
For odd `n`, this can be viewed as a quadratic-extension norm with the stated
coefficient ring retained. It gives no `nZ` support restriction.

The source's two non-projective-closure examples (464–531) explicitly use
that false support restriction; these particular proofs are therefore not
admitted as benchmark counterexamples. The examples themselves are not shown
false here. Separately, the affine iff statement/proof (427–452) moves from
existence of a disjoint embedded RP2 to a missed diameter in the fixed braid
diagram without proving that step. We do not use its necessity direction.
Word occurrence of `σ_k` is also not subgroup membership: insertion of
`σ_k σ_k^-1` changes occurrence but not the braid. A normal-form membership
test alone would not repair the topological gap.

## 5. Dispositions and next receivers

Deep-read cards: `C003` restricted smooth theorem plus native Hodge response;
`C005` guarded deck-quotient contract and explicit index-two control;
`C007` exact scalar-corollary falsifier and downstream proof quarantine;
`C104` gluing proof gap plus corrected `Gm/BGm` obstruction. These updates
are append-only local review, not edits to Wave35's mirrored scout records.

`C004/2609.26336` was optional and intentionally deferred: a new D-module
receiver is outside this native bridge scope. No conclusion on its theorem
is made. Other Wave35 cards remain scout-level in this reader's packet; their
full identifiers/dispositions are in the JSON, including the independently
handled tropical and spanning-tree lanes. No unreviewed card is promoted.

Strong successor: finish the T249 plane-cover node maps into the explicit
refined quotient, then construct the proper/refined fourfold join comparison.
Orthogonal successor: represent localization natural transformations and
coefficient-ring extensions as typed objects, so the two source errors become
small replayable hostile controls rather than source-authority shortcuts.
