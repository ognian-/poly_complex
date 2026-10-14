# Exact Theory412 opening sequence

Do this only after Theory411's actual clean documentary closure and push. Keep
the existing active Theory410–413 goal; obtain a current `get_goal` receipt,
not a replacement goal. The generator must run before any Theory412 files are
created, since its final-parent gate requires a clean tree.

1. Substitute the actual full closed411 commit hash in both commands below.
   The currently operative maps are the v1 paths shown. If a later reviewed
   map supersedes either before closure, supply that actual version explicitly.

```bash
python3 -B campaign-code/theory411/successor-engineering/generate_successor_helpers_v1.py generate \
  --repository-commit ACTUAL_CLOSED_411_COMMIT \
  --continuity-advisory campaign-code/theory411/review-continuity/advisory-packet-v1.json \
  --runtime-role-map campaign-code/theory411/review-runtime/publication-role-map-v1.json

python3 -B campaign-code/theory411/successor-engineering/generate_successor_helpers_v1.py generate \
  --repository-commit ACTUAL_CLOSED_411_COMMIT \
  --continuity-advisory campaign-code/theory411/review-continuity/advisory-packet-v1.json \
  --runtime-role-map campaign-code/theory411/review-runtime/publication-role-map-v1.json \
  --root-apply
```

2. Review the generated `publication-engineering/implementation-manifest-v1.json`
   and `predecessor-input-pins-v1.json`. They pin the actual finalizer, helper
   origins, current versions, full context manifest and current routing. Root
   then creates these inputs under `campaign-code/theory412/root/`:

   - `goal-opening-v1.json`: current active goal in its `goal` field, with the
     same threadId, createdAt and objective as the predecessor; index3 and
     completed campaigns410,411. Do not infer completion of the enclosing goal.
   - `predecessor-current-pointer-v1.json`: an exact byte copy of the generated
     `publication-engineering/predecessor-current-pointer-snapshot-v1.json`.
   - `baseline-observation-v1.json`: root adoption of the generated
     `baseline-observation-advisory-v1.json`, retaining the actual clean/remote
     observation and adding its exact advisory pin and root authority fields.

3. Run the generated baseline proposal. The scope below is the actual published
   version reviewed here; check that it equals `roles.complete_successor.path`
   in the generated capture before invocation. Use that exact captured version
   if closure selected a later one.

```bash
python3 -B campaign-code/theory412/publication-engineering/prepare_baseline_advisory_v1.py \
  --repository-commit ACTUAL_CLOSED_411_COMMIT \
  --goal campaign-code/theory412/root/goal-opening-v1.json \
  --observation campaign-code/theory412/root/baseline-observation-v1.json \
  --pointer campaign-code/theory412/root/predecessor-current-pointer-v1.json \
  --scope planning/after-theory411/scope-v1.json
```

   Root freezes the stdout proposal in a new advisory file, then adopts its
   `baseline` object as `theory412-baseline.json`, adding the exact advisory pin,
   `root_adjudicated: true`, and `adjudicated_by: "root"`. The helper prints a
   proposal; it does not write that baseline.

4. Freeze a fresh four-client blind packet before exposing its agents to
   expected Theory412 conclusions or corpus suggestions. Separately root
   prepares `root/prospective-research-contract-v1.json` with schema
   `Theory412ProspectiveResearchContract-v1`, campaign412, batch410–413/index3,
   actual baseline/scope/portfolio pins, coherent priorities and guards, and
   integer planned effort with at least25% protected paper implementation.
   Include `opening_reason`, `opening_changes.lines`,
   `opening_changes.inputs`, and `accepted_discussion_clarification`.
   `role_test_ordinals`, if supplied, must partition all current test ordinals;
   an owner-role rename also needs `historical_owner_roles`.

   Root adopts the frozen blind packet as `root/blind-adjudication-v1.json`
   with schema `Theory412BlindRootAdjudication-v1`, root authority and zero
   automatic promotions, `source_phase_may_begin: true`,
   `all_four_clients_received_fresh_sentinel: true`, and exact `blind_packet`
   and `blind_seal` pins under Theory412 `blind/` or `halo/blind/`. The packet
   itself must contain the actual baseline commit and both blindness fields
   `corpus_consulted: false` and
   `new_campaign_expected_conclusions_read: false`.

5. Preview then apply the opening. Supply a later contract or blind revision
   explicitly if root used one; do not rely on a stale default.

```bash
python3 -B campaign-code/theory412/publication-engineering/prepare_opening_scope_v1.py \
  --baseline theory412-baseline.json \
  --capture campaign-code/theory412/publication-engineering/predecessor-input-pins-v1.json \
  --contract campaign-code/theory412/root/prospective-research-contract-v1.json \
  --blind campaign-code/theory412/root/blind-adjudication-v1.json \
  --goal campaign-code/theory412/root/goal-opening-v1.json

python3 -B campaign-code/theory412/publication-engineering/prepare_opening_scope_v1.py \
  --baseline theory412-baseline.json \
  --capture campaign-code/theory412/publication-engineering/predecessor-input-pins-v1.json \
  --contract campaign-code/theory412/root/prospective-research-contract-v1.json \
  --blind campaign-code/theory412/root/blind-adjudication-v1.json \
  --goal campaign-code/theory412/root/goal-opening-v1.json --apply
```

6. Derive and adopt publication support, then validate the actual opening.

```bash
python3 -B campaign-code/theory412/publication-engineering/prepare_support_advisory_v1.py \
  --scope campaign-code/theory412/root/execution-scope-v1.json --revision 1

python3 -B campaign-code/theory412/publication-engineering/official_commitment_check_v1.py validate \
  --scope campaign-code/theory412/root/execution-scope-v1.json
```

   Between those commands, root adopts
   `publication-engineering/publication-support-proposal-v1.json` as
   `root/publication-support-v1.json`, retaining the exact capture/implementation
   pins and setting root authority (`root_adjudicated: true`,
   `adjudicated_by: "root"`, `root_adoption_required: false`). Freeze the
   official check's stdout and sealed-wrapper stderr separately. The wrapper
   invokes the reviewed sealed410 implementation on this explicit412 scope.
   Commit and push the coherent opening checkpoint; continue the full research
   scope and recurrent lanes. Helper installation itself is not campaign work.
