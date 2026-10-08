#!/usr/bin/env python3
"""Fresh bounded benchmark sentinel; owned advisory directory only."""
from dataclasses import asdict
from datetime import datetime, timezone
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import time

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent
BASELINE = "045a79f11a5de10629a403546ed8ba54b96fc17d"
CONFIG = "theory359-search-current-v3.json"


def digest(value):
    return sha256(json.dumps(value, sort_keys=True, separators=(",", ":"), allow_nan=False).encode()).hexdigest()


def write(path, data):
    path = OUT / path
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, sort_keys=True, allow_nan=False) + "\n")
    return {"path": str(path.relative_to(ROOT)), "sha256": sha256(path.read_bytes()).hexdigest(), "bytes": path.stat().st_size}


def ref(path):
    path = ROOT / path
    return {"path": str(path.relative_to(ROOT)), "sha256": sha256(path.read_bytes()).hexdigest(), "bytes": path.stat().st_size}


def main():
    import theory359_search_v2 as operator
    from theory253_global_index import grammar_chain
    from theory359_live_search_current_v2 import AtlasObjectBoundSearch
    from theory261_search import ObjectRegistry

    started = datetime.now(timezone.utc).isoformat()
    config, config_ref = operator.cli.load_config(ROOT / CONFIG)
    clients_manifest = json.loads((ROOT / "benchmark-clients/manifest.json").read_text())
    clients = [json.loads((ROOT / r["path"]).read_text()) for r in clients_manifest["clients"]]
    core = ["AGENTS.md", "benchmark-halo-protocol.md", "SETUP.md", CONFIG,
            "benchmark-clients/manifest.json", "benchmark-clients/manifest-v31.json",
            "apoly/theory359_search_v2.py", "campaign-code/theory358/run-python.sh"]
    core += list(config["data"].values()) + [r["path"] for r in clients_manifest["clients"]]
    core_refs = [ref(p) for p in core]
    mismatches = []
    for p in core:
        base = subprocess.run(["git", "show", BASELINE + ":" + p], cwd=ROOT, capture_output=True, check=True).stdout
        if sha256(base).hexdigest() != ref(p)["sha256"]:
            mismatches.append(p)
    if mismatches:
        raise RuntimeError("baseline core changed: " + repr(mismatches))
    write("opening-freeze.json", {
        "schema": "Theory360BlindOpeningFreeze-v1", "baseline_commit": BASELINE,
        "started_utc": started, "core_refs": core_refs, "core_current_bytes_equal_baseline": True,
        "blindness": "No Theory360 frontier, goal, new source, or historical blind execution consumed.",
        "given": [], "use_catalogue": False, "automatic_promotions": 0,
        "budget": {"target_sorts": 19, "interface_limit_per_sort": 64,
                   "grammar_limit_per_sort": 16, "native_constructor_calls": 0}})
    print("Opening freeze written; creating exact pinned backend.", flush=True)
    t0 = time.monotonic()
    live = AtlasObjectBoundSearch(given=[], use_catalogue=False, config=config["data"])
    try:
        live.verify()
        rules = [{"name": r.name, "input_sorts": list(r.inputs), "output_sort": r.output,
                  "contract_id": r.contract_id} for r in live.native._rules.values()]
        interfaces = [{"name": s.name, "input_sorts": list(s.input_types), "output_sort": s.output_type,
                       "templates": list(s.templates), "question_patterns": list(s.question_patterns)}
                      for s in live.native._interfaces.values()]
        inventory_ref = write("raw/native-inventory.json", {
            "schema": "Theory360BlindNativeInventory-v1", "rules": rules, "interfaces": interfaces,
            "rule_count": len(rules), "interface_count": len(interfaces),
            "raw_sorts": sorted(live.native.registry.raw_types),
            "rules_digest": live.native._rules_digest, "registry_digest": live.native.registry.digest,
            "source_materialized": live.source_materialized,
            "automatic_promotions": 0})
        pins_ref = write("raw/backend-pins.json", {"pins": dict(live._pins), "count": len(live._pins)})
        print(f"Backend ready in {time.monotonic()-t0:.3f}s: {len(rules)} rules, {len(interfaces)} interfaces.", flush=True)
        rows, handles = grammar_chain(ROOT, config["data"]["grammar"])
        print(f"Exact grammar materialized: {len(rows)} declarations.", flush=True)
        results = []
        sentinels = []
        for client in clients:
            residual_digest = digest(client["normalized_residuals"])
            guard_digest = digest(client["type_guards"])
            selected = [(o["id"], o["expected_type"], "hard-gate") for o in client["hard_obligations"]]
            selected.append((client["client_id"] + ":global-target", client["target_interface"], "global-target"))
            client_results = []
            for obligation_id, output_sort, kind in selected:
                discovered = live.interfaces(output_sort, limit=64)
                declarations = [{"declaration": r, "source": asdict(handles[r["id"]]),
                                 "declared_arity_matches_inputs": r.get("arity") == len(r.get("input_sorts", [])) if "arity" in r else None,
                                 "execution_binding_admitted_by_this_command": False}
                                for r in rows if r.get("output_sort") == output_sort]
                matching_rules = [r for r in rules if r["output_sort"] == output_sort]
                packet = {"schema": "Theory360BlindExactOutputReceipt-v1", "client_id": client["client_id"],
                          "obligation_id": obligation_id, "kind": kind, "output_sort": output_sort,
                          "configuration": config_ref, "backend": config["backend"],
                          "given": [], "use_catalogue": False, "interface_discovery": discovered,
                          "matching_native_rules": matching_rules,
                          "grammar": {"matches": declarations[:16], "matched_before_cap": len(declarations),
                                      "limit": 16, "all_matched_ids": [m["declaration"]["id"] for m in declarations]},
                          "signature_reachability": {"seed_sorts": [], "reachable_sorts": [],
                                                     "all_native_rules_have_positive_arity": all(r["input_sorts"] for r in rules),
                                                     "unreachable_from_empty_input": True,
                                                     "scope": "No producer added, no inference, no source casting, exact registered signatures only."},
                          "guards_sha256": guard_digest, "residuals_sha256": residual_digest,
                          "checker_calls": 0, "automatic_promotions": 0, "atlas_mutated": False}
                receipt = write("raw/" + obligation_id.replace(":", "--") + ".json", packet)
                summary = {"obligation_id": obligation_id, "output_sort": output_sort, "kind": kind,
                           "native_interface_count": len(discovered["matched_interfaces"]),
                           "native_rule_count": len(matching_rules), "grammar_count": len(declarations),
                           "supplied_request_count": len(discovered["requests"]), "receipt": receipt,
                           "conclusion": "no exact native producer and no route from empty input" if not matching_rules and not discovered["matched_interfaces"] else "exact signature candidate; supplied native input and receiver-local proof still required"}
                results.append(summary)
                client_results.append(summary)
            sentinels.append({"schema": "SentinelDelta-v1", "client_id": client["client_id"],
                              "spec_version": client["spec_version"], "spec_ref": ref(next(r["path"] for r in clients_manifest["clients"] if r["client_id"] == client["client_id"])),
                              "baseline_digest": client["digest"], "guards_sha256": guard_digest,
                              "residual_before_sha256": residual_digest, "residual_after_sha256": residual_digest,
                              "changed_typed_inputs": [], "blind_results": client_results,
                              "conditioned_result": "not run; fresh blind stage only",
                              "bounded_conclusion": "No hard-gate discharge under pinned native signatures, current grammar and empty supplied inputs.",
                              "reopening_condition": client["reopening_policy"],
                              "automatic_promotions": 0})
            print(f"Frozen {client['client_id']}: {len(client_results)-1} gates plus global target.", flush=True)
        # Hostile objects are synthetic encoding controls, never purported mathematics.
        hostile_rows = []
        raw_sort = "ActualAlignedStarFlowInput359"
        for case, supplied in [
            ("source-card-cannot-be-raw-object", [{"id": "synthetic-source-card", "type": "SourceCard", "value": {"authority": "source-scoped", "text": "No theorem or construction supplied."}}]),
            ("intermediate-certificate-cannot-be-raw-object", [{"id": "synthetic-certificate", "type": "ActualAlignedStarFlowConstruction359", "value": {"accepted": True}}]),
            ("extra-authority-field-cannot-upgrade-object", [{"id": "synthetic-authority", "type": raw_sort, "value": {}, "authority": "proved"}]),
            ("stale-digest-rejected", [{"id": "synthetic-stale", "type": raw_sort, "value": {}, "digest": "0" * 64}])]:
            try:
                ObjectRegistry(supplied, extra_raw_types=live.native.registry.raw_types)
                result = {"status": "unexpectedly-admitted"}
            except ValueError as error:
                result = {"status": "rejected", "reason": str(error)}
            hostile_rows.append({"case": case, "supplied": supplied, "result": result, "checker_calls": 0})
        for case, request in [
            ("named-source-is-not-inferred-input", {"interface": "actual-aligned-star-flow", "inputs": ["synthetic-source-card"]}),
            ("global-target-is-not-interface-cast", {"interface": "GlobalAlgebraicCycleRealization", "inputs": []}),
            ("structured-request-schema-cast", {"interface": "actual-aligned-star-flow", "inputs": [], "authority": "proved"})]:
            hostile_rows.append({"case": case, "request": request, "result": live.native.translate(request), "checker_calls": 0})
        hostile_ref = write("raw/casting-hostiles.json", {"schema": "Theory360BlindCastingHostiles-v1", "cases": hostile_rows,
                                                         "synthetic_encoding_controls_only": True,
                                                         "native_constructor_calls": 0, "automatic_promotions": 0})
        sentinel_ref = write("sentinels.json", {"schema": "Theory360BlindFourClientSentinels-v1", "clients": sentinels})
        live.verify()
        closing = {"schema": "Theory360BlindFreezeManifest-v1", "baseline_commit": BASELINE,
                   "campaign": "Theory360", "role": "fresh blind sentinel; all four standing clients",
                   "started_utc": started, "frozen_utc": datetime.now(timezone.utc).isoformat(),
                   "config_ref": ref(CONFIG), "core_refs": core_refs,
                   "inventory": inventory_ref, "backend_pin_manifest": pins_ref,
                   "sentinels": sentinel_ref, "hostiles": hostile_ref, "outputs": results,
                   "bounds": {"target_sorts": len(results), "hard_gates": 15, "global_targets": 4,
                              "interface_limit_per_sort": 64, "grammar_limit_per_sort": 16,
                              "registered_rules_scanned": len(rules), "registered_interfaces_scanned": len(interfaces),
                              "grammar_declarations_scanned": len(rows), "given_objects": 0,
                              "use_catalogue": False, "native_constructor_calls": 0,
                              "casting_hostiles": len(hostile_rows), "checker_calls": 0},
                   "source_materialized": live.source_materialized,
                   "all_target_exact_producers_absent": all(r["native_rule_count"] == 0 and r["native_interface_count"] == 0 for r in results),
                   "all_exact_grammar_outputs_absent": all(r["grammar_count"] == 0 for r in results),
                   "authority": "advisory exact computational sentinel; no mathematical impossibility claim",
                   "automatic_promotions": 0, "atlas_mutated": False}
        write("freeze-manifest.json", closing)
        print(json.dumps({"frozen": True, "outputs": len(results), "rules": len(rules), "interfaces": len(interfaces),
                          "grammar": len(rows), "all_target_exact_producers_absent": closing["all_target_exact_producers_absent"],
                          "all_exact_grammar_outputs_absent": closing["all_exact_grammar_outputs_absent"],
                          "source_materialized": live.source_materialized}, sort_keys=True), flush=True)
    finally:
        live.close()


if __name__ == "__main__":
    main()
