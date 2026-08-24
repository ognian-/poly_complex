# Work 111 — occurrence-wallet lifting boundary

Status: complete as an obstruction audit: the cancellation no-go is proved
under an additional face-persistence premise, while the concrete Work-79/v3.1
occurrence lift remains open. Independent geometry, theory, and red-team
review is recorded in `audit-6-reviews.json`.

Artifacts:

- `apoly/occurrence_wallet_obstruction.py` — exact section-representation
  audit, quotient swap identities, finite schema budget, degree-indexed
  opposite-pair witnesses, an executable Work-79 incidence-gap witness, the
  conditional all-bound first-touch certificate, and the minimal enrichment
  route;
- `EnvLean/OccurrenceWalletObstruction.lean` — a faithful conditional
  occurrence-to-wallet adapter, canonical-bag swap equations, protected-face
  path persistence, and the uniform finite-locality no-go;
- `experiments/exp126_occurrence_wallet_obstruction.py` — the no-argument
  provenance, representation, locality, mutation, source-hash, and focused
  Lean gate;
- `theory-3.md`, `theorem-ledger-3.json`, `audit-6-coverage.md`, and
  `audit-6-reviews.json` — the versioned integration surfaces; and
- this Work log.

## 1. Requested theorem and exact exit

Audit 6 asked Work 111 to lift factor swap, occurrence swap, opposite-pair
cancellation, and birth through the finite wallet/collar interface, then use
the Work-86 normalizer to reduce every collection-zero wallet to literal
empty without invoking geometric-kernel completeness.

The algebraic implication is valid.  The strongest proved geometric result is
a no-go under the additional `BoundedFacePersistence` premise.  The
executable Work-79 AST does not derive that premise, so this is a conditional
kill criterion rather than a refutation of the current concrete relation. The
exact disposition is

```text
conditional-face-persistence-obstruction; concrete-work79-occurrence-lift-open.
```

No occurrence-cell extension is inserted into `v3.1`; the attempted

```text
M_total/post-audit5/occurrence-wallet/v3.2
```

is recorded as not promoted. Work 110 remains the selected literal
presentation.

## 2. The section-representation split

Work 80's two implementation surfaces do not retain the same syntax.

Executable Python `SignedOccurrence` sorts its atom tuple at construction,
`OccurrenceBag` sorts occurrences, and `G` constructs from that bag. Hence
both Work-86 swap rules have equal executable section images. Work 111
constructs distinct ordered source and target words, independently erases
them, and checks literal equality of both resulting macroballs. Their path
length is zero.

These are quotient identities, not faithful ordered-wallet lifts. Sign,
multiplicity, and opposite pairs still survive; cancellation does not.

The Lean raw section instead accepts `List RawSignedOccurrence`, constructs
each monomial base from the literal atom list, recurses in literal occurrence
order, and proves

```text
occurrenceList (G implementation w).sphere.boundary = w
```

relative to the named `FormalZeroPortSectionImplementation`. Thus its factor
swap changes one active polygon and its occurrence swap changes the ordered
port sum. Work 111 source-binds both frozen surfaces and forbids one claim
from silently switching between them.

## 3. Noncircular conditional adapter

Lean defines `OccurrenceWalletRealization` with

```text
realize            : Context -> List RawSignedOccurrence -> Wallet
decode             : Context -> Wallet -> List RawSignedOccurrence
decode(realize w)  = w
realize empty      = canonicalEmpty
walletPhi(realize w)
                  = replayCollectedPolynomial(collectCoefficients w).
```

The exact decoder excludes a constant-empty realization. A separate
`LiftsOccurrenceRules` premise requires a path in the supplied wallet
relation for every Work-86 step in every context. Lean proves

```text
map_occurrenceConnected
collectionZero_wallet_reduces_canonicalEmpty.
```

The second theorem composes the first with Work 86's
`zeroCollected_connected_empty`. It does not call `B~G(U(B))`, a kernel
theorem, a target oracle, or polynomial equality as a path constructor. It is
conditional packaging and does not assert that the required geometric cells
exist.

## 4. Conditional face-persistence obstruction

The Work-80 monomial section has one active polygonal base face. Its valence
is exactly

```text
degree + 4
```

by both the executable constructor and Lean's `monomial_base_degree`.

Work 111 isolates the following stronger, load-bearing contract:

- every changed semantic face carries its complete finite vertex/edge
  incidence in the closed selected patch;
- interface nodes and semantic labels agree literally before and after;
- the unchanged complement is literal;
- structural reindexing preserves active-face valence and lineage; and
- vertical carrier moves preserve the semantic boundary.

In Lean this is the explicit `BoundedFacePersistence` premise: a protected
face survives every permitted step and therefore every finite path unless a
step carries its complete incidence.  Let any registry satisfying that
premise have maximum changed-incidence bound `B`.
Choose the exact collection-zero word

```text
w_B = [+x^(B+1), -x^(B+1)].
```

Its section contains two distinct active base faces of valence `B+5`, while
the literal empty section contains no active face. If a path existed, take
the first step which changes, deletes, subdivides, or redecorates either
tracked face. The complete-face premise forces more than `B` incidences into
that step. Earlier steps, reindexings, and vertical moves preserve the
tracked face, so no finite path reaches the empty target.

Lean formalizes the compositional part as

```text
faceProtected_path
no_path_to_faceAbsent
no_uniform_bounded_oppositePair_discharge.
```

The theorem explicitly receives the face-persistence premise. It is not
inferred from a Boolean and is not generalized to other object encodings.

