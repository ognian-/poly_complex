# September 2026 intake: independent schema and hostile review

Status: advisory design packet, 2026-10-01. No source paper or candidate packet
was opened for this review. No theorem, technique contract, constructor, atlas
edge, grammar rule, benchmark discharge, training example, or search-default
change is admitted by this document. `automatic_promotions = 0`.

## Frozen baseline and inherited boundaries

Repository baseline: `1900cc344e195dcd282a0b81b9fbc70afd45e148`.
The current configured backend is `theory345_live_search_current`, entrypoint
`apoly/theory345_search.py`. Broad default search is metadata retrieval.
Reading-family labels are not native types; source cards do not supply objects.
The existing curated reading-contract index is a bounded historical library,
not a classifier for a new whole-corpus intake. Historical source-role review
is not proof verification. Exact namespace resolution can expose a declaration
without supplying an atlas node or constructor binding.

Frozen SHA-256 dependencies for this design:

| Dependency | SHA-256 |
| --- | --- |
| `AGENTS.md` | `b33054b19d7e863e12eaa4e561cae61511c256c8f0be58d44593d0d6d725e0bb` |
| `corpus-observatory.md` | `04ff2d2e731c427d0560babe460fbdf2f83cc2ebc293e6eee25001444f090401` |
| `mechanism-discovery-protocol.md` | `1c4bfef92fce50f8bc0ebcea2ae97a5fbe433a9834c3833ee3648a20e971cd34` |
| `benchmark-halo-protocol.md` | `6f6bdeb40cc70ddda542eed541839849f65e3458a7a93af66e91e83ebd7cdf71` |
| `atlas-trajectory-synthesis-protocol.md` | `85c0e4c80fdf11059b679ca7a8b5bff1dce428ff54f2c53692c58a5e18a7f954` |
| `search-manual.md` | `bc93f50d1df1f5dbbb74aae0fed055d28180af4f9c1d65f8e846ab64357ed6a7` |
| `search-current.json` | `85459829983f48fc3793ac91bd82a0d36fc0a0e7e0eeefaacfa12082ba0d878f` |
| `apoly/theory345_visibility.py` | `2c9a63dd15c1020bad30abe98c0bb14454a7099716c79e71cedf52d1784fd794` |
| `apoly/theory345_search.py` | `4f0d8c5d8208be35d2045874dafebde505614c01e841693148ce53726c80bf1a` |
| `atlas-deltas/theory345/atlas/manifest.json` | `0d60cdb71ee437b3d0b7c42ecfb0e119f20cc3cc5cac816c7dad3887f512936c` |
| `atlas-deltas/theory345/grammar-manifest.json` | `b7a40306f4846f03b0d529be88ae1cbc9fa16433002d5878ee4df4bd420ae152` |
| `theory345-coordinate-delta.json` | `e0b9e1898253dae63c00acc75fa6244f60b9719943ea184199f5e85f4914a571` |

Inherited obligations: freeze the blind four-client packet before source intake;
keep `../poly-assist` read-only; retain source/receiver coefficient, domain,
branch, orientation, grading, variance, effectivity, functoriality and native-
realization guards; preserve bounded failures and reopening conditions. The
schema review does not execute or replace the parent campaign's blind pass.
The current source registry remains at its configured historical pin; this
design does not add intake rows to it.

## Minimal distinct record types

Use UTF-8 JSONL records plus append-only manifests. Schema validation should
reject unknown fields, nonliteral booleans, malformed hashes and unsupported
authority values. Five substantive types and one event type suffice. Each
record has `schema`, `record_id`, `campaign_id`, `created_at`, `producer_role`,
`baseline_commit`, `payload_sha256`, and `automatic_promotions: 0`.
Hash canonical serialized content excluding the self-hash; separately hash
the actual artifact bytes. Never confuse the two digest kinds.

