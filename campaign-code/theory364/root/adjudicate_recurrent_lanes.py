"""Root's bounded admission of completed advisory lanes; no query or proof replay."""
from pathlib import Path
from hashlib import sha256
from collections import Counter
import json

R = Path(__file__).resolve().parents[3]


def read(path):
    return json.loads((R / path).read_text())


def pin(path):
    data = (R / path).read_bytes()
    return dict(path=path, bytes=len(data), sha256=sha256(data).hexdigest())


def write(path, data):
    target = R / path
    assert not target.exists(), path
    target.write_text(json.dumps(data, sort_keys=True, indent=2) + "\n")


halo_manifest = read("halo-deltas/theory364/manifest.json")
halo_validation = read("campaign-code/theory364/conditioned-halo/validation-v1.json")
assert halo_validation["status"] == "PASS"
assert halo_manifest["bounds"]["targets"] == 19
assert halo_manifest["native_contracts_and_callable_identities_equal_blind"]
assert halo_manifest["typed_deep_triggers"] == halo_manifest["hard_discharges"] == 0
assert halo_manifest["bounds"]["rules"] == 420
assert halo_manifest["bounds"]["interfaces"] == 432
write("theory364-halo-adjudication-v1.json", dict(
    schema="Theory364RootHaloAdjudication-v1", adjudicated_by="root",
    advisory_packet=pin("halo-deltas/theory364/manifest.json"),
    actual_validation=pin("campaign-code/theory364/conditioned-halo/validation-v1.json"),
    scope_advisory=pin("campaign-code/theory364/conditioned-halo/mathematical-scope-advisory-v1.json"),
    scope="Accept the actual full signature comparison and explicit receiver guards; local mathematics was adjudicated separately.",
    outcome="Named Fermat graph cycles and the all-S singular lifts strengthen the geometric compiler. Genuine integral Heisenberg third cells strengthen the changed higher graph. Neither supplies the exact standing-target, native cycle-class/filtered-period, building/boundary, categorical/Floer or solid/perfectoid maps. All 15 hard gates and four global targets remain open with their exact reopening conditions.",
    standing_clients=4, standing_exact_outputs=19, standing_deep_triggers=0,
    standing_native_growth=0, native_rules=420, native_interfaces=432,
    automatic_promotions=0,
))

manifest = read("campaign-code/theory364/trajectory/manifest-v1.json")
validation = read("campaign-code/theory364/trajectory/validation-v1.json")
evaluation = read("campaign-code/theory364/trajectory/evaluation-v1.json")
transcripts = read("campaign-code/theory364/trajectory/finite-checker-transcripts-v1.json")
assert validation["status"] == "PASS"
assert manifest["records"] == validation["canonical_records"] == 367
assert manifest["source_events"] == 316
assert manifest["proof_families"] == 11
assert manifest["prospective_actual_events"] == 146
assert manifest["postchange_actual_events"] == 170
assert not manifest["training_performed"] and not manifest["weights_created"]
assert manifest["native_checker_calls"] == manifest["source_queries_replayed"] == 0
assert evaluation["actual_fresh_local_guard_calls"] == 80
assert evaluation["effective_independent_training_samples"] == 0
assert validation["frozen_action_ASTs_and_orders_unchanged_from_v1"]
assert validation["all_frozen_requests_raws_and_receipt_rows_equal"]
assert validation["exact_original_postchange_parents"] == 63
arm_actions = []
for name, rows in transcripts["arms"].items():
    assert len(rows) == 40
    assert Counter(row["terminal_class"] for row in rows) == {"useful-partial": 10, "invalid": 30}
    assert all(row["feedback"]["native_constructor_calls"] == 0 for row in rows)
    assert len({row["family"] for row in rows}) == 10
    assert evaluation["arms"][name]["actual_local_guard_calls"] == 40
    assert evaluation["arms"][name]["accepted"] == 10
    assert evaluation["arms"][name]["rejected"] == 30
    arm_actions.append({row["action_id"]: row["feedback"] for row in rows})
assert len(arm_actions) == 2 and arm_actions[0] == arm_actions[1]
for key in ("dataset", "evaluation", "family_groups", "model_card", "transcripts", "execution_freeze", "frozen_plan"):
    assert manifest[key] == pin(manifest[key]["path"])

authority = ("Canonical captured evidence and exact finite guard diagnostics only. "
             "These shadows do not execute the analytic, Chow, topological or native constructions. "
             "The ranking is unfitted and its design is conditioned on advisory guards; "
             "no learned holdout gain, confidence gain or new mathematical authority is admitted.")
write("theory364-policy-lane.json", dict(
    schema="Theory364VerifierConstrainedTrajectoryLane-v1", adjudicated_by="root",
    manifest=pin("campaign-code/theory364/trajectory/manifest-v1.json"),
    validation=pin("campaign-code/theory364/trajectory/validation-v1.json"),
    evaluation=pin("campaign-code/theory364/trajectory/evaluation-v1.json"),
    model_card=pin("campaign-code/theory364/trajectory/model-card-v1.json"),
    canonical_records=367, source_observation_records=316,
    prospective_source_results=146, fresh_current_full_source_results=170,
    uncaptured_current_query_branches=0, mathematical_family_views=11,
    finite_guard_families=10, finite_actions=40, arms=evaluation["arms"],
    authority=authority, training_performed=False, weights_created=False,
    independent_training_effective_sample_size=0,
    readiness_gate=evaluation["readiness_gate"],
    temporal_and_whole_lineage_scope="Unfitted chronological partitions and cached family-masked ordering diagnostics; no learned generalization metric.",
    effective_sample_size_claim="Companions and same-campaign guard examples add no independent eligible training samples.",
    automatic_promotions=0,
))
write("theory364-trajectory-adjudication-v1.json", dict(
    schema="Theory364RootTrajectoryAdjudication-v1", adjudicated_by="root",
    compact_advisory=pin("theory364-policy-lane.json"),
    manifest=pin("campaign-code/theory364/trajectory/manifest-v1.json"),
    validation=pin("campaign-code/theory364/trajectory/validation-v1.json"),
    pre_execution_root_guard_review=pin("campaign-code/theory364/root/policy-action-review-v1.json"),
    authority=authority, canonical_records=367,
    actual_prospective_source_calls=146, fresh_postchange_source_calls=170,
    original63_query_branches="All 63 exact original-context full portfolios saved; no retrospective repair of Theory363 unknown branches.",
    mathematical_family_views=11, finite_guard_families=10,
    equal_checker_arms=2, per_arm_budget=40,
    finite_accepts_each=10, finite_rejects_each=30,
    training_performed=False, independent_training_effective_sample_size=0,
    automatic_promotions=0,
))
print("PASS root recurrent-lane adjudications; 170 captured watches and 80 bounded guards; no training or native promotion")
