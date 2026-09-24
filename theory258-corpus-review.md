# Theory258 — post-freeze corpus and orthogonal-adapter review

Status: staged advisory source packet; no authoritative atlas or grammar change.
The public question packet was already frozen at SHA256
`9dc6bea4501aaaf3d5b9a56cc5edd4983d1b23a1ea678d7002b82a318d54c529`
before any corpus access. This report must not be used to tune the held-out
implementation before its freeze.

## Boundary and coverage

All three papers were read from actual mirrored TeX under
`../poly-assist/sources/arxiv`; no source was downloaded, extracted, rewritten,
or managed. Archive hashes below were independently checked against the mirror.
The mirror has no Git repository at its root, so no mirror commit is asserted.
Exact-source, adapter-reader and orthogonal-surprise roles were combined in this
bounded agent lane. The packet covers selected statements and their local
arguments, not all results of these papers.

### 1. Cerna–Buran: One or Nothing, 2207.08918v6

Archive SHA256:
`d6f39533ed6091f4e4f7b179959062fcc0c23b83c2c04a50efd9482fb500f780`.
Read `source/main.tex`, especially lines 207–407 (term/substitution conventions,
superpatterns, the chosen input pair and tightening), 407–481 (pseudo-patterns)
and 516–560 (strict refinement and the nullarity theorem).
TeX SHA256:
`7813e6f3d97d7cb9502dcdb2c20535aea9b6c91ec76cbe9843fa2ffe8eb20eb7`.

Source statement: anti-unification over deep simply typed lambda terms, and over
the paper's superpattern fragment, can lack a minimal complete set. The source
uses capture-avoiding, type-preserving substitutions, equality modulo
alpha/beta/eta, and a signature containing a constant of every simple type.
It is not a theorem that a generalization never exists. The two closed inputs
lambda x y. f(x) and lambda x y. f(y) have generalizations obtained by substituting
left and right projections into a binary free variable. The local strict-refinement
mechanism nests that binary variable. The paper's tightening and pseudo-pattern
lemmas extend the witness to its nullarity conclusion.

Adapter hypothesis: question interpretation and portable-mechanism generalization
should declare the permitted term fragment and substitution semantics. A finite
proposal portfolio may remain useful without claiming to be a canonical least
general mechanism. This is a proposal, not a finding that the present campaign
uses deep lambda anti-unification.

Cheapest hostile: test the two input terms above and retain both the shallow
generalization and its nested refinement, with projection substitutions. Any
claim of a universally least general deep answer must survive the source's
strict-refinement witness. Missing inputs for application to the atlas are a
representation translation, an admissible substitution judgment and proof that
the selected fragment matches the paper. This does not prohibit first-order or
top-maximal shallow algorithms.

Authority: source-scoped nullarity theorem; local projection witness independently
understood. No kernel-checked nullarity proof, no software completeness theorem.

### 2. Bonchi et al.: String Diagram Rewrite Theory I, 2012.01847v2

Archive SHA256:
`765e055ebd4642efb6a856d936c49aeb0ab7d77dd4f4e13cb1323aa6d1545d36`.
Read `part1-frops-revised.tex` lines 15–49,
`part1-combint-revised.tex` lines 408–520, and
`part1-equivalence-revised.tex` lines 222–349, including both directions of
the theorem labelled `thm:frobeniusrewriting`.
Their TeX SHA256 values respectively are
`2147029a7d0f9b0abb3d2354d3fa2c87c0b109a0e1693a40ed8e5f134e2a49a2`,
`b3162d267f47cfbfb2a36f803a7fdafbe02c8dc336d26547afe1ed576dcbac76`,
and `131a2297c9e9e21ec4357724a48d82c8eb828260d641b9e47d0149ab29b73afa`.

Source statement: for the specified free symmetric monoidal syntax equipped with
special commutative Frobenius structure, rewriting is soundly and completely
represented by double-pushout rewriting of labelled hypergraphs with interfaces,
after bending input wires into the single combined interface. The proof passes
through the full and faithful syntax interpretation and the fact that cospan
composition is pushout. Boundary copairing retains the input/output maps; it is
not permission to erase them.

Load-bearing finite guards: the actual span L <- K -> R, actual boundary embeddings,
a matching, and the no-dangling and no-identification conditions. If K -> L is
monic, a pushout complement is unique up to commuting isomorphism when it exists;
without this condition a choice of complement can remain part of the output.

Adapter hypothesis: a native finite rewrite constructor should emit its preserved
interface and both pushout witnesses, not only the resulting hypergraph or
matching score. A receiver with no specified Frobenius operations cannot import
the syntactic soundness/completeness theorem by resemblance.