1. `SourcePin`: `paper_base_id`, literal `version`, `source_id`, read-only
   mirror-relative path, source kind, archive/raw SHA-256 and byte size,
   member path/hash/size/decoding records, root files, include graph, included
   and excluded members, and exclusion reasons. Record PDF-only,
   missing-includes, encrypted, image-only or unreadable cases explicitly.
   Metadata title/subjects and any scouting score are attribution only.
2. `SourceReadReceipt`: pinned `source_id`, bounded assignment ID, reader role,
   source availability, truthful reading depth, actual read spans and member
   hashes, section/dependency map, theorem-and-hypothesis map, proof roadmap,
   selected claim/proof anchors, inherited notation dependencies, truncated or
   skipped material, unresolved inputs, and a bounded conclusion. Store the
   producing command/tool envelope or read transcript address where available;
   byte delivery alone is not evidence of mathematical comprehension.
3. `ProofMechanismPacket`: immutable `mechanism_id`, source/read-receipt IDs,
   local result/lemma and proof-step anchors, source-scoped claim, relational
   input configuration with named object roles, hypotheses, ordered move or
   dependency DAG, intermediate objects/maps, preserved/forgotten/newly
   observable data, conclusion scope, guard statuses, source-native positive
   instance, cheapest falsifier or hostile mutation, residuals, and reopening
   conditions. `proof_status` separates `source-asserted` from independently
   reconstructed or checked local work. Raw intake authority is
   `advisory-source-scoped`; portable-contract review is pending.
4. `SpeculativeAtlasContact`: mechanism ID, exact frozen target address and
   namespace, target-source pin, target obligation/receiver, proposed relation
   kind (`reading-contact`, `structural-analogy`, or `adapter-question`),
   explicit source-to-target role correspondence, guard comparisons, required
   missing maps/producers, native-realization debt, cheapest receiver-side
   probe, and possible outcomes. `atlas_node_exists`, if reported, comes from
   actual exact lookup, never naming convention. Missing target lookup is
   `unresolved-address`, not permission to fabricate an alias.
5. `ProvisionalSearchCard`: address to one mechanism packet or a clearly
   labelled reading receipt, source/version/anchor pins, scope text, retained
   guards, source-reading depth, provisional authority, pending-review status,
   exact relation type, mechanism-family grouping and version aliases. Search
   scores and rankings live in run results, not as truth fields on the card.
   A reading-receipt-only card must be labelled `reading-lead`, never mechanism.
6. `IntakeEvent`: manifest/assignment/source/record IDs, event kind, old/new
   record references, named reason and reviewer, as-of pins, outcome, and debt.
   Events distinguish extraction, correction, rejected anchor, manual review,
   alias review, index issuance and later receiver-local adjudication. A
   correction appends a successor and a supersession link; it does not erase
   the earlier mistaken packet.

Optional fields are not loopholes. A packet without a proof anchor is a reading
lead; a packet without a source move is not a proof mechanism; a packet without
a reviewed hostile source instance is not an admitted `TechniqueContract`.
An invented hostile target mutation must be marked `proposed-hostile`, not
misrepresented as a paper counterexample. Multi-paper mechanisms retain
separate pins/anchors and explicit interface compatibility debts for every
dependency. Cross-paper synthesis is a proposal, not an inherited theorem.

## Reading-depth truthfulness

Use a depth enum, not a universal `read: true` flag:

- `metadata-only`: metadata or abstract/title only.
- `surface-screen`: sampled statements/sections; no complete structure claim.
- `structural-read`: all substantive source members/sections have been
  traversed with a section and dependency map; main result hypotheses and
  proof architecture have anchored summaries; any unread substantive part
  remains disclosed and prevents a complete structural-read claim.
- `selected-deep-read`: structural coverage plus specified proof mechanisms
  reconstructed at named steps; other proofs are not thereby verified.
- `selected-source-verified`: an identified statement and its proof/hypotheses
  were checked at source decision points, with exact remaining debt. It does
  not mean the entire paper or its target adapter was verified.

