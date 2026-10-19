# Theory435 detour gate

This directory stages three accepted questions and conserves the entire inherited
frontier. It does not install the ledger, publish a pointer, close mathematics or
accept a paper. The original canonical checker and its predicates are unchanged.

The compact `conservation-scope-v1.json` is a canonical complete scope with 278
pending IDs. It inherits all fine-grain facets, historical alternatives and source
followups by the exact complete-frontier pin. Its canonical `must_attempt` field
is deliberately intact; this is a conservation view, not evidence that all those
questions were executed. `execution-scope-v1.json` separately activates the three
paper questions and defers all 275 existing pending questions. The broad parent
relations are recorded on each registration without claiming that their entire
breadth must be executed or has been answered.

## Opening review and installation

Preparation is idempotent before installation and only writes this directory:

```sh
python3 -B campaign-code/theory435/continuity/prepare_detour_v1.py
python3 -B campaign-code/theory435/continuity/detour_gate_v1.py opening --scope campaign-code/theory435/continuity/execution-scope-v1.json --manifest-pin campaign-code/theory435/continuity/staged-manifest-pin-v1.json --overlay-root campaign-code/theory435/continuity/staged-publication-v1
python3 -B campaign-code/theory435/continuity/test_detour_gate_v1.py
```

Root independently reviews the gate and writes an admission JSON containing
`adjudicated_by: "root"`, `approved: true`, `automatic_promotions: 0`, exact physical
pins named `proposal`, `gate`, and `install_helper`, and an `independent_review`
list of pinned review artifacts. The proposal is `opening-proposal-v1.json`;
the other two filenames are `detour_gate_v1.py` and `install_opening_v1.py`.
Root then invokes:

```sh
python3 -B campaign-code/theory435/continuity/install_opening_v1.py --admission campaign-code/theory435/root/detour-opening-admission-v1.json
```

The helper uses the reviewed segmented adapter's `prepare_append`, `root_lock`
and `install`. It verifies the actual opening gate and exact proposed manifest
before installing only events 6039–6041 and manifest v22. Root separately publishes
the authoritative frontier pointer after installation. Keep `commitment_scope`
pointing to the canonical conservation view, and add a distinct pinned
`detour_execution_scope` field pointing to the active view. Canonical `validate`
continues to mean complete scheduling/conservation, not execution. Canonical
full-frontier `closure` is not the detour closure command.

## Actual closure contract

Keep the opening files immutable. Root appends actual ordinary canonical events
under `scope_id: "theory435-paper-detour"` through the same segmented adapter.
All three active questions must receive a new substantive pass; a partial result
keeps its question pending. Do not append attempts on deferred IDs. Meaningful
changes still enter canonical `change` events or each attempt's `changes` field.
New discoveries are explicitly partitioned active/deferred; every new active
question receives a genuine attempt. A broader reopening requires a new reviewed
scope revision rather than an unrecorded exception.

Write a new executed-scope JSON with the opening fields and a `closure` object:

- `new_active_commitment_ids`, `new_deferred_commitment_ids`: exact disjoint
  partition of registrations after opening, empty lists if there were none.
- `active_attempt_receipts`: one row per active question with `commitment_id`,
  latest actual `attempt_sequence`, `adjudicated_by: "root"`,
  `actual_substantive_pass: true`, the event's exact `atlas_disposition`, and
  nonempty physical-pin lists `prospective_search`, `source_mechanisms`,
  `atlas_publication`, `root_adjudication`. These are real research evidence,
  not registration, scheduling or manuscript-only receipts.
- `deferred_watch_changes`: exact map from affected deferred ID to ordered change
  event sequences, computed using `affected_ids` on the canonical current items.
  Empty declarations give `{}`; deferred changes confer no execution credit.
- `deferred_execution_credit: 0`.
- `paper_to_execution`: `actual_units` and `implementation_units`, with a positive
  denominator and ratio at least 0.25; include the actual effort rationale and
  evidence. Manuscript writing and continuity engineering are excluded.
- Nonempty physical-pin lists `four_client_halo`, `fresh_source_readers`,
  `skeptical_review`, `trajectory_evaluation`.
- `successor_scope`: exact physical pin to the complete successor active/deferred
  view, whose `conservation_scope` pins a complete canonical successor containing
  every current pending ID. Both use the latest logical prefix/event count. The
  successor retains the authorized detour and inherited complete-frontier pins,
  `return_condition`, and `inherited_deferred_watch_changes` equal to this closure's
  watched-change map. Every unfinished paper target remains active. The successor
  has `detour_status: "continuing"`, `user_acceptance_recorded: false`, and
  `full_frontier_execution_claimed: false`.

Run against the installed ledger, or supply its proposed manifest and read-only
overlay as in the opening command:

```sh
python3 -B campaign-code/theory435/continuity/detour_gate_v1.py closure --scope campaign-code/theory435/root/executed-detour-scope-v1.json
```

This checks evidence identity, canonical event semantics, conservation, watches,
actual attempt linkage and complete handoff. Root and independent reviewers still
decide mathematical pertinence and truth; no structural gate can establish that
an evidence file proves its claimed theorem. The gate explicitly does not certify
the user's satisfaction with the paper or authorize ending the detour.
