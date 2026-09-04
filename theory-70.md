# Theory 70 — stacky descent, Hochster reconstruction, and rank-skipping incidence

Status: promoted scoped theory. Date: 2026-09-04.

## 1. The arranged reconstruction packet

Let `(W,S)` be a finite Coxeter system and `K` a labelled simplicial complex
on a subset of `S`. The campaign supports the packet

\[
\mathfrak D(W,K)=
(\mathcal C_W,\{M_{W,D},E_D\}_D,
 \mathcal B_K,\{K_D\}_D,\operatorname{Tor},
 \operatorname{Path},\mathcal R,\mathcal F,\Gamma).
\tag{70.1}
\]

Here `C_W` is the parabolic coefficient diagram, `M_(W,D)` retains internal
Coxeter labels and degrees, `E_D` carries incidence support, `B_K` is the
normalized simplicial replacement, `K_D` is an induced subcomplex,
`Tor` is the squarefree Stanley–Reisner observer, `Path` retains rewrite and
word histories, `R` contains typed residuals, `F` contains genuine higher
fillers, and `Gamma` records side, domain, connectivity, coefficient, and
realization guards.

This is not one new universal object. It is a typed complex of exact
adapters. Its central lesson is that arranging simple local objects produces
meaning along four independent coordinates: internal labels, incidence,
history/coherence, and observer residuals.

## 2. Descent-support factorization precedes every fold

For `D subset S`, define

\[
M_{W,D}=\bigoplus_{\operatorname{Des}_R(w)=D}
            \mathbb Z[2\ell(w)]
\tag{70.2}
\]

and let `E_D(I)` be `Z` when `I` is disjoint from `D` and zero otherwise,
with identity maps inside the support and zero maps on exit. Then the
coefficient diagram admits the natural based isomorphism

\[
\boxed{
\mathcal C_W\cong
\bigoplus_{D\subseteq S}M_{W,D}\otimes E_D.
}
\tag{70.3}
\]

The proof is the minimal-coset criterion

\[
w\in W^I\iff I\cap\operatorname{Des}_R(w)=\varnothing.
\tag{70.4}
\]

It is pointwise and natural before bar construction, homology, or geometry.
It cleanly separates Coxeter coefficients from complex incidence while
retaining every individual `w` label. Replacing `M_(W,D)` by a descent
polynomial is a useful virtual aggregation but is no longer reflecting.

## 3. The bar complex is an exact nested fold

The normalized parabolic bar differential preserves `w`, uses the parabolic
map on its first face, and ordinary alternating faces thereafter. Its square
vanishes integrally. Splitting by `w` gives literal based relative
order-complex blocks. Two explicit integral strong deformation retracts then
produce

\[
\boxed{
\mathcal B_K(W)\simeq
\bigoplus_{D\subseteq S}
M_{W,D}\otimes
\Sigma\widetilde C_*(\operatorname{sd}K_D).
}
\tag{70.5}
\]

The first retract cancels a relative cone by unit pivots and retains its
projection, inclusion, and homotopy matrices. The second uses the closure
map `I -> I intersect D` and the order-homotopy prism. The augmented
degree `-1` is represented by the relative apex rather than silently removed.

This is an integral algebraic Morse fold. Singular Schubert closures prevent
its promotion to a geometric Forman collapse without an additional regular
model.

## 4. Arrangement itself can create torsion and detect homotopy

On every tested inclusion of labelled rank-three complexes, the quotient of
the complete `A3` parabolic bar map is acyclic exactly when every
induced-subcomplex quotient is acyclic. The closure fold is literally natural
for these inclusions. The source theorem promotes this chain detector to a
homotopy detector only for its simply connected Weyl realizations and stated
maps; homology does not classify arbitrary spaces.

A six-vertex triangulation of `RP^2` contributes a `Z/2` summand in total
degree 44 over a rank-six Weyl system even though the individual Schubert
cellular pieces are free and even. Thus

\[
\boxed{\text{new global torsion can be carried by incidence among free local pieces}.}
\tag{70.6}
\]

Ghost supports, a wrong first-face sign, and a homology-sphere control show
that augmentation, orientation, and connectivity guards are structural.

## 5. Hochster and Koszul give the exact factorization chart

For a field `k`, complementing a squarefree Koszul wedge by its face and
applying the solved integral shuffle-sign gauge gives the chain adapter

\[
\operatorname{Tor}^{k[x_s]}_i(k[K],k)_D
\cong
\widetilde H^{|D|-i-1}(K_D;k).
\tag{70.7}
\]