Depth and coverage are orthogonal: store requested depth, achieved depth,
structural coverage, and deep-proof scope separately. Completion of a
25-source assignment is not proof that each source reached requested depth.
TeX macro/include dependencies affecting a selected theorem belong in its
read set. Bibliography, style files and unused appendices may be excluded only
with stated reasons; an appendix carrying a used lemma is substantive.
Literal author theorem/proof labels should survive beside reader summaries.
Structural reading is not full proof reconstruction or a line-by-line proof.

The coverage predicate is checked against the frozen source-member inventory,
not against whichever files an extractor happened to emit. Discovery of an
omitted include creates a correction event and lowers affected current depth
until inspected. Truncation, bad decoding, context exhaustion, tool failure or
an unavailable proof appendix is `incomplete`, not `no-mechanism-found`.
An empty mechanism list is legitimate after an honest read, but must have a
source-specific explanation and reopening condition, not an absence theorem.

## Proof mechanisms, anchors and versions

A mechanism explains *why a move works*: which object has each premise, the
specific proof transition, what new object/map is constructed, and what
identity/estimate/obstruction makes it usable. Keywords, topic labels,
theorem conclusions and “uses a spectral sequence” alone do not satisfy this
criterion. One paper may yield multiple separately anchored steps; a long
summary does not force a nonzero mechanism count.

Each exact source anchor carries archive hash, relative member path, raw
member hash, one-based line span (or PDF page span), literal label when present,
and a short excerpt/normalized-excerpt hash. State the normalization/decoding
algorithm. The raw member hash is decisive; fuzzy matching only suggests a
new anchor for review. Preserve statements, hypothesis passages and proof
steps separately when they occur in different locations. Do not execute TeX
to recover an include or macro. Reject path traversal, symlink escape and
archive members outside the pinned read-only root.

Stable human IDs may use `sep26:<base-id>:<version>:m<local-number>`;
uniqueness is certified by the full pinned source hash and immutable record
digest, not by a short hash or title. A changed extraction receives a new
record revision. `paper_base_id` groups versions but never substitutes latest
for a pinned version. Alias kinds distinguish `same-bytes`,
`same-reviewed-local-result`, and `related-version`; the last is not a theorem
alias. A renamed theorem label requires reviewed anchor correspondence.
One mechanism supported in several versions consumes one family portfolio
slot only after alias review; all source addresses and proof changes survive.
Unreviewed duplicates remain visible as potential duplicates, not silently
independent mechanisms or training examples.

## Thousands of sources: coverage before compression

Freeze a census of all existing September source versions before assignment;
record exact `N_source_versions`, `N_paper_base_ids`, and unavailable/unsupported
counts. Do not infer an actual corpus count in this review: the mirror was not
inspected. Use disjoint bounded assignments of at most 25 source versions,
thus at least `ceil(N_source_versions / 25)` assignment receipts. The source
inventory, not triage rank, decides the coverage denominator. Every source has
one current receipt and an append-only event history; supplemental independent
reads do not enlarge the denominator.

Each worker returns per-source rows, not one narrative about 25 papers. Split
large papers into member/section chunks and continue the same source receipt
across tool/context boundaries. A fixed first-12k-characters or abstract-only
pass cannot fulfill universal structural reading. If a source cannot be
completed within a worker budget, queue explicit continuation; do not mark it
read to close the batch. Thousands of sources require hundreds of bounded
assignments, not a larger confidence threshold.

Report the funnel with exact denominators:

`censused -> accessible -> structurally read -> selected deep read -> mechanism
anchored -> reviewed contract -> indexed -> retrieved -> proposed -> probed`.

Keep source-version, paper-family and independent-mechanism-family counts
separate. Review and probe budgets can remain much smaller than the all-source
structural-reading budget; the campaign must say which was completed. Reserve
orthogonal/historical review capacity and stop new deep-adapter proposals when
manual adjudication debt exceeds budget. This does not cancel unread source
coverage obligations. Old packets reopen on named new obligations or source
changes, not indiscriminate replay.

## Searchable but provisional

