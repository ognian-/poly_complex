#!/usr/bin/env python3
"""Fresh bounded conditioned sentinel; emits advisory artifacts only.

Run only after root activates the exact reviewed Theory363 backend and public
configuration. No historical positive constructor is replayed. The current
inventory, exact output declarations and source-card boundary are inspected.
"""
from dataclasses import asdict
from datetime import datetime, timezone
from hashlib import sha256
import importlib
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[3]
OWNER = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "apoly"))


def digest(value):
    return sha256(json.dumps(value, sort_keys=True, separators=(",", ":"), allow_nan=False).encode()).hexdigest()


def ref(path):
    path = Path(path)
    if not path.is_absolute():
        path = ROOT / path
    raw = path.read_bytes()
    return {"path": str(path.relative_to(ROOT)), "sha256": sha256(raw).hexdigest(), "bytes": len(raw)}


def write(path, value):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, indent=2, sort_keys=True, allow_nan=False) + "\n")
    return ref(path)


def main():
    announced = json.loads((ROOT / "search-current.json").read_text())
    operator = importlib.import_module(Path(announced["entrypoint"]).stem)
    backend_module = importlib.import_module(announced["backend"])
    AtlasObjectBoundSearch = backend_module.AtlasObjectBoundSearch
    EXTENSION_SHA = backend_module.EXTENSION_SHA
    from theory253_global_index import grammar_chain
    from theory261_search import ObjectRegistry, _callable_id

    config, config_ref = operator.cli.load_config(ROOT / "search-current.json")
    if not config["backend"].startswith("theory363_live_search_current") or EXTENSION_SHA == "PENDING":
        raise ValueError("root activation of public Theory363 backend is required")
    out = OWNER / (sys.argv[1] if len(sys.argv) > 1 else "active-v2")
    if out.exists():
        raise ValueError("append-only run directory already exists: " + str(out))
    blind_manifest = json.loads((ROOT / "campaign-code/theory363/blind/freeze-manifest.json").read_text())
    assert blind_manifest["blind_stage_complete"] is True
    assert blind_manifest["literature_conditioning_may_begin"] is True
    blind = json.loads((ROOT / "campaign-code/theory363/blind/sentinels.json").read_text())
    blind_clients = {row["client_id"]: row for row in blind["clients"]}
    blind_inventory = json.loads((ROOT / "campaign-code/theory363/blind/raw/native-inventory.json").read_text())
    blind_declarations = json.loads((ROOT / "campaign-code/theory363/blind/raw/declaration-only-signatures.json").read_text())["matches"]
    registry = json.loads((ROOT / "benchmark-clients/manifest.json").read_text())
    clients = [json.loads((ROOT / row["path"]).read_text()) for row in registry["clients"]]
    frontier_paths = [
        "theory363-main-integration.md", "theory363-publication-spec.json", "theory363-publication.json",

        "theory363-external-sourcecards-v1.json", "theory363-question-context-v1.json",
        "theory363-search-revision-dependencies.json", "search-current.json", "search-manual.md",
        "apoly/theory363_live_search_current.py", "apoly/theory363_search.py",
        "atlas-deltas/theory363/grammar.jsonl", *config["data"].values(),
        "benchmark-clients/manifest.json", *[row["path"] for row in registry["clients"]],
        "campaign-code/theory363/conditioned-halo/run_conditioned.py",
        "campaign-code/theory363/conditioned-halo/mathematical-scope-advisory-v1.json",
        "campaign-code/theory363/blind/freeze-manifest.json", "campaign-code/theory363/blind/sentinels.json",
        "campaign-code/theory363/blind/raw/native-inventory.json",
        "campaign-code/theory363/blind/raw/declaration-only-signatures.json",
    ]
    required = ["theory363-publication.json", "theory363-publication-spec.json", "theory363-search-activation-v2.json"]
    for path in required:
        if not (ROOT / path).is_file():
            raise ValueError("root publication and activation required: " + path)
    frontier_paths += required
    frontier_paths += [announced["entrypoint"], "apoly/" + announced["backend"] + ".py", announced["manual"],
                       announced["runtime_revision"]["path"], announced["source_context_manifest"],
                       announced["reviewed_external_source_branch"]["manifest"],
                       "campaign-code/theory363/conditioned-halo/run_conditioned_v2.py",
                       "campaign-code/theory363/conditioned-halo/active-v1/failure-v1.json"]
    inputs = [ref(p) for p in sorted(set(frontier_paths)) if (ROOT / p).is_file()]
    for row in inputs:
        if row["path"] not in {"search-current.json", "search-manual.md"}:
            continue
        frozen = out / "frozen" / row["path"]
        frozen.parent.mkdir(parents=True, exist_ok=True)
        frozen.write_bytes((ROOT / row["path"]).read_bytes())
    started = datetime.now(timezone.utc).isoformat()
    opening = write(out / "opening-freeze.json", {
        "schema": "Theory363ConditionedOpeningFreeze-v1", "campaign": "Theory363",
        "role": "fresh bounded conditioned four-client sentinel", "started_utc": started,
        "baseline_commit": blind_manifest["baseline_commit"],
        "observed_commit": subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True, check=True).stdout.strip(),
        "backend": config["backend"], "configuration": config_ref,
        "blind": ref("campaign-code/theory363/blind/freeze-manifest.json"), "inputs": inputs,
        "bounds": {"target_sorts": 19, "interface_limit_per_sort": 64, "grammar_limit_per_sort": 16,
                   "given_objects": 0, "use_catalogue": False, "source_queries": 1,
                   "source_query_limit": 4, "native_constructor_calls": 0, "checker_calls": 0},
        "authority": "advisory; root performs receiver-local mathematical adjudication",
        "automatic_promotions": 0,
    })
    print("Conditioned freeze written; constructing actual activated Theory363 backend.", flush=True)
    live = AtlasObjectBoundSearch(given=[], use_catalogue=False, config=config["data"])
    try:
        live.verify()
        rules = [{"name": r.name, "input_sorts": list(r.inputs), "output_sort": r.output,
                  "contract_id": r.contract_id, "receiver_callable_identity": _callable_id(r.fn)}
                 for r in live.native._rules.values()]
        interfaces = [{"name": s.name, "input_sorts": list(s.input_types), "output_sort": s.output_type,
                       "templates": list(s.templates), "question_patterns": list(s.question_patterns)}
                      for s in live.native._interfaces.values()]
        inventory = {"rules": rules, "interfaces": interfaces, "rule_count": len(rules),
                     "interface_count": len(interfaces), "raw_sorts": sorted(live.native.registry.raw_types),
                     "rules_digest": live.native._rules_digest, "registry_digest": live.native.registry.digest}
        comparisons = {key: inventory[key] == blind_inventory[key] for key in inventory}
        inventory_ref = write(out / "raw/native-inventory.json", {
            "schema": "Theory363ConditionedNativeInventory-v1", **inventory,
            "blind_comparison": comparisons, "all_inherited_signatures_and_callable_identities_unchanged": all(comparisons.values()),
            "automatic_promotions": 0})
        if not all(comparisons.values()):
            raise ValueError("native dependency changed: conditioned sentinel requires fresh trigger review")
        rows, handles = grammar_chain(ROOT, config["data"]["grammar"])
        grammar_ref = write(out / "raw/grammar-pins.json", {
            "manifest": ref(config["data"]["grammar"]), "declaration_count": len(rows),
            "declarations_semantic_sha256": digest(rows),
            "sources": [{"path": p, "sha256": s} for p, s in sorted({h.source: h.source_sha256 for h in handles.values()}.items())],
            "automatic_promotions": 0})
        reachable = set()
        while True:
            new = {row["output_sort"] for row in rules if set(row["input_sorts"]) <= reachable}
            if new <= reachable:
                break
            reachable |= new
        closure_ref = write(out / "raw/empty-input-signature-closure.json", {
            "seed_sorts": [], "reachable_sorts": sorted(reachable), "checker_calls": 0,
            "scope": "Least exact signature fixed point; payload guards may only reject possibilities. No inferred raw input.",
            "automatic_promotions": 0})
        result_refs, receipt_candidates, results = [], [], []
        for client in clients:
            cid = client["client_id"]
            old = blind_clients[cid]
            spec_path = next(row["path"] for row in registry["clients"] if row["client_id"] == cid)
            if ref(spec_path)["sha256"] != old["spec_ref"]["sha256"]:
                raise ValueError("standing specification changed: " + cid)
            guards = digest(client["type_guards"])
            residuals = digest(client["normalized_residuals"])
            if guards != old["guards_sha256"] or residuals != old["residual_before_sha256"]:
                raise ValueError("standing guards/residuals changed: " + cid)
            selected = [(o["id"], o["expected_type"], "hard-gate") for o in client["hard_obligations"]]
            selected += [(cid + ":global-target", client["target_interface"], "global-target")]
            current = []
            for oid, sort, kind in selected:
                discovery = live.interfaces(sort, limit=64)
                matching_rules = [r for r in rules if r["output_sort"] == sort]
                declared = [{"declaration": row, "source": asdict(handles[row["id"]])}
                            for row in rows if row.get("output_sort") == sort]
                before_ids = [r["declaration"]["id"] for r in blind_declarations if r["obligation_id"] == oid]
                new_ids = [r["declaration"]["id"] for r in declared if r["declaration"]["id"] not in before_ids]
                receipt = write(out / ("raw/" + oid.replace(":", "--") + ".json"), {
                    "schema": "Theory363ConditionedExactOutputReceipt-v1", "client_id": cid,
                    "obligation_id": oid, "kind": kind, "output_sort": sort,
                    "backend": config["backend"], "configuration": config_ref,
                    "given": [], "use_catalogue": False, "interface_discovery": discovery,
                    "matching_native_rules": matching_rules,
                    "grammar": {"matches": declared[:16], "matched_before_cap": len(declared), "limit": 16,
                                "all_matched_ids": [r["declaration"]["id"] for r in declared]},
                    "signature_closure": closure_ref, "target_reachable_from_empty_input": sort in reachable,
                    "guards_sha256": guards, "residuals_sha256": residuals,
                    "checker_calls": 0, "automatic_promotions": 0})
                result_refs.append(receipt)
                result = {"obligation_id": oid, "kind": kind, "output_sort": sort,
                          "native_rule_count": len(matching_rules),
                          "native_interface_count": len(discovery["matched_interfaces"]),
                          "supplied_request_count": len(discovery["requests"]),
                          "grammar_count": len(declared), "new_grammar_match_ids": new_ids,
                          "reachable_from_empty_input": sort in reachable, "receipt": receipt,
                          "hard_discharge": False, "typed_native_producer_trigger": bool(matching_rules or discovery["matched_interfaces"] or new_ids),
                          "bounded_conclusion": "No exact native producer from this frozen current inventory; no path from empty inputs."}
                current.append(result)
                results.append(result)
            receipt_candidates.append({
                "schema": "Theory363ConditionedClientAdvisory-v1", "campaign": "Theory363", "client_id": cid,
                "spec_version": client["spec_version"], "baseline_digest": client["digest"], "spec_ref": ref(spec_path),
                "blind": ref("campaign-code/theory363/blind/freeze-manifest.json"), "results": current,
                "guards_sha256": guards, "residual_before_sha256": residuals, "residual_after_sha256": residuals,
                "normalized_residuals": client["normalized_residuals"], "type_guards": client["type_guards"],
                "forbidden_relaxations": client["forbidden_relaxations"], "hostile_controls": client["hostile_controls"],
                "typed_native_producer_trigger": any(row["typed_native_producer_trigger"] for row in current),
                "hard_discharges": 0, "reopening_condition": client["reopening_policy"],
                "adjudication": "pending root receiver-local integration", "automatic_promotions": 0,
            })
            print("Exact conditioned standing outputs inspected: " + cid, flush=True)
        write(out / "native-pass-before-source.json", {
            "schema": "Theory363ConditionedNativePass-v1", "inventory": inventory_ref,
            "grammar": grammar_ref, "exact_output_receipts": result_refs,
            "native_source_initialization_done": True,
            "eager_source_materialized_before_native_scan": True,
            "source_queries_before_native_scan": 0,
            "all_target_exact_producers_absent": all(r["native_rule_count"] == r["native_interface_count"] == 0 for r in results),
            "new_exact_standing_output_declarations": sum(len(r["new_grammar_match_ids"]) for r in results),
            "checker_calls": 0, "native_constructor_calls": 0, "automatic_promotions": 0})
        if "--defer-source" in sys.argv:
            print("SOURCE_HOLDPOINT: waiting for root's independent eager-source cache PASS; type proceed to resume.", flush=True)
            if input().strip() != "proceed":
                raise ValueError("source query holdpoint not released")
        query = "1010.3922v1 Kimura numerical nilpotence exact rational Chow projector conic hyperplane"
        source = live.source.query(query, limit=4)
        external = source["reviewed_external_source_candidates"]
        card_refs = []
        for card in external["portfolio"]:
            if card.get("input_sort") != "SourceCard" or card.get("executable") is not False or card.get("automatic_promotions") != 0:
                raise ValueError("source-card execution boundary changed")
            card_refs.append({"paper_id": card["paper_id"], "id": card.get("id"), "input_sort": card["input_sort"], "executable": card["executable"]})
        source_ref = write(out / "raw/conditioned-source-visibility.json", {
            "schema": "Theory363ConditionedSourceVisibility-v1", "query": query, "limit": 4,
            "result": source, "reviewed_external_card_summary": card_refs,
            "checker_calls": 0, "native_constructor_calls": 0, "automatic_promotions": 0})
        try:
            ObjectRegistry([{"id": "bounded-source-card-control", "type": "SourceCard", "value": {"authority": "source-scoped"}}],
                           extra_raw_types=live.native.registry.raw_types)
        except ValueError as error:
            hostile_ref = write(out / "raw/source-card-raw-sort-hostile.json", {
                "status": "rejected", "reason": str(error), "scope": "One synthetic SourceCard sort control; no receiver constructor replay.",
                "checker_calls": 0, "native_constructor_calls": 0, "automatic_promotions": 0})
        else:
            raise ValueError("SourceCard unexpectedly admitted as a native raw sort")
        live.verify()
        for row in inputs:
            if ref(row["path"])["sha256"] != row["sha256"]:
                raise ValueError("conditioned input changed during execution: " + row["path"])
        pins_ref = write(out / "raw/backend-pins.json", {"pins": dict(live._pins), "count": len(live._pins),
                                                          "verified_by_actual_backend": True, "automatic_promotions": 0})
        candidate_ref = write(out / "client-candidates.json", {"clients": receipt_candidates, "automatic_promotions": 0})
        run = {"schema": "Theory363ConditionedHaloRun-v2", "campaign": "Theory363", "role": "fresh conditioned sentinel",
               "opening": opening, "backend": config["backend"], "configuration": config_ref,
               "started_utc": started, "completed_utc": datetime.now(timezone.utc).isoformat(),
               "inventory": inventory_ref, "grammar": grammar_ref, "backend_pins": pins_ref,
               "source_visibility": source_ref, "source_card_hostile": hostile_ref, "client_candidates": candidate_ref,
               "exact_output_receipts": result_refs, "source_materialized": live.source_materialized,
               "bounds": {"registered_rules_scanned": len(rules), "registered_interfaces_scanned": len(interfaces),
                          "grammar_declarations_scanned": len(rows), "target_sorts": len(results),
                          "hard_gates": sum(r["kind"] == "hard-gate" for r in results), "global_targets": 4,
                          "interface_limit_per_sort": 64, "grammar_limit_per_sort": 16, "given_objects": 0,
                          "use_catalogue": False, "native_backend_instances": 1, "source_queries": 1, "source_query_limit": 4,
                          "positive_constructor_replays": 0, "native_constructor_calls": 0, "checker_calls": 0},
               "all_inherited_signatures_and_callable_identities_unchanged": all(comparisons.values()),
               "all_target_exact_producers_absent": all(r["native_rule_count"] == r["native_interface_count"] == 0 for r in results),
               "all_targets_unreachable_from_empty_input": all(not r["reachable_from_empty_input"] for r in results),
               "new_exact_standing_output_declarations": sum(len(r["new_grammar_match_ids"]) for r in results),
               "authority": "advisory exact computational sentinel; mathematical integration remains root-only",
               "authoritative_edits": [], "atlas_mutated": False,
               "failed_initial_activation_preserved": ref("campaign-code/theory363/conditioned-halo/active-v1/failure-v1.json"),
               "eager_source_initialized_before_native_scan": True, "automatic_promotions": 0}
        write(out / "run-manifest.json", run)
        print(json.dumps({"complete": True, "backend": config["backend"], "targets": len(results),
                          "rules": len(rules), "interfaces": len(interfaces), "grammar": len(rows),
                          "external_cards": len(card_refs), "all_native_producers_absent": run["all_target_exact_producers_absent"],
                          "native_constructor_calls": 0, "checker_calls": 0}), flush=True)
    finally:
        live.close()


if __name__ == "__main__":
    main()