Together with (70.5), this creates the exact guarded cospan

\[
\text{descent block}
\longleftrightarrow
\widetilde C(K_D)
\longleftrightarrow
\text{squarefree Koszul/Tor block}.
\tag{70.8}
\]

The same formula specializes correctly to boundaries, a rank-one
polyhedral product, the uniform matroid `U(2,4)` through a Tutte evaluation,
and homology-sphere Alexander symmetry. None of these additive observers
constructs cup products, equivariant structure, or Poincaré duality.

There is nevertheless a reflecting rung. The full labelled row
`beta_(1,D)` records exactly the minimal nonfaces and hence reconstructs the
labelled simplicial complex. Total Poincaré series, unlabelled descent
profiles, and fibre cardinalities do not.

## 6. Coxeter elements retain a higher word history

Every reduced-expression fibre in the finite fixtures is connected by single
Coxeter braid moves. Its terminal letters recover right descents, while
lexicographically chosen sections leave explicit braid paths as factor
residuals. Non-length-additive multiplication exits this groupoid because
cancellation is required.

Each single braid admits two guarded lifts:

- an ETP cell retaining law, substitution, occurrence address, context,
  direction, seam, and endpoints;
- a Work2 cell retaining parented generator events and every intermediate
  Coxeter state.

Both fold to the same element and descent support, but neither native history
is recovered by that fold. Disjoint occurrences generate a genuine
commuting square. The construction does not identify Coxeter word braids with
configuration-space root braids.

For `E6`, the exponent packet `(1,4,5,7,8,11)` is a valuable cospan: it
controls both the selected order-12 lattice spectrum and the full Weyl length
factorization. Orders 12 and 51840, and their carriers, remain distinct.

## 7. Local reconstruction is common only after residual typing

Suppose a local section `s` provides mutually inverse coordinates

\[
F\underset{\operatorname{decode}_s}
 {\stackrel{\operatorname{encode}_s}{\rightleftarrows}}R_s.
\]

Then section change is

\[
\tau_{s,t}=\operatorname{encode}_t\operatorname{decode}_s
\tag{70.9}
\]

and automatically satisfies identity, inverse, and cocycle laws. A rooted
tree reconstructs local coordinates; omitted chords retain the obstruction
to global effectivity. Failure of a section to respect composition raises the
residual to a factor 2-cocycle.

This theorem has six different realizations: nonabelian Čech holonomy,
Kummer ratios, partial EML deck classes, affine Kähler offset classes,
group-extension factors, and pointed Coxeter support. Their transports are,
respectively, groupoid, finite torsor, partial groupoid, affine torsor,
crossed product, and noninvertible pointed collapse.

The common coordinate proof is real; a common ontology is not. In particular,
the Coxeter support fibres are generally neither groups nor cosets, and an
affine Kähler fibre gains a group law only after choosing an origin.

## 8. Object-per-dimension becomes object-per-bidegree

A bar generator naturally has the ordered bidegree

\[
(a,q)=(2\ell(w),\text{incidence-chain degree}),
\tag{70.10}
\]

and the differential has bidegree `(0,-1)`. Descent colour, internal degree,
and incidence degree remain separate through both folds. Total degree alone
cannot reconstruct them.

Nested folds also have genuine higher incidence. For two interval
contractions, folding `A` then `B` and `B` then `A` gives the same projection
but different homotopies. The degree-two map

\[
K=h_A\otimes h_B
\]

fills their difference:

\[
H_{AB}-H_{BA}=Kd-dK.
\tag{70.11}
\]

The Koszul sign makes the total differential square to zero. Deleting it
fails over `Z`, although characteristic two hides the defect. This is the
first literal 2-cell between orders of a nested fold in the descent sector.

## 9. Cambrian incidence has a closed rank-jump law

In the chosen type-`A` orientation, binary trees correspond to 312-avoiding
sortable permutations. Tamari right rotations increase right weak order,
right-descent numbers have the Narayana distribution, and the associahedral
pentagon and independent-rotation square become higher cells. Crucially, a
rotation need not be a weak-order cover.

Candidate-blind search noticed the complete skip distribution without seeing
its native name. Independent reconstruction then proved the following.

Let `R_(n,j)` count directed right rotations among binary trees with `n`
internal vertices whose Coxeter-length increase is `j`. Then

\[
\boxed{
R_{n,j}=C_{j-1}\binom{2(n-j)}{n-j-1},
\qquad 1\le j<n.
}
\tag{70.12}
\]