Use a separately pinned opt-in provisional index. Query results must disclose
index/schema/code digests, source census and reading-depth denominators,
included authority classes, tokenizer, ranking rule, deterministic truncation,
family diversity policy, caps, and actual omitted counts. Recheck packet and
source pins at issuance; unavailable sources are distinguished from empty
results. Emit full source addresses and guard/debt summaries, not only scores.

Do not insert raw extracted cards into the historical operational source-role
registry, atlas graph or native registry by accidental namespace reuse.
No `executor`, `semantic_executable`, `native`, `proved`, theorem-authority
upgrade, grammar rule or exact operand binding may be generated by intake.
Even a manually reviewed source theorem is not a transported target theorem.
Only a separate main-agent receiver-local adjudication event can authorize a
later typed atlas/grammar delta. Current `query` remains metadata-default;
changing the entrypoint/default requires tested manual/config maintenance and
campaign-local snapshots under the repository protocol. This file does not
claim the proposed provisional index is already callable.

## Hostile acceptance tests

| Control | Required outcome |
| --- | --- |
| Abstract and title delivered; receipt requests structural-read | Reject complete depth; preserve surface/metadata coverage. |
| First chunk read; theorem proof in omitted include or appendix | Incomplete receipt and continuation debt, not completed read. |
| Same keyword but different object carries the needed property | No mechanism reuse; explicit role mismatch. |
| “Spectral sequence” present without differential/abutment mechanism | Reading lead only; no proof-mechanism or contract admission. |
| Attractive theorem statement; proof anchor points to introduction | Anchor review fails mechanism status. |
| Rational projector proposed for integral saturation | Hard coefficient/saturation debt; no coercion or promotion. |
| Finite ordinary descent proposed for infinite solid/perfectoid realization | Missing completion/limit/native adapter, not theorem transport. |
| Observer zero or matching rank proposed as native filler | Research question or rejected native claim; no producer invented. |
| Local lemma, label or native input mutated after pinning | Digest refusal and appended correction; stale guards invalidated. |
| Two distinct versions share base ID and theorem number | Keep distinct pins until reviewed local-result alias. |
| Grammar/coordinate ID supplied as atlas node seed | Exact existence check fails seed; no fabricated alias. |
| Negative keyword match is a quoted failed approach | Retain source polarity; never rank it as a proven producer. |
| Unreadable source gets an empty mechanisms array | Unavailable/incomplete, never negative truth/training label. |
| Duplicate paper versions/companion records multiply recall | Family-deduplicate only reviewed aliases; report raw/canonical counts. |
| More cards improve candidate count but not useful anchored moves | No usefulness/ranking gain claimed. |
| Provisional record asks for native execution or atlas write | Reject unsupported capability before any checker call. |
| Retrieval cap yields no path | Bounded visible-index outcome with explicit reopening condition. |
| Worker reads corpus before blind packet is frozen | Blindness-contaminated event; do not label run blind. |
| Include path escapes mirror or requires TeX execution | Reject unsafe dependency; preserve source-availability debt. |

These are proposed tests, not executed receipts. Acceptance requires actual
test artifacts and results; schemas/hash checks alone do not validate
mathematical reading or an underlying theorem.

## Frozen prospective retrieval questions

The following questions are frozen here before any September source/candidate
inspection by this reviewer. They have no expected paper IDs, mechanism IDs,
gold answers or claimed absence. They are a retrieval deck, not replacements
for the independent blind benchmark sentinel.

