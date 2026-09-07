# Krasner residual hypergeometry in the typed complex

## 1. The common object is a quotient operation with a witness fibre

Works 1775--1821 isolate a small construction that sits simultaneously in
the fold, ETP, polynomial, factorization, matroid, metric, dynamic, valued,
and reflective lineages. Given a source operation

\[
 \mu:A\times A\longrightarrow A
\]

and a quotient map `q : A -> B`, its exact relational image is

\[
 z\in x\boxplus y
 \quad\Longleftrightarrow\quad
 \exists a,b\in A:\ q(a)=x,\ q(b)=y,\ q(\mu(a,b))=z.       \tag{91.1}
\]

The associated witness fibre is

\[
 W_q(x,y;z)=
 \{(a,b):q(a)=x,\ q(b)=y,\ q(\mu(a,b))=z\}.               \tag{91.2}
\]

Thus a quotient need not receive a function in order to receive exact
operational semantics. The resulting typed packet is

\[
 \mathcal Q_\mu=
 (A,B,q,\mu,\boxplus,W_q,\operatorname{Aut}_q,
   \operatorname{Res}_q,\Gamma_q),                         \tag{91.3}
\]

where the last fields record quotient symmetries, residual information, and
guards. This is the campaign's bounded **residual-fibration principle**:

\[
 \boxed{
 \text{failed functional descent}
 \Longrightarrow
 \text{exact relational descent plus a typed witness fibre}.} \tag{91.4}
\]

The implication applies to the relational image construction. It does not
say that every quotient is a hyperfield, that every relation is associative,
or that its witnesses form a locally trivial topological fibration.

## 2. Krasner supplies the coefficient laboratory, not a universal axiom

For a field `F` and multiplicative subgroup `G`, Krasner's quotient `F/G`
with the relational sum (91.1) is the source-faithful coefficient model.
The campaign verifies the two-element Krasner hyperfield, the sign
hyperfield, and the nontrivial finite quotient `F_7/{+/-1}` in explicit
tables. The last example contains a genuinely multivalued sum and therefore
separates three objects that ordinary notation can obscure:

\[
 \text{output support}
 \leftarrow
 \text{output multiplicity}
 \leftarrow
 \text{representative witnesses}.                         \tag{91.5}
\]

An arbitrary choice of one output from each hyper-sum is not an algebra: the
finite selector laboratory is nonassociative. In the checked quotient-
hyperfield models, relational associativity holds and one source triple
refines both parenthesizations. The common-source direction is automatic for
an associative operation, but surjectivity onto all histories requires the
stated quotient hypotheses. The two histories can have different
intermediate fibres even when their output sets agree.

This identifies the first genuine higher cell. Its boundary consists of the
left and right parenthesized histories; its interior is the common source
witness, not merely equality of the two output sets. Pentagon and rectangle
tests then distinguish filled coherence from unfilled witness components and
relative gauge sectors.

## 3. Fold becomes relational and compositional

The plain fold `q` remembers only the quotient value. The completed fold

\[
 a\longmapsto(q(a),\operatorname{Res}_q(a))                \tag{91.6}
\]

can retain representatives, orbits, phase, valuation digits, or proof
history as typed residuals. For nested quotients

\[
 A\xrightarrow q B\xrightarrow r C,
\]

the relational operation induced by `r o q` is equivalent to first forming
the `q`-relation and then pushing it through `r`. The Lean theorem
`pushBinary_nested_iff` proves both directions with explicit witnesses.

This is stronger than a slogan that folds compose. It says precisely what
must be transported through the intermediate attachment. It also explains
why relative folds are essential: the meaningful dimension of a witness is
measured relative to the quotient boundary at which it is attached.

## 4. ETP gains genuine multivalued operations

ETP no longer needs every operation symbol to denote a function. A binary
symbol may denote a typed span or relation

\[
 A\times A\ \longleftarrow\ W_\mu\ \longrightarrow\ A,    \tag{91.7}
\]

