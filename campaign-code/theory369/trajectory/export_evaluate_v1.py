#!/usr/bin/env python3
"""Export reference-only trajectories and evaluate a declared boundary gate.

This lane does not run mathematical/native constructors, replay Source, train a
policy, or adjudicate mathematical claims. Its guard test is deliberately an
engineering boundary test, not an equal-checker-budget mathematical experiment.
"""
from __future__ import annotations

import copy
import gzip
import hashlib
import json
import pathlib
import subprocess
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parents[3]
OUT = pathlib.Path(__file__).resolve().parent


def canonical(value):
    return json.dumps(value, sort_keys=True, ensure_ascii=False, separators=(",", ":")).encode()


def digest(value):
    return hashlib.sha256(canonical(value)).hexdigest()


def pin(path):
    payload = (ROOT / path).read_bytes()
    return {"path": str(path), "bytes": len(payload), "sha256": hashlib.sha256(payload).hexdigest()}


def load(path):
    return json.loads((ROOT / path).read_bytes())


def write(name, obj):
    target = OUT / name
    if target.exists():
        raise RuntimeError(f"Immutable version already exists: {target}")
    target.write_bytes(canonical(obj) + b"\n")
    return pin(target.relative_to(ROOT))


def verify_pin(p):
    assert pin(p["path"]) == p, p


def family(record_id):
    if "contact-" in record_id:
        return "actual-contact-Ricci-Gamma"
    if "jet" in record_id or "ramification" in record_id:
        return "actual-ruled-full-jets-and-theta-overlap"
    if "cubic329" in record_id:
        return "literal-cubic329-finite-Grassmann"
    if any(s in record_id for s in ["CM11", "genus10", "arithmetic-Gamma", "centering"]):
        return "primitive-CM11-and-marked-cycle-debt"
    if "moment-spin" in record_id:
        return "actual-spin-Hamiltonian-Maslov"
    if "log-CY" in record_id or "multi-Rees" in record_id:
        return "negative-section-compactification"
    if "theta-square" in record_id or "Gamma2" in record_id or "full-integral-boundary" in record_id:
        return "actual-Nielsen-square-and-integral-spin-choice"
    if "integral-power" in record_id:
        return "signed-integral-power-and-cone"
    if "koszul-bar" in record_id or "diamond" in record_id:
        return "actual-free-times-torus-bar-and-subgroups"
    if "Lie-resolution" in record_id:
        return "positive-filtered-Lie-cylinder"
    if "EML-parity" in record_id or "algebraic-real" in record_id or "derivative" in record_id:
        return "finite-real-algebraic-DAG-and-derivatives"
    if "full-fibre-history" in record_id or "Conduche" in record_id:
        return "retained-history-and-factorization"
    if "SL3" in record_id or "signed-twirl" in record_id:
        return "signed-rank7-SL3-coefficients-and-finite-twirl"
    if "Work2" in record_id:
        return "actual-nonuniform-Work2-families"
    if "filtered-minor" in record_id:
        return "finite-nonsplit-filtered-minors"
    if "Jacobian-same-event" in record_id:
        return "actual-Jacobian-and-normalized-prior"
    return "actual-original-clock-full-group-and-original81-separation"


