# Theory 257 — native incidence source kernels

The final native packet is
`adjudication/theory257/native-incidence-review-v2.json`: **2,162 frozen
selected records receive an explicit source-supported disposition**, with no
unsupported cases in this bounded portfolio. The earlier v1 is preserved as
an intermediate receipt, not rewritten. All decisions have
`automatic_promotions = 0` and must be integrated by the main agent.

| Final scope | Records |
|---|---:|
| Nonvacuous bounded native witnesses/counterexamples | 1,813 |
| Vacuous Koszul instances, explicitly distinguished | 55 |
| Exact Fermat compiler applicability, geometric theorem source-scoped | 292 |
| Archival receipt / uninstantiated guarded declaration | 2 |
| Total | 2,162 |

This is not 2,162 independent proofs. It is shared mathematical kernel review
plus exact per-selected-instance applicability. Full source/payload binding is
rechecked by `SnapshotSources.selected_occurrence`, not trusted from the
sampler. Native arguments, generators, input evidence and dependencies are
byte-pinned. The packet pins its own checker bytes. Source snapshots were
checked unchanged before publication.

## Reviewed mathematical arguments and exact predicates

### 1. Parabolic subword link — 1,313 instances

For two disjoint type-A parabolic alphabets, a reduced subword of their block
product projects to a reduced subword in each factor; the length adds and
cross-alphabet generators commute. Conversely, interleaving the two reduced
subwords gives the block product. Taking position complements makes the
reduced-choice product the join of factor subword facets. Conjugation by the
long element reverses the two blocks; this reversal is retained in the map.

The checker independently enumerates the eight actual factor facet sets and
their minimal nonfaces. It reconstructs each encountered pair's local link
and join exactly, then applies the order-preserving embedding theorem to each
selected embedding. Each row checks the actual Q4 and shifted-Q4 subsequences
in Q8, disjoint supports, embedding inventory, target reversal, selected
positions, unused sixteen-position face and source facet counts. Pair-local
enumeration is shared; per-position applicability is not skipped.

It also counts ambient facets and explicitly records whether the chosen star
is the whole carrier. In general it is not. The mathematical output is a
link/star comparison, not equality of all ambient complexes or a general
Schubert multiplication theorem.

Sources: `direct-sum-subword-link-theorem.md`,
`apoly/direct_sum_subword_link.py`, and the original SR carrier evidence.

### 2. Addressed pipe groupoid and metric — 295 + 25 instances

Charts of one pipe class retain a common occurrence inventory. If each chart
map is injective, the transition is `i_target ∘ i_source⁻¹` on its image.
Identity, inverse and the cocycle follow by actual composition through a
middle chart. This is a span groupoid over the addressed pipe fibre, not a
claim that the ambient carriers are the same.

For every touched chart the checker reconstructs its bounded multicluster
carrier from reduced subwords, its exact prefix stratum from source pipe
occurrences, injectivity, and preserved/reflected flip edges. It builds the
transition dictionaries and independently composes through every available
middle chart in that class. This avoids relying on the old generator's
`direct` and `staged` variables, which are built from identical expressions.

The 25 selected metric rows additionally receive two independent BFS runs:
one in the pipe flip graph and one in the complete ambient flip graph. Actual
distance equality is tested, including absence of ambient shortcuts. No
Euclidean isometry, general rank or ambient automorphism is inferred.

Sources: `pipe-multicluster-metric-groupoid.md`, the three native pipe
chart/completion/groupoid generators and their source pipe inventory.

### 3. Addressed Stanley associator and hostiles — 98 + 5 instances

Three separated alphabets allow unique projection of a reduced word to its
three factors. Rebracketing shuffle choices preserves the final word and
its occurrences. The checker reconstructs the factor reduced words,
both nested shuffle multisets and the actual target reduced-word multiset,
then binds the selected word and its two labelled addresses.

The five ordinary-product hostile rows are not accepted from archived false
flags. Their ordinary Schubert polynomials are recomputed by the source BGG
divided-difference routine; an independent compatible-sequence expansion
checks the actual target polynomial. A differing monomial and its two exact
integer coefficients are retained as the counterexample. Stable Stanley
factorization is not contradicted by failure of the shifted ordinary product.

Sources: `apoly/stanley_three_block_shuffle_associator.py` and
`apoly/schubert_bott_common.py`, with exact source panel bindings.

### 4. Signed SR/Koszul coherence — 132 instances

In a commutative monomial ring the Koszul differential removes wedge generator
j with sign `(-1)^j` and multiplies its coefficient. Removing two generators
in the opposite order produces the same monomial with opposite sign, proving
d² = 0. Disjoint variable blocks preserve factor addresses; concatenation of
labelled generator lists has a strict associator.

Each selected panel binds actual minimal-nonface generators, disjoint offsets,
counts and wedge inventory. A fresh sparse integer differential expands every
selected panel's mixed degree-four or tricolour degree-three cell; mixed and
pure boundary faces and bidegrees are checked. **55 panels have zero cells**.
They have a valid vacuous differential statement, and three-block cases retain
the list associator, but they do not supply nonzero geometric fillers.

This scope is relative algebraic Koszul coherence, not absolute geometric cell
dimension, Hochster multiplication or an ambient direct-sum identification.

### 5. Fermat compiler applicability — 292 instances

The source rational-sector predicate requires all six Galois conjugate
least-residue sums to be 21. Complement matchings pair positions with residues
summing to seven. The checker reconstructs each representative's free Galois
orbit, canonical representative, full matching inventory, selected matching,
shift in 0–5 and compressed-choice flag, and checks the exact route fields.

This verifies the compiler input and retained alternative path. The geometric
root-plane, intersection, Gram and Fourier theorem remains source-scoped;
`mathematical_claim_verified` is deliberately false for these 292 rows. There
is no integral saturation, deformation transport or general Hodge upgrade.

### 6. Two source-role exceptions

`RW3-RECEIPT-00013` is exactly the archival projection of grammar rule P942,
with work 2081 and the link-source pointer. It contains no factor pair or
embedding, so it is not itself a selected link construction.

P941 is the guarded two-input declaration `LiftSRETPToFourthCoherence`. Its
source schema is legitimate, but it requires actual disjoint generator lists,
ring, signs, occurrence and target. The presence of the two input sort names
is not an instantiated differential. These two role judgments are affirmative
and precise, not blanket unresolved dispositions.

## Validation and effort

Implementation: `apoly/theory257_incidence_kernels.py`.
Tests: `apoly/test_theory257_incidence_kernels.py` — **11 tests passed**,
including exact source mutation rejection, invalid generator and shift,
nonvacuous/vacuous distinction, a sign-flipped nonzero second boundary,
independently composed chart maps, ordinary-product hostile and declaration
versus instance distinctions.

The first bulk execution was interrupted before any artifact publication to
cache the unchanged embedding inventory once instead of recomputing it for
every instance. The final v2 pass succeeded with no unsupported cases and
unchanged source pins. The initial `python -m unittest apoly/...` invocation
hit the unrelated package-level missing SymPy dependency; direct execution of
the standard-library-only test module succeeded, so no environment was changed.

Shared native-kernel review, implementation, tests and final v2 publication ran
after the observed Lean completion at **17:34:13 UTC** and were complete at
**17:44:31 UTC, 2026-09-24** (10 min 18 sec elapsed). This interval includes the
relational-proof report and coordination; exclusive substeps were not timed.
It is not an independent-record average or a count of 2,162 theorem proofs.
Final narrative reporting is additional. No historical source, atlas, grammar
or main Lean import was mutated.
