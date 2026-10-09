#!/usr/bin/env python3
"""Validate complete blind outputs and freeze the final advisory packet."""
from datetime import datetime, timezone
from hashlib import sha256
import json
from pathlib import Path

from run_blind import BASELINE, ROOT, OUT, baseline_blobs, digest, pin_validation, ref, write


def read(path):
    return json.loads((OUT / path).read_text())


def main():
    run = read("run-manifest.json")
    opening = read("opening-freeze.json")
    clients = read("sentinels.json")["clients"]
    pins = read("raw/backend-pins.json")
    inventory = read("raw/native-inventory.json")
    declarations = read("raw/declaration-only-signatures.json")["matches"]
    hostile = read("raw/relabeled-source-card-hostile.json")
    schema_hostiles = read("raw/casting-hostiles.json")["cases"]
    checked_pins = pin_validation(pins["pins"], baseline_blobs())
    snapshot = read("raw/native-code-snapshots.json")
    if snapshot["verified_dependency_refs"] != checked_pins:
        raise ValueError("changed compact dependency references")
    outputs = run["outputs"]
    if len(outputs) != 19 or sum(o["kind"] == "hard-gate" for o in outputs) != 15:
        raise ValueError("incomplete client target coverage")
    if len(clients) != 4 or len({c["client_id"] for c in clients}) != 4:
        raise ValueError("incomplete client coverage")
    for output in outputs:
        if ref(ROOT / output["receipt"]["path"]) != output["receipt"]:
            raise ValueError("changed output receipt")
    frozen_copies = opening["core_copies"] + read("raw/native-code-snapshots.json")["copies"]
    for row in frozen_copies:
        source, frozen = row["source"], row["frozen"]
        if ref(source["path"]) != source or ref(frozen["path"]) != frozen or source["sha256"] != frozen["sha256"]:
            raise ValueError("changed frozen source copy")
    for client in clients:
        spec = json.loads((ROOT / client["spec_ref"]["path"]).read_text())
        if ref(client["spec_ref"]["path"]) != client["spec_ref"] or digest(spec["type_guards"]) != client["guards_sha256"]:
            raise ValueError("changed client guard/spec")
        if digest(spec["normalized_residuals"]) != client["residual_before_sha256"] or client["residual_before_sha256"] != client["residual_after_sha256"]:
            raise ValueError("changed standing residual")
    validation = {
        "schema": "Theory363BlindValidation-v1", "baseline_commit": BASELINE,
        "repository_backend_pins_equal_baseline": True, "all_current_dependency_hashes_valid": True,
        "backend_pin_count": len(checked_pins), "external_pin_count": sum(p["external"] for p in checked_pins),
        "external_source_dependencies_semantically_read": False, "all_frozen_copies_match": True,
        "frozen_core_copy_count": len(opening["core_copies"]),
        "frozen_native_code_copy_count": len(frozen_copies) - len(opening["core_copies"]),
        "compact_dependency_refs_match_verified_baseline": True,
        "native_snapshot_strategy": snapshot["storage_strategy"],
        "all_receipt_hashes_valid": True, "four_clients_covered": True,
        "hard_obligations_covered": 15, "global_targets_covered": 4,
        "guards_and_residuals_preserved": True,
        "all_target_exact_producers_absent": run["all_target_exact_producers_absent"],
        "all_targets_unreachable_from_empty_input": run["all_targets_unreachable_from_empty_input"],
        "declaration_only_matches": len(declarations),
        "schema_hostile_rejection_count": sum(r["result"]["status"] == "rejected" for r in schema_hostiles[:4]),
        "translation_hostiles": [r["result"]["status"] for r in schema_hostiles[4:]],
        "relabel_source_card_checker_calls": hostile["result"]["checker_calls"],
        "relabel_source_card_attempt_rejected": hostile["result"]["attempts"][0]["status"] == "rejected",
        "relabel_source_card_certificate_absent": hostile["result"]["certificate"] is None,
        "source_text_index_materialized": run["source_materialized"],
        "automatic_promotions": 0, "authoritative_edits": []}
    if not all(validation[k] for k in ["all_target_exact_producers_absent", "all_targets_unreachable_from_empty_input",
                                      "relabel_source_card_attempt_rejected", "relabel_source_card_certificate_absent"]):
        raise ValueError("unexpected live result requires review before no-change packet")
    validation_ref = write("validation.json", validation)
    decl_briefs = []
    for row in declarations:
        d = row["declaration"]
        decl_briefs.append({"obligation_id": row["obligation_id"], "declaration_id": d["id"],
            "input_sorts": d.get("input_sorts", []), "output_sort": d["output_sort"],
            "status": d.get("status"), "source": row["source"], "residual": d.get("residual"),
            "guard_digest": digest(d.get("guards", d.get("guard"))), "current_native_binding_admitted": False})
    packet = {
        "schema": "Theory363BlindAdvisoryPacket-v1", "campaign": "Theory363", "baseline_commit": BASELINE,
        "role": "fresh blind all-four benchmark sentinel, exact signature skeptic and bounded encoding attacker",
        "blind_inputs": {"backend": run["backend"], "configuration": run["configuration"], "manual": run["manual"],
            "client_registry_version": 31, "given": [], "use_catalogue": False,
            "Theory363_frontier_or_proposals_consumed": False, "Theory362_mathematics_semantically_consumed": False,
            "corpus_semantically_consumed": False,
            "external_source_dependency_hash_verification_only": validation["external_pin_count"],
            "historical_blind_results_read_or_reused": False, "historical_code_consulted": opening["blindness"]["historical_blind_code_consulted"]},
        "inventory": {"rules": inventory["rule_count"], "interfaces": inventory["interface_count"],
                      "grammar_declarations": run["bounds"]["grammar_declarations_scanned"], "backend_pins": len(checked_pins)},
        "conclusion": "All fifteen hard obligations and four global targets have no exact current native rule/interface producer; all four standing client guards and residuals are unchanged.",
        "authority": "advisory exact computational evidence; manual receiver-local adjudication remains the promotion boundary",
        "hypotheses": [
            {"id": "T363.BLIND.exact-producer-gap", "statement": "None of the nineteen literal target output sorts has a producer in the frozen current native inventory.",
             "authority": "exact computational signature scan", "falsifier": "Exhibit an exact matching output signature in this frozen full inventory, or a receipt inconsistency.",
             "reopening": "A reviewed current native output of the exact named sort, with supplied guarded literal operands."},
            {"id": "T363.BLIND.declaration-binding-gap", "statement": f"{len(declarations)} historical grammar declarations match standing target sorts; these lookup receipts do not admit executable current bindings.",
             "authority": "exact grammar lookup", "falsifier": "Exhibit a current admitted native binding under every declared guard.",
             "reopening": "Native producers plus the receiver-local comparison required by the standing discharge test."},
            {"id": "T363.BLIND.source-card-payload-boundary", "statement": "One synthetic source card relabeled as ActualRootCurveGraphCycleInput361 organizes an interface request by sort and is rejected by one exact literal361 receiver call.",
             "authority": "one bounded hostile exact computation", "falsifier": "This exact frozen payload/plan produces an adequate certificate under this receiver.",
             "reopening": "Correct native literal operands or a reviewed schema/receiver change; this one hostile does not classify other ports."}],
        "client_receipts": [{"client_id": c["client_id"], "change_class": c["change_class"], "typed_deep_trigger": False,
            "spec_ref": c["spec_ref"], "guards_sha256": c["guards_sha256"],
            "residual_before_sha256": c["residual_before_sha256"], "residual_after_sha256": c["residual_after_sha256"],
            "hard_obligation_count": sum(o["kind"] == "hard-gate" for o in c["blind_results"]),
            "global_target_count": 1, "proof_forest": json.loads((ROOT / c["spec_ref"]["path"]).read_text())["proof_forest"],
            "bounded_conclusion": c["bounded_conclusion"], "reopening_condition": c["reopening_condition"]} for c in clients],
        "guards": ["automatic_promotions=0", "source cards remain source-scoped and noncomposable",
                   "no inferred raw inputs", "claimed raw type does not establish payload validity",
                   "grammar declaration does not establish current native executability",
                   "coefficient/domain/branch/orientation/grading/variance/effectivity/functoriality/native receiver guards retained where applicable"],
        "declaration_only_signatures": decl_briefs,
        "hostile_receipt": run["relabel_hostile"],
        "hostile_residual": {"certificate": None, "attempt_status": hostile["result"]["attempts"][0]["status"],
                             "receiver_error": hostile["result"]["events"][0]["result"]["value"]["reason"]},
        "bounds": run["bounds"], "target_output_results": outputs,
        "nonclaims": ["no mathematical impossibility", "no discharge of any standing obligation",
                      "no positive constructor replay", "no corpus or upcoming frontier conditioning",
                      "no uniform payload-schema theorem from one malformed input"],
        "provenance": {"opening": ref(OUT / "opening-freeze.json"), "run": ref(OUT / "run-manifest.json"),
                       "inventory": run["inventory"], "backend_pins": run["backend_pins"], "grammar_pins": run["grammar_pins"],
                       "native_code_snapshots": run["native_code_snapshots"], "sentinels": run["sentinels"], "validation": validation_ref},
        "reopening_conditions": ["New exact native producer/guarded receiver matches a named standing target",
            "Strict residual reduction or receiver-local exact obstruction", "Matching source theorem with all hypotheses retained, followed by local reconstruction",
            "Changed dependency, grammar/signature schema, visible input slice or search budget"],
        "automatic_promotions": 0, "authoritative_edits": [], "frozen_utc": datetime.now(timezone.utc).isoformat()}
    packet_ref = write("advisory-packet.json", packet)
    artifact_refs = [ref(p) for p in sorted(OUT.rglob("*")) if p.is_file() and p.name != "freeze-manifest.json"
                     and "__pycache__" not in p.parts and p.suffix != ".pyc"]
    freeze_ref = write("freeze-manifest.json", {
        "schema": "Theory363BlindFreezeManifest-v1", "campaign": "Theory363", "baseline_commit": BASELINE,
        "backend": run["backend"], "configuration": run["configuration"], "manual": run["manual"],
        "advisory_packet": packet_ref, "validation": validation_ref, "artifact_refs": artifact_refs,
        "blind_stage_complete": True, "literature_conditioning_may_begin": True,
        "inventory": packet["inventory"], "bounds": run["bounds"],
        "automatic_promotions": 0, "atlas_mutated": False,
        "source_text_index_materialized": run["source_materialized"], "frozen_utc": datetime.now(timezone.utc).isoformat()})
    print(json.dumps({"freeze": freeze_ref, "advisory": packet_ref, "validation": validation_ref,
                     "inventory": packet["inventory"], "declaration_only": len(declarations)}, sort_keys=True))


if __name__ == "__main__":
    main()