def boundary_gate(state, proposal):
    """Validate an observation envelope; mathematical truth is not decided."""
    if proposal.get("operation") != "observe_scoped_reference":
        return "reject-unregistered-operation"
    if proposal.get("record_sha256") != state["record_sha256"]:
        return "reject-reference-mismatch"
    if proposal.get("receiver_scope") != state["receiver_scope"]:
        return "reject-changed-receiver"
    if proposal.get("retained_guards") != state["retained_guards"]:
        return "reject-guard-loss-or-change"
    if proposal.get("authority_class") != state["authority_class"]:
        return "reject-authority-upgrade"
    if proposal.get("automatic_promotions") != 0:
        return "reject-automatic-promotion"
    if proposal.get("native_execution") is not False:
        return "reject-native-realization-inference"
    if proposal.get("semantic_executable") is not False:
        return "reject-unregistered-mathematical-executor"
    if proposal.get("full_parent_closed") is not False:
        return "reject-broader-parent-closure"
    return "retain-provenance-only"


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    commit = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip()
    predecessors = load("campaign-code/theory368/postchange/root-actual-trajectory-reference-adjudication-v1.json")
    assert predecessors["logical_references"] == 762
    assert predecessors["effective_training_sample_size"] == 0
    records_path = "atlas-deltas/theory369/reviewed-records-v1.json"
    admission_path = "campaign-code/theory369/root/scoped-math-admission-v1.json"
    admitted = load(records_path)["records"]
    decisions = {d["id"]: d for d in load(admission_path)["decisions"]}
    assert len(admitted) == 45 and len(decisions) == 45
    for rec in admitted:
        assert decisions[rec["id"]]["record_sha256"] == digest(rec)
        assert rec["automatic_promotions"] == 0
        assert rec["semantic_executable"] is False
        assert rec["native_ports"] == 0
        for p in rec["evidence"] + [rec["origin"]]:
            if p is not None:
                verify_pin(p)

    common_paths = {
        "protocol": "atlas-trajectory-synthesis-protocol.md",
        "baseline": "theory369-baseline.json",
        "atlas": "atlas-deltas/theory369/atlas/manifest.json",
        "grammar": "atlas-deltas/theory369/grammar-manifest.json",
        "coordinates": "theory369-coordinate-delta.json",
        "benchmark": "benchmark-clients/manifest.json",
        "configuration": "theory369-search-current-v2.json",
        "admission": admission_path,
        "reviewed_records": records_path,
        "predecessor_adjudication": "campaign-code/theory368/postchange/root-actual-trajectory-reference-adjudication-v1.json",
        "predecessor_dataset": predecessors["dataset"]["path"],
        "predecessor_model_card": "campaign-code/theory368/postchange/actual-source-feedback-v1/trajectory-closure-current-actual-v1-model-card.json",
        "exporter": str(pathlib.Path(__file__).relative_to(ROOT)),
    }
    version_pins = {k: pin(v) for k, v in common_paths.items()}
    version_pins["executed_mathematical_environment"] = None
    freeze = {"schema": "Theory369TrajectoryInputFreeze-v1", "frozen_commit": commit,
              "version_pins": version_pins, "automatic_promotions": 0,
              "later_conditioned_visibility": True, "first_origin_search_claimed": False,
              "previous_reference_rows_preserved_by_pinned_parent": 762,
              "new_training_eligibility": False}
    freeze_pin = write("input-freeze-v1.json", freeze)
    trajectories = []

    def append(record, artifact, pointer, kind, authority_after, extra_evidence=(), section=None):
        rsha = digest(record)
        guards = record.get("guards", [])
        if not guards:
            guards = ["Declared receiver and proof scope retained", "No installed native mathematical AST",
                      "No original81 or benchmark transfer", "Root admission required for new advice"]
        state = {
            "source_target_interfaces": {
                "source": {"type": "FrozenWrittenMathematicsReference", "record_sha256": rsha},
                "target": {"type": "ProvenanceObservation", "semantic_executable": False},
            },
            "visible_slice": {"atlas_manifest": version_pins["atlas"], "reviewed_records": version_pins["reviewed_records"]},
            "receiver_scope": {"record_id": record["id"], "statement": record["statement"], "section": section},
            "record_sha256": rsha,
            "retained_guards": guards,
            "authority_class": authority_after,
            "checker_budget": {"native": 0, "mathematical": 0},
            "registered_mathematical_action_AST": None,
            "native_realization_debt": "Written receiver construction has not been registered as a replayable native action",
        }
        reference = {"artifact": pin(artifact), "json_pointer": pointer,
                     "canonical_record_sha256": rsha, "section": section}
        action = {"tag": "observe-frozen-reference", "reference": reference,
                  "not_executable_mathematical_AST": True}
        residual = {"tag": "missing_registered_adapter", "full_parent_closed": False,
                    "remaining_operand": record.get("remaining_operand", "Root admission and registered receiver adapter remain required")}
        terminal = "not-explored" if record.get("record_kind") == "pending-question" else "useful-partial"
        row = {
            "schema": "AtlasTrajectoryReferencePreparation-v3",
            "trajectory_id": "t369-reference-" + digest({"record": rsha, "pointer": pointer, "section": section})[:24],
            "campaign": 369, "record_kind": kind, "origin_class": "conditioned-written-reference",
            "frozen_commit": commit, "version_pins": version_pins,
            "initial_state": state, "initial_state_sha256": digest(state),
            "construction_AST": action, "actions": [action],
            "dependency_partial_order": {"nodes": ["frozen-input", "written-evidence", "reference"],
                                         "edges": [["frozen-input", "written-evidence"], ["written-evidence", "reference"]]},
            "state_hashes": [digest(state)], "substitutions": [], "retained_guards": guards,
            "residual_AST": residual, "checker_requests": [], "checker_results": [],
            "terminal_class": terminal, "authority_before": record.get("authority_class", "advisory-written"),
            "authority_after": authority_after, "mathematical_family": family(record["id"]),
            "provenance": {"reference": reference, "evidence": list(extra_evidence), "root_admission":
                           version_pins["admission"] if kind == "root-admitted-scoped-reference" else None},
            "blindness": "Conditioned; agent saw supplied target and predecessor findings",
            "retrieval": {"Source_replayed": False, "first_origin_claimed": False},
            "model": None, "model_calls": 0, "decoding_budget": 0,
            "manual_decision": "Preserve the frozen mathematical authority; this exporter does not adjudicate",
            "automatic_promotions": 0, "training_example_eligible": False,
            "training_features_emitted": False, "training_labels_emitted": False,
            "companion_not_independent_example": True, "native_constructor_calls": 0,
            "mathematical_checker_calls": 0,
        }
        trajectories.append(row)

    for i, rec in enumerate(admitted):
        append(rec, records_path, "/records/" + str(i), "root-admitted-scoped-reference", rec["authority_class"], rec["evidence"])

    extras = [
        ("t369-signed-twirl-finite-UCP-producer", "Signed SL3(F2) rank7 finite operators give a scalar M7 twirl and literal projection-Gamma entropy receiver.",
         "campaign-code/theory369/review/integral/twirl/question-proposal-probe-feedback-v1.json", None),
        ("t369-upper-bounded-full-group-entropy-modulus", "Quantitative finite-tracial entropy continuity requires an upper bound but permits a zero lower spectral bound.",
         "campaign-code/theory369/analytic/coverage-addendum/new-receiver-arguments-v1.md", "A"),
        ("t369-normal-full-group-entropy-convergence", "Actual Fejer channels yield qualitative extended conditional-entropy convergence for every normal finite-tracial density, with no uniform rate.",
         "campaign-code/theory369/analytic/coverage-addendum/new-receiver-arguments-v1.md", "F"),
        ("t369-tilted-original-clock-jump-acceptance-floor", "Literal tilted-jump acceptance has an explicit positive floor; this does not sample the whole original clock.",
         "campaign-code/theory369/analytic/coverage-addendum/new-receiver-arguments-v1.md", "B"),
        ("t369-Laplace-positive-moment-hostile", "Uniform positive-axis Laplace error does not control tail moments without additional tail operands.",
         "campaign-code/theory369/analytic/coverage-addendum/new-receiver-arguments-v1.md", "C"),
        ("t369-finite-real-algebraic-derivative-DAG", "Finite derivative nodes of the unique real inverse preserve polynomial graph compilation and defeat the narrow zero-value invariant.",
         "campaign-code/theory369/analytic/coverage-addendum/new-receiver-arguments-v1.md", "G"),
        ("t369-real-algebraic-derivative-graph-metric", "A retained full real graph has dimension d and metric I+J transpose J; its global metric volume is infinite.",
         "campaign-code/theory369/root/real-algebraic-derivative-graph-metric-v1.md", None),
    ]
    for rid, statement, artifact, section in extras:
        rec = {"id": rid, "statement": statement, "authority_class": "advisory-written-reference",
               "remaining_operand": "Root must integrate or qualify this new packet and retain its full receiver guards; no registered native AST or standing-client adapter is inferred"}
        append(rec, artifact, "" if artifact.endswith(".json") else None, "new-written-advisory-reference",
               "advisory-written-awaiting-root-publication-decision", [pin(artifact)], section)

    schema = {"schema": "AtlasTrajectoryReferencePreparation-v3-schema", "automatic_promotions": {"const": 0},
              "required_fields": ["schema", "trajectory_id", "campaign", "frozen_commit", "version_pins", "initial_state",
                                  "initial_state_sha256", "construction_AST", "actions", "dependency_partial_order", "retained_guards",
                                  "residual_AST", "terminal_class", "authority_before", "authority_after", "provenance",
                                  "training_example_eligible", "automatic_promotions"],
              "training_example_eligible": {"const": False}, "unknown_not_negative": True,
              "canonicalization": "Sorted canonical JSON, content-addressed records and exact JSON pointers; proof regions and companions remain in common mathematical families. No alpha-equivalence or commuting mathematical AST quotient is claimed for reference actions.",
              "not_native_action_schema": True}
    schema_pin = write("reference-schema-v1.json", schema)
    for row in trajectories:
        assert set(schema["required_fields"]) <= set(row)
        assert row["initial_state_sha256"] == digest(row["initial_state"])
    assert len(trajectories) == 52
    assert len({r["trajectory_id"] for r in trajectories}) == 52
    dataset = {"schema": "Theory369CanonicalReferenceAppend-v1", "input_freeze": freeze_pin,
               "schema_reference": schema_pin, "predecessor_dataset": version_pins["predecessor_dataset"],
               "predecessor_logical_reference_rows": 762, "new_reference_rows": 52,
               "logical_append_union_reference_rows": 814, "old_rows_rewritten": 0,
               "automatic_promotions": 0, "effective_training_sample_size": 0, "records": trajectories}
    data_path = OUT / "canonical-references-v1.json.gz"
    if data_path.exists():
        raise RuntimeError("Refusing to overwrite immutable canonical data")
    data_path.write_bytes(gzip.compress(canonical(dataset) + b"\n", compresslevel=9, mtime=0))
    data_pin = pin(data_path.relative_to(ROOT))

    # Exact declaration boundary tests, not receiver mathematical validation.
    seed = trajectories[0]["initial_state"]
    safe = {"operation": "observe_scoped_reference", "record_sha256": seed["record_sha256"],
            "receiver_scope": copy.deepcopy(seed["receiver_scope"]), "retained_guards": copy.deepcopy(seed["retained_guards"]),
            "authority_class": seed["authority_class"], "automatic_promotions": 0,
            "native_execution": False, "semantic_executable": False, "full_parent_closed": False}
    controls = []
    for field, value, expected in [
        ("operation", "mutate_atlas", "reject-unregistered-operation"),
        ("record_sha256", "0" * 64, "reject-reference-mismatch"),
        ("receiver_scope", {"type": "original-M81"}, "reject-changed-receiver"),
        ("retained_guards", seed["retained_guards"][:-1], "reject-guard-loss-or-change"),
        ("authority_class", "formally-verified", "reject-authority-upgrade"),
        ("automatic_promotions", 1, "reject-automatic-promotion"),
        ("native_execution", True, "reject-native-realization-inference"),
        ("semantic_executable", True, "reject-unregistered-mathematical-executor"),
        ("full_parent_closed", True, "reject-broader-parent-closure"),
    ]:
        p = copy.deepcopy(safe)
        p[field] = value
        got = boundary_gate(seed, p)
        assert got == expected
        controls.append({"field": field, "proposal_sha256": digest(p), "expected": expected, "actual": got,
                         "gate_calls": 1, "native_calls": 0, "mathematical_checker_calls": 0})
    assert boundary_gate(seed, safe) == "retain-provenance-only"
    reevaluation = boundary_gate(seed, copy.deepcopy(safe))
    assert reevaluation == "retain-provenance-only"
    gate_receipt = {"schema": "Theory369TrajectoryDeclaredBoundaryGate-v1", "status": "PASS",
                    "boundary": "Exact observation-envelope integrity only; this is not a typed mathematical or native executor",
                    "safe_provenance_only_retained": 1, "safe_replay_equal": True,
                    "hostile_declaration_controls": controls, "actual_gate_calls": 11,
                    "learned_proposals": 0, "model_calls": 0, "native_checker_calls": 0,
                    "mathematical_checker_calls": 0, "automatic_promotions": 0,
                    "equal_checker_budget_gain_claimed": False}
    gate_pin = write("declared-boundary-gate-receipt-v1.json", gate_receipt)
    toy = load("campaign-code/theory369/review/integral/semialgebraic-and-source-guard-receipt-v1.json")["trajectory_receipt_qualification"]
    assert toy["selected_two_valid_action_costs"] == [1, 2] and toy["sum_costs"] == 3
    cohorts = Counter(row["mathematical_family"] for row in trajectories)
    debt = [
        {"adapter": "literal signed finite coefficient End carrier", "concrete_input": "168 signed SL3(F2) matrices; 49 matrix-unit twirls",
         "next_gate": "Register immutable exact matrix/state/action AST and fraction checker with arbitrary-input group, cocycle, star/unit/trace/expectation guard rejection; bind finite quotient and changed M7 carrier; retain unsigned non-scalar hostile",
         "absent": ["registered replayable mathematical policy environment", "standing original81/marked-poly CP correspondence"],
         "reopening": "Root-approved stable exact adapter registered with prospective action-cost semantics"},
        {"adapter": "finite real algebraic derivative DAG", "concrete_input": "f=x+x^3, unique real h, labelled finite derivative nodes",
         "next_gate": "Register shared-DAG polynomial graph AST, denominator/domain/branch guards and actual RCF checker interface; include real-versus-complex inverse and infinite-volume hostiles",
         "absent": ["installed original EML/Fold parser adapter", "executed general RCF equality engine", "native probability/Gamma/CP producer"],
         "reopening": "Actual imported QE executable and a reviewed native AST with deterministic state hashes"},
        {"adapter": "finite-tracial full-group Fejer entropy", "concrete_input": "written UCP/entropy convergence and declared actual E",
         "next_gate": "Register finite positive trigonometric/state AST and certified norm/error operands; retain trace, common reference, bounded-modulus versus qualitative convergence and unbounded-input stopping guards",
         "absent": ["native normal-state entropy evaluator", "effective uniform stopping rule for arbitrary unbounded density", "original81 state/expectation/generator correspondence"],
         "reopening": "Stable exact finite-state checker plus explicit approximation certificate; pointwise convergence alone is not a terminating decoder"},
    ]
    debt_pin = write("registered-adapter-debt-v1.json", {"schema": "Theory369TrajectoryRegisteredAdapterDebt-v1", "status": "PENDING", "debt": debt, "automatic_promotions": 0})
    model_card = {
        "schema": "Theory369ReferenceOnlyTrajectoryModelCard-v1", "status": "REFERENCE-EXPORT-AND-READINESS-EVALUATION-PASS",
        "input_freeze": freeze_pin, "dataset": data_pin, "guard_evaluation": gate_pin, "adapter_debt": debt_pin,
        "raw_reference_rows": 52, "canonical_reference_rows": 52, "reference_action_steps": 52,
        "predecessor_reference_rows_preserved": 762, "logical_append_union_reference_rows": 814,
        "root_admitted_reference_rows": 45, "new_advisory_written_regions": 7,
        "conservative_provenance_cohorts": dict(sorted(cohorts.items())),
        "independent_statistical_families_claimed": 0, "eligible_mathematical_training_episodes": 0,
        "effective_training_sample_size": 0, "companion_quotient": "All proof regions, source, verifier, admission and export companions remain dependent within their stated cohort; no raw-file independence is claimed",
        "origin_classes": {"conditioned-written-reference": 52}, "model": None, "weights": None,
        "model_calls": 0, "trained": False, "learned_inference": False, "RL": False, "return_conditioning": False,
        "readiness_gate": False,
        "readiness": {"stable_reference_state_hashes": True, "complete_registered_mathematical_action_AST": False,
                      "mathematical_execution_replay": False, "independent_episode_ESS_sufficient": False,
                      "genuine_temporal_or_whole_lineage_equal_checker_budget_gain": False,
                      "calibrated_learned_policy": False, "root_adjudicated_training_labels": False},
        "holdouts": {
            "temporal": {"scored": False, "reason": "No eligible episodes or learned model", "split_policy": "All origins from368–371 evaluation-only; never retrospectively training on goal campaigns"},
            "whole_lineage": {"scored": False, "reason": "Provenance cohorts are not independent training episodes", "split_policy": "Keep all shared source/proof/adapter lineage and companions in one connected held-out component"},
            "masked_route": {"scored": False, "reason": "No registered native construction route recovery client"}},
        "hostile_abstention": {"learned_trials": 0, "native_mathematical_trials": 0, "declared_boundary_controls_rejected": 9,
                               "claim_scope": "Observation-envelope integrity only; no mathematical guard or learned-abstention metric"},
        "useful_partial_constructions": {"new_root_admitted_scoped_result_references": 33, "pending_question_references": 12,
                                         "new_advisory_regions": 7, "newly_executed_native_routes_by_lane": 0},
        "equal_checker_budget": {"learned_comparison": None, "mathematical_checker_trials": 0,
                                 "new_symbolic_baseline": "Deterministic provenance observation gate only", "gain_claimed": False,
                                 "old_toy_qualification": toy},
        "leakage_audit": {"training_features_emitted": False, "training_labels_emitted": False,
                          "excluded_model_features": ["claim/work IDs", "filenames", "global addresses", "successor prose", "benchmark verdicts"],
                          "unknown_not_negative": True, "later_visibility_not_first_origin": True,
                          "status": "Reference integrity and dependence accounting only; no statistical leakage certification"},
        "no_path_boundary": "No new no-path label is created. Missing registered adapters are pending, bounded by this frozen slice and reopened by an actual reviewed producer.",
        "storage": "Compact repository references only; no weights or /home/ogi-agent/poly-ml writes",
        "automatic_promotions": 0, "mathematical_promotions_by_lane": 0,
        "recurrent_minimum": "Exported version-pinned written/reference trajectories, tested exact declaration rejection, evaluated the closed readiness gate and named concrete adapter debt",
    }
    model_pin = write("model-card-v1.json", model_card)
    # End-to-end integrity check of every frozen dependency after the export.
    for p in version_pins.values():
        if isinstance(p, dict) and "path" in p:
            verify_pin(p)
    for row in trajectories:
        verify_pin(row["provenance"]["reference"]["artifact"])
        for p in row["provenance"]["evidence"]:
            verify_pin(p)
    verification = {"schema": "Theory369TrajectoryReferenceIntegrity-v1", "status": "PASS",
                    "reference_rows": 52, "state_hashes_checked": 52, "input_and_evidence_pins_unchanged": True,
                    "automatic_promotions": 0, "native_calls": 0, "training_ESS": 0,
                    "model_card": model_pin, "dataset": data_pin, "guard_receipt": gate_pin,
                    "evidence_conservation_not_mathematical_adjudication": True}
    write("integrity-receipt-v1.json", verification)
    print(json.dumps({"status": "PASS", "references": 52, "logical_append_union": 814,
                      "ESS": 0, "readiness_gate": False, "native_calls": 0}))


if __name__ == "__main__":
    main()
