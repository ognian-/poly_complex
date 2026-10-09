#!/usr/bin/env python3
"""Fresh blind native-signature sentinel. Writes only campaign-local advice."""
from __future__ import annotations

from copy import deepcopy
from hashlib import sha256
import inspect
import json
from pathlib import Path
import platform
import subprocess
import sys
import time

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "apoly"))

from theory261_search import ObjectRegistry, GoalBinding
from theory365_interfaces import engine
from theory365_services import verify as verify_services
import sympy

BASELINE = "039562861ec27550506721d2eba2b16a821e0649"
BOUNDS = {"max_steps": 6, "max_nodes": 128, "max_candidates": 16, "checker_budget": 6}


def digest(value):
    return sha256(json.dumps(value, sort_keys=True, separators=(",", ":"), allow_nan=False).encode()).hexdigest()


def write(name, value):
    path = OUT / name
    if path.exists():
        raise RuntimeError("append-only freeze: refusing overwrite " + str(path))
    path.write_text(json.dumps(value, indent=2, sort_keys=True) + "\n")
    return {"path": str(path.relative_to(ROOT)), "sha256": sha256(path.read_bytes()).hexdigest(), "bytes": path.stat().st_size}


def capture(fn):
    try:
        return {"outcome": "returned", "value": fn()}
    except Exception as exc:
        return {"outcome": "raised", "exception": type(exc).__module__ + "." + type(exc).__qualname__, "message": str(exc)}


def pin(path):
    raw = (ROOT / path).read_bytes()
    return {"path": path, "sha256": sha256(raw).hexdigest(), "bytes": len(raw)}


