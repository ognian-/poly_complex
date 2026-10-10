#!/usr/bin/env python3
"""Append exact root-admitted references; do not replay mathematical actions."""
import gzip
import pathlib
import subprocess
import json
from collections import Counter
from export_evaluate_v1 import ROOT, OUT, canonical, digest, family, load, pin, verify_pin


def write(name, value):
    p = OUT / name
    assert not p.exists(), p
    p.write_bytes(canonical(value) + b"\n")
    return pin(p.relative_to(ROOT))


def main():
    parent_path = "campaign-code/theory369/trajectory/canonical-references-v1.json.gz"
    parent = json.loads(gzip.decompress((ROOT / parent_path).read_bytes()))
    assert parent["new_reference_rows"] == 52
    assert parent["logical_append_union_reference_rows"] == 814
    advice = [r for r in parent["records"] if r["record_kind"] == "new-written-advisory-reference"]
    assert len(advice) == 7
    qualifiers = []
    for row in advice:
        ref = row["provenance"]["reference"]
        verify_pin(ref["artifact"])
        new = {"artifact": ref["artifact"], "section": ref["section"],
               "annotation_sha256": ref["canonical_record_sha256"],
               "annotation_fields": row["initial_state"]["receiver_scope"],
               "not_a_canonical_primary_payload_hash": True}
        if ref["artifact"]["path"].endswith(".json"):
            new["json_pointer"] = ""
            new["canonical_primary_payload_sha256"] = digest(load(ref["artifact"]["path"]))
        else:
            new["json_pointer"] = None
        qualifiers.append({"trajectory_id": row["trajectory_id"], "corrected_reference_interpretation": new})
    qualification = write("advisory-annotation-qualification-v1.json", {
        "schema": "Theory369ReferenceAnnotationQualification-v1", "status": "QUALIFIED",
        "historical_dataset": pin(parent_path), "old_bytes_rewritten": 0,
        "issue": "Seven advisory hashes describe exporter annotations, not full primary payloads. Their artifact byte pins are correct. This interpretation correction creates no mathematical or training authority.",
        "affected_rows": qualifiers, "mathematical_authority_changed": False,
        "training_labels_created": False, "automatic_promotions": 0})
    records_path = "atlas-deltas/theory369/reviewed-records-supplement-v1.json"
    admission_path = "campaign-code/theory369/root/supplement-admission-v1.json"
    records = load(records_path)["records"]
    decisions = {r["id"]: r for r in load(admission_path)["decisions"]}
    assert len(records) == len(decisions) == 16
    config_path = "theory369-search-current-v4.json"
    config = load(config_path)
    versions = {"atlas": config["current_written_atlas"], "grammar": config["current_written_grammar"],
                "coordinates": config["current_written_coordinates"], "configuration": pin(config_path),
                "benchmark": pin("benchmark-clients/manifest.json"), "records": pin(records_path),
                "admission": pin(admission_path), "parent_dataset": pin(parent_path),
                "parent_qualification": qualification, "exporter": pin(pathlib.Path(__file__).relative_to(ROOT)),
                "actual_registered_mathematical_environment": None}
    commit = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip()
    freeze = write("input-freeze-v2.json", {"schema": "Theory369SupplementTrajectoryInputFreeze-v1",
                                           "frozen_commit": commit, "version_pins": versions,
                                           "automatic_promotions": 0, "admitted_records": 16,
                                           "later_conditioned_visibility": True, "first_origin_search_claimed": False})
    links = {
        "t369-upper-bounded-density-entropy-modulus-with-zeros": ["t369-upper-bounded-full-group-entropy-modulus"],
        "t369-all-normal-tracial-Fejer-relative-entropy-convergence": ["t369-normal-full-group-entropy-convergence"],
        "t369-tilted-jump-positive-acceptance-resource-floor": ["t369-tilted-original-clock-jump-acceptance-floor"],
        "t369-compact-Laplace-control-does-not-bound-tail-moments": ["t369-Laplace-positive-moment-hostile"],
        "t369-signed-SL3-rank7-scalar-twirl-literal-Gamma-entropy": ["t369-signed-twirl-finite-UCP-producer"],
        "t369-real-algebraic-derivative-DAG-graph-dimension-and-metric": ["t369-finite-real-algebraic-derivative-DAG", "t369-real-algebraic-derivative-graph-metric"]}
    previous = {r["initial_state"]["receiver_scope"]["record_id"]: r["trajectory_id"] for r in advice}
    rows = []
    for i, record in enumerate(records):
        rsha = digest(record)
        assert decisions[record["id"]]["record_sha256"] == rsha
        assert record["automatic_promotions"] == 0 and record["native_ports"] == 0
        assert record["semantic_executable"] is False and record["full_parent_closed"] is False
        for evidence in record["evidence"]:
            verify_pin(evidence)
        reference = {"artifact": versions["records"], "json_pointer": "/records/" + str(i), "canonical_record_sha256": rsha}
        state = {"source_target_interfaces": {"source": "FrozenRootAdmittedWrittenMathematics", "target": "ProvenanceObservation"},
                 "visible_slice": {"atlas_manifest": versions["atlas"], "records": versions["records"]},
                 "receiver_scope": {"record_id": record["id"], "statement": record["statement"]},
                 "record_sha256": rsha, "retained_guards": record["guards"],
                 "authority_class": record["authority_class"], "checker_budget": {"native": 0, "mathematical": 0},
                 "registered_mathematical_action_AST": None, "native_realization_debt": record["remaining_operand"]}
        action = {"tag": "observe-frozen-reference", "reference": reference, "not_executable_mathematical_AST": True}
        rows.append({"schema": "AtlasTrajectoryRootAdmittedReference-v1",
                     "trajectory_id": "t369-admitted-reference-" + digest(reference)[:24], "campaign": 369,
                     "frozen_commit": commit, "version_pins": versions, "record_kind": "root-admitted-supplement-reference",
                     "origin_class": "conditioned-root-admitted-written-reference", "initial_state": state,
                     "initial_state_sha256": digest(state), "construction_AST": action, "actions": [action],
                     "state_hashes": [digest(state)], "substitutions": [], "retained_guards": record["guards"],
                     "dependency_partial_order": {"nodes": ["inputs", "proof", "admission", "reference"],
                                                  "edges": [["inputs", "proof"], ["proof", "admission"], ["admission", "reference"]]},
                     "residual_AST": {"tag": "missing_registered_adapter", "remaining_operand": record["remaining_operand"], "full_parent_closed": False},
                     "checker_requests": [], "checker_results": [],
                     "terminal_class": "not-explored" if record["record_kind"] == "pending-question" else "useful-partial",
                     "authority_before": "written-advisory", "authority_after": record["authority_class"],
                     "provenance": {"reference": reference, "evidence": record["evidence"], "root_admission": versions["admission"]},
                     "mathematical_family": family(record["id"]),
                     "earlier_dependent_advisory_regions": [previous[rid] for rid in links.get(record["id"], [])],
                     "companions_not_independent_training_examples": True,
                     "blindness": "Conditioned; no blind or first-origin relabeling", "retrieval": {"Source_replayed": False, "first_origin_claimed": False},
                     "model": None, "model_calls": 0, "decoding_budget": 0,
                     "manual_decision": "Retain actual root record authority; no promotion by exporter",
                     "automatic_promotions": 0, "training_example_eligible": False,
                     "training_features_emitted": False, "training_labels_emitted": False,
                     "native_constructor_calls": 0, "mathematical_checker_calls": 0})
    assert len(rows) == len({r["trajectory_id"] for r in rows}) == 16
    assert sum(bool(r["earlier_dependent_advisory_regions"]) for r in rows) == 6
    assert sum(len(r["earlier_dependent_advisory_regions"]) for r in rows) == 7
    dataset = {"schema": "Theory369CanonicalRootSupplementReferenceAppend-v1", "input_freeze": freeze,
               "parent_dataset": versions["parent_dataset"], "parent_annotation_qualification": qualification,
               "parent_logical_reference_rows": 814, "new_reference_rows": 16, "logical_append_union_reference_rows": 830,
               "root_admitted_unique_record_references": 61, "dependent_earlier_advisory_regions": 7,
               "old_rows_rewritten": 0, "effective_training_sample_size": 0, "automatic_promotions": 0, "records": rows}
    p = OUT / "canonical-references-v2.json.gz"
    assert not p.exists(), p
    p.write_bytes(gzip.compress(canonical(dataset) + b"\n", compresslevel=9, mtime=0))
    data_pin = pin(p.relative_to(ROOT))
    card = dict(load("campaign-code/theory369/trajectory/model-card-v1.json"))
    card.update({"schema": "Theory369ReferenceOnlyTrajectoryModelCard-v2", "input_freeze": freeze, "dataset": data_pin,
                 "parent_annotation_qualification": qualification, "parent_model_card": pin("campaign-code/theory369/trajectory/model-card-v1.json"),
                 "raw_reference_rows": 16, "canonical_reference_rows": 16, "reference_action_steps": 16,
                 "campaign_logical_reference_rows": 68, "predecessor_reference_rows_preserved": 762,
                 "logical_append_union_reference_rows": 830, "root_admitted_unique_record_references": 61,
                 "root_admitted_reference_rows": 61, "root_admitted_reference_rows_this_append": 16,
                 "unique_authoritative_scoped_result_references": 43, "unique_authoritative_pending_question_references": 18,
                 "dependent_advisory_regions_retained": 7, "new_advisory_written_regions": 0,
                 "effective_training_sample_size": 0, "readiness_gate": False,
                 "family_dependence": "Six admitted records bind all seven earlier advisory regions; later admission is not independent confirmation",
                 "conservative_provenance_cohorts": "See parent and this append; provenance groups are not independent statistical families",
                 "conservative_provenance_cohorts_this_append": dict(sorted(Counter(r["mathematical_family"] for r in rows).items())),
                 "origin_classes": {"conditioned-root-admitted-written-reference": 16}, "automatic_promotions": 0,
                 "useful_partial_constructions": {"new_scoped_result_references": 10, "new_pending_question_references": 6, "native_routes_executed_by_lane": 0},
                 "recurrent_minimum": "Append sixteen actual admitted references; qualify seven historical annotation hashes; conserve frozen parents and all guards without native replay/training"})
    model_pin = write("model-card-v2.json", card)
    for p in versions.values():
        if isinstance(p, dict) and "path" in p:
            verify_pin(p)
    integrity = write("integrity-receipt-v2.json", {"schema": "Theory369ReferenceAppendIntegrity-v2", "status": "PASS",
                                                   "dataset": data_pin, "model_card": model_pin, "parent_qualification": qualification,
                                                   "root_record_pointers_verified": 16, "root_admission_digests_verified": 16,
                                                   "state_hashes_checked": 16, "old_advisory_regions_bound_as_companions": 7,
                                                   "new_unique_admitted_records_binding_old_regions": 6, "prior_rows_rewritten": 0,
                                                   "input_and_evidence_pins_unchanged": True, "effective_training_sample_size": 0,
                                                   "native_calls": 0, "mathematical_checker_calls": 0, "automatic_promotions": 0,
                                                   "reference_integrity_not_mathematical_adjudication": True})
    write("advisory-manifest-v2.json", {"schema": "Theory369TrajectoryAdvisoryManifest-v2", "status": "PASS-REFERENCE-ONLY",
                                        "root_integration_required": True, "dataset": data_pin, "model_card": model_pin,
                                        "integrity": integrity, "annotation_qualification": qualification,
                                        "readiness_gate": False, "ESS": 0, "automatic_promotions": 0})
    print(json.dumps({"status": "PASS", "append_rows": 16, "campaign_rows": 68, "unique_admitted_records": 61,
                      "logical_union": 830, "ESS": 0, "readiness_gate": False}))


if __name__ == "__main__":
    main()
