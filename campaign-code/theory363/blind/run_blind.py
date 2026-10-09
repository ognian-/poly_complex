#!/usr/bin/env python3
"""Fresh Theory363 blind sentinel. All writes stay in this advisory directory."""
from dataclasses import asdict
from datetime import datetime, timezone
from hashlib import sha1, sha256
import json
from pathlib import Path
import subprocess
import time
import sys

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent
BASELINE_FILE = OUT / "baseline-commit.txt"
BASELINE = BASELINE_FILE.read_text().strip() if BASELINE_FILE.exists() else ""
CONFIG = "search-current.json"
sys.path.insert(0, str(ROOT / "apoly"))


def digest(value):
    return sha256(json.dumps(value, sort_keys=True, separators=(",", ":"), allow_nan=False).encode()).hexdigest()


def ref(path):
    path = Path(path)
    if not path.is_absolute():
        path = ROOT / path
    raw = path.read_bytes()
    return {"path": str(path.relative_to(ROOT)), "sha256": sha256(raw).hexdigest(), "bytes": len(raw)}


def write(name, value):
    path = OUT / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, indent=2, sort_keys=True, allow_nan=False) + "\n")
    return ref(path)


def freeze(path, prefix="frozen"):
    source = ROOT / path
    destination = OUT / prefix / path
    destination.parent.mkdir(parents=True, exist_ok=True)
    raw = source.read_bytes()
    destination.write_bytes(raw)
    return {"source": ref(source), "frozen": ref(destination)}


def baseline_blobs():
    raw = subprocess.run(["git", "ls-tree", "-rz", BASELINE], cwd=ROOT,
                         capture_output=True, check=True).stdout
    out = {}
    for entry in raw.split(b"\0"):
        if entry:
            metadata, name = entry.split(b"\t", 1)
            out[name.decode()] = metadata.split()[2].decode()
    return out


def pin_validation(pins, blobs):
    rows = []
    for name, expected in sorted(pins.items()):
        path = ROOT / name
        raw = path.read_bytes()
        actual = sha256(raw).hexdigest()
        if actual != expected:
            raise ValueError("changed dependency: " + name)
        external = not path.resolve().is_relative_to(ROOT)
        row = {"path": name, "sha256": actual, "bytes": len(raw), "external": external}
        if not external:
            oid = sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest()
            if blobs.get(name) != oid:
                raise ValueError("dependency differs from baseline: " + name)
            row["baseline_git_blob"] = oid
        else:
            row["semantic_source_reading"] = False
        rows.append(row)
    return rows


