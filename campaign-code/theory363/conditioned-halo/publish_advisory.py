#!/usr/bin/env python3
"""Publish compact conditioned advisory receipts without standing mutations."""
from datetime import datetime, timezone
from hashlib import sha256
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[3]
OWNER = Path(__file__).resolve().parent
HALO = ROOT / "halo-deltas/theory363"


def ref(path):
    path = Path(path)
    if not path.is_absolute():
        path = ROOT / path
    raw = path.read_bytes()
    return {"path": str(path.relative_to(ROOT)), "sha256": sha256(raw).hexdigest(), "bytes": len(raw)}


def write(path, value):
    if path.exists():
        raise ValueError("append-only advisory path already exists: " + str(path))
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, indent=2, sort_keys=True, allow_nan=False) + "\n")
    return ref(path)


def main():
    out = OWNER / (sys.argv[1] if len(sys.argv) > 1 else "active-v1")
    run = json.loads((out / "run-manifest.json").read_text())
    if not run["all_inherited_signatures_and_callable_identities_unchanged"]:
        raise ValueError("changed native dependencies require trigger review")
    if not run["all_target_exact_producers_absent"] or run["new_exact_standing_output_declarations"]:
        raise ValueError("new standing outputs require receiver-local adjudication")
    if not run["all_targets_unreachable_from_empty_input"]:
        raise ValueError("new reachable standing target requires receiver-local adjudication")
    scope_path = OWNER / "mathematical-scope-advisory-v1.json"
    scope = json.loads(scope_path.read_text())
    candidates_path = out / "client-candidates.json"
    candidates = json.loads(candidates_path.read_text())["clients"]
    run_ref, scope_ref, candidates_ref = ref(out / "run-manifest.json"), ref(scope_path), ref(candidates_path)
    for row in scope["frontier_provenance"]:
        if ref(row["path"])["sha256"] != row["sha256"]:
            raise ValueError("mathematical source changed after advisory freeze: " + row["path"])
    receipts = []
    for candidate in candidates:
        cid = candidate["client_id"]
        mathematical = scope["clients"][cid]
        if mathematical["deep_attack_trigger"] or candidate["typed_native_producer_trigger"]:
            raise ValueError("new deep trigger requires root adjudication: " + cid)
        receipt = {
            "schema": "SentinelDelta-v1", "campaign": "Theory363", "client_id": cid,
            "role": "fresh conditioned sentinel", "authority": "advisory exact signature evidence and receiver-scope comparison",
            "root_adjudication_required": True, "spec_version": candidate["spec_version"],
            "spec_ref": candidate["spec_ref"], "baseline_digest": candidate["baseline_digest"],
            "blind": candidate["blind"], "actual_conditioned": run_ref,
            "mathematical_scope_advisory": scope_ref, "guard_and_residual_ast_receipt": candidates_ref,
            "change_class": mathematical["sentinel_change_class"],
            "reason_affected_or_no_change": mathematical["reason_affected"],
            "changed_typed_evidence": mathematical["changed_typed_evidence"],
            "actual_new_native_inputs": [], "source_or_proof_evidence_is_native_input": False,
            "guards_sha256": candidate["guards_sha256"],
            "residual_before_sha256": candidate["residual_before_sha256"],
            "residual_after_sha256": candidate["residual_after_sha256"],
            "hard_discharges": 0, "typed_deep_trigger": False,
            "results": [{k: r[k] for k in ["obligation_id", "kind", "output_sort", "native_rule_count",
                                          "native_interface_count", "supplied_request_count", "grammar_count",
                                          "new_grammar_match_ids", "reachable_from_empty_input", "receipt"]}
                        for r in candidate["results"]],
            "bounded_conclusion": "Standing hard gates remain open under the frozen activated Theory363 atlas, grammar, guard set, exact signature scan and empty-input bounds; this is no permanent impossibility claim.",
            "reopening_condition": candidate["reopening_condition"],
            "specific_reopening_conditions": mathematical["reopening_conditions"],
            "standing_spec_mutated": False, "automatic_promotions": 0,
        }
        if mathematical["changed_typed_evidence"]:
            receipt["receiver_local_mathematical_disposition"] = mathematical["receiver_local_disposition"]
            receipt["source_guard_delta"] = mathematical["guards"]
            receipt["hostile_mismatches"] = mathematical["hostile_mismatches"]
        receipts.append(write(HALO / (cid + ".json"), receipt))
    synthesis = write(HALO / "cross-client-advisory.json", {
        "schema": "CrossClientSynthesis-v1", "campaign": "Theory363", "authority": "advisory",
        "root_adjudication_required": True, "automatic_promotions": 0,
        "shared_residual_signatures": "The standing residual operator remains missing-native-output; receiver, coefficients and discharge tests are client-specific and are not anti-unified into a shared construction.",
        "candidate_common_adapters": [], "failed_shared_schemas": [
            "A proved scoped rational Hodge class on X/E products is not a native standing cycle or filtered comparison on a distinct variety.",
            "A faithful group action or a finite natural density tensor does not create a native higher-chain or categorical receiver map.",
            "Finite-ancilla expectation factorization does not supply completed solid tensor/limit exchange or effective perfectoid descent.",
        ],
        "new_standing_grammar_requests": [],
        "next_exact_obligations": {
            "classical-hodge": scope["clients"]["classical-hodge"]["reopening_conditions"],
            "categorical-kahler": scope["clients"]["categorical-kahler"]["reopening_conditions"],
            "discrete-lie": scope["clients"]["discrete-lie"]["reopening_conditions"],
            "condensed-perfectoid": scope["clients"]["condensed-perfectoid"]["reopening_conditions"],
        },
        "unchanged_clients": ["categorical-kahler", "condensed-perfectoid"],
        "nearby_source_or_guard_advances": ["classical-hodge", "discrete-lie"],
        "hard_gate_discharges": 0, "deep_attacks_triggered": 0,
    })
    artifact_refs = [ref(path) for path in sorted(out.rglob("*")) if path.is_file()]
    artifact_refs += [ref(Path(__file__).resolve()), scope_ref, *receipts, synthesis]
    manifest = {
        "schema": "HaloRunManifest-v1", "campaign": "Theory363", "run_id": out.name,
        "role": "fresh conditioned four-client sentinel", "authority": "advisory; root is sole promotion authority",
        "root_adjudication_required": True, "created_utc": datetime.now(timezone.utc).isoformat(),
        "blind": ref("campaign-code/theory363/blind/freeze-manifest.json"), "conditioned": run_ref,
        "mathematical_scope_advisory": scope_ref, "clients": receipts, "cross_client_synthesis": synthesis,
        "bounds": run["bounds"], "native_inventory_and_callable_identities_unchanged": True,
        "new_exact_standing_output_declarations": 0, "deep_attacks_triggered": 0,
        "hard_discharges": 0, "standing_specifications_mutated": False,
        "local_geometry_is_distinct_from_standing_hodge_receiver": True,
        "source_query_visibility_changed": "The actual conditioned Source query is retained on the separate nonexecutable SourceCard branch; source cardinality is not a theorem or native producer.",
        "artifact_refs": artifact_refs, "automatic_promotions": 0,
    }
    manifest_ref = write(HALO / "manifest.json", manifest)
    validation = {
        "schema": "Theory363ConditionedAdvisoryValidation-v1", "manifest": manifest_ref,
        "all_artifact_refs_match": all(ref(row["path"]) == row for row in artifact_refs),
        "client_count": len(receipts), "hard_gate_count": run["bounds"]["hard_gates"],
        "global_target_count": run["bounds"]["global_targets"],
        "hard_discharges": 0, "native_constructor_calls": 0, "checker_calls": 0,
        "standing_specs_changed": False, "automatic_promotions": 0,
    }
    if not validation["all_artifact_refs_match"] or len(receipts) != 4:
        raise ValueError("advisory artifact validation failed")
    write(OWNER / "validation-v1.json", validation)
    print(json.dumps({"manifest": manifest_ref, "clients": len(receipts), "validation": "PASS",
                      "standing_hard_discharges": 0, "root_adjudication_required": True}, sort_keys=True), flush=True)


if __name__ == "__main__":
    main()