Indeed, `((A,B),C)->(A,(B,C))` has jump `|C|+1`. Fixing `|C|=j-1`
contributes `C_(j-1)`, while the two remaining subtrees and one-hole context
have series

\[
\frac{C(x)^2}{\sqrt{1-4x}}=C'(x).
\]

The coefficient identity

\[
[x^{m-1}]C'(x)=mC_m=\binom{2m}{m-1}
\tag{70.13}
\]

gives (70.12). The clean-room engine checks 26,181 rotations through `n=9`,
and five generic Lean theorems certify the local jump, Catalan coefficient,
factorization, first diagonal, and orientation boundary. This proves all
sizes in the selected type-`A` orientation, not other Cambrian types.

## 10. Additive folds require independent enrichment receipts

An interval SDR has a nonzero metric kernel, so no positive metric makes the
lossy fold an isometry. A chosen image/kernel splitting can retain the full
metric through its image, kernel, and cross Gram blocks.

Likewise, `S^2 wedge S^2 wedge S^4` and `S^2 times S^2` have the same
additive cohomology but different cup-pairing rank. Trivial and swap actions
of `C2` on the same rank-two chain complex have the same ordinary homology but
different characters and invariant ranks.

Thus metric, multiplication, and action data survive only through their own
typed receipts:

\[
(G_{\rm im},G_{\rm ker},G_{\rm cross}),\qquad
\mu\text{ or a chain diagonal},\qquad
\{\rho_g\}_g.
\tag{70.14}
\]

The additive Hochster/Morse theorem supplies none of these automatically.

## 11. The global relation complex is now an active discovery chart

The append-only ranked atlas contains 64 nodes, 100 typed adapters, 25 higher
cells, 25 residual species, and 35 guarded grammar productions. Homological
sieves check boundaries, torsion, Koszul signs, labelled reflection,
bidegree totalization, and negative cup/equivariant controls. Holonomy sieves
route residual degrees zero, one, and two without sending pointed collapse to
a group test.

The anonymous corpus has 233 rows. Candidate-blind search retained 24 review
requests, all 192 proof paths and 168 predicted attacks, eight data-level
rejections, and zero promotions. The strongest unplanned candidate became
(70.12) only after reveal, clean-room reconstruction, an all-size proof, Lean
elaboration, and twelve hostile models.

This is self-catalytic in the intended limited sense: the relation complex
can expose a new theorem-shaped pattern and then retain its new incidence for
future searches. Rigorous native mathematics remains the admission authority.

## 12. Unified consequence

The lineages now fit one operational diagram:

\[
\boxed{
\begin{array}{c}
\text{internal objects and labels}\\
\downarrow\ \text{support factorization}\\
\text{indexed incidence complex}\\
\downarrow\ \text{bar/fold/Koszul adapters}\\
\text{derived additive shadows}\\
\downarrow\ \text{lossy observers with receipts}\\
\text{typed reconstruction or explicit obstruction},
\end{array}}
\tag{70.15}
\]

while word, ETP, Work2, and associahedral cells retain the higher path
geometry between presentations. Polyhedral incidence supplies `K_D`;
factorization supplies both `M_(W,D) tensor E_D` and the Koszul chart; fold
supplies explicit homotopies; EML, Kummer, and Kähler test section residuals;
object-per-dimension supplies ordered degrees and coherence levels.

The larger principle is therefore sharper than “equivalent computations have
the same value”:

\[
\boxed{
\text{arrangement separates coefficient, support, history, and enrichment;
folding is safe exactly to the extent that its lost coordinates are retained
or proved irrelevant}.}
\tag{70.16}
\]

## 13. Open frontier

The next wide-impact frontier is a multiplicative and equivariant
stacky-Hochster–Cambrian lift. It should construct chain diagonals or product
models on selected descent blocks, attach action and Gram receipts, and test
whether typed local reconstruction glues them over a genuine comparison
nerve. In parallel it should seek the conceptual generalization of
(70.12) to other finite Cambrian types and identify what replaces the local
right-subtree statistic.

Still open are a universal stack-effectivity theorem, naturality of arbitrary
Morse choices, a geometric Forman realization, general cup/equivariant/metric
enhancements, a complete higher Coxeter-word presentation, other Cambrian
types, global partial-analytic sheaves, and the existing perfectoid,
condensed, and Kähler conjectural realization frontiers. These are retained
as typed destinations rather than declared consequences.

> **Freeze evidence, not ontology.**
