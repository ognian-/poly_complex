# Theory398 runtime inputs before freezing

Engineering consumer contract only. These fields describe the generated publication
engine and the additive closure adapter; they make no runtime or mathematical claim.
All exact references are `{path, bytes, sha256}` pins. Use frozen predecessor search
and manual pins from the actual capture, never live aliases that activation changes.

## Runtime review

Freeze `campaign-code/theory398/review-runtime/review-v1.json` with schema
`Theory398CandidateRuntimeAdmissionReview-v1`, `status: PASS`, integer
`automatic_promotions: 0`, `public_admission_performed: false`,
`registry_mutated: false`, and integer `admitted_native_ports: 0`.

Required service fields are `inherited_service_count`, `proposed_service_count`,
`proposed_service_registry`, and `reviewed_contracts`. The proposal must live at
`review-runtime/proposed-service-registry-vN.json`; contracts at
`root/candidate-service-contracts-vN.json`. The root publication decision selects
both exact pins. Preserve the entire inherited checked-service row prefix from
the capture, including contracts, authority text, evidence, and guards.

Also include these direct closure count fields as nonnegative integers:
`total_services`, `new_services`, `new_native_rules`, `new_native_interfaces`,
`inherited_Source_rules`, `inherited_Source_interfaces`,
`current_entrypoint_rule_union`, `current_entrypoint_interface_union`.
The total equals the proposed total; new equals proposed minus inherited; new
native values remain zero under the present implementation. Source counts and
current dispatcher unions are different quantities. Read their values from the
captured predecessor search; do not reuse older campaign constants.

A necessary future alias-only revision may use review schema v2 with the exact
v1 predecessor, unchanged arithmetic, and the two frozen-equivalent alias pins.
The serializer preserves the inherited v2 migration checks. Prefer frozen paths
in v1 so this migration is unnecessary.

## Trajectory evaluation

Freeze `review-runtime/trajectory/evaluation-v1.json` with schema
`Theory398TrajectoryEvaluation-v1`, `status: PASS`, integer
`automatic_promotions: 0`, and `training_effective_sample_size: 0`.
Set `training_performed`, `learned_model_used`, `readiness_gate`,
`reinforcement_learning`, `return_conditioning`, and `ranking_gain_claimed` to
false for the present evaluation-only boundary. Any readiness change needs a
separately reviewed implementation.

The additive closure uses `canonical_case_kind: typed-construction-state`.
Explicit nonnegative integer counts are `canonical_cases`,
`raw_trajectory_records`, `canonical_mathematical_families`, and
`executed_mathematical_families`. Canonical cases count states, including bounded
states on which no checker ran. Raw records count all policy outcomes. Preserve
actual checker calls separately. Executed families cannot exceed canonical
families, which cannot exceed states. The closure displays states, traces,
actual calls, and executed families under those exact meanings.

`policy_results` contains at least two symbolic baseline policies. Each policy
has `outcomes`, `actual_checker_calls`, `allocated_checker_budget`, and exact
`terminal_classes` counts for all of `validated`, `useful-partial`, `invalid`,
`bounded-no-path`. Each outcome has `case`, integer `checker_budget`, integer
`checker_calls`, and `terminal_class`. Policies consume the same unique ordered
case sequence with equal per-case allocated and actual checker budgets. Calls
must lie between zero and the budget. Policy sums, terminal counts, and raw
record totals must agree exactly. Changes to this equal-budget policy need
explicit review rather than reshaping receipts to pass it.

Provide `temporal_holdout`, `whole_lineage_holdout`, `bounded_no_path`,
`comparison_limit`, and `leakage_audit`. The latter must retain
`companion_receipts_grouped: true` and `first_origin_claim: false`. Report actual
exposure and holdout semantics; availability holdouts do not imply unseen
lineage generalization. The model card and frozen suite should pin the exact
evaluation and expose the same state/call/family definitions. The present
closure validates the evaluation; it does not independently reconstruct a
model-card or suite field that the evaluation does not pin.

Raw evaluation runtime fields are:

- `local_Euler_supporting_engine_rules`, `local_Euler_supporting_engine_interfaces`;
- `inherited_Source_rules`, `inherited_Source_interfaces`;
- `current_entrypoint_rule_union`, `current_entrypoint_interface_union`;
- `new_native_rules: 0`, `new_native_interfaces: 0`.

Do not include the ambiguous `native_runtime_union`. Publication derives useful
partial counts from actual terminal outcomes. Omit a self-referential
`useful_partial_constructions.source` in the raw evaluation; the publication
adapter adds the exact raw pin after freezing.

## Publication qualification

Freeze `review-runtime/trajectory/publication-qualification-v1.json` with schema
`Theory398TrajectoryPublicationQualification-v1`, `status: PASS`, integer
`automatic_promotions: 0`, `raw_evaluation` equal to the exact evaluation pin,
`scope_qualification` equal to a separate scope receipt pin,
`evaluation_and_traces_unchanged: true`, `training_effective_sample_size: 0`,
and `useful_partials_by_policy` equal to counts of `useful-partial` outcomes.

The pinned scope receipt requires `status: PASS`, integer
`automatic_promotions: 0`,
`affected_field: explicit_runtime_counts_and_terminal_display`,
`evaluation` equal to the raw pin, `frozen_arithmetic_or_traces_changed: false`,
`native_api_review` equal to the actual runtime/native review pin, and a
nonempty `current_receiver_scope` explaining the receiver limitation.

Qualification, scope, and native API review repeat six equal nonnegative
integer counts: `local_supporting_engine_rules`,
`local_supporting_engine_interfaces`, `inherited_Source_rules`,
`inherited_Source_interfaces`, `current_entrypoint_rule_union`, and
`current_entrypoint_interface_union`. The first two correspond to the raw
`local_Euler_supporting_engine_*` names; the remaining names are unchanged.
The native review requires `status: PASS`, integer `automatic_promotions: 0`,
and new native rule/interface counts zero. Every nested evidence pin is checked
by publication. These display receipts do not authorize new execution or claims.