def main():
    import theory362_search as operator
    from theory362_live_search_current import AtlasObjectBoundSearch
    from theory253_global_index import grammar_chain
    from theory261_search import ObjectRegistry, _callable_id

    if len(BASELINE) != 40 or any(c not in "0123456789abcdef" for c in BASELINE):
        raise ValueError("a root-confirmed clean committed baseline is required")
    head = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, check=True, text=True).stdout.strip()
    if head != BASELINE:
        raise ValueError("HEAD differs from root-confirmed baseline")
    if subprocess.run(["git", "diff", "--quiet", "HEAD"], cwd=ROOT).returncode != 0:
        raise ValueError("tracked worktree differs from clean committed baseline")
    started = datetime.now(timezone.utc).isoformat()
    config, config_ref = operator.cli.load_config(ROOT / CONFIG)
    if config["backend"] != "theory362_live_search_current":
        raise ValueError("wrong current backend")
    manifest = json.loads((ROOT / "benchmark-clients/manifest.json").read_text())
    clients = [json.loads((ROOT / row["path"]).read_text()) for row in manifest["clients"]]
    blobs = baseline_blobs()
    core = ["AGENTS.md", "benchmark-halo-protocol.md", "SETUP.md", CONFIG,
            "search-manual.md", "benchmark-clients/manifest.json", "benchmark-clients/manifest-v31.json",
            "apoly/theory362_search.py", "apoly/theory362_live_search_current.py",
            "campaign-code/theory361/run-python.sh"] + list(config["data"].values()) + [r["path"] for r in manifest["clients"]]
    core = sorted(set(core))
    core_rows = pin_validation({p: ref(p)["sha256"] for p in core}, blobs)
    core_copies = [freeze(p) for p in core]
    write("inputs/empty-given.json", [])
    write("opening-freeze.json", {
        "schema": "Theory363BlindOpeningFreeze-v1", "baseline_commit": BASELINE,
        "started_utc": started, "backend": config["backend"], "configuration": config_ref,
        "core_pins": core_rows, "core_copies": core_copies,
        "blindness": {"Theory363_frontier_read": False, "Theory363_proposals_read": False,
                      "Theory362_mathematics_semantically_read": False,
                      "corpus_semantically_read": False, "historical_blind_receipts_read_or_reused": False,
                      "historical_blind_code_consulted": ["campaign-code/theory362/blind/run_blind.py",
                          "campaign-code/theory362/blind/finalize_blind.py"]},
        "bounds": {"target_sorts": 19, "hard_obligations": 15, "global_targets": 4,
                   "interface_limit_per_sort": 64, "grammar_limit_per_sort": 16,
                   "given_objects": 0, "use_catalogue": False, "target_checker_calls": 0,
                   "native_backend_instances": 1, "positive_constructor_replays": 0,
                   "hostile_checker_budget": 1, "hostile_max_steps": 1,
                   "hostile_max_nodes": 1, "hostile_max_candidates": 1},
        "automatic_promotions": 0})
    print("Opening freeze written; constructing one current backend.", flush=True)
    t0 = time.monotonic()
    live = AtlasObjectBoundSearch(given=[], use_catalogue=False, config=config["data"])
    try:
        live.verify()
        rules = [{"name": r.name, "input_sorts": list(r.inputs), "output_sort": r.output,
                  "contract_id": r.contract_id, "receiver_callable_identity": _callable_id(r.fn)}
                 for r in live.native._rules.values()]
        interfaces = [{"name": s.name, "input_sorts": list(s.input_types), "output_sort": s.output_type,
                       "templates": list(s.templates), "question_patterns": list(s.question_patterns)}
                      for s in live.native._interfaces.values()]
        inventory = write("raw/native-inventory.json", {
            "schema": "Theory363BlindNativeInventory-v1", "rules": rules, "interfaces": interfaces,
            "rule_count": len(rules), "interface_count": len(interfaces),
            "raw_sorts": sorted(live.native.registry.raw_types), "rules_digest": live.native._rules_digest,
            "registry_digest": live.native.registry.digest, "source_materialized": live.source_materialized,
            "automatic_promotions": 0})
        pins = dict(live._pins)
        pin_rows = pin_validation(pins, blobs)
        pin_ref = write("raw/backend-pins.json", {"schema": "Theory363BlindBackendPins-v1",
                        "baseline_commit": BASELINE, "pins": pins, "count": len(pins), "validated_rows": pin_rows,
                        "external_source_dependency_semantic_reading": False})
        native_copy_ref = write("raw/native-code-snapshots.json", {
            "copies": [], "storage_strategy": "compact core code copies plus all baseline-verified dependency references",
            "baseline_commit": BASELINE, "verified_dependency_refs": pin_rows,
            "source_dependency_semantic_reading": False})
        print(f"Current backend ready in {time.monotonic()-t0:.3f}s; {len(rules)} rules, {len(interfaces)} interfaces.", flush=True)
        rows, handles = grammar_chain(ROOT, config["data"]["grammar"])
        grammar_sources = {h.source: h.source_sha256 for h in handles.values()}
        grammar_sources[config["data"]["grammar"]] = ref(config["data"]["grammar"])["sha256"]
        grammar_ref = write("raw/grammar-pins.json", {
            "schema": "Theory363BlindGrammarPins-v1", "declaration_count": len(rows),
            "declarations_semantic_sha256": digest(rows),
            "sources": pin_validation(grammar_sources, blobs), "manifest": ref(config["data"]["grammar"])})
        print(f"Exact grammar materialized: {len(rows)} declarations.", flush=True)

        reachable = set()
        while True:
            new = {r["output_sort"] for r in rules if set(r["input_sorts"]) <= reachable}
            if new <= reachable:
                break
            reachable |= new
        signature_ref = write("raw/empty-input-signature-closure.json", {
            "seed_sorts": [], "reachable_sorts": sorted(reachable),
            "positive_arity_rule_count": sum(bool(r["input_sorts"]) for r in rules),
            "zero_arity_rule_count": sum(not r["input_sorts"] for r in rules),
            "proof": "Least fixed point under exact registered rule signatures from no seeds; payload guards can only reject these possibilities.",
            "checker_calls": 0, "automatic_promotions": 0})
        outputs, sentinels, declaration_only = [], [], []
        for client in clients:
            guards = digest(client["type_guards"])
            residuals = digest(client["normalized_residuals"])
            selected = [(o["id"], o["expected_type"], "hard-gate") for o in client["hard_obligations"]]
            selected += [(client["client_id"] + ":global-target", client["target_interface"], "global-target")]
            client_outputs = []
            for oid, sort, kind in selected:
                discovery = live.interfaces(sort, limit=64)
                declarations = [{"declaration": r, "source": asdict(handles[r["id"]]),
                                 "declared_arity_matches_inputs": r.get("arity") == len(r.get("input_sorts", [])) if "arity" in r else None,
                                 "execution_binding_admitted_by_this_command": False}
                                for r in rows if r.get("output_sort") == sort]
                matching_rules = [r for r in rules if r["output_sort"] == sort]
                raw_ref = write("raw/" + oid.replace(":", "--") + ".json", {
                    "schema": "Theory363BlindExactOutputReceipt-v1", "client_id": client["client_id"],
                    "obligation_id": oid, "kind": kind, "output_sort": sort,
                    "backend": config["backend"], "configuration": config_ref,
                    "given": [], "use_catalogue": False, "interface_discovery": discovery,
                    "matching_native_rules": matching_rules,
                    "grammar": {"matches": declarations[:16], "matched_before_cap": len(declarations),
                                "limit": 16, "all_matched_ids": [r["declaration"]["id"] for r in declarations]},
                    "signature_reachability": {"closure": signature_ref, "target_reachable": sort in reachable,
                                               "scope": "Exact registered signatures; no inferred input or source-card casting."},
                    "guards_sha256": guards, "residuals_sha256": residuals,
                    "checker_calls": 0, "automatic_promotions": 0, "atlas_mutated": False})
                result = {"obligation_id": oid, "kind": kind, "output_sort": sort,
                          "native_rule_count": len(matching_rules), "native_interface_count": len(discovery["matched_interfaces"]),
                          "supplied_request_count": len(discovery["requests"]), "grammar_count": len(declarations),
                          "reachable_from_empty_input": sort in reachable, "receipt": raw_ref,
                          "conclusion": "no exact current native producer; no path from empty input" if not matching_rules and not discovery["matched_interfaces"] else
                                        "signature candidate only; supplied native inputs and receiver-local proof required"}
                outputs.append(result)
                client_outputs.append(result)
                for d in declarations:
                    declaration_only.append({"obligation_id": oid, **d})
            sentinels.append({"schema": "SentinelDelta-v1", "client_id": client["client_id"],
                "spec_version": client["spec_version"], "spec_ref": ref(next(r["path"] for r in manifest["clients"] if r["client_id"] == client["client_id"])),
                "baseline_digest": client["digest"], "guards_sha256": guards,
                "residual_before_sha256": residuals, "residual_after_sha256": residuals,
                "changed_typed_inputs": [], "blind_results": client_outputs, "conditioned_result": "not run; blind packet only",
                "change_class": "unchanged-open", "typed_deep_trigger": False,
                "bounded_conclusion": "No hard-gate discharge under pinned current native signatures, grammar, guards, empty inputs and stated budget.",
                "reopening_condition": client["reopening_policy"], "automatic_promotions": 0})
            print(f"Frozen {client['client_id']}: {len(selected)-1} gates plus global target.", flush=True)

        raw_sort, out_sort, port = "ActualRootCurveGraphCycleInput361", "ActualRootCurveGraphCycleConstruction361", "actual-root-curve-graph-cycle"
        hostiles = []
        for case, supplied in [
            ("source-card-not-raw-object", [{"id": "synthetic-card", "type": "SourceCard", "value": {"authority": "source-scoped"}}]),
            ("intermediate-certificate-not-raw-object", [{"id": "synthetic-certificate", "type": out_sort, "value": {"accepted": True}}]),
            ("authority-field-not-upgrade", [{"id": "synthetic-authority", "type": raw_sort, "value": {}, "authority": "proved"}]),
            ("stale-digest-rejected", [{"id": "synthetic-stale", "type": raw_sort, "value": {}, "digest": "0" * 64}])]:
            try:
                ObjectRegistry(supplied, extra_raw_types=live.native.registry.raw_types)
                result = {"status": "unexpectedly-admitted"}
            except ValueError as error:
                result = {"status": "rejected", "reason": str(error)}
            hostiles.append({"case": case, "supplied": supplied, "result": result, "checker_calls": 0})
        for case, request in [
            ("source-name-not-inferred-input", {"interface": port, "inputs": ["synthetic-card"]}),
            ("standing-global-target-not-interface-cast", {"interface": "GlobalAlgebraicCycleRealization", "inputs": []}),
            ("request-schema-authority-cast", {"interface": port, "inputs": [], "authority": "proved"})]:
            hostiles.append({"case": case, "request": request, "result": live.native.translate(request), "checker_calls": 0})
        hostile_schema_ref = write("raw/casting-hostiles.json", {"schema": "Theory363BlindCastingHostiles-v1",
            "cases": hostiles, "synthetic_encoding_controls_only": True, "native_constructor_calls": 0, "automatic_promotions": 0})

        from theory361_interfaces import engine
        from theory269_search import discover
        supplied = [{"id": "synthetic-relabeled-source-card", "type": raw_sort,
                     "value": {"schema": "SyntheticSourceCard", "authority": "source-scoped",
                               "text": "Source proximity alone supplies no literal native operands."}}]
        request = {"interface": port, "inputs": [supplied[0]["id"]]}
        goal = {"output_type": out_sort, "alternatives": [{"rule": port, "inputs": [{"object": supplied[0]["id"]}]}],
                "accepted_statuses": ["constructed", "obstructed"], "label": port}
        write("inputs/relabeled-source-card.json", supplied)
        write("inputs/relabeled-source-card-request.json", request)
        write("inputs/relabeled-source-card-goal.json", goal)
        hostile_native = engine(supplied)
        translation = hostile_native.translate(request)
        plan = hostile_native.plan(goal, max_steps=1, max_nodes=1, max_candidates=1)
        result = hostile_native.execute(plan, goal=goal, reviewer="Theory363 fresh blind sentinel",
            evidence="Synthetic encoding hostile only; frozen exact public signature; no purported source theorem", checker_budget=1)
        relabel_ref = write("raw/relabeled-source-card-hostile.json", {
            "schema": "Theory363BlindRelabeledSourceCardHostile-v1", "supplied": supplied, "request": request,
            "independent_goal": goal, "discovery": discover(hostile_native, out_sort, 1),
            "translation": translation, "plan": plan, "result": result,
            "bounds": {"max_steps": 1, "max_nodes": 1, "max_candidates": 1, "checker_budget": 1},
            "synthetic_encoding_control_only": True, "automatic_promotions": 0, "atlas_mutated": False,
            "scope": "One literal361 port and one malformed source-card payload; no universal port theorem."})
        if result["checker_calls"] != 1 or result["certificate"] is not None or result["attempts"][0]["status"] != "rejected":
            raise RuntimeError("source-card hostile did not reject as bounded")
        if any(r["result"]["status"] != "rejected" for r in hostiles[:4]):
            raise RuntimeError("registry hostile unexpectedly admitted")
        sentinel_ref = write("sentinels.json", {"schema": "Theory363BlindFourClientSentinels-v1", "clients": sentinels})
        declarations_ref = write("raw/declaration-only-signatures.json", {"matches": declaration_only,
                                            "current_native_binding_admitted": False, "automatic_promotions": 0})
        live.verify()
        pin_validation(pins, blobs)
        summary = {
            "schema": "Theory363BlindRunManifest-v1", "campaign": "Theory363", "baseline_commit": BASELINE,
            "started_utc": started, "run_completed_utc": datetime.now(timezone.utc).isoformat(),
            "backend": config["backend"], "configuration": ref(CONFIG), "manual": ref("search-manual.md"),
            "core_pins": core_rows, "inventory": inventory, "backend_pins": pin_ref,
            "native_code_snapshots": native_copy_ref, "grammar_pins": grammar_ref, "signature_closure": signature_ref,
            "sentinels": sentinel_ref, "declaration_only": declarations_ref, "schema_hostiles": hostile_schema_ref,
            "relabel_hostile": relabel_ref, "outputs": outputs,
            "bounds": {"target_sorts": len(outputs), "hard_gates": sum(r["kind"] == "hard-gate" for r in outputs),
                       "global_targets": sum(r["kind"] == "global-target" for r in outputs),
                       "registered_rules_scanned": len(rules), "registered_interfaces_scanned": len(interfaces),
                       "grammar_declarations_scanned": len(rows), "interface_limit_per_sort": 64, "grammar_limit_per_sort": 16,
                       "native_backend_instances": 1, "hostile_native_engine_instances": 1,
                       "given_objects_for_targets": 0, "use_catalogue": False, "target_checker_calls": 0,
                       "native_constructor_calls": 1, "actual_checker_calls": result["checker_calls"],
                       "positive_constructor_replays": 0, "source_text_queries": 0, "deep_attacks": 0},
            "source_materialized": live.source_materialized,
            "all_target_exact_producers_absent": all(r["native_rule_count"] == r["native_interface_count"] == 0 for r in outputs),
            "all_targets_unreachable_from_empty_input": all(not r["reachable_from_empty_input"] for r in outputs),
            "all_exact_grammar_outputs_absent": all(r["grammar_count"] == 0 for r in outputs),
            "authority": "advisory exact computational sentinel; no mathematical impossibility claim",
            "automatic_promotions": 0, "atlas_mutated": False}
        write("run-manifest.json", summary)
        print(json.dumps({"run_complete": True, "outputs": len(outputs), "rules": len(rules),
            "interfaces": len(interfaces), "grammar": len(rows), "backend_pins": len(pins),
            "declaration_only_matches": len(declaration_only), "all_target_exact_producers_absent": summary["all_target_exact_producers_absent"],
            "hostile_checker_calls": result["checker_calls"], "hostile_status": result["attempts"][0]["status"],
            "source_materialized": live.source_materialized}, sort_keys=True), flush=True)
    finally:
        live.close()


if __name__ == "__main__":
    main()
