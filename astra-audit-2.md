# Astra audit II: making the atlas useful for unexpected mathematical moves

Date: 2026-09-23. Baseline: `27a95de9a90cf079e7e99c03e68fb8e7a76a2f25`
(Theory 249). This supplements, rather than replaces, the
[first audit](astra-audit.md).

## 1. The central diagnosis

**The atlas has become much richer as mathematical memory than as a reusable
language of research moves.** The most important missing connection is not
another ranking strategy. It is the operational bridge from recorded mathematics
to portable techniques, from techniques to proposed changes of viewpoint, and
from the results of investigating those proposals back into the next search.

In the representative current workflow, global search retrieves descriptions and
existing incidences; a separate, genuinely typed constructor composes a small
campaign-specific set of supplied operations. Several of the most valuable new
operations enter that set *after independent mathematical work finds them*.
Consequently, a much larger atlas need not give the constructor a proportionately
larger space of possible moves. More ranking, larger beams, or more papers cannot
by themselves close that gap.

This is not a demand for an automatic theorem prover. Quite the opposite: the
missing product is often an unusually good question for a mathematician, such as
“could this obstruction disappear after passing to a quotient where the desired
character exchange becomes an automorphism?” A useful search should explain the
structural reason, expose the missing construction, identify a cheap discriminating
test, and let manual work decide. It need not construct the quotient or prove the
theorem before the suggestion earns its place in the review queue.

My confidence is high about the inspected implementation gap, and moderate that
it is the dominant cause of the reported low surprise rate. The repository does
not yet supply a prospective, family-deduplicated measurement of that rate. The
experiment in §9 is intended to distinguish this diagnosis from alternatives.

### Direct answers to the questions

| Question | Assessment |
|---|---|
| Is search insufficiently fine-grained? | Yes at some *interfaces*: reusable proof steps, dependent hypotheses, intermediate objects, and exact obstruction scope. Not simply too few nodes or work records. Finer records without composable meaning can make retrieval worse. |
| Are candidates dismissed too quickly? | Not the principal pattern in the sampled mathematical history. Important near-misses received sustained follow-through. However, two constructor policies demonstrably suppress informative partials before review; these should be repaired without weakening guards. |
| Are relation types missing? | The atlas already has extensive relational machinery. The greater need is to make selected relations operational, and to represent changes of problem/presentation as proposals rather than only compose already named conclusions. |
| Should more mathematics be represented? | Yes, selectively: extract portable mechanisms and discriminating examples from existing work and sources. Do not prioritize bulk ingestion or another layer of companion records. |
| Are the search strategies too fragmented? | In recent execution, substantially so. Preserve their different strengths, but give them shared research states, technique contracts, candidate identities, and feedback. Do not replace them with one universal score or a new monolithic theory. |
| Is search being used for the wrong task? | Often it is being used to recover, organize, and guard constructions already supplied by the campaign. That is valuable, but it is a different experiment from generating an unanticipated next move. Run and measure both explicitly. |

## 2. Scope, baseline, and improvements since the first audit

This is an architectural and discovery-process audit, not a new mathematical
campaign or a verification of every archived proof. I inspected the current
roadmap and protocols, traced current loaders and search entry points, sampled
Theory 236–249 candidate histories, checked earlier generative components, and
inspected the literature handoff read-only. Three fresh advisory lanes covered
blind benchmark visibility, executable dataflow, and manual candidate histories;
literature inspection began after the blind packet was frozen. Small read-only
diagnostics are reproduced in §11. No atlas, grammar, source mirror, benchmark
specification, model, or mathematical authority was changed.

The [current atlas manifest](atlas-deltas/theory249/atlas/manifest.json) records
26,726 nodes, 28,416 edges, 5,686 higher cells, 168,995 proof routes, and 4,975
residual signatures: 234,798 records altogether. The
[grammar manifest](atlas-deltas/theory249/grammar-manifest.json) records 44,280
productions. These are storage counts, not independent techniques, available
constructor actions, or independent discoveries.

Some apparent scale is deliberately companion structure: for example, the
[Theory 237 campaign generator](apoly/theory237_campaign.py) constructs 896
records as 28 phases × eight aspects × four receipt variants. Those records may
be useful recovery evidence; they are not 896 independent opportunities for a
surprising transfer. Preserve them, but measure discovery capacity separately.

Pinned semantic identifiers:

```text
atlas:   cd061c04de1f18280f490c497b94b2e337e24633677cca31d1e7a632952dfdcf
grammar: 8b0a6eef63660b190e3d78c062ff08994d2bec9b8fb31e11b314e2986a5a0497
benchmark registry: v27
```

The project has addressed real weaknesses identified in the first audit:

- A persistent, digest-checked atlas loader and lazy semantic payload access
  exist: [federation](apoly/federated_atlas.py),
  [persistent cache](apoly/persistent_federated_atlas.py).
