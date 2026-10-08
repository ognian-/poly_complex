#!/usr/bin/env python3
"""Append final advisory packet and complete fresh blind freeze."""
from datetime import datetime, timezone
from hashlib import sha1, sha256
import json
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent
BASELINE = "045a79f11a5de10629a403546ed8ba54b96fc17d"


def sha(path):
    return sha256(path.read_bytes()).hexdigest()


def ref(path):
    return {"path": str(path.relative_to(ROOT)), "sha256": sha(path), "bytes": path.stat().st_size}


def write(name, value):
    path = OUT / name
    path.write_text(json.dumps(value, indent=2, sort_keys=True, allow_nan=False) + "\n")
    return ref(path)


def main():
    v1 = json.loads((OUT / "freeze-manifest.json").read_text())
    sentinels = json.loads((OUT / "sentinels.json").read_text())
    hostile = json.loads((OUT / "raw/relabeled-source-card-hostile.json").read_text())
    pins = json.loads((OUT / "raw/backend-pins.json").read_text())["pins"]
    tree_raw = subprocess.run(["git", "ls-tree", "-rz", BASELINE], cwd=ROOT, capture_output=True, check=True).stdout
    baseline_blobs = {}
    for entry in tree_raw.split(b"\0"):
        if entry:
            metadata, name = entry.split(b"\t", 1)
            baseline_blobs[name.decode()] = metadata.split()[2].decode()
    changed = []
    untracked = []
    bad_pins = []
    external_pins = []
    for name, expected in pins.items():
        path = ROOT / name
        raw = path.read_bytes()
        if sha256(raw).hexdigest() != expected:
            bad_pins.append(name)
        blob = sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest()
        if not path.resolve().is_relative_to(ROOT):
            external_pins.append({"path": name, "sha256": expected, "bytes": len(raw)})
        elif name not in baseline_blobs:
            untracked.append(name)
        elif blob != baseline_blobs[name]:
            changed.append(name)
    if bad_pins or changed or untracked:
        raise RuntimeError(repr({"bad_pins": bad_pins, "changed_from_baseline": changed, "untracked_pins": untracked}))
    results = v1["outputs"]
    declarations = []
    for row in results:
        raw = json.loads((ROOT / row["receipt"]["path"]).read_text())
        for match in raw["grammar"]["matches"]:
            d = match["declaration"]
            declarations.append({"obligation_id": row["obligation_id"], "id": d["id"], "name": d["name"],
                                 "input_sorts": d.get("input_sorts", []), "output_sort": d["output_sort"],
                                 "status": d.get("status"), "residual": d.get("residual"), "source": match["source"],
                                 "current_native_binding": False,
                                 "guard_digest": sha256(json.dumps(d.get("guards", d.get("guard")), sort_keys=True).encode()).hexdigest()})
    validation = {"schema": "Theory360BlindValidation-v1", "baseline_commit": BASELINE,
                  "backend_pin_count": len(pins), "repository_pin_count": len(pins) - len(external_pins),
                  "all_repository_backend_pins_match_baseline_blobs": True,
                  "external_source_pins": external_pins,
                  "external_source_pins_semantically_read": False,
                  "all_backend_pins_match_current_sha256": True,
                  "current_inventory": {"rules": v1["bounds"]["registered_rules_scanned"],
                                        "interfaces": v1["bounds"]["registered_interfaces_scanned"]},
                  "target_receipts": len(results), "all_target_receipt_hashes_valid": all(
                      sha(ROOT / r["receipt"]["path"]) == r["receipt"]["sha256"] for r in results),
                  "hard_gate_count": sum(r["kind"] == "hard-gate" for r in results),
                  "global_target_count": sum(r["kind"] == "global-target" for r in results),
                  "all_target_native_rule_interface_counts_zero": all(r["native_rule_count"] == r["native_interface_count"] == 0 for r in results),
                  "declaration_only_count": len(declarations), "client_guard_and_residual_digests_preserved": all(
                      c["residual_before_sha256"] == c["residual_after_sha256"] for c in sentinels["clients"]),
                  "source_text_index_materialized": v1["source_materialized"],
                  "hostile_checker_calls": hostile["result"]["checker_calls"],
                  "hostile_attempt_rejected": hostile["result"]["attempts"][0]["status"] == "rejected",
                  "hostile_certificate_absent": hostile["result"]["certificate"] is None,
                  "automatic_promotions": 0, "authoritative_edits": []}
    if not all(validation[k] for k in ["all_target_receipt_hashes_valid", "all_target_native_rule_interface_counts_zero",
                                      "client_guard_and_residual_digests_preserved", "hostile_attempt_rejected", "hostile_certificate_absent"]):
        raise RuntimeError("receipt validation failed")
    validation_ref = write("validation.json", validation)
    packet = {"schema": "Theory360BlindAdvisoryPacket-v1", "baseline_commit": BASELINE,
              "role": "Fresh blind all-four sentinel, exact signature skeptic and bounded encoding attacker",
              "blind_inputs": {"client_manifest": "benchmark-clients/manifest-v31.json",
                               "config": "theory359-search-current-v3.json", "backend": "theory359_live_search_current_v2",
                               "supplied_native_inputs": [], "catalogue": False, "new_corpus_semantically_consumed": False,
                               "external_source_dependency_bytes_hash_checked": len(external_pins),
                               "external_source_dependency_reading_scope": "Inherited baseline dependency hash verification only; no semantic source reading or text retrieval.",
                               "Theory360_frontier_consumed": False, "historical_blind_receipts_reused": False},
              "inventory": {"rules": 406, "interfaces": 418, "grammar_declarations": 45712, "backend_pins": len(pins)},
              "conclusion": "All fifteen hard gates and four global targets have no exact registered native producer; their v31 guards and residuals are unchanged.",
              "authority": "advisory exact computational evidence; no claim of mathematical impossibility, proof, or automatic promotion",
              "hypotheses": [
                  {"id": "H1-exact-producer-gap", "statement": "Under the frozen current native inventory, the nineteen literal target output sorts have no rule or interface producer.",
                   "authority": "exact computational inventory", "falsifier": "Exhibit a matching output signature in the frozen 406-rule/418-interface inventory, or a receipt inconsistency.",
                   "reopening": "A reviewed current native producer with one of the exact target sorts and guarded literal inputs."},
                  {"id": "H2-declaration-binding-gap", "statement": "Eight historical grammar declarations address six hard-gate sorts, but declaration matching admits no current native binding.",
                   "authority": "exact declaration lookup", "falsifier": "An admitted current native interface supplies the same target under all declared receiver guards.",
                   "reopening": "Supply the declared native objects and prove the receiver-local comparison, then review a current executable contract."},
                  {"id": "H3-relabeled-source-card", "statement": "The single synthetic source card relabeled as ActualAlignedStarFlowInput359 binds by its claimed raw sort but fails the exact native packet-field guard.",
                   "authority": "one bounded exact hostile computation", "falsifier": "This exact input and frozen one-step goal receive a non-null adequate certificate under the pinned receiver.",
                   "reopening": "Correct native literal operands or a reviewed schema/receiver change; this one hostile does not classify all ports."}],
              "guards": {"per_client": [{"client_id": c["client_id"], "spec_ref": c["spec_ref"],
                                           "guards_sha256": c["guards_sha256"], "residuals_sha256": c["residual_before_sha256"]}
                                          for c in sentinels["clients"]],
                         "operating": ["automatic_promotions=0", "source cards remain advisory and noncomposable",
                                       "no inferred raw inputs", "literal claimed sort is not payload validity",
                                       "historical semantic_executable flags do not admit current constructors",
                                       "native source/target carrier, coefficients, branch, domain, orientation, grading, variance, effectivity and functoriality must be retained where applicable"]},
              "declaration_only_signatures": declarations,
              "residuals": {"before": "v31 missing-native-output ASTs; see frozen specifications and sentinels.json",
                            "after": "Identical digests; no obligation discharged, split, or silently narrowed.",
                            "source_cast_hostile": "no-certificate; exact attempt rejected: literal native star packet fields"},
              "bounded_conclusions": {"classical_hodge": "three hard gates plus global target unchanged-open",
                                      "categorical_kahler": "four hard gates plus global target unchanged-open",
                                      "discrete_lie": "four hard gates plus global target unchanged-open",
                                      "condensed_perfectoid": "four hard gates plus global target unchanged-open"},
              "budget": {"exact_target_sorts": 19, "interface_limit_per_sort": 64, "grammar_limit_per_sort": 16,
                         "complete_native_signatures_scanned": True, "given_objects_for_targets": 0,
                         "rules": 406, "interfaces": 418, "grammar_rows": 45712,
                         "registry_schema_hostiles": 4, "translation_hostiles": 3,
                         "relabelled_source_card_receiver_hostiles": 1,
                         "positive_constructor_replays": 0, "native_constructor_calls": 1,
                         "hostile_max_steps": 1, "hostile_max_nodes": 1, "hostile_max_candidates": 1,
                         "hostile_checker_budget": 1, "actual_checker_calls": 1,
                         "source_text_queries": 0, "deep_attacks": 0},
              "provenance": {"opening_freeze": ref(OUT / "opening-freeze.json"), "exact_output_freeze": ref(OUT / "freeze-manifest.json"),
                             "native_inventory": ref(OUT / "raw/native-inventory.json"), "backend_pins": ref(OUT / "raw/backend-pins.json"),
                             "hostile": ref(OUT / "raw/relabeled-source-card-hostile.json"), "validation": validation_ref},
              "reopening_conditions": ["New reviewed native output matching an exact standing obligation or global target",
                                       "A matching source theorem with all hypotheses followed by manual receiver-local reconstruction",
                                       "Strict residual reduction, exact hostile obstruction, changed native guard, or changed dependency closure",
                                       "Changed grammar/signature schema reopens this bounded absence only within its new pins and explicit budget"],
              "automatic_promotions": 0, "authoritative_edits": [],
              "frozen_utc": datetime.now(timezone.utc).isoformat()}
    packet_ref = write("advisory-packet.json", packet)
    artifacts = [ref(p) for p in sorted(OUT.rglob("*")) if p.is_file() and p.name != "freeze-manifest-v2.json"]
    v2 = {"schema": "Theory360BlindFreezeManifest-v2", "baseline_commit": BASELINE,
          "previous_freeze": ref(OUT / "freeze-manifest.json"), "advisory_packet": packet_ref,
          "validation": validation_ref, "artifact_refs": artifacts,
          "frozen_utc": datetime.now(timezone.utc).isoformat(), "blind_stage_complete": True,
          "backend": "theory359_live_search_current_v2", "config_ref": ref(ROOT / "theory359-search-current-v3.json"),
          "inventory_counts": {"rules": 406, "interfaces": 418, "grammar_declarations": 45712},
          "target_count": 19, "hard_gate_count": 15, "global_target_count": 4,
          "native_constructor_calls": 1, "positive_constructor_replays": 0, "automatic_promotions": 0,
          "atlas_mutated": False, "source_text_index_materialized": False,
          "literature_conditioning_may_begin": True}
    freeze_ref = write("freeze-manifest-v2.json", v2)
    print(json.dumps({"freeze": freeze_ref, "packet": packet_ref, "validation": validation_ref,
                      "declaration_only_signatures": len(declarations), "backend_pins_verified": len(pins)}, sort_keys=True))


if __name__ == "__main__":
    main()
