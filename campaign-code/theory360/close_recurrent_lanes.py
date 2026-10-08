"""Root integration of fresh final-current halo and trajectory receipts."""
import json
from hashlib import sha256
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def read(path):
    return json.loads((ROOT / path).read_text())


def pin(path):
    raw = (ROOT / path).read_bytes()
    return dict(path=path, sha256=sha256(raw).hexdigest(), bytes=len(raw))


def write(path, value):
    target = ROOT / path
    assert not target.exists(), path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(value, indent=2, sort_keys=True) + "\n")


base = "campaign-code/theory360/review/runtime/active/"
conditioned = read(base + "conditioned-halo.json")
assert len(conditioned["clients"]) == 4 and conditioned["hard_gates"] == 15
assert conditioned["global_targets"] == 4 and conditioned["unchanged_client_spec_guard_and_residual_bytes"]
assert conditioned["all_inherited_signatures_unchanged"]
clients = []
for client in conditioned["clients"]:
    assert client["hard_discharges"] == 0 and not client["typed_trigger"]
    assert client["residual_before_sha256"] == client["residual_after_sha256"]
    clients.append(dict(
        client_id=client["client_id"], spec_ref=client["spec_ref"],
        guards_sha256=client["guards_sha256"], residual_sha256=client["residual_after_sha256"],
        status="unchanged standing client; receiver-local constructions retained separately",
        hard_discharges=0, typed_trigger=False, guards_unchanged=True, residuals_unchanged=True,
        reopening_condition=client["reopening_condition"],
        authority="No standing claim from source proximity, changed characteristic, period rank, local groupoid or finite torsion"))
write("halo-deltas/theory360/manifest.json", dict(
    schema="Theory360HaloManifest-v1", campaign=360,
    parent_manifest=pin("halo-deltas/theory359/manifest.json"),
    blind_freeze=pin("campaign-code/theory360/blind/freeze-manifest-v2.json"),
    blind_packet=pin("campaign-code/theory360/blind/advisory-packet.json"),
    conditioned_packet=pin(base + "conditioned-halo.json"),
    all_four_clients_received_fresh_blind_and_conditioned_sentinel=True,
    clients=clients, standing_hard_gates=15, global_targets=4, standing_hard_discharges=0,
    native_rule_count=conditioned["current_rules"], native_interface_count=conditioned["current_interfaces"],
    inherited406rules418interfaces_preserved=True, empty_input_sentinel_checker_calls=0,
    literal_profile_execution=pin(base + "profiles-receipt.json"), native_literal_profiles_executed=10,
    local_advances=[
        "actual full84 rational period/form/deck comparison; integral producer729 and deck-equivariant pureweight3^73 obstructions; no standing rational-cycle/Hodge comparison",
        "actual local symplecticgroupoid with Lagrangianunit and moment-offset composition; categorical/Floer/globalambient adapter remains missing",
        "actual integral D8 lowercentral/augmentation comparison and105generator Work2 cover; no general boundary/building/arithmeticity output",
        "actual crystallinepoint Nygaard/scaling/cofiber and derivednegativecohomology; positive-dimensional/semilinear and solidtensor/infinite-limit maps remain missing"],
    deep_standing_attacks="Not triggered: no exact new standing output with actual same-carrier inputs",
    bounded_absence_not_impossibility=True, automatic_promotions=0))

policy = read(base + "current69-policy-receipt.json")
assert len(policy["comparisons"]) == 63 and policy["equal_limit_episodes"] == 189
assert policy["native_constructor_calls"] == 0 and not policy["learned_training"]
totals = []
for limit in policy["limits"]:
    episodes = [e for question in policy["comparisons"] for e in question["episodes"] if e["limit"] == limit]
    assert len(episodes) == 63
    assert all(e["rows_scanned_per_arm"] == 69 and e["checker_calls_per_arm"] == 0 for e in episodes)
    totals.append(dict(limit=limit, original_questions=63,
                       lexical_interface_slots=sum(e["baseline_interface_slots"] for e in episodes),
                       typed_family_interface_slots=sum(e["current_interface_slots"] for e in episodes),
                       rows_scanned_per_arm=69, checker_budget_per_arm=0,
                       source_budget_per_arm=0, manual_adjudication_budget_per_arm=0))
write("theory360-policy-lane.json", dict(
    schema="Theory360RootTrajectoryLane-v1", automatic_promotions=0,
    canonical_actions=pin("theory360-canonical-trajectories.json"),
    actual_execution_companions=pin(base + "canonical-literal-trajectories.json"),
    written_boundary=pin("theory360-policy-lane.md"),
    actual_current69_comparison=pin(base + "current69-policy-receipt.json"),
    literal_execution=pin(base + "profiles-receipt.json"),
    guard_controls=pin(base + "native-hostile-receipt.json"),
    intent_controls=pin(base + "intent-controls.json"),
    mechanism_pin_controls=pin(base + "mechanism-receipt.json"),
    original_questions=63, equal_limit_episodes=189, visibility_totals=totals,
    new_canonical_actions=10, mathematical_family_upper_bound=5,
    independent_training_effective_sample_size=0,
    useful_partial_constructions="Ten separately supplied local literal constructions execute at one exact checker each. Ranking only retrieves their guarded references.",
    visibility_boundary="Interface slots are retrieval diversity; no semantic relevance, first-origin discovery or mathematical independence follows.",
    family_and_lineage_leakage_audit="Companion parameters, profiles, sources, proof ancestry and three limits stay grouped. Question labels and benchmark verdicts are excluded from ranking features.",
    hostile_abstention="Source-card, wrong-sort, strict output/goal/envelope/zero-budget and missing/stale/late question-pin controls pass.",
    temporal_holdout=policy["temporal_holdout"], whole_lineage_holdout=policy["whole_lineage_holdout"],
    fitted_model=None, learned_training=False,
    readiness_gate="Closed: no independent labeled training/holdout population; return-conditioned and reinforcement training remain disabled",
    automatic_atlas_mutation=False))
print("Fresh four-client unchanged receipts and current69 equal-budget trajectory evaluation integrated")
