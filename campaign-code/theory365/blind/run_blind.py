#!/usr/bin/env python3
"""Fresh Theory365 blind sentinel. All writes stay in this advisory directory."""
from dataclasses import asdict
from datetime import datetime, timezone
from hashlib import sha1, sha256
import json
from pathlib import Path
import subprocess
import time
import sys

OPENING_COMMIT = "f327d1b241c78a07a5a02bc30fb1e30521afd296"

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent
BASELINE_FILE = Path(__file__).resolve().parent / "baseline-commit.txt"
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
            # Physical pin occurrence is retained; Git uses normalized repository paths.
            baseline_git_path = str(path.resolve().relative_to(ROOT.resolve()))
            row["baseline_git_path"] = baseline_git_path
            if blobs.get(baseline_git_path) != oid:
                raise ValueError("dependency differs from baseline: " + name)
            row["baseline_git_blob"] = oid
        else:
            row["semantic_source_reading"] = False
        rows.append(row)
    return rows


def main():
    import theory364_search as operator
    from theory361_interfaces import engine as current_native_engine
    from theory269_search import discover

    class CurrentNativeSlice:
        """Exact unchanged native executor only; no Source backend construction.

        The current364 backend inherits this361 engine without new native rules.
        Core backend code and configured data are pinned separately below.
        This adapter intentionally makes no retrieval/runtime-Source claim.
        """
        def __init__(self):
            self.native = current_native_engine([])
            self._pins = dict(self.native._pins)
            self.source_materialized = False
        def verify(self):
            self.native._verify()
        def interfaces(self, sort, limit=64):
            self.verify()
            return discover(self.native, sort, limit)
        def close(self):
            pass
    from theory253_global_index import grammar_chain
    from theory261_search import ObjectRegistry, _callable_id

    if len(BASELINE) != 40 or any(c not in "0123456789abcdef" for c in BASELINE):
        raise ValueError("a root-confirmed clean committed baseline is required")
    head = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, check=True, text=True).stdout.strip()
    if head != BASELINE:
        raise ValueError("HEAD differs from confirmed mathematical baseline before blind freeze")
    started = datetime.now(timezone.utc).isoformat()
    config, config_ref = operator.cli.load_config(ROOT / CONFIG)
    if config["backend"] != "theory364_live_search_current":
        raise ValueError("wrong current backend")
    manifest = json.loads((ROOT / "benchmark-clients/manifest.json").read_text())
    clients = [json.loads((ROOT / row["path"]).read_text()) for row in manifest["clients"]]
    blobs = baseline_blobs()
    core = ["AGENTS.md", "benchmark-halo-protocol.md", "SETUP.md", CONFIG,
            "search-manual.md", "benchmark-clients/manifest.json", "benchmark-clients/manifest-v31.json",
            "apoly/theory364_search.py", "apoly/theory364_live_search_current.py",
            "apoly/theory362_live_search_current.py", "apoly/theory361_live_search_current.py",
            "apoly/theory361_interfaces.py", "theory364-search-revision-dependencies.json",
            "campaign-code/theory361/run-python.sh"] + list(config["data"].values()) + [r["path"] for r in manifest["clients"]]
    core = sorted(set(core))
    core_rows = pin_validation({p: ref(p)["sha256"] for p in core}, blobs)
    core_copies = [freeze(p) for p in core]
    write("inputs/empty-given.json", [])
    write("opening-freeze.json", {
        "schema": "Theory365BlindOpeningFreeze-v1", "baseline_commit": BASELINE,
        "actual_execution_head": head, "opening_commit": OPENING_COMMIT,
        "started_utc": started, "backend": config["backend"], "configuration": config_ref,
        "core_pins": core_rows, "core_copies": core_copies,
        "blindness": {"Theory365_frontier_read": False, "Theory365_proposals_read": False,
                      "current_operational_manual_read": True, "full_source_backend_constructed": False,
                      "corpus_semantically_read": False, "historical_blind_receipts_read_or_reused": False,
                      "historical_blind_code_consulted": ["campaign-code/theory364/blind/run_blind_v2.py",
                          "campaign-code/theory364/blind/finalize_blind_v2.py"]},
        "bounds": {"target_sorts": 19, "hard_obligations": 15, "global_targets": 4,
                   "interface_limit_per_sort": 64, "grammar_limit_per_sort": 16,
                   "given_objects": 0, "use_catalogue": False, "target_checker_calls": 0,
                   "full_source_backend_instances": 0, "native_slice_instances": 1, "positive_constructor_replays": 0,
                   "hostile_checker_budget": 1, "hostile_max_steps": 1,
                   "hostile_max_nodes": 1, "hostile_max_candidates": 1,
                   "independent_client_mathematical_guard_controls": 4},
        "automatic_promotions": 0})
    print("Opening freeze written; constructing exact current inherited native engine only; no Source backend.", flush=True)
    t0 = time.monotonic()
    live = CurrentNativeSlice()
    try:
        live.verify()
        rules = [{"name": r.name, "input_sorts": list(r.inputs), "output_sort": r.output,
                  "contract_id": r.contract_id, "receiver_callable_identity": _callable_id(r.fn)}
                 for r in live.native._rules.values()]
        interfaces = [{"name": s.name, "input_sorts": list(s.input_types), "output_sort": s.output_type,
                       "templates": list(s.templates), "question_patterns": list(s.question_patterns)}
                      for s in live.native._interfaces.values()]
        inventory = write("raw/native-inventory.json", {
            "schema": "Theory365BlindNativeInventory-v1", "rules": rules, "interfaces": interfaces,
            "rule_count": len(rules), "interface_count": len(interfaces),
            "raw_sorts": sorted(live.native.registry.raw_types), "rules_digest": live.native._rules_digest,
            "interface_semantic_sha256": digest(interfaces), "rules_semantic_sha256": digest(rules),
            "native_pins": dict(live.native._pins), "native_pins_semantic_sha256": digest(dict(live.native._pins)),
            "registry_digest": live.native.registry.digest, "source_materialized": live.source_materialized,
            "source_materialization_note": "Compact native-only engine; full Source backend and index were never constructed in this completed attempt.",
            "automatic_promotions": 0})
        pins = dict(live._pins)
        pin_rows = pin_validation(pins, blobs)
        pin_ref = write("raw/backend-pins.json", {"schema": "Theory365BlindBackendPins-v1",
                        "baseline_commit": BASELINE, "pins": pins, "count": len(pins), "validated_rows": pin_rows,
                        "external_source_dependency_semantic_reading": False, "scope": "Exact current inherited native executor pins; current Source retrieval/runtime is outside this compact sentinel"})
        native_copy_ref = write("raw/native-code-snapshots.json", {
            "copies": [], "storage_strategy": "compact core code copies plus all baseline-verified dependency references",
            "baseline_commit": BASELINE, "verified_dependency_refs": pin_rows,
            "source_dependency_semantic_reading": False})
        print(f"Current backend ready in {time.monotonic()-t0:.3f}s; {len(rules)} rules, {len(interfaces)} interfaces.", flush=True)
        rows, handles = grammar_chain(ROOT, config["data"]["grammar"])
        grammar_sources = {h.source: h.source_sha256 for h in handles.values()}
        grammar_sources[config["data"]["grammar"]] = ref(config["data"]["grammar"])["sha256"]
        grammar_ref = write("raw/grammar-pins.json", {
            "schema": "Theory365BlindGrammarPins-v1", "declaration_count": len(rows),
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
        from fractions import Fraction
        import sympy as sp
        z = sp.Symbol("z")
        # Fresh bounded controls chosen from the standing client guards only.
        # They are mathematical guard checks, not positive constructor replays.
        t = sp.Symbol("t")
        jet_left = sp.Matrix([[1, 0], [0, 1]])
        jet_right = sp.Matrix([[1, t**4], [t**4, 1]])
        low_jet_equal = all(sp.diff(jet_left[i,j]-jet_right[i,j],t,k).subs(t,0)==0
                            for i in range(2) for j in range(2) for k in range(4))
        lie_actions = {"trivial-group": [0], "C3": [0,1,2]}
        exact_control_rows = [
            {"client_id": "classical-hodge", "id": "T365.BLIND.HODGE.coefficient-guard",
             "guard": "Q-cycle and Q-Hodge class; no C-only coercion",
             "inputs": {"coefficient": "sqrt(2)", "candidate_domain": "R subset C", "required_domain": "Q"},
             "exact_check": {"coefficient_squared": str(sp.sqrt(2)**2),
                             "sqrt_two_is_rational": bool(sp.sqrt(2).is_rational)},
             "passed": sp.sqrt(2)**2 == 2 and sp.sqrt(2).is_rational is False,
             "derivation": "If sqrt(2)=a/b in lowest integral terms, a^2=2b^2 forces a and then b even, a contradiction.",
             "conclusion": "A real coefficient can fail the Q guard; a complex/real base extension supplies no rational-cycle coefficient certificate.",
             "scope": "Coefficient separator only; no algebraicity or Hodge-conjecture claim."},
            {"client_id": "categorical-kahler", "id": "T365.BLIND.KAHLER.finite-jet-guard",
             "guard": "finite jet does not prove nonlinear identity",
             "inputs": {"A(t)": [[1,0],[0,1]], "B(t)": [[1,"t^4"],["t^4",1]],
                        "jet_order": 3, "domain": "abs(t)<1"},
             "exact_check": {"all_entries_jet3_equal_at_zero": bool(low_jet_equal),
                             "off_diagonal_difference_at_half": str(jet_right[0,1].subs(t,sp.Rational(1,2))),
                             "B_determinant": str(sp.factor(jet_right.det())),
                             "B_determinant_at_half": str(jet_right.det().subs(t,sp.Rational(1,2)))},
             "passed": low_jet_equal and jet_right[0,1].subs(t,sp.Rational(1,2)) == sp.Rational(1,16)
                       and jet_right.det().subs(t,sp.Rational(1,2)) == sp.Rational(255,256),
             "derivation": "All derivatives of t^4 through order three vanish at zero; B has determinant 1-t^8, positive for abs(t)<1.",
             "conclusion": "Two positive definite local response matrices have identical three-jets and different nonlinear off-diagonal data.",
             "scope": "Local analytic response-data separator only; no native categorical geometric receiver is supplied."},
            {"client_id": "discrete-lie", "id": "T365.BLIND.LIE.stabilizer-guard",
             "guard": "bare quotient cannot recover stabilizers",
             "inputs": {"underlying_set": ["point"], "actions": lie_actions,
                        "all_group_elements_fix_point": True},
             "exact_check": {"orbit_counts": {g:len({"point" for _ in xs}) for g,xs in lie_actions.items()},
                             "point_stabilizer_orders": {g:len(xs) for g,xs in lie_actions.items()}},
             "passed": all(len({"point" for _ in xs})==1 for xs in lie_actions.values())
                       and len(lie_actions["trivial-group"])!=len(lie_actions["C3"]),
             "conclusion": "The same singleton orbit set occurs with point stabilizers of orders one and three.",
             "scope": "Finite action-groupoid separator only; no measurable boundary, building or lattice-rigidity claim."},
            {"client_id": "condensed-perfectoid", "id": "T365.BLIND.COND.tensor-rank-guard",
             "guard": "finite-stage agreement does not erase tensor/limit effectivity and topology guards",
             "inputs": {"finite_block_size": 4, "proposed_pure_tensor_budget": 3, "target_block": "I4"},
             "exact_check": {"target_rank": int(sp.eye(4).rank()), "maximum_rank_of_three_outer_products": 3,
                             "target_determinant": int(sp.eye(4).det())},
             "passed": sp.eye(4).rank() == 4 and sp.eye(4).det() == 1,
             "derivation": "Each outer product u v^T has image in span(u). A sum of three has image in span(u1,u2,u3), so rank at most three. I4 has rank four.",
             "conclusion": "The 4x4 diagonal block cannot be represented by three pure tensors; finite tensor budgets must remain explicit.",
             "scope": "Bounded rank separator only; no condensed or infinite tensor/product comparison theorem."},
        ]
        if len(exact_control_rows) != 4 or not all(bool(r["passed"]) for r in exact_control_rows):
            raise RuntimeError("independent client guard control failed")
        for control in exact_control_rows:
            control["passed"] = bool(control["passed"])
            control["checker_calls"] = 0
            control["automatic_promotions"] = 0
        independent_guard_ref = write("raw/independent-client-guard-controls.json", {
            "schema": "Theory365BlindIndependentClientGuardControls-v1", "cases": exact_control_rows,
            "distinct_client_controls": 4, "actual_native_checker_calls": 0,
            "authority": "advisory exact small mathematical hostile controls; receiver-local target guards remain required",
            "automatic_promotions": 0})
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
                    "schema": "Theory365BlindExactOutputReceipt-v1", "client_id": client["client_id"],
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
                "baseline_digest": client["digest"], "source_sorts": client["initial_interfaces"],
                "target_sort": client["target_interface"], "type_guards": client["type_guards"],
                "hard_obligations": client["hard_obligations"], "guard_obligations": client["forbidden_relaxations"],
                "guards_sha256": guards,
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
        hostile_schema_ref = write("raw/casting-hostiles.json", {"schema": "Theory365BlindCastingHostiles-v1",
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
        result = hostile_native.execute(plan, goal=goal, reviewer="Theory365 fresh blind sentinel",
            evidence="Synthetic encoding hostile only; frozen exact public signature; no purported source theorem", checker_budget=1)
        relabel_ref = write("raw/relabeled-source-card-hostile.json", {
            "schema": "Theory365BlindRelabeledSourceCardHostile-v1", "supplied": supplied, "request": request,
            "independent_goal": goal, "discovery": discover(hostile_native, out_sort, 1),
            "translation": translation, "plan": plan, "result": result,
            "bounds": {"max_steps": 1, "max_nodes": 1, "max_candidates": 1, "checker_budget": 1},
            "synthetic_encoding_control_only": True, "automatic_promotions": 0, "atlas_mutated": False,
            "scope": "One literal361 port and one malformed source-card payload; no universal port theorem."})
        if result["checker_calls"] != 1 or result["certificate"] is not None or result["attempts"][0]["status"] != "rejected":
            raise RuntimeError("source-card hostile did not reject as bounded")
        if any(r["result"]["status"] != "rejected" for r in hostiles[:4]):
            raise RuntimeError("registry hostile unexpectedly admitted")
        sentinel_ref = write("sentinels.json", {"schema": "Theory365BlindFourClientSentinels-v1", "clients": sentinels})
        declarations_ref = write("raw/declaration-only-signatures.json", {"matches": declaration_only,
                                            "current_native_binding_admitted": False, "automatic_promotions": 0})
        live.verify()
        pin_validation(pins, blobs)
        summary = {
            "schema": "Theory365BlindRunManifest-v1", "campaign": "Theory365", "baseline_commit": BASELINE,
            "actual_execution_head": head, "opening_commit": OPENING_COMMIT,
            "started_utc": started, "run_completed_utc": datetime.now(timezone.utc).isoformat(),
            "backend": config["backend"], "configuration": ref(CONFIG), "manual": ref("search-manual.md"),
            "core_pins": core_rows, "inventory": inventory, "backend_pins": pin_ref,
            "native_code_snapshots": native_copy_ref, "grammar_pins": grammar_ref, "signature_closure": signature_ref,
            "sentinels": sentinel_ref, "declaration_only": declarations_ref, "schema_hostiles": hostile_schema_ref,
            "relabel_hostile": relabel_ref, "outputs": outputs,
            "independent_client_guard_controls": independent_guard_ref,
            "bounds": {"target_sorts": len(outputs), "hard_gates": sum(r["kind"] == "hard-gate" for r in outputs),
                       "global_targets": sum(r["kind"] == "global-target" for r in outputs),
                       "registered_rules_scanned": len(rules), "registered_interfaces_scanned": len(interfaces),
                       "grammar_declarations_scanned": len(rows), "interface_limit_per_sort": 64, "grammar_limit_per_sort": 16,
                       "full_source_backend_instances": 0, "native_slice_instances": 1, "hostile_native_engine_instances": 1,
                       "given_objects_for_targets": 0, "use_catalogue": False, "target_checker_calls": 0,
                       "native_constructor_calls": 1, "actual_checker_calls": result["checker_calls"],
                       "independent_client_mathematical_guard_controls": 4,
                       "positive_constructor_replays": 0, "source_text_queries": 0, "semantic_literature_reads": 0, "deep_attacks": 0},
            "source_materialized": live.source_materialized,
            "all_target_exact_producers_absent": all(r["native_rule_count"] == r["native_interface_count"] == 0 for r in outputs),
            "all_targets_unreachable_from_empty_input": all(not r["reachable_from_empty_input"] for r in outputs),
            "all_exact_grammar_outputs_absent": all(r["grammar_count"] == 0 for r in outputs),
            "authority": "advisory exact native-slice computational sentinel; no Source runtime or mathematical impossibility claim",
            "automatic_promotions": 0, "atlas_mutated": False,
            "native_slice_only": True, "current_source_backend_initialized": False,
            "interrupted_attempt": ref(OUT / "failed-full-backend-attempt-v1/disposition.json")}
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