def main():
    started = time.time()
    commit = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip()
    if commit != BASELINE:
        raise RuntimeError("baseline changed before blind sentinel")
    configuration = json.loads((ROOT / "search-current.json").read_text())
    manifest = json.loads((ROOT / "benchmark-clients/manifest.json").read_text())
    specs = [json.loads((ROOT / row["path"]).read_text()) for row in manifest["clients"]]
    fixed_paths = ["AGENTS.md", "benchmark-halo-protocol.md", "SETUP.md", "search-current.json", "search-manual.md", configuration["manual"], "benchmark-clients/manifest.json", *[r["path"] for r in manifest["clients"]], *configuration["data"].values(), configuration["coordinate_conventions"], "apoly/theory365_interfaces.py", "apoly/theory365_services.py", "apoly/theory357_policy.py", "apoly/theory321_search_capacity.py", "apoly/theory261_search.py", "apoly/autonomous_runtime.py", "apoly/theory345_interfaces.py", "apoly/theory295_native.py", "apoly/theory258_constructors.py", "apoly/theory260_planner.py", "campaign-code/theory361/run-python.sh", "campaign-code/theory358/run-python.sh"]
    provenance = {
        "schema": "Theory366BlindNativePins-v1", "repository_commit": commit,
        "configuration_projection": {"schema": configuration["schema"], "backend": configuration["backend"], "entrypoint": configuration["entrypoint"], "documentation_revision": configuration["documentation_revision"], "manual": configuration["manual"], "data": configuration["data"], "coordinate_conventions": configuration["coordinate_conventions"]},
        "client_manifest_schema": manifest["schema"], "client_registry_version": manifest["registry_version"],
        "client_specifications": [{"client_id": s["client_id"], "spec_version": s["spec_version"], "declared_digest": s["digest"]} for s in specs],
        "fixed_file_pins": [pin(p) for p in sorted(set(fixed_paths))],
        "runtime": {"python": sys.version, "python_executable": sys.executable, "sympy": sympy.__version__, "platform": platform.platform()},
        "visibility": {"blind_to_theory366_expected_mathematical_conclusions": True, "theory365_or_theory366_synthesis_or_frontier_read": False, "corpus_source_content_read": False, "prior_blind_or_conditioned_receipts_read": False, "full_baseline_configuration_metadata_visible": True, "metadata_note": "An initial command printed full search-current.json, including source IDs and metadata paths. Those IDs were not consumed as literature suggestions; no source content or campaign conclusions were consulted. Permitted client specs and native API/source declarations were read.", "catalogue_loaded": False, "Source_instances_loaded": False, "whole_source_retrieval": False},
        "authority": "advice", "automatic_promotions": 0,
    }
    verify_start = time.time()
    verification = capture(verify_services)
    if verification["outcome"] != "returned":
        raise RuntimeError("actual services failed verification: " + json.dumps(verification))
    tuple_failure = capture(lambda: engine(given=()))
    assert tuple_failure["outcome"] == "raised" and "explicit raw objects" in tuple_failure["message"]
    native = engine(given=[])
    rules = [{"name": r.name, "inputs": list(r.inputs), "output": r.output, "contract_id": r.contract_id, "callback": r.fn.__module__ + "." + r.fn.__qualname__} for r in native._rules.values()]
    interfaces = [{"name": s.name, "input_types": list(s.input_types), "output_type": s.output_type, "templates": deepcopy(list(s.templates))} for s in native._interfaces.values()]
    assert len(rules) == 423 and len(interfaces) == 435
    assert native.registry.snapshot()["objects"] == {}
    # Exact forward sort closure is a necessary condition, not object inference.
    reachable = set()
    rounds = []
    for depth in range(1, BOUNDS["max_steps"] + 1):
        newly = sorted({r["output"] for r in rules if set(r["inputs"]) <= reachable} - reachable)
        rounds.append({"depth": depth, "new_sorts": newly})
        reachable.update(newly)
        if not newly:
            break
    observations = []
    for spec in specs:
        targets = [(h["id"], h["expected_type"], h["discharge_test"]) for h in spec["hard_obligations"]]
        targets += [("global-target:" + spec["client_id"], spec["target_interface"], "complete native standing-client target")]
        for obligation, target, test in targets:
            observations.append({"client_id": spec["client_id"], "obligation_id": obligation, "expected_type": target, "discharge_test": test, "exact_native_rules": [r for r in rules if r["output"] == target], "exact_native_interfaces": [s for s in interfaces if s["output_type"] == target], "raw_admission": target in native.registry.raw_types, "empty_given_sort_reachable": target in reachable, "actual_checker_calls": 0, "residual": {"op": "missing-native-output", "expected_type": target, "test": test}, "conclusion": "no certificate under this empty-given native signature slice; this is not a mathematical impossibility or full-atlas search", "reopening_conditions": ["review an exact executable producer with this output type and receiver guards", "supply explicit admissible named raw inputs for a reviewed target program", "receiver-local adjudication proves a coefficient/domain-correct adapter"]})
    # A real known interface cannot bind from empty givens.
    empty_binding = capture(lambda: native.bind("rational-homology", ["missing-chain"]).to_dict())
    assert empty_binding["outcome"] == "raised" and "no registered object" in empty_binding["message"]
    output_only_goal = capture(lambda: native.plan(GoalBinding("CycleClassMap", (), label="blind-empty-alternatives"), **{k:v for k,v in BOUNDS.items() if k != "checker_budget"}))
    assert output_only_goal["outcome"] == "raised" and "exact target expressions" in output_only_goal["message"]
    native_sources = {"schema": "Theory366BlindNativeContract-v1", "engine_signature": str(inspect.signature(engine)), "engine_class": type(native).__module__ + "." + type(native).__qualname__, "method_signatures": {n: str(inspect.signature(getattr(native, n))) for n in ["bind", "plan", "execute", "search"]}, "service_verification": verification, "verification_and_engine_elapsed_seconds": time.time()-verify_start, "rules": rules, "interfaces": interfaces, "raw_types": sorted(native.registry.raw_types), "rules_digest": native._rules_digest, "registry_digest": native.registry.digest, "registry_objects": {}, "source_pins": dict(sorted(native._pins.items())), "all_rules_have_nonempty_inputs": all(r["inputs"] for r in rules), "empty_given_reachability_rounds": rounds, "api_controls": {"tuple_givens_rejection": tuple_failure, "empty_named_binding": empty_binding, "output_sort_alone_rejection": output_only_goal}, "authority": "advice", "automatic_promotions": 0}
    # Source card text and putative output certificates never count as raw producers.
    admission_controls = []
    for sort in ["SourceCard", "Source", "LiteratureCard", "CycleClassMap", "AlgebraicCycleFamily", "PerfectoidRealization", "InfinitePerfectoidTower"]:
        result = capture(lambda sort=sort: ObjectRegistry([{"id":"forged-"+sort, "type":sort, "value":{"title":"advisory source text", "claim":"not a native certificate"}}], extra_raw_types=native.registry.raw_types).snapshot())
        assert result["outcome"] == "raised" and "raw input sort not registered" in result["message"]
        admission_controls.append({"sort": sort, "result": result})
    qchain = {"ranks":[1,1], "boundaries":[[[0]]], "coefficient":"Q"}
    sourcecard = {"schema":"SourceCard-v1", "authority":"source-scoped", "title":"No theorem content loaded", "automatic_promotions":0}
    chain_cases = [
        ("q-chain-positive", qchain, "constructed"),
        ("c-coefficient-mismatch", {**qchain,"coefficient":"C"}, "rejected"),
        ("boolean-boundary-not-rational", {**qchain,"boundaries":[[[True]]]}, "rejected"),
        ("float-boundary-not-exact", {**qchain,"boundaries":[[[0.0]]]}, "rejected"),
        ("negative-rank-domain", {**qchain,"ranks":[-1,1]}, "rejected"),
        ("not-a-chain-square", {"ranks":[1,1,1],"boundaries":[[[1]],[[1]]],"coefficient":"Q"}, "rejected"),
        ("sourcecard-masked-as-rational-chain", sourcecard, "rejected"),
    ]
    lattice = {"boundary_matrix":[[2]], "target":[[1]], "coefficient":"Z", "receiver":"finite-integral-chain-image"}
    lattice_cases = [
        ("integral-image-not-rational-substitute", lattice, "constructed"),
        ("integral-image-q-coercion", {**lattice,"coefficient":"Q"}, "rejected"),
        ("integral-image-wrong-native-receiver", {**lattice,"receiver":"global-perfectoid-tower"}, "rejected"),
        ("sourcecard-masked-as-integral-image", sourcecard, "rejected"),
    ]
    given = [{"id":name,"type":"RationalChain","value":value} for name,value,_ in chain_cases]
    given += [{"id":name,"type":"IntegralFoldImageInput","value":value} for name,value,_ in lattice_cases]
    controlled = engine(given=given)
    controls = []
    checker_calls = 0
    for interface, cases in [("rational-homology", chain_cases), ("integral-fold-image-exact", lattice_cases)]:
        for name, value, expected in cases:
            goal = controlled.bind(interface, [name])
            result = controlled.search(goal, reviewer="Theory366 fresh blind advisory sentinel", evidence="literal control generated in run_sentinel.py; no literature or catalogue input", **BOUNDS)
            observed = result["events"][-1]["result"]["status"]
            assert observed == expected, (name, observed, expected)
            checker_calls += result["checker_calls"]
            if name == "integral-image-not-rational-substitute":
                val = result["events"][-1]["result"]["value"]
                assert val["integral_chain_exists"] is False and val["rational_chain_exists"] is True
            controls.append({"case":name,"interface":interface,"raw_payload":value,"expected_receiver_status":expected,"observed_receiver_status":observed,"result":result})
    wrong_typed_binding = capture(lambda: controlled.bind("rational-homology", ["integral-image-not-rational-substitute"]).to_dict())
    assert wrong_typed_binding["outcome"] == "raised" and "incompatible interface sorts" in wrong_typed_binding["message"]
    control_packet = {"schema":"Theory366BlindGuardControls-v1","bounds":BOUNDS,"admission_controls":admission_controls,"wrong_typed_binding":wrong_typed_binding,"literal_givens":given,"receiver_controls":controls,"checker_calls":checker_calls,"receiver_claim_scope":"Finite exact chain and integral-image guards only. They neither prove nor refute standing geometric, measurable, solid, or perfectoid obligations.","authority":"advice","automatic_promotions":0}
    refs = [write("provenance-v1.json", provenance), write("native-contract-v1.json", native_sources), write("raw-guard-controls-v1.json", control_packet)]
    clients = []
    for spec in specs:
        rows = [r for r in observations if r["client_id"] == spec["client_id"]]
        assert all(not r["exact_native_rules"] and not r["exact_native_interfaces"] and not r["empty_given_sort_reachable"] for r in rows)
        clients.append({"client_id":spec["client_id"],"spec_version":spec["spec_version"],"spec_declared_digest":spec["digest"],"type_guards":spec["type_guards"],"observations":rows,"hard_discharge_count":0,"status":"bounded native-signature no-certificate; standing hard obligations remain open","hypothesis":"A future receiver-local producer may supply the exact named output under the retained guards.","falsifier_for_this_native_observation":"An exact installed Rule.output or InterfaceSpec.output_type equal to the named target, or a valid bound native certificate, contradicts the reported producer absence.","guard_control_refs":[refs[2]["path"]],"deeper_hostile_controls":"transcendental class, failed naturality, global apartment gluing, and infinite-limit/descent constructions require native mathematical inputs; they were not inferred from these finite controls","deep_attack_trigger_seen":False,"authority":"advice","automatic_promotions":0})
    packet = {"schema":"Theory366BlindHaloPacket-v1","campaign":"Theory366","role":"fresh blind benchmark sentinel","repository_commit":commit,"bounds":BOUNDS,"native_rule_count":len(rules),"native_interface_count":len(interfaces),"named_hard_gate_count":15,"global_target_count":4,"actual_guard_checker_calls":checker_calls,"clients":clients,"artifact_refs":refs,"visibility":provenance["visibility"],"elapsed_seconds":time.time()-started,"non_claims":["No source-scoped theorem, atlas record, grammar declaration, or source proximity is treated as an executable producer.","No global benchmark theorem or impossibility is established.","No complete atlas path search, source retrieval, learned proposal, literature intake, or conditioned frontier comparison was run.","The sort-closure audit is limited to installed native signatures and six construction steps under empty givens; it is not a substitute for receiver-local discharge tests."],"authority":"advice","automatic_promotions":0}
    refs.append(write("advisory-packet-v1.json",packet))
    refs.append(pin(str(Path(__file__).relative_to(ROOT))))
    freeze = {"schema":"Theory366BlindFreezeManifest-v1","repository_commit":commit,"role":"fresh blind benchmark sentinel","artifacts":refs,"packet_path":refs[-2]["path"],"packet_sha256":refs[-2]["sha256"],"visibility":provenance["visibility"],"authority":"advice","automatic_promotions":0,"freeze_policy":"All listed files are immutable; root alone integrates conditioned or authoritative deltas."}
    frozen = write("freeze-manifest-v1.json",freeze)
    print(json.dumps({"frozen":frozen,"packet_sha256":freeze["packet_sha256"],"clients":len(clients),"hard_gates":15,"global_targets":4,"guard_checker_calls":checker_calls,"elapsed_seconds":time.time()-started},indent=2))


if __name__ == "__main__":
    main()