| ID | Question and acceptable bounded return |
| --- | --- |
| SR-Q01 | Which source-native proof move retains integral cokernel/transfer information lost by rational ranks, and what exact coefficient/degree hypotheses does it use? Return anchored source moves or abstain. |
| SR-Q02 | Which completion/descent proof constructs an actual comparison map, and where are infinite-limit/topology hypotheses used? Distinguish finite shadows from the requested receiver. |
| SR-Q03 | Which proof constructs an algebraic cycle or correspondence rather than only a projector, dimension count or cohomology class? Preserve effectivity and realization debt. |
| SR-Q04 | Which proof retains higher coherence or off-diagonal transport data beyond first-order/diagonal observer agreement? Return the actual intermediate map/diagram, not a topic match. |
| SR-Q05 | Which construction upgrades a finite or local action to a named lattice/building/global receiver, and which hypotheses prevent upgrading only a spectral diagnostic? |
| SR-Q06 | What source-native intermediate object reformulates a blocked question without silently changing its receiver? State the parent/branch comparison debt. |
| SR-Q07 | Is there an anchored proof mechanism outside these four standing clients that suggests an orthogonal or historical reopening? No standing-client connection is required. |
| SR-Q08 | When an invariant vanishes, which proof supplies a native realization, and which only proves observer-zero or formal filling? Correct abstention/negative polarity is useful. |

Parent integration should hash this deck and freeze exact index/code/config
versions, visible source slice, caps and budgets *before* retrieval. Changing
one question, alias library or source slice creates a new run; it does not
retroactively improve the old prospective result. Lack of predeclared gold
IDs permits source-grounded manual usefulness review, not a recall estimate.

## Cheap trajectory-policy evaluation, without training

Proposed recurring-lane action: improve canonical evidence/guard and leakage
representation, then evaluate deterministic proposal baselines. Freeze this
deck and the prospective index. Compare (a) deterministic uniform-family
selection, (b) token retrieval, and (c) anchored mechanism/guard-aware symbolic
ranking under identical source visibility, eight displayed family slots per
question, identical manual review budget and zero native checker calls.
Reserve one of eight slots for an orthogonal family when available; leave it
empty rather than invent a contact. This is a reading/proposal experiment,
not an action policy improvement or equal-cost theorem-search comparison.

Record question -> proposal -> source/provenance check -> manual feedback,
including rejections, partials, honest abstentions, anchors, guard status,
state/event hashes and first origin. If no actual operands were supplied,
mark deterministic native execution `not-requested`; hostile unsupported-
capability tests must reject before checking. Any later native probe needs a
separate typed receiver and pinned input/goal/checker budget; zero-budget
stops remain distinct from mathematical guard rejections.

Publish raw rows, canonical records, paper/version families, independent
mechanism families, duplicate groups, anchored-validity rate, guard retention,
hostile abstention, useful partials and manual usefulness/time-to-decisive
source inspection. Split whole paper/version and mechanism lineages together;
report temporal splits only if source timestamps support them. No held-out
claim follows merely from empty expected-target arrays. Audit filenames,
paper IDs, future verdicts, work numbers, aliases and gold/reviewer text for
leakage; source addresses remain provenance, not ranking features.

Training, RL, return conditioning, weights and automatic promotion remain
off. No model comparison or learned gain is claimed. If the campaign only
builds an index without running the comparison, the honest lane receipt is
representation/leakage work plus evaluation deferred, not a fabricated
evaluation result. No-path remains bounded by this exact frozen slice and
budgets, reopening on newly read source, corrected anchor, reviewed alias,
new receiver producer, or larger explicitly frozen review budget.

## Integration recommendation and residuals

Adopt the distinct types, depth/coverage split, immutable versioned anchors,
and hard non-execution clamp before starting bulk reader assignments. Keep
raw advisory mechanisms searchable even when no atlas contact is known;
today's receiver taxonomy must not gate source coverage or erase useful
proof paths. Main integration alone decides which packets merit portable-
contract review and receiver-local probes.

This review ran repository authority/schema inspection and froze prospective
questions. It did not run corpus reads, benchmark sentinels, retrieval,
checkers, formal proof or training. Corpus census, actual reader coverage,
mechanism quality, hostile-test execution, provisional-index implementation,
parent blindness pin, and manual adjudication remain parent-campaign debt.
The strongest successor is an honestly complete source-structural coverage
manifest plus a small independently audited, proof-anchored mechanism sample,
not a larger automatically promoted taxonomy.
