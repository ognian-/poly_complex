"""Root integration of fresh advisory halo and bounded trajectory receipts."""
import json
from hashlib import sha256
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def read(path):
    return json.loads((ROOT / path).read_text())


def pin(path):
    data = (ROOT / path).read_bytes()
    return {"path": path, "sha256": sha256(data).hexdigest(), "bytes": len(data)}


def write(path, value):
    target = ROOT / path
    assert not target.exists(), path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(value, indent=2, sort_keys=True) + "\n")


base = "campaign-code/theory359/review/runtime/"
conditioned = read(base + "conditioned-halo.json")
assert len(conditioned["clients"]) == 4
assert conditioned["hard_gates"] == 15
assert conditioned["unchanged_spec_and_guard_bytes"]
assert conditioned["all_inherited_rule_interface_signatures_preserved"]
clients = []
for client in conditioned["clients"]:
    assert client["hard_discharges"] == 0
    assert not client["typed_inventory_trigger"]
    assert client["normalized_residuals_before"] == client["normalized_residuals_after"]
    clients.append({
        "client_id": client["client_id"],
        "spec_version": client["spec_version"],
        "spec_digest": client["spec_digest"],
        "spec_file_sha256": client["spec_file_sha256"],
        "normalized_residual_digest": client["normalized_residual_digest"],
        "status": "unchanged standing client; local advances retained under separate receiver guards",
        "hard_discharges": 0,
        "typed_inventory_trigger": False,
        "guards_unchanged": True,
        "residuals_unchanged": True,
        "root_authority": "no promotion from source cards, period proximity, characteristic change or local construction",
    })
write("halo-deltas/theory359/manifest.json", {
    "schema": "Theory359HaloManifest-v1",
    "campaign": 359,
    "parent_manifest": pin("halo-deltas/theory358/manifest.json"),
    "blind_freeze": pin("campaign-code/theory359/blind/freeze.json"),
    "blind_packet": pin("campaign-code/theory359/blind/blind-packet-v2.json"),
    "blind_manifest": pin("campaign-code/theory359/blind/blind-freeze-manifest-v2.json"),
    "conditioned_packet": pin(base + "conditioned-halo.json"),
    "all_four_clients_received_blind_and_conditioned_sentinel": True,
    "clients": clients,
    "standing_hard_gates": 15,
    "standing_hard_discharges": 0,
    "native_rule_count": 406,
    "native_interface_count": 418,
    "old_396_rules_and_408_interfaces_preserved": True,
    "empty_input_sentinel_checker_calls": 0,
    "separate_literal_profile_receipt": pin(base + "profiles-receipt.json"),
    "native_literal_profiles_executed": 13,
    "local_advances": [
        "actual elliptic integral tubes, Gamma/Beta periods and compact CM curve; no standing rational Chow-to-Hodge comparison",
        "actual characteristic-two Hermitian planes and integral coefficient descent; no characteristic-zero cycle transfer",
        "exact local moment/action correspondence and Morse carrier; categorical/Floer receiver remains missing",
        "actual chosen Work2 group/module/higher maps; no general boundary/building or arithmeticity output",
        "actual finite thickness kernel and semilinear field guards; no solid tensor/infinite-limit exchange",
    ],
    "deep_standing_attacks": "not triggered: no new exact standing gate/global output and no supplied same-carrier inputs",
    "bounded_absence_not_impossibility": True,
    "reopening_conditions": conditioned["reopening_conditions"],
    "automatic_promotions": 0,
})

policy = read(base + "current59-policy-receipt.json")
assert policy["raw_original_query_count"] == 63
assert policy["equal_limit_episodes"] == 189
assert policy["native_constructor_calls"] == 0
totals = []
for limit in policy["limits"]:
    episodes = [episode for question in policy["comparisons"]
                for episode in question["comparisons"] if episode["limit"] == limit]
    assert len(episodes) == 63
    assert all(episode["rows_scanned_per_arm"] == 59 for episode in episodes)
    assert all(episode["checker_calls_per_arm"] == 0 for episode in episodes)
    totals.append({
        "limit": limit,
        "questions": len(episodes),
        "lexical_interface_slots": sum(e["baseline_interface_slots"] for e in episodes),
        "typed_family_interface_slots": sum(e["current_interface_slots"] for e in episodes),
        "checker_budget_per_arm": 0,
        "source_budget_per_arm": 0,
        "manual_adjudication_budget_per_arm": 0,
        "rows_scanned_per_arm": 59,
    })
write("theory359-policy-lane.json", {
    "schema": "Theory359RootTrajectoryLane-v1",
    "canonical_actions": pin("theory359-canonical-trajectories-v2.json"),
    "written_analysis": pin("theory359-policy-lane.md"),
    "opening46_comparison": pin("campaign-code/theory359/search/policy-receipt.json"),
    "actual_current59_comparison": pin(base + "current59-policy-receipt.json"),
    "literal_execution": pin(base + "profiles-receipt.json"),
    "guard_controls": pin(base + "native-hostile-receipt.json"),
    "mechanism_pin_controls": pin(base + "mechanism-receipt.json"),
    "raw_original_questions": 63,
    "equal_limit_episodes": 189,
    "visibility_totals": totals,
    "intent_diagnostics": 13,
    "useful_partial_constructions": "thirteen supplied local constructions execute separately; the ranking lane retrieves their references and constructs nothing",
    "visibility_metric_boundary": "interface slots are retrieval diversity, not semantic relevance, new mathematics, first-origin success or independent training examples",
    "new_canonical_action_count": 13,
    "new_mathematical_family_upper_bound": 7,
    "independent_training_effective_sample_size": 0,
    "family_and_lineage_leakage_audit": "same receiver, parameters, source proofs and companion receipts remain grouped; original question labels and benchmark verdicts absent from ranking features",
    "hostile_abstention": "five current ranking controls, native source-card/wrong-sort rejection, revision goal and parser controls, and missing/stale/late mechanism pins passed",
    "temporal_holdout": policy["temporal_holdout"],
    "whole_lineage_holdout": policy["whole_lineage_holdout"],
    "fitted_model": None,
    "learned_training": False,
    "readiness_gate": "closed: no independently labeled training/holdout population; no return-conditioned or reinforcement training",
    "automatic_promotions": 0,
})
print("Four unchanged standing-client receipts and actual current59 trajectory evaluation integrated.")