- ConstructionSketch V3 performs actual bounded backward construction with
  shared substitutions, object/coefficient/branch checks, missing inputs, and
  alternate derivations. It is not a feature-subset counter:
  [constructor](apoly/theory245_sketch_v3.py#L220).
- The literature and benchmark protocols already require orthogonal readers,
  guarded transport, retained partials, bounded negatives, and manual authority.
- Recent reports explicitly distinguish search-originated ideas from manually
  supplied constructions, and stored-route recovery from independent synthesis.
  [Theory 247](theory247-search.md) and [Theory 249](theory249-search.md) are
  particularly candid.
- Earlier macro-generation, abduction, state enrichment, and adaptive observer
  feedback are implemented, not merely wished for. See
  [generated macros](apoly/generated_meta_productions.py),
  [abductive reflector](apoly/theory174_abductive_reflector.py),
  [enrichment](apoly/theory185_enrichment.py), and
  [adaptive loop](apoly/atlas_adaptive_spectral_loop_v1.py).

The next intervention should connect and generalize these assets. Another charter
saying “use typed search, abduction, and hostile controls” would largely repeat
existing policy.

One older positive control deserves explicit credit: the
[Theory 174 reflector experiment](theory174-abductive-reflector-consequence.md)
reports recovery of the masked K7-to-Work2 contact by enumerating 15 pairs and
20 triples and proposing a receiver with a checker plan. Its
[retrospective synthesis](theory174-retrospective-synthesis.md) identifies the
application as previously human-supplied. This is evidence for useful structural
rediscovery, and an asset to reconnect—not evidence that all search has only
ranked lists, nor a prospective first-origin discovery measurement.

## 3. What the current search actually sees and does

### 3.1 Global retrieval is not global construction

The common V3 driver inherits V2's lexical coarse retrieval. It searches labels
when enabled, features, route steps, and guards using substring queries, with a
192-row limit for each token/table query, then adds neighborhoods of explicitly
supplied channel identifiers. The SQL has no ordering clause before those
limits. Subsequent ranking cannot recover records excluded at this stage.
[Implementation](apoly/atlas_search_driver_v2.py#L269).

Multi-input “joins” are Cartesian combinations of top channel records. Their
score rewards token matches and lineage diversity and penalizes missing tokens
and adapter cost. This bundles possible ingredients; it does not itself wire a
new mathematical construction. V3's adaptive chart chooses among indexed axis
values, and a complete horn means its addressed incidence records exist—not that
a native filler or commuting comparison has been constructed.
[Joins](apoly/atlas_search_driver_v2.py#L373),
[V3 chart and horns](apoly/atlas_search_driver_v3.py#L110),
[explicit Theory 248 interpretation](theory248-search.md).

These are useful memory operations. They are weak instruments for discovering a
remote intermediate object whose name, local neighborhood, or mechanism has not
already entered the query. Label masking helps control some leakage; it does not
turn campaign-specific feature words, channel choices, or preview ingredients
into an answer-blind problem formulation.

### 3.2 A large registered grammar is not the grammar being executed

The current construction pilot is real, but it searches declared local `Rule`
and `Seed` tables. Representative local rule counts are 16 in Theory 242, 12 in
Theory 244, 15 in Theory 245, and 9 in Theory 248. These counts are not directly
comparable mathematical units to the 44,280 global productions; the relevant
fact is that the latter are not automatically loaded as constructor actions.
[Theory 242](apoly/theory242_adapter_search.py),
[Theory 244](apoly/theory244_search.py),
[Theory 245](apoly/theory245_sketch_v3.py),
[Theory 248](apoly/theory248_search.py).

There is an important working bridge: Theory 245 binds the retrieved
`t244-client-cone` to a constructor seed after checking exact payload, source,
receiver, and authority contracts. Its rational coefficient comes from the
reviewed source, not the atlas's generic `retained` marker. This is a good model
to generalize, not evidence that retrieval is wholly disconnected.
[Binding](apoly/theory245_sketch_v3.py#L520).

But in Theory 246–248, retrieval results and typed charts chiefly run alongside
one another; the charts use separately declared construction ingredients.
Theory 248 supplies the relative quotient, reciprocal graph, nonline curve, and
pairing as preview seeds. The constructor then exposes their compositions and
debts. It did not derive those ingredients from the whole atlas.
[Theory 246 build](apoly/theory246_sketch_v3.py#L205),
[Theory 247 build](apoly/theory247_search.py#L403),
[Theory 248 build](apoly/theory248_search.py#L449).

Even `semantic_executable=true` needs interpretation. Recent grammar entries
point to finite checking scripts while explicitly limiting their executor scope
to finite support, not execution of the geometric theorem. Such a script is not
automatically a parameterized constructor for arbitrary compatible inputs.
[Theory 249 productions](atlas-deltas/theory249/grammar.jsonl).

### 3.3 Much recorded information is not in the active search interface

A read-only measurement of the existing **Theory 247**, not Theory 249, index
gives the following exact counts of uninformative indexed values:

| Collection | Records | Coefficient `unspecified` | Receiver `unspecified` | Scale `{}` | Variance `unspecified` |
|---|---:|---:|---:|---:|---:|
| Nodes | 26,694 | 10,613 | 7,666 | 20,090 | 23,480 |
| Edges | 28,374 | 28,374 | 28,374 | 28,374 | 28,374 |
| Higher cells | 5,677 | 4,708 | 4,571 | 5,186 | 5,414 |
| Proof routes | 168,983 | 168,983 | 168,983 | 168,983 | 168,983 |
| Residual signatures | 4,964 | 2,322 | 2,818 | 3,407 | 3,723 |

This is **not** evidence that the underlying mathematics lacks those data, nor
that every axis is meaningful for every record. Proof routes dominate aggregate
percentages; quoting only the aggregate would exaggerate the node-level gap.
The measurement shows that the search projection cannot routinely use all the
typing that may be available in source arguments. The loader extracts selected
shallow fields and feature strings, not general technique contracts.
[Projection](apoly/federated_atlas.py#L158).

An unknown coefficient is not silently accepted as `Q`: an explicit `Q` request
rejects it without a directed witness. But omitted or wildcard query axes impose
no such restriction. Thus “strict” means compatible with the *requested* axes,
not a fully reconstructed mathematical interface.
[Repair semantics](apoly/atlas_search_driver_v2.py#L291).

Theory 185 already enriches routing state through witnessed incidence. Credit
that work. Its routing categories—endpoint, history, domain, completion,
curvature, observer, coherence—are not the coefficient/receiver values measured
above, and the inspected current V3 loader does not automatically consume those
sidecars. This is an integration opportunity, not a reason to redo enrichment.
[State index](apoly/theory184_atlas_index.py),
[enriched foundry](apoly/theory185_enriched_foundry.py).

### 3.4 Feedback and older generative capabilities are not one default loop

The common driver's `external_checker` is a returned label, not a dispatched
checker invocation. Sketch produces checker requests, with mathematical review
outside the engine. Keeping proof external is correct; the missing convenience
is a common way to return its *informative outcome* to proposal generation.
[Driver result](apoly/atlas_search_driver_v2.py#L447),
[sketch packet](apoly/theory245_sketch_v3.py#L328).

The earlier adaptive spectral loop really recomputes observers and requests
refinement; the abductive reflector really proposes missing receivers; generated
macros really compose producer/consumer interfaces. However, these controllers
are not imported by the inspected Theory 236–249 frontier entry points. Several
capabilities remain in separate experimental lanes; the inspected entry points
do not demonstrate a shared executable loop connecting them. Absence of direct
imports is not an exhaustive invocation-graph audit, and mathematical feedback
clearly does operate manually across campaigns.

The architectural loss occurs when a failure is exported as a report but not
made available as the next search state's precise question: “this coefficient
change loses the needed torsion”; “this observer cannot distinguish the pair”;
“this construction works on the quotient but not the original presentation.”

## 4. Are worthwhile candidates being dismissed?

### 4.1 The mathematical history mostly shows appropriate persistence

| Trace | What happened | Discovery-process lesson |
|---|---|---|
| Missing explicit nonline surface divisors | Theory 243 retained the 48-direction construction hole; Theory 248 supplied explicit curves and a graph/transfer argument; Theory 249 computed a two-class integral Gram pilot while retaining saturation debt. | A near-miss received substantial manual construction. Rational existence, explicit representatives, and integral generation were correctly kept distinct. |
| Fixed-Fermat residual orbit | Theory 247's independent orthogonal construction passed to a genus-three quotient with a hidden automorphism, then pulled back its graph and applied a rational projector and join. Search registered the route afterward. | The crucial invention was a change of presentation/intermediate object, not a better ranking of the original graphs. |
| Fixed-fibre versus relative/nonsplit realization | Theory 248 changed the question to a selected class on a compatible split pencil; Theory 249 obstructed its labelled continuation in a specific nonsplit slice and left other classes/directions open. | A scoped obstruction can generate a new question rather than terminate a lineage. |
| Gamma/Fox resemblance | The missing contour/pole/convergence data remained explicit; a Fox partial survived, while separate prime-transfer work proved a conditional theorem with a named analytic hypothesis. | Rejection of an unsupported identification is not rejection of all useful surrounding mathematics. |

Evidence: [Theory 243 adjudication](theory243-search-adjudication.md),
[explicit surface curves](theory248-nonline.md),
[integral pilot](theory249-surface-gram.md),
[quotient construction](theory247-explicit-correspondence.md),
[relative construction](theory248-relative.md),
[labelled obstruction](theory249-hodge-agent.md),
[Fox partial](theory245-sketch-adjudication.md), and
[conditional prime transfer](theory246-prime-transfer.md).

Likewise, the universal cone map and root-orbit fold are explicitly credited to
orthogonal mathematics, not bounded search:
[Theory 244](theory244-search-adjudication.md),
[Theory 245](theory245-sketch-adjudication.md). This is strong evidence for
keeping independent mathematical readers, not evidence that more search records
would have generated the same ideas.

I would therefore not prescribe “accept more candidates.” I would prescribe
“make better research invitations, retain informative partials, and reserve
serious manual effort for a small diverse set.” The sampled history does not
establish a global candidate-dismissal rate in either direction.

### 4.2 Two actual visibility losses should be fixed

First, Theory 248's blind relative constructor needed five absent ingredients,
but the constructor permits at most three holes. Its saved machine result has
zero candidates and no hard rejections. The prose correctly explains the bound,
but the informative oversized partial is absent from the candidate list.
[Receipt and explanation](theory248-search.md),
[hole cap](apoly/theory245_sketch_v3.py#L274).

Preserve an **overflow partial** containing the proposed skeleton, unresolved
inputs, and pruning reason. Do not necessarily expand it or put it in the main
beam. It can still tell a human which missing mechanism would unlock a family
of routes. Count independent unresolved obligations after substitution, not
just the number of leaf appearances; shared obligations must remain explicitly
shared, not be treated as automatically discharged. Share only when obligation,
context, occurrence, and resource/linearity requirements permit it; identical
sort names do not make two required witnesses interchangeable.

Second, the constructor permits a latent producer only when no seed or rule of
the same output sort exists. A tiny diagnostic shows:

```text
Wanted: AuditCarrier on wanted-X
No producer:                         1 partial, with 1 hole
Add AuditCarrier on unrelated-X:     0 partials, hard type rejection
```

Rejecting the wrong-object seed is correct. Losing the separate possibility of
an unknown producer for `wanted-X` is not necessary for safety. Additional
irrelevant knowledge has reduced abductive visibility.
[Producer selection and fallback](apoly/theory245_sketch_v3.py#L233).

Keep the invalid application rejected. Separately emit a proposal-only question:
“is there another native producer for this exact context?” It must neither reuse
the rejected seed nor erase its obstruction. Distinguish:

- impossible for this supplied producer under these guards;
- no known producer in the visible library;
- insufficiently represented or unexamined;
- stopped by a search budget;
- a proved obstruction for a precisely quantified class of producers.

The recent prose mostly observes these distinctions. They should also be native
machine states, so downstream tools cannot collapse them into one `no_path`.

## 5. The missing level: techniques and changes of viewpoint

The useful unit between a theorem record and an entire theory is a **portable
technique with an explicit interface**. It should record:

1. The configuration it recognizes, including relations between objects—not
   just words, one output sort, or the theorem's final conclusion.
2. The move it proposes or executes, with parameters and dependent inputs.
3. Which hypotheses are essential, which have only been checked in the source
   instance, and which remain unknown in a proposed target instance.
4. What it preserves, forgets, separates, or makes newly observable.
5. A small successful instance, a hostile instance, and the cheapest useful
   target-side test.
6. Exact source/proof dependencies, authority, and the bounds of any executable
   component.

Do not require every technique to be executable mathematics. Use three separate
capabilities: **execute a checked instance**, **instantiate a reviewed research
recipe**, and **suggest an unverified structural analogy**. All may help a human;
only the first supplies its stated checked output, and none grants new theorem
authority merely by appearing in search.

The appropriate granularity is decision-driven. Split a proof when a step can be
reused, substituted, tested, or fail independently. Keep a macro for the complete
argument, with its expansion retained. Conversely, do not split one symmetry
orbit, parameter variant, or generated receipt into hundreds of independent
“techniques.” Coarse mechanism search should request finer data only where a
candidate needs them.

### A concrete model: the quotient-mediated surprise

Theory 247 explains why the obvious graphs failed: the required character
exchange became an automorphism only after quotienting the curve. That gives a
much more reusable search pattern than the final named production:

```text
desired observable component absent from familiar correspondences
    → propose an intermediate quotient retaining the relevant subspace
    → look for a symmetry on that simpler presentation
    → pull back its graph
    → test the required component by a pairing
    → transfer/project to the original receiver, retaining degree and branch debt
```

This is a retrospective *technique-extraction example*, not a claim that search
could have found the published formula unaided. A historical test must withhold
the quotient, automorphism, and future preview records. Success could be a
well-motivated quotient question with the right character/pairing test—not the
full genus-three construction or a proof of the final Hodge statement.

Related proposal actions worth extracting from actual successful histories are:

- Find two constructions equal under the current observer but separated by a
  finer invariant; propose the missing observer or intermediate carrier.
- Factor an obstruction through a smaller object and ask whether a different
  class, direction, coefficient system, or realization avoids it.
- Replace a failed direct map by a span, quotient, product, localization, or
  relative construction, keeping its comparison obligations explicit.
- Turn an unavailable theorem into a conditional lemma whose hypothesis has an
  independent test and whose conclusion advances the current problem.
- Generalize a successful proof step across compatible instances; retain the
  exact disagreements as obligations rather than declaring the analogy proved.

These are not reasons to weaken native-realization, orientation, or coefficient
guards. They are reasons to allow the *question* and proposed intermediate objects
to change while preserving the old evidence.

## 6. Unify the investigation, not the algorithms

I recommend a small shared research runtime built around the existing Sketch
representation, persistent loader, and receiver-local checkers. This is an
implementation and adoption task, not another competing search family.

```text
immutable atlas + pinned source mechanisms
                  ↓ reviewed, versioned interfaces
       shared research state / partial construction
                  ↑                  ↓
  observations and scoped       proposal services:
  manual decisions              retrieval, grammar, analogy,
                  ↑             abduction, spectral/refinement,
                  └── probes ←  learned scheduling when ready

       separate manual boundary for mathematical promotion
```

The state should contain the current question and permitted variants, actual
objects/maps, substitutions, observations, rejected applications, missing data,
open hypotheses, alternative derivations, provenance, and remaining budgets.
A “change receiver” proposal creates a new branch with a comparison obligation;
it does not silently change the meaning of the original goal.

Give the existing components distinct jobs:

| Component | Job in the shared runtime |
|---|---|
| Atlas retrieval | Find evidence and possible ingredients through lexical, typed-port, and relational-role indexes; expose what each retrieval channel missed. |
| Grammar / Sketch | Compose and partially instantiate reviewed interfaces, preserving dependent context and alternate routes. |
| Meta-grammar | Suggest reusable abstractions from actual derivations, with an expansion and an unproved-generalization boundary. |
| Spectral / multiscale | Prioritize neighborhoods, detect collisions or bottlenecks, and request discriminating refinements. Spectral proximity is never a semantic map. |
| Abduction / analogy | Suggest missing producers, intermediate objects, altered hypotheses, and new receivers as explicitly unresolved branches. |
| Checkers and manual work | Return exact witnesses, counterexamples, missing hypotheses, or research judgments as typed events, not just success/failure strings. |
| ML policy | Eventually schedule among available actions and readings. It cannot invent usable actions absent from the representation merely by ranking better. |

Use stable operation identities independent of campaign numbering. A specific
theorem instance can refine an operation's contract without forcing every action
to receive a new unrelated name. Theory 248's policy reports zero exact action
name overlap between its nine actions and Theory 247's eight; that is an interface
compatibility problem, not proof of zero mathematical overlap.
[Policy implementation](apoly/theory248_policy.py#L277).

Do not conflate analogy, one-way implication, equivalence, and equality while
unifying storage. In particular, a proposal relation must not merge proof states
as if a certified isomorphism existed. Keep lossless macro expansions and the
project's higher-coherence distinctions.

For retrieval, start with reviewed offer/demand signatures and small role
patterns, alongside lexical recall. Unknown types should trigger targeted source
inspection or a deferred branch—not wildcard mathematical acceptance, and not
automatic deletion of a potentially useful record. Replace opaque early caps by
logged, deterministic, family-diverse selection. Increasing `LIMIT 192` alone
would still leave the main semantic bottleneck intact.

For scheduling, keep relevance, structural novelty, testability, potential
mathematical value, and proof debt separate. A distant lineage name is not
orthogonality. The useful question is whether the proposed move changes the
available mechanism or the formulation of the problem. Reserve review capacity
for such proposals rather than expecting a relevance-weighted score to find them
accidentally.

## 7. Literature intake: improve the handoff, not just the mirror

Poly Assist already has the right declared division of labor: source-grounded
visibility and cheap tests, with mathematical decisions in this repository.
Its [README](../poly-assist/README.md) explicitly asks for typed translations,
cross-paper synthesis, near-misses, and reopening conditions. Its Wave 31 distant
track actually reserved capacity for low-adjacency sources and tested alien
vocabulary; this is not an absent policy to invent.
[Distant-track record](../poly-assist/wave-31-track5-distant.md).

The implemented broad screening remains lexical: weighted regex families over
abstracts, section titles, and truncated extracted statements. Wave 31 limits
statement text to 600 characters in its screening fields. Its distant review
found papers with zero vocabulary-family hits that were already cited by the
project. It also rejected attractive but unproductive structural resemblances.
This demonstrates both the screening blind spot and the value of the existing
manual surprise lane; it does not prove that keyword screening should disappear.
[Screen](../poly-assist/wave-31-screen.py#L315),
[positive and negative controls](../poly-assist/wave-31-track5-distant.md).

Wave 33 gives a stronger practical lesson than “download more.” It revisited old
questions, cross-vocabulary descriptions, and bibliographies, including historical
`math/` identifiers. The output included 454 corpus-rescan leads and 78 backward
bibliography leads. Theory 247 then explicitly inventoried all 532 and adjudicated
the twelve deep cards and additional opportunity clusters. Thus a blanket claim
that literature never reaches the project would be false.
[Wave 33](../poly-assist/wave-33.md),
[intake](theory247-corpus.md),
[adjudication](theory247-wave33-adjudication.md).

Two concrete handoff issues show where additional granularity and verification
would pay off:

1. The companion's [packet specification](../poly-assist/2026-arxiv-corpus-direction.md#L275)
   explicitly permits multiple mechanisms per paper. But the
   [Theory 247 inventory](apoly/theory247_wave33_inventory.py#L32) builds one
   deep-packet entry per paper and rejects duplicate paper entries. Its lead
   index retains addresses, scores, asks, and dispositions, not the full typed
   mechanism. Fix that interface before asking readers to extract more distinct
   mechanisms; otherwise improved source representation cannot pass through it.
2. A sampled `source_fact` packet, `W33-4-P07`, assigns formal étaleness to
   `J^p`. The [pinned Pridham source](../poly-assist/sources/arxiv/1208.3111v4/source/semireg2.tex#L156)
   instead assigns it to the periodic cyclic term `HP`, then derives the shifted
   cyclic tangent of `J^p`. The subject changed in the
   [summary packet](../poly-assist/derived/arxiv/packets/wave33-track4-packets.jsonl#L7).
   This bounded check does not indict all packets or overturn Theory 247's
   guarded adjudication. It shows why searchable contracts must preserve which
   object has which property, with dependency-level source anchors; a populated
   template and an authority label are not verification.

The source error is reported here as an audit finding; the read-only mirror was
not corrected. It is not used to advance a mathematical claim in the atlas.

The next interface should make that successful reopening practice reusable:

- Export a version-pinned **research need**, not only a topical keyword list:
  current diagram, desired change, already failed mechanisms, exact obstruction
  scope, acceptable problem variants, and cheapest missing observation.
- Return **mechanism-level packets**, potentially several per paper. Keep source
  theorem, proof technique, example, and speculative transport distinct. Use
  paper/version/anchor/mechanism identifiers, not paper identity as the unit of
  deduplication.
- On a new atlas technique or residual, rescan the relevant old packets and
  bibliographies by changed interface. On a new source mechanism, test it against
  several old unresolved needs. This is event-triggered re-evaluation, not repeated
  full corpus replay or automatic theory intake.
- Return structured mathematical feedback: which input is missing, which
  hypothesis failed, which observation changed, what narrower claim survived,
  and precisely what would reopen the contact. Do not encode “not usable now”
  as a permanent negative training label.
- Keep protected distant and historical reading capacity. Expanding vocabulary
  after every miss is helpful but cannot replace a channel that is independent
  of today's vocabulary and preferred frontier.

Neither repository should mutate the other's canonical records during this
handoff. Poly Assist owns its mirror and scouting artifacts; this repository
owns reviewed mathematical adapters. A packet can be searchable long before it
is admitted as mathematics.

## 8. Make manual review a discovery instrument

A candidate should earn attention by presenting a specific move, not by listing
ten adjacent papers or reporting a high score. A compact review card should say:

```text
Current obstacle and exact scope:
Proposed move / changed question:
Source mechanism and target-side correspondence:
What is actually new relative to this investigation:
Known mismatch, missing data, and retained hard rejections:
Smallest decisive calculation or reading:
What a positive, negative, or inconclusive result would change:
First-origin provenance and family identifier:
```

Allocate a small fixed review portfolio—for example eight distinct mechanism
families, with two protected orthogonal/reopening slots—and select at most two
for deeper mathematical work initially. Those numbers are a suggested starting
budget, not measured optima. A search-produced conditional lemma or illuminating
counterexample counts as useful even if the original route remains blocked.

Separate review depth from disposition. “Indexed,” “looked at,” “source checked,”
“native construction attempted,” and “independently reconstructed” should not
all become “adjudicated.” Some older adjudication ledgers are generated from
authority/output-name lookup tables; they can serialize a legitimate judgment,
but a nonempty reason field does not independently demonstrate deep review.
[Theory 237 classifier](apoly/theory237_adjudication.py#L21),
[Theory 238 classifier](apoly/theory238_adjudication.py#L35).
The detailed recent geometric packets are a better model of review evidence.

Preserve chronology: frozen question → first proposed move → human investigation
→ proof/counterexample → subsequent registration. Credit manual and source-origin
discoveries accurately. This helps learn which machinery actually changes a
mathematician's next action, rather than rewarding a system for recalling an idea
it was given after the discovery.

## 9. A bounded experiment before a large rebuild

The first implementation target should be **one end-to-end, answer-blind
investigation using a portable mechanism library**, not atlas-wide conversion
and not another isolated search demonstration.

### Phase A: expose the bottlenecks

Instrument the existing pipeline with a visibility funnel:

```text
recorded mechanisms → reviewed interfaces → retrieved ingredients
→ proposed constructions/questions → retained partials
→ manual review → discriminating probes → useful mathematical outcomes
```

Record losses and reasons at each transition, including incompatible context,
missing contract, retrieval cap, hole overflow, family duplication, and exhausted
review budget. The denominator should be mechanism families in the chosen slice,
not every work file or generated route. This distinguishes “the atlas lacks the
technique” from “we never made the technique available to this search.”

Repair the two visibility losses in §4.2 and add regression controls: an unrelated
same-sort object must not erase a separate unknown-producer question; over-budget
partials must retain their pruning reason; hostile applications remain rejected.
Keep strict construction results separate from exploratory questions.

### Phase B: operationalize a deliberately small cross-lineage library

Start with roughly 20–40 reviewed techniques from three or four mathematically
different lineages. Include successful constructions, informative failures, and
problem reformulations—not just theorem endpoints. Reuse current contracts and
code where possible. Include at least one action that can be instantiated in two
independent contexts without writing a new campaign-specific rule.

The success criterion is not “40 contracts written.” It is that a current query
can retrieve and use an older mechanism that its author did not explicitly name
in its local rule table, or can receive a well-typed exploratory question derived
from that mechanism. For each input/output, inspect the native source rather than
blindly promoting shallow metadata into a contract.

### Phase C: compare useful leads, with manual work in scope

Use historical pre-discovery slices as debugging tests, followed by prospective
frontiers whose answers are not supplied. The quotient-mediated correspondence,
nonline graph transfer, and cone correspondence are good historical challenges,
but extracting their successful mechanisms from their *future proofs* and then
testing on those same problems is leakage. Freeze source visibility, code,
contracts, previews, and reviewer instructions—not just atlas digests.

Compare, at equal source access and explicit checker/manual-review budgets:

1. Current retrieval plus ordinary independent mathematical reading.
2. The same process with the portable mechanism library and structural retrieval.
3. The same library with explicit reformulation/abductive proposals and preserved
   overflow partials.
4. The preceding arm with one feedback round driven by actual probe outcomes.

Where reviewer capacity is limited, sequence these as ablations rather than
running a large factorial study. Blind reviewers to engine labels and numerical
scores when practical. Keep some low-adjacency problems outside the main Hodge
lineage; otherwise a successful Hodge-specific adapter can look like general
discovery capability.

Primary outcomes should include:

- distinct proposals that an independent mathematician judges worth pursuing;
- useful new constructions, conditional reductions, separators, or counterexamples
  attributable to the first search packet;
- information gained per unit of source-reading, checker, and manual time;
- whether an unexpected intermediate object or changed formulation appeared
  before its manual registration;
- coverage and survival of actionable near-misses, with honest abstention.

Report both machine cost and human time. Theorem completion is a valuable delayed
outcome, but too demanding as the only metric for a system meant to assist manual
discovery. Candidate volume, lexical distance, recovered labels, complete incidence
horns, and agent agreement are not substitutes.

Falsifiers for this audit's diagnosis: if broader reviewed interface coverage
does not improve useful leads, investigate proposal objectives and problem
selection; if exploratory questions improve coverage but waste review time,
improve discriminating tests and scheduling; if leads are strong but consistently
uninvestigated, manual follow-through really is the binding constraint. Measure
these alternatives rather than deciding them by intuition.

### What to defer

Do not start by increasing all beams, adding another spectral/ML mode, converting
all 44,280 productions, or training on generated companion receipts. Theory 249's
274 trajectories reduce to four effective positive families, and its report
correctly claims no learned gain or training readiness. A policy cannot learn
reliable cross-lineage scheduling from raw route multiplicity.
[Policy evaluation](theory249-policy.md).

Once stable action interfaces and genuinely independent review outcomes exist,
evaluate cheap symbolic scheduling and supervised ranking under temporal and
whole-lineage holdouts. The existing
[trajectory protocol](atlas-trajectory-synthesis-protocol.md) already specifies
the right authority and readiness boundaries; this audit does not authorize
training or relax them.

## 10. Useful external design precedents, with limits

Two established ideas clarify the recommendation without adding new search lanes.
Gentner's structure-mapping account prioritizes connected relations over shared
object attributes. Here that suggests storing the relational mechanism and its
unmatched hypotheses, rather than expecting nouns or family labels to carry
analogy. It is a design precedent, not a theorem-transfer guarantee.
[Primary paper](https://onlinelibrary.wiley.com/doi/10.1207/s15516709cog0702_3).

DreamCoder separates growing a reusable program library from learning how to
search it. The relevant lesson is that improving the reusable language can matter
more than retuning a search policy over a fixed impoverished language. Its program
synthesis results do not establish performance on this project's open mathematics,
and they are not a reason to begin neural training now.
[Primary paper](https://arxiv.org/abs/2006.08381).

The architectural recommendation is my inference from the repository evidence,
not a conclusion established for this project by either paper.

## 11. Diagnostic receipts and audit closure

### Reproducible small constructor diagnostic

Run from the repository root; this imports the constructor but does not execute a
campaign or write artifacts:

```bash
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=apoly python3 -B - <<'PY'
from theory245_sketch_v3 import Constructor, Seed, port

target = port('AuditCarrier', obj='wanted-X')
cases = [
    ('no_producer', ()),
    ('irrelevant_same_sort', (
        Seed('other', port('AuditCarrier', obj='other-X'),
             'synthetic-control', 'fixture'),)),
]
for label, seeds in cases:
    engine = Constructor(seeds, rules=())
    routes = engine.solve(target)
    print(label, len(routes), [len(r['holes']) for r in routes],
          [r['reason'] for r in engine.rejections])
PY
```

Observed at the pinned baseline:

```text
no_producer 1 [1] []
irrelevant_same_sort 0 [] ['hard-type-unification']
```

This is an exact software visibility diagnostic. It proves nothing about the
existence of a mathematical producer for a real research problem.

### Index measurement provenance

The inspected existing cache was opened with SQLite `mode=ro`; it was not rebuilt.
Its manifest is `atlas-deltas/theory247/atlas/manifest.json`, file SHA-256
`b283f34e37bf1fe9dd24f6ef77bade827f2d330ee7c7a9b1d4e7b458a1863c0d`,
with semantic digest
`6a5e16208d99268e069901569e736cf9fb75fc030eca3429552e76163fd6c389`.
The local cache path was:

```text
/tmp/poly-complex-atlas-cache/atlas-b283f34e37bf1fe9dd24f6ef77bade827f2d330ee7c7a9b1d4e7b458a1863c0d-v1.sqlite
```

It is an ephemeral diagnostic input, not a new canonical evidence artifact. The
query producing §3.3 was:

```sql
SELECT collection, COUNT(*) AS total,
       SUM(coefficient = 'unspecified') AS coefficient_unknown,
       SUM(receiver = 'unspecified') AS receiver_unknown,
       SUM(scale = '{}') AS scale_unknown,
       SUM(variance = 'unspecified') AS variance_unknown
FROM records
GROUP BY collection;
```

Current baseline file hashes, distinct from semantic target digests:

```text
atlas-deltas/theory249/atlas/manifest.json
44a4480286f455d15368ea622c0a63348108a06bb5086a1697b81c90994b892b
atlas-deltas/theory249/grammar-manifest.json
58cd153440996f46c41c02612224299010089f636b8b8e4b88d3d429b9f8c062
apoly/atlas_search_driver_v2.py
39610deb4a810bef02a3df2bf4ddbc1066e520f95d4bee0b7027142a7f500659
apoly/atlas_search_driver_v3.py
f3c5f3c51c4031c12a4b1523242483ad25134083ea99205ea9c10ea68f0d9cac
apoly/theory245_sketch_v3.py
4a9ce1bc5b112286ffeaf3b5750e7f6a3f4f91a8918ac5b7faf8169f6edccda2
```

The companion is not a Git repository. Selected read-only interface inputs are
pinned by SHA-256 instead:

```text
../poly-assist/2026-arxiv-corpus-direction.md
a4d33e4e397b0c2efee45db75bd7037c88b4a796a88d6aa4b94d9cdbd48034b7
../poly-assist/wave-33.md
e88851e400d890c6823c1f138b272da16809ab78c2f75e3c1fb295ff5ff92b9d
../poly-assist/derived/arxiv/packets/wave33-track4-packets.jsonl
d3d8984e4fb6ebf81397d24190b33e64a0b806bc0f935c0a441e7015f10777be
../poly-assist/sources/arxiv/1208.3111v4/source.tar
2430c6c7cd6a7ff4981162cd35d9c1e61632cd058e08bb664266980dc9ec82bd
```

### Recurrent-lane accounting

| Lane | What ran in this audit | Authority / unchanged clients |
|---|---|---|
| Blind benchmark halo | Fresh read-only sentinel of all four v27 specifications and representative current search receipts, frozen before literature inspection. | No new mathematical benchmark attack. Classical Hodge retains cycle map, cycle-family coverage, and same-object filtered comparison obligations; categorical Kähler, discrete-Lie, and condensed-perfectoid receive audit no-change receipts. All 15 hard obligations remain open. |
| Corpus observatory / surprise | Fresh read-only interface and source-packet inspection; historical/distant-literature practice compared with actual handoff. | No mirror changes, source ingestion into mathematics, or source-derived theorem promotion. |
| Verifier-constrained trajectory policy | Evaluated current action compatibility, family counts, leakage boundaries, and readiness receipts. | No model update or new training experiment. Existing no-update decision retained. |
| Independent manual-history review | Traced successful and unresolved candidates across recent campaigns, separately from implementation inspection. | Advisory process findings, not independent verification of every cited proof. |

The standing-client receipts refer to
[registry v27](benchmark-clients/manifest-v27.json). Deep mathematical attacks,
atlas/grammar deltas, broad historical replay, Lean formalization, and a synthesis
commit for a new theory campaign were intentionally not performed: this task asks
for an audit and advice, not implementation or new theorem authority.

The strongest successor is a small, prospective **mechanism-to-manual-discovery
pilot**. Its decisive question is whether search can propose a useful intermediate
object, a changed question, or a discriminating experiment before the campaign's
authors supply that move themselves. That would demonstrate the atlas's discovery
potential much more directly than another increase in record, route, or candidate
counts. `automatic_promotions = 0` remains unchanged.