and composition is by witness-compatible pullback. Ordinary magmas remain
the singleton-fibre sector. Hyperoperations, constraint cells, and
quotient-induced operations inhabit the same interface while retaining their
different algebraic laws.

The important gain is not simply additional arity. ETP can now represent the
**failure of descent itself** as an operation-bearing object. Its output
relation and provenance fibre occupy different relative ranks, and
associativity is a comparison of composed spans rather than a forced equality
of selected values.

## 5. EML remains universal syntax only above domain and branch guards

The EML cell `E(x,y)=exp(x)-log(y)` does not automatically descend through a
multiplicative quotient. Exponentiation and logarithm depend on modulus,
domain, lift, and branch data that the coarse quotient may erase. The
campaign therefore retains an `EMLHyperfieldDescentBoundary` instead of
inventing a hyperfield-valued EML gate.

This is constructive rather than negative. An EML macro can be evaluated on
a chosen cover or sheaf chart and then pushed through (91.1), producing a
relation whose witnesses retain analytic lifts. EML trees can also be folded
by quotienting repeated subtrees or analytic outputs while keeping expansion
and branch receipts. What is forbidden is identifying those receipts with a
single quotient value.

## 6. Polynomial and factorization semantics split into four levels

The coefficient ladder now separates

\[
 \text{source coefficient}
 \to \text{sign}
 \to \text{Krasner support},
 \qquad
 \text{source coefficient}
 \to \text{valuation plus leading residue}
 \to \text{tropical value}.                               \tag{91.8}
\]

Each arrow is useful, and each loses named information. Two controls make the
boundary sharp.

- Naive set-valued polynomial convolution over the sign hyperfield is not
  associative. For `p=q=1+T` and `r=1-T`, the two parenthesizations produce
  9 and 5 possible coefficient vectors. Hyperpolynomial expressions must
  therefore retain a parenthesization, a simultaneous source system, or a
  stronger tract/semiring-system envelope.
- `1+T^2` has no root in `F_7`, while its image has a hyperroot in
  `F_7/{+/-1}`. A hyperroot is an existential quotient relation; it neither
  selects a source root nor supplies a source factor.

Sign multiplicity still recovers a Descartes-type bound, and tropical roots
still recover Newton slopes. Neither recovers coefficient residue,
discriminant, projector frame, or a factorization lift. Factorization is
therefore not weakened by the campaign; it receives a more accurate input
type.

## 7. Matroids provide the coefficient-to-combinatorics bridge

The `U(2,4)` chart gives a native three-term Pluecker circuit over exact,
sign, Krasner, and tropical coefficients. The triangle Bergman fan is then
reconstructed independently from its tropical circuit. Exact coefficients
supply one common-source comparison cell between the sign and valuation
legs.

The converse is false. Equal support can hide different labelled
chirotopes, and a support matroid does not certify realizability over a chosen
source field. The global complex now records both the forward coefficient
transport and these non-reconstruction residuals. This makes matroid-over-
hyperfield semantics a natural bridge between polynomial incidence and
topological fans without collapsing them.

## 8. Quotient geometry meets collision and dynamics through residual frames

The complex-modulus quotient `C/U(1)` turns hyperaddition into the triangle
interval

\[
 [\lvert r-s\rvert,r+s].                                  \tag{91.9}
\]

Its interior has a two-sheeted phase witness and its endpoints are ramified.
This is an explicit geometric fibre whose complement and intrinsic topology
are separate observers. It does not imply a Bing shrinking theorem.

The same pattern reappears at a repeated eigenvalue. Characteristic data can
agree while rank-one limiting projectors differ; the full collision block is
canonical, while an eigenline is approach-frame data. Tropical collision
order and Rees/HN slope record when collision occurs but do not restore the
frame. The frame is a typed residual, not an error term to discard.

On the dynamic side, every finite star in the proved model with a
higher-rank sink and one-dimensional source arms has strict mass decay by
Loewner order and converges to zero. Endpoint BGP reflection preserves the combined moment
operator only after the affine parameter transport