### The Work-79 interface gap

`FinitePatchPattern` records only the incidences written in its finite AST; it
does not assert that they are the complete ambient incidences of a selected
cell.  Work 111 constructs an exact accepted `LocalSchema` whose before patch
contains one `FACE` node, records no incidence to it, and whose after patch
deletes it while preserving a single interface vertex.  The schema has exact
bound `2` and passes every Work-79 constructor guard.

Therefore neither complete ambient face incidence nor
`BoundedFacePersistence` follows from executable Work-79 well-formedness.
No adapter establishes that premise for all inherited v2 cells, structural
equations, vertical schemas, Work-109 cells, or Work-110 compound cells.  The
conditional theorem is consequently not instantiated for the concrete v3.1
Pachner relation.

## 5. Current presentation instance

The four Work-109 and six Work-110 contextual directed schemas have exact
closed-AST bounds

```text
27, 27, 34, 34, 124, 124, 124, 124, 124, 124.
```

Their maximum is `124`. This is a diagnostic maximum for exactly those ten
new contextual `LocalSchema` rows, not a bound for the whole inherited
presentation.  The budget separately records four retained v2 ground cells,
two structural equations, four vertical schemas, and one tetrahedral reindex
family, while explicitly declining to certify a whole-presentation bound.

Using the ten-row diagnostic value as `B`, the exact Work-111 witness uses
degree `125`; its
two active faces have valence `129`. The source and `G(empty)` have equal
semantic value zero but distinct semantic digests, and the latter has a
literal empty occurrence bag. Additional panels at bounds `1`, `4`, and `16`
replay the same formulas. These instances audit the constructors; the Lean
theorem carries the all-`B` quantifier.

The four occurrence-rule dispositions are:

```text
factor swap       Python quotient identity; faithful geometric lift open
occurrence swap   Python quotient identity; faithful ordered port lift open
cancellation      conditional face-persistence no-go
birth             faithful geometric lift open.
```

Consequently Work 111 does not promote the requested all-four lift or a
universal collection-zero discharge.  Cancellation alone blocks the all-four
theorem in every category satisfying `BoundedFacePersistence`; it does not
settle the concrete Work-79/v3.1 category.  Factor and birth remain open
because no decorated-face theorem or inverse-closure theorem was supplied.

## 6. Minimal creative route after the no-go

The closest scalable construction changes category explicitly. Replace one
high-valence active face with bounded sign, factor, seam, end, and port tiles.
Then adjacent factor exchange is a bounded switch, opposite cancellation is a
degree-linear zipper/peeling path, occurrence exchange uses a fixed ordered
port spine, and a fixed leaf-pruning rule enforces literal terminal emptiness.

The alternative selected for the next global branch transfers the polynomial
weight to the sole critical two-cell of a primal-tree/complementary-dual-tree
Morse reduction. Both variants leave the same first unproved comparison:

```text
literal high-valence Work-80 G face
  -> bounded modular or Morse-localized wallet.
```

Without a literal bounded comparison, the new paths belong only to the
enriched/localized category. This is the exact scope change anticipated by
the Audit-6 completion alternative, not a repair silently inserted into the
original presentation.

## 7. Verification and commitments

The focused gate completes

```text
exp126              119 PASS, 0 FAIL
report digest       c9223792ecc4ac34ca10155462912b6292b2912e6411917856650c4dfce1369c
no-go digest        b5260b8d821e645acd9028f2028695e9f1e8339b10d37338d33b3fc74c654c41
incidence-gap       3c07a2dd9dccc63cec3bb722db04d8689621a9bface4972fcbba7ec16bb861d1
split digest        53504b6e6e55d1d3946a7bab6464ab072c00343fec1d167b7ed5473331464aa2
enrichment digest   f1c35d824f8071d20b3c31f22feb45b8be0c47b623bd30d3d59fecbb230b0481.
```

The gate attacks reordered canonical words, unequal cancellation atoms,
negative/stale bounds, wrong degree and face valence, metadata-only terminal
emptiness, removed collection evidence, opaque changed faces, deleted
no-oracle premises, quotient identities promoted to faithful cells, an open
port lift promoted from the Python quotient, a positive discharge flag, a
forged Work-79 persistence promotion, and an enriched path promoted to
original geometry. Canonical erasure also runs with `phi_semantic` replaced
by a function which raises.

Stable source commitments are

```text
production  9adcda559740342d14f092a510608afb675b05874d1f25c491adda6cf25e085d
Lean        8ae2137aac6e873a60250aeb3b86c8f0da3fee4dd0b8413feb6222b24aeb01e0
exp126      eb13eaf6b10eb3b2537c51fd1ee4bccf1470b64d7a65a370407cad8a19547dc1.
```

## 8. Exact retained boundary and next scope

Work 111 proves neither a faithful occurrence compiler nor a positive
collection-zero discharge in the original category. It does not refute an
explicitly factorized, input-dependent, infinite, cyclic-context-enriched, or
Morse-localized encoding. It proves no arbitrary all-zero sphere
normalization, geometric-kernel completeness, component-map injectivity,
coherence, or finite derivation type.

Proceed to Work 112. Assemble the literal carrier/semantic/occurrence ladder,
record the first unavailable map exactly—an actual v3.1 occurrence lift or a
proof that v3.1 satisfies `BoundedFacePersistence`—and determine the strongest
honest original-category consequence. Then execute the Work-113
Morse-localized global classification.
