Theory434 opening registration is prepared for root review in `prepared-v1/proposal-v1.json`. Baseline: `5ba358b90c2a579fc842c9b36ede735048813032`. No live ledger, pointer, atlas, grammar, or existing scope was changed. This is administrative preparation and earns zero paper-to-execution credit.

Run from the repository root:

```sh
python3 -B campaign-code/theory434/opening-continuity/prepare_registration_v1.py
python3 -B campaign-code/theory434/opening-continuity/test_coverage_v1.py
```

The preparation validates the reviewed logical snapshot, canonical projection and complete proposed scope. It requires the pinned predecessor pointer/scope/question metadata and ledger event count5160. It refuses changed dependencies and conflicting immutable output bytes. It produces canonical events5161–5411, proposed manifest20, and a scope with314 pending canonical commitments. Rerunning with changed root inputs requires a reviewed configuration/version and fresh output directory; do not rewrite old evidence to make it fit.

Root adoption sequence:

1. Review helper pins in `helper-review-inputs-v1.json`, all251 child questions/completion predicates and their original pinned metadata, and exact staged bytes. Each child depends on its named original broad parents. Existing78 historical canonical commitments remain;251 new children yield329 total,314 pending, with63 original broad parents separately identified.75 receiver variants are retained under56 children;195 triage children remain source-triage. There are270 additional facet checks, not270 independent discoveries. Existing89 executable portfolio tests,601 historical literal variants,5353 context occurrences, prior facets and complete input references remain unchanged; new contexts are additive namespaced records in the inventory.
2. Reconstruct `plan = L.prepare_append(L.LedgerSnapshot(ROOT), suffix_bytes)` using the reviewed Theory424 adapter. Compare `plan.manifest_ref`, `plan.outputs` and `plan.alias` byte-for-byte with this proposal. Only root may adopt using `with L.root_lock(ROOT) as lock: L.install(plan, lock)`. The helper itself has no install path. Never concatenate to frozen commitments-v1.jsonl or directly replace aliases.
3. Materialize a root-adjudicated current scope from the proposal. Bind the actual authorized goal and current prospective contract, fresh frozen blind packet, assignments, hostile controls, mathematical success/nonclaims and protected effort budget. Its inherited six-campaign goal/header fields are historical and require explicit current overrides. `registration_preparation_only` and `campaign_opened=False` must not masquerade as execution admission. Preserve the immutable predecessor scope and context inventory; merge BOTH supplements and all seven addenda before the current scope is frozen. Keep old `counts` as inherited portfolio counts and use explicit additive registration counts for314 pending commitments/251 children/270 new facets. Consumers must read the added registration inventory, not silently continue the old63-only role projection.
4. Update the live frontier only after root adoption, referencing the current scope, manifest, goal and registration inventory. Run the canonical segmented `validate --scope ROOT_ADOPTED_SCOPE`. All314 pending IDs belong to carried/must-attempt IDs and execution batches. The canonical checker now requires a distinct child attempt for each251 item. An old broad-parent attempt or a generic all-source paragraph cannot discharge them.
5. At campaign closure run BOTH the segmented canonical closure checker and the additional facet consistency gate:

```sh
python3 -B campaign-code/theory434/opening-continuity/check_paper_coverage_v1.py --inventory campaign-code/theory434/opening-continuity/prepared-v1/paper-item-inventory-v1.json --attempts ROOT_PAPER_FACET_ASSESSMENTS --successor ROOT_PENDING_PAPER_FACET_HANDOFF
```

The opening `all-pending-paper-handoff-v1.json` contains every270 pending facet and all314 canonical IDs; it is an initial pending template, not a closure receipt. Assessments must be root-adjudicated, exact-question/completion bound, carry substantive pinned evidence, source location/hypotheses, actual receiver, guards, honest dispositions, missing registered producers and reopening conditions. Source-triage and receiver-transfer have separate predicates. Closing triage with a concrete receiver followup requires the registered followup to survive in the canonical successor. Pending variants retain their child IDs. A bounded local source non-match cannot close a broad parent. Schema validation does not evaluate mathematical pertinence; root must do so.

Preparation inspected only existing metadata and registration schemas. No source theorem transfer was performed. No helper can grant novelty, native execution or mathematical promotion; `automatic_promotions=0` remains invariant.