\[
 (C,z)\longmapsto(C+pI,z-p).                               \tag{91.10}
\]

There is no fixed parameter that absorbs every shift in a nontrivial additive
group. Matroid rank shadows can be transported across this picture, but they
do not prove dynamic covariance or a metric Lyapunov inequality.

## 9. Valued towers are finite-resolution witness systems

The quotients

\[
 \mathbb Q_3/(1+3^n\mathbb Z_3),\qquad n=1,2,3,            \tag{91.11}
\]

form a finite precision tower. Cancellation produces branching lift trees:
compatible finite shadows constrain a lift but do not select one. In the
truncated DVR comparison, resolving `n` angular digits after valuation `v`
requires total precision at least `v+n`. This diagonal budget is the precise
interface between valuation rank and residual rank.

The campaign attaches this finite packet to existing perfectoid and condensed
receivers only under their stated hypotheses. A valued hyperfield is not a
perfectoid field; a compatible tower is not automatically an inverse-limit
point or condensed realization. Jun's `H`-point adapter similarly transports
the relevant topology and Gauss skeleton under its source guards without
turning a Newton wall into an analytic zero.

## 10. Object-per-dimension is now operational

One absolute cell dimension cannot encode all the roles revealed here. The
same datum may be a coefficient at one attachment, a witness fibre at another,
and a proof residual at a third. The campaign uses the relative rank vector

\[
 (r_{\rm quotient},r_{\rm witness},r_{\rm parenthesis},
   r_{\rm coefficient},r_{\rm response},r_{\rm valuation},r_{\rm proof}).
                                                               \tag{91.12}
\]

Rank-skipping incidence is meaningful: an exact coefficient can attach
directly to a Pluecker comparison cell while bypassing a coarse support node;
a source representative can attach to both ETP and associahedral histories;
a projector residue can attach above characteristic data without pretending
to be another eigenvalue. Relative dimension preserves the semantic role of
each attachment.

## 11. Reflectivity receives a decisive calibration

The rule complex normalized 41 prospective operations and ranked six
parallel two-step shells. A prospectively frozen clean-room checker rebuilt
all 21 held-out outcomes from native definitions and rejected 21 tempting
promotions. Only two of the six shells had a genuine common-source comparison
cell; four were merely parallel dependency paths.

This is both a success and a warning. Homological and grammatical search
found real cross-lineage cells, but raw incidence had a two-thirds false-
positive rate on this deliberately small deck. Consequently the persistent
complex retains:

- all 21 reconstructed proof routes;
- both native comparison cells;
- all 21 rejected implications as obstruction residuals; and
- the four unresolved shells as open incidence residuals.

Search controls visibility. Native reasoning, source transport, independent
reconstruction, and machine checking control admission.

## 12. Global integration and the next frontier

Proof-only promotion adds 46 productions. The persistent grammar now has 695
productions, and the global relation complex has 683 nodes, 1,446 typed edges,
468 higher cells, and 398 residual signatures. No inherited path is deleted.

The strongest common structure is not “everything is a hyperfield.” It is a
typed residual quotient whose operation, provenance, coefficient shadow,
geometric fibre, response block, valuation precision, and proof history can
be observed separately and recombined by guarded adapters.

The highest-value successor is a **stacky residual coefficient fibration**.
It should replace witness sets by quotient action groupoids where isotropy is
nontrivial, compare hyperfields with hyperrings, tracts, and semiring systems
through explicit adapters, test Beck--Chevalley-style base change for nested
quotients, and relate stabilizers to phase ramification and collision frames.
The finite `F_7/{+/-1}`, modulus, Pluecker, and 3-adic charts provide cheap
positive and hostile laboratories. Perfectoid or condensed realization
should remain downstream until that finite groupoid packet is exact.

Evidence: [promoted grammar](evidence/Krasner-residual-promoted-grammar-v1.json),
[global atlas](evidence/Krasner-residual-promoted-atlas-v1.json), and
[integration certificate](evidence/Krasner-residual-global-integration-v1.json).

> **Freeze evidence, not ontology.**