Cheapest hostile: propose deleting an internal vertex with an unmatched incident
edge. The pushout-complement guard must fail. Independently permute the boundary
embedding while holding the graph pictures fixed: the represented rule changes,
so an address-free match is not enough. Missing inputs are the chosen native
signature, SCFA structure, interpretation functor and exact boundary/matching
data. No global geometric arrow follows from the free syntax.

Authority: source-scoped theorem and its local proof read; candidate finite
constructor contract. No campaign implementation or benchmark promotion.

### 3. Husainov: The Cubical Homology of Trace Monoids, 1110.6293v1

The mirror directory is named `1110.6293`; its metadata pins v1.
Archive SHA256:
`82d5bc4e922a79defa78cca0283df0863d0deb7a061c797851db811a5b59bd5a`.
TeX `source/main.tex` SHA256:
`70d243b7764d20930cf1a0366490d0c0a769c9e6874fe16b7a8a661879f807a9`.
Read lines 192–350 (independence, partial actions, augmentation and categorical
homology), 652–711 (factorization-category comparison), 787–843
(coefficient-functor complex), and 996–1065 (state-category chain formula).
Some general comparison results are stated as results from the author's prior
work rather than reproved in this overview; that authority boundary is retained.

Source mechanism: an independence relation is symmetric and irreflexive; a
partial right trace-monoid action is a functor to partial maps, not merely a
labelled graph. Ordered pairwise independent letters whose composite action is
defined index cubical chains. The differential is the alternating difference
between acting by the deleted letter and leaving the initial state unchanged.
For the factorization-category comparison the paper explicitly assumes no
infinite pairwise-independent set. A finite alphabet and finite state set give
the bounded finite constructor proposed here.

Local independent reconstruction: with states s0,s1, independent a,b, and actions
s0*a=s0, s1*a=s1, s0*b=s1 (s1*b undefined), the source's sign convention gives
C0=Z^2, C1=Z^3 ordered (s0,a),(s0,b),(s1,a), C2=Z.
The matrices are

    d1 = [[0, 1, 0], [0, -1, 0]],
    d2 = [[-1], [0], [1]].

Thus d1*d2=0, H0=Z, H1=Z and H2=0. This uses the exact partial-action table,
not a spectral similarity or a declaration that a commuting square exists.
It is a small reconstruction relevant to a possible new adapter, not a replay
of the repository's historical numerical campaigns.

Cheapest hostile: delete the transition s1*a=s1 while retaining s0*a=s0 and
s0*b=s1. Then from s0 the composite ab exists but ba does not. It is no longer
a partial action of the trace monoid with a,b independent and must be rejected
before a cubical chain complex is built. The domain-of-definition guard is as
important as endpoint equality. Missing inputs for a global action application
include a named action, full stabilizer and panel coherence, and comparison maps.

Authority: source-scoped general homology comparison; independently reconstructed
two-state integral complex; candidate finite constructor only. No building,
rigidity, analytic completion or categorical Kähler realization.

## Cross-paper and surprise synthesis

The strongest candidate is a two-level contract: first validate a genuinely
defined finite action/rewrite interface; then construct its finite combinatorial
or chain receiver. Arbitrary graph rewriting need not preserve a partial
trace-monoid action. A bridge between the second and third papers would require
an explicit proof that each allowed rewrite preserves domains of definition,
independence and the coefficient action; no such bridge is asserted here.

The anti-unification source supplies an orthogonal warning: richer generalization
syntax can remove canonical minimal answers. This supports bounded portfolios
with explicit fragment declarations, not a claim that today's bounded search
exhausts the mathematical construction space.

## Compact benchmark receipts

- Classical Hodge, v31 digest
  `1bbb089e44c21955b7e7dcf0914374ce146a0252587ac4dfcdca70637fc023db`:
  unchanged; these sources supply no cycle-class producer or algebraic family.
- Categorical Kähler, v31 digest
  `843ef34915d8651165206a6c7b03979ab42230ab52acef117a2a5198ffeeeea0`:
  unchanged hard gates; free Frobenius syntax is not the missing native geometry.
- Discrete-Lie, v31 digest
  `b129c3f2a2dfd8270b6ce053e7823abe0e05a05a7afd562b6036384c27789e20`:
  unchanged hard gates; finite partial-action chain construction is a possible
  adapter, without a named building/action receiver or globalization proof.
- Condensed-perfectoid, v31 digest
  `64d4c6fb6ea57b061b68a2c2d3cdbb9e09450d071f1e8060aed8e1f29ec5c34b`:
  unchanged; no solid coefficient, tensor/limit or effective-descent input.

No deep benchmark attack is triggered solely by this packet. Reopening requires
the explicitly missing receiver data or a checked native adapter. All source
intake is advisory, `automatic_promotions=0`, and the frozen question/key files
remain unchanged.
