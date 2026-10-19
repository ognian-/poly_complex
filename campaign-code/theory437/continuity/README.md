# Theory437 continuation

The opening scope is the exact Theory436 handoff plus the reviewed continuation
metadata. It preserves all three unfinished paper questions, all 275 deferred
questions, their original completion predicates, and all 275 inherited watched
changes. The fixed baseline is `b7f6a8ba2fc1936b68502fadd0a290aa470845cb`.

The gate reprojects the complete immutable canonical event prefix and checks its
exact bytes, while treating the pinned, reviewed Theory436 closure as the old
evidence boundary. New event evidence is verified directly. This avoids replaying
old physical evidence while preserving every canonical event predicate. It does
not certify mathematical truth or full-frontier execution. Independent opening
review and hostile controls are required before root admits this gate; the
engineering opening receipt alone does not supply independent review.

```sh
python3 -B campaign-code/theory437/continuity/detour_gate_v1.py opening \
  --scope campaign-code/theory437/continuity/execution-scope-v1.json
```

The closure builder accepts an actual root-approved plan, stages append-only
events and a complete successor, then runs the closure gate. It never installs a
manifest, edits current aliases, commits, or pushes. Root reviews the staging and
installs it through the unchanged Theory424 ledger transport.

```sh
python3 -B campaign-code/theory437/continuity/stage_closure_v1.py \
  --plan campaign-code/theory437/root/closure-plan-v1.json \
  --output-dir campaign-code/theory437/continuity/staged-v1
```

The root plan uses schema `Theory437DetourClosureRootPlan-v1`,
`adjudicated_by: root`, `approved: true`, `template_only: false`, and integer
`automatic_promotions: 0`. It supplies exact `opening_scope` and
`expected_manifest` pins, a distinct `successor_scope_id`, `new_questions`
(possibly empty), one actual consolidated `change`, and `attempts` keyed by all
three active IDs plus any new active questions. Each new question retains its
canonical registration fields and an `execution_disposition` of `active` or
`deferred`. No original active question can silently be deferred.

Each attempt supplies `outcome`, `result`, `next_action`, actual `evidence` pins,
`atlas_disposition`, `revisit_triggers`, and pinned `prospective_search`,
`source_mechanisms`, `atlas_publication`, and `root_adjudication` evidence. A
closed outcome additionally supplies the exact original
`completion_test_addressed` and explicit `residual_commitment_ids`; a blocked
outcome supplies registered `blocking_commitment_ids`. Root supplies real
`paper_to_execution` effort reconciliation and four recurring evidence lists:
`four_client_halo`, `fresh_source_readers`, `skeptical_review`, and
`trajectory_evaluation`. Manuscript writing and administration do not count as
protected implementation effort.

The single consolidated change precedes the final attempts. Attempt events then
declare no additional changes, so their final adjudication covers that known
producer set. Inherited and new deferred watches are both carried into the
successor. If discoveries require later producer changes, revise the actual plan
before staging rather than claiming earlier attempts cover them.

The successor gate is deliberately not authorized to open Theory438. A narrow
reviewed continuation is required then. A satisfactory paper still requires the
user's acceptance; the detour does not exit automatically.

`trajectory-plan-v1.json` is prospective only. Root must replace planned receiver
routes with actual pinned traces or an honest no-op evaluation; no training,
holdout score, independent sample size, or research success is inferred here.
