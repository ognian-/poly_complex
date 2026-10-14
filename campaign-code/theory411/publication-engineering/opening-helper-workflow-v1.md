# Theory411 root opening workflow

This engineering helper derives a compact opening inventory from the exact closed Theory410 capture and preserves every original test field and complete consumer dependency. It gives no mathematical or source-execution credit. The already generated publication helpers remain unchanged.

The actual captured predecessor is commit `a5ae3ea7523f20d86274eebd76cefad3e62d6563`; its selected scope, configuration, and manual are v3. The capture supplies these exact references. No filename-recency selection or guessed version/count is used.

## Root inputs

The root has prepared `theory411-baseline.json`, `root/goal-opening-v1.json`, `root/baseline-observation-v1.json`, `root/predecessor-current-pointer-v1.json`, and `root/prospective-research-contract-v1.json` under Theory411. The predecessor pointer must equal the generated snapshot byte for byte. The baseline goal pin must equal the supplied goal receipt; this must be the same active enclosing goal, with campaigns `[410,411,412,413]` and index 2.

The prospective contract must supply the mathematical scope, priorities, success criteria, hostile controls, nonclaims, accepted-discussion clarification, and integer planned effort. The protected implementation fraction must be at least one quarter. Its exact baseline, complete-scope, and inherited-test-portfolio pins must match the current capture. The single ledger event additionally needs these root-authored fields:

```json
{
  "opening_reason": "Root's concrete reason for the complete successor opening",
  "opening_changes": {"lines": [], "inputs": []}
}
```

The helper uses the exact inherited assignment unless the contract supplies `role_test_ordinals`. Any override must assign every ordinal exactly once. Actual inherited counts are integral-history 33, analytic 25, geometry 27, root-marking 3 (83,88,89), and root-runtime 1 (87).

After the fresh blind packet is frozen, root supplies `campaign-code/theory411/root/blind-adjudication-v1.json` with schema `Theory411BlindRootAdjudication-v1`, `root_adjudicated: true`, `adjudicated_by: "root"`, `automatic_promotions: 0`, `source_phase_may_begin: true`, `all_four_clients_received_fresh_sentinel: true`, and exact `blind_packet`/`blind_seal` pins. Those two files must be under Theory411 `blind/` or `halo/blind/`. The packet must record the actual baseline commit, zero automatic promotions, and both `blindness.corpus_consulted` and `blindness.new_campaign_expected_conclusions_read` as false.

## Preview and apply

From the repository root, after those inputs are ready:

```sh
python3 -B campaign-code/theory411/publication-engineering/prepare_opening_scope_v1.py --goal campaign-code/theory411/root/goal-opening-v1.json
```

The default preview checks the inputs and builds all outputs in memory. It prints a compact receipt; it writes no inventory, authority files, ledger, or current pointer. Root reviews that receipt and then runs the same command with `--apply` to authorize the actual opening:

```sh
python3 -B campaign-code/theory411/publication-engineering/prepare_opening_scope_v1.py --goal campaign-code/theory411/root/goal-opening-v1.json --apply
```

Optional `--baseline`, `--capture`, `--contract`, and `--blind` arguments accept explicit paths; the defaults are the root inputs above and generated `predecessor-input-pins-v1.json`. Do not use Python `-O`.

The helper freezes the compact `opening-continuity/` inventory and role views plus root execution portfolio, scope, routing, qualification, and opening validation. It appends exactly one event to the unchanged ledger prefix and atomically publishes the active Theory411 pointer. All outputs and the resulting ledger remain strictly below 100 MB. An interrupted exact append can be retried without duplication. Conflicting existing output, changed ledger prefix, or unrelated current-pointer mutation is rejected. This is a single-root publication procedure; it does not promise a filesystem-wide atomic transaction.

The role views hold exact pointers to complete original rows, not copies of the full historical context payload. The execution portfolio retains all original test fields and adds exact source pointers. Full binding, literal-variant, source, discovery, context and qualification dependencies remain mandatory. The observed input inventory is 89 tests, 2,299 pending bindings, 601 literal variants, 38 qualifications, 129 source groups, 489 source-consumer pairs, 607 discovery groups, and 3,164 discovery-consumer pairs. These are derived observations, not future quotas.

After opening, root can use the existing generated `prepare_support_advisory_v1.py` with `--scope campaign-code/theory411/root/execution-scope-v1.json`, inspect/adopt its output, and run the required official opening validation separately. This helper does not run official campaign checks, mutate atlas/search, commit, push, or complete the enclosing goal. Theory412 stays unopened.

## Bounded engineering tests

`python3 -B campaign-code/theory411/publication-engineering/test_opening_scope_v1.py` passed three tests: actual complete-input inventory derivation; rejection of dropped, duplicated or Boolean ordinals; and temporary-fixture exact-append recovery/conflict rejection. These tests do not execute a Theory411 opening or replay official mathematics/closure checks.
