#!/usr/bin/env python3
"""Append one manually admitted divisor/specialization qualification."""
import gzip
import json
import pathlib
import subprocess
from export_evaluate_v1 import ROOT, OUT, canonical, digest, load, pin, verify_pin


def write(name, value):
    target = OUT / name
    assert not target.exists(), target
    target.write_bytes(canonical(value) + b"\n")
    return pin(target.relative_to(ROOT))


def main():
    parent_path = "campaign-code/theory369/trajectory/canonical-references-v2.json.gz"
    parent = json.loads(gzip.decompress((ROOT / parent_path).read_bytes()))
    assert parent["logical_append_union_reference_rows"] == 830
    records_path = "atlas-deltas/theory369/reviewed-records-qualification-v1.json"
    admission_path = "campaign-code/theory369/root/qualification-admission-v1.json"
    records = load(records_path)["records"]
    decisions = load(admission_path)["decisions"]
    assert len(records) == len(decisions) == 1
    record, decision = records[0], decisions[0]
    assert record["id"] == "t369-horizontal-divisor-versus-vertical-specialization-qualification"
    assert decision["id"] == record["id"] and decision["record_sha256"] == digest(record)
    assert record["semantic_executable"] is False and record["native_ports"] == 0
    assert record["full_parent_closed"] is False and record["automatic_promotions"] == 0
    for evidence in record["evidence"]:
        verify_pin(evidence)
    configs = sorted(ROOT.glob("theory369-search-current-v*.json"), key=lambda p: int(p.stem.rsplit("v", 1)[1]))
    config_path = configs[-1].relative_to(ROOT)
    config = load(config_path)
    versions = {"atlas": pin("atlas-deltas/theory369/qualification/atlas/manifest.json"),
                "grammar": pin("atlas-deltas/theory369/qualification/grammar-manifest.json"),
                "coordinates": config["current_written_coordinates"], "configuration": pin(config_path),
                "benchmark": pin("benchmark-clients/manifest.json"), "records": pin(records_path),
                "admission": pin(admission_path), "parent_dataset": pin(parent_path),
                "mathematical_qualification": pin("campaign-code/theory369/review/continuity/mathematical-qualifications-v1.md"),
                "reviewed_frontier_manifest": pin("atlas-deltas/theory369/reviewed-frontier-manifest-v3.json"),
                "exporter": pin(pathlib.Path(__file__).relative_to(ROOT)), "registered_mathematical_environment": None}
    # Freeze the actual mathematical publication independently of CLI maintenance.
    frontier_manifest = load(versions["reviewed_frontier_manifest"]["path"])
    assert records_path in json.dumps(frontier_manifest)
    installed_manifest = load(config["reviewed_frontier"]["manifest"]["path"])
    installation_observation = {"configuration": versions["configuration"],
                                "qualification_in_observed_installed_configuration": records_path in json.dumps(installed_manifest),
                                "export_authority": "Written root-admitted reference; no CLI installation claim"}
    commit = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip()
    freeze = write("input-freeze-v3.json", {"schema": "Theory369QualificationTrajectoryInputFreeze-v1",
                                           "frozen_commit": commit, "version_pins": versions,
                                           "automatic_promotions": 0, "admitted_records": 1,
                                           "installation_observation": installation_observation,
                                           "later_conditioned_visibility": True, "first_origin_search_claimed": False})
    reference = {"artifact": versions["records"], "json_pointer": "/records/0", "canonical_record_sha256": digest(record)}
    state = {"source_target_interfaces": {"source": "FrozenRootAdmittedWrittenQualification", "target": "ProvenanceObservation"},
             "visible_slice": {"atlas_manifest": versions["atlas"], "records": versions["records"]},
             "receiver_scope": {"record_id": record["id"], "statement": record["statement"]},
             "record_sha256": digest(record), "retained_guards": record["guards"],
             "authority_class": record["authority_class"], "checker_budget": {"native": 0, "mathematical": 0},
             "registered_mathematical_action_AST": None, "native_realization_debt": record["remaining_operand"]}
    action = {"tag": "observe-frozen-reference", "reference": reference, "not_executable_mathematical_AST": True}
    row = {"schema": "AtlasTrajectoryRootAdmittedReference-v1",
           "trajectory_id": "t369-admitted-reference-" + digest(reference)[:24], "campaign": 369,
           "frozen_commit": commit, "version_pins": versions, "record_kind": "root-admitted-qualification-reference",
           "origin_class": "conditioned-root-admitted-written-reference", "initial_state": state,
           "initial_state_sha256": digest(state), "construction_AST": action, "actions": [action],
           "state_hashes": [digest(state)], "substitutions": [], "retained_guards": record["guards"],
           "dependency_partial_order": {"nodes": ["finite-matrix-input", "divisor-and-specialization-proof", "root-admission", "reference"],
                                        "edges": [["finite-matrix-input", "divisor-and-specialization-proof"], ["divisor-and-specialization-proof", "root-admission"], ["root-admission", "reference"]]},
           "residual_AST": {"tag": "missing_registered_adapter", "remaining_operand": record["remaining_operand"], "full_parent_closed": False},
           "checker_requests": [], "checker_results": [], "terminal_class": "useful-partial",
           "authority_before": "written-advisory", "authority_after": record["authority_class"],
           "provenance": {"reference": reference, "evidence": record["evidence"], "root_admission": versions["admission"],
                          "continuity_qualification": versions["mathematical_qualification"]},
           "mathematical_family": "finite-nonsplit-filtered-minors",
           "dependent_earlier_claim": "t369-nonsplit-finite-filtered-minor-specialization",
           "companions_not_independent_training_examples": True,
           "blindness": "Conditioned mathematical correction; no first-origin relabeling",
           "retrieval": {"Source_replayed": False, "first_origin_claimed": False},
           "model": None, "model_calls": 0, "decoding_budget": 0,
           "manual_decision": "Retain actual root qualification; no promotion by exporter",
           "automatic_promotions": 0, "training_example_eligible": False,
           "training_features_emitted": False, "training_labels_emitted": False,
           "native_constructor_calls": 0, "mathematical_checker_calls": 0}
    dataset = {"schema": "Theory369CanonicalQualificationReferenceAppend-v1", "input_freeze": freeze,
               "parent_dataset": versions["parent_dataset"], "parent_logical_reference_rows": 830,
               "new_reference_rows": 1, "logical_append_union_reference_rows": 831,
               "root_admitted_unique_record_references": 62, "dependent_earlier_advisory_regions": 7,
               "old_rows_rewritten": 0, "effective_training_sample_size": 0, "automatic_promotions": 0, "records": [row]}
    path = OUT / "canonical-references-v3.json.gz"
    assert not path.exists(), path
    path.write_bytes(gzip.compress(canonical(dataset) + b"\n", compresslevel=9, mtime=0))
    dataset_pin = pin(path.relative_to(ROOT))
    card = dict(load("campaign-code/theory369/trajectory/model-card-v2.json"))
    card.update({"schema": "Theory369ReferenceOnlyTrajectoryModelCard-v3", "input_freeze": freeze,
                 "dataset": dataset_pin, "parent_model_card": pin("campaign-code/theory369/trajectory/model-card-v2.json"),
                 "raw_reference_rows": 1, "canonical_reference_rows": 1, "reference_action_steps": 1,
                 "campaign_logical_reference_rows": 69, "logical_append_union_reference_rows": 831,
                 "root_admitted_unique_record_references": 62, "root_admitted_reference_rows": 62,
                 "root_admitted_reference_rows_this_append": 1, "unique_authoritative_scoped_result_references": 44,
                 "unique_authoritative_pending_question_references": 18,
                 "conservative_provenance_cohorts_this_append": {"finite-nonsplit-filtered-minors": 1},
                 "origin_classes": {"conditioned-root-admitted-written-reference": 1},
                 "family_dependence": "This divisor/specialization correction remains dependent on the existing finite filtered-matrix family; no independent training example",
                 "useful_partial_constructions": {"new_scoped_qualification_references": 1, "new_pending_question_references": 0, "native_routes_executed_by_lane": 0},
                 "recurrent_minimum": "Append the exact admitted horizontal/vertical specialization qualification; preserve all earlier reference versions, authority and pending adapter debt",
                 "readiness_gate": False, "effective_training_sample_size": 0, "automatic_promotions": 0})
    model_pin = write("model-card-v3.json", card)
    for p in versions.values():
        if isinstance(p, dict) and "path" in p:
            verify_pin(p)
    assert digest(load(records_path)["records"][0]) == reference["canonical_record_sha256"]
    assert digest(row["initial_state"]) == row["initial_state_sha256"]
    integrity = write("integrity-receipt-v3.json", {"schema": "Theory369QualificationReferenceAppendIntegrity-v1", "status": "PASS",
                                                   "dataset": dataset_pin, "model_card": model_pin,
                                                   "exact_root_record_pointers_verified": 1, "root_admission_digests_verified": 1,
                                                   "state_hashes_checked": 1, "earlier_versions_rewritten": 0,
                                                   "input_and_evidence_pins_unchanged": True,
                                                   "campaign_reference_rows": 69, "unique_admitted_records": 62,
                                                   "logical_union_reference_rows": 831, "effective_training_sample_size": 0,
                                                   "native_calls": 0, "mathematical_checker_calls": 0, "automatic_promotions": 0,
                                                   "reference_integrity_not_mathematical_adjudication": True})
    write("advisory-manifest-v3.json", {"schema": "Theory369TrajectoryAdvisoryManifest-v3", "status": "PASS-REFERENCE-ONLY",
                                        "root_integration_required": True, "dataset": dataset_pin, "model_card": model_pin,
                                        "integrity": integrity,
                                        "parent_manifest": pin("campaign-code/theory369/trajectory/advisory-manifest-v2.json"),
                                        "readiness_gate": False, "ESS": 0, "automatic_promotions": 0})
    print(json.dumps({"status": "PASS", "append_rows": 1, "campaign_rows": 69,
                      "unique_admitted_records": 62, "logical_union": 831, "ESS": 0, "readiness_gate": False}))


if __name__ == "__main__":
    main()
