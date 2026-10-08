"""Fresh bounded blind sentinel: inventory and hostile guards, never promotion."""
from __future__ import annotations

from copy import deepcopy
from datetime import datetime, timezone
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys

from theory358_interfaces import engine
from theory269_search import discover
from theory261_search import ObjectRegistry

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent
BASELINE = "09db66e9bae4a5b85c273765ee0b6c413738e806"


def encoded(value):
    return (json.dumps(value, sort_keys=True, indent=2) + "\n").encode()


def write(name, value):
    path = OUT / name
    path.write_bytes(encoded(value))
    return {"path": str(path.relative_to(ROOT)), "sha256": sha256(path.read_bytes()).hexdigest()}


def file_pin(path):
    return {"path": path, "sha256": sha256((ROOT / path).read_bytes()).hexdigest()}


def current_commit():
    return subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip()


def inventory(native):
    return {
        "rules": [{"name": r.name, "inputs": list(r.inputs), "output": r.output,
                   "contract_id": r.contract_id} for r in sorted(native._rules.values(), key=lambda r:r.name)],
        "interfaces": [{"name": i.name, "input_types": list(i.input_types),
                        "output_type": i.output_type, "templates": deepcopy(list(i.templates)),
                        "question_patterns": list(i.question_patterns)}
                       for i in sorted(native._interfaces.values(), key=lambda i:i.name)],
        "raw_types": sorted(native.registry.raw_types),
        "rules_digest": native._rules_digest,
        "source_pins": dict(sorted(native._pins.items())),
    }


def load_specs():
    registry = json.loads((ROOT / "benchmark-clients/manifest-v31.json").read_text())
    keys = ["client_id", "spec_version", "digest", "hard_obligations", "target_interface",
            "initial_interfaces", "type_guards", "normalized_residuals", "hostile_controls",
            "forbidden_relaxations", "reopening_policy", "source_scope"]
    specs = []
    for ref in registry["clients"]:
        data = json.loads((ROOT / ref["path"]).read_text())
        specs.append({**{key:data[key] for key in keys}, "spec_path": ref["path"],
                      "spec_file_sha256": file_pin(ref["path"])["sha256"]})
    return registry, specs


def freeze():
    assert current_commit() == BASELINE
    native = engine([])
    config = json.loads((ROOT / "search-current.json").read_text())
    registry, specs = load_specs()
    assert len(native._rules) == 396 and len(native._interfaces) == 408
    assert len(specs) == 4 and sum(len(s["hard_obligations"]) for s in specs) == 15
    config_ref = write("search-current.snapshot.json", config)
    client_ref = write("client-slice.json", specs)
    inventory_ref = write("native-inventory.json", inventory(native))
    pinned_paths = ["AGENTS.md", "benchmark-halo-protocol.md", "search-current.json",
                    "benchmark-clients/manifest-v31.json", "campaign-code/theory358/run-python.sh",
                    "apoly/theory358_search.py", "apoly/theory358_live_search_current.py",
                    "apoly/theory269_search.py", "apoly/theory261_search.py"]
    pinned_paths += list(config["data"].values()) + [s["spec_path"] for s in specs]
    freeze_packet = {
        "schema": "Theory359BlindHaloFreeze-v1", "campaign": "Theory359",
        "created_utc": datetime.now(timezone.utc).isoformat(), "repository_commit": BASELINE,
        "authority": "fresh bounded advisory sentinel; no theorem adjudication",
        "automatic_promotions": 0, "blind_role": "all-four benchmark sentinel",
        "backend": config["backend"], "entrypoint": config["entrypoint"],
        "atlas_manifest": config["data"]["atlas"], "grammar_manifest": config["data"]["grammar"],
        "registry_version": registry["registry_version"], "registry_declared_digest": registry["digest"],
        "rules": len(native._rules), "interfaces": len(native._interfaces),
        "raw_types": len(native.registry.raw_types), "rules_digest": native._rules_digest,
        "source_pins": [file_pin(path) for path in sorted(set(pinned_paths))],
        "snapshots": [config_ref, client_ref, inventory_ref],
        "allowed_visibility": ["repository operating protocol", "current configuration path and source-byte pins",
                               "stable benchmark client v31 specs", "native interface inventory and guard code"],
        "excluded_visibility": ["Theory359 scope or expected conclusions", "separate prior campaign conclusion packets",
                                "literature corpora, source cards, searches or source text", "historical positive constructor inputs"],
        "unavoidable_configuration_fields": "current config and stable client bytes are frozen intact; campaign_state and status prose are not used to select or adjudicate probes",
        "search_bounds": {"exact_requested_output_sorts": 19, "interface_limit_per_sort": 64,
                          "visible_rules": 396, "visible_interfaces": 408,
                          "supplied_raw_objects": 0, "historical_catalogue": False,
                          "positive_constructor_executions": 0, "literature_queries": 0,
                          "planning_depth": 0, "learned_proposals": 0,
                          "hostile_new_receiver_schema_calls": 10,
                          "inventory_rule_and_interface_matching": "exhaustive equality on exact declared output sorts",
                          "guard_rejection_tests": "unknown raw source card; extra authority field; stale digest; intermediate output cast; missing exact goal; empty alternatives; theorem-status claim; source-reference input; hostile schemas at all10 current native ports"},
        "success_criteria": "all15 hard gates and four global targets receive exact inventory receipts; hostile casts cannot silently become certificates; preserve all client guards and normalized residuals",
        "non_claims": ["inventory absence is not a mathematical impossibility", "sort matching is not semantic applicability",
                       "constructor presence is not a benchmark discharge", "schema rejection is not receiver-level mathematical proof"],
        "reopening_conditions": ["new exact typed producer or interface matching a named target",
                                 "actual receiver-local inputs and a full target-local discharge certificate",
                                 "changed atlas/grammar/backend/guards requiring a new freeze"],
    }
    ref = write("freeze.json", freeze_packet)
    print(json.dumps(ref, sort_keys=True))


def test_call(label, fn, payload):
    try:
        result = fn()
        return {"id":label, "payload":payload, "rejected":False, "result":result,
                "authority":"hostile guard probe only"}
    except Exception as exc:
        return {"id":label, "payload":payload, "rejected":True,
                "exception":type(exc).__name__, "message":str(exc),
                "status":getattr(exc,"status",None), "authority":"exact guard-rejection receipt"}


def probe():
    assert current_commit() == BASELINE
    frozen = json.loads((OUT / "freeze.json").read_text())
    for pin in frozen["source_pins"] + frozen["snapshots"]:
        assert file_pin(pin["path"])["sha256"] == pin["sha256"], pin["path"]
    native = engine([])
    inv = json.loads((OUT / "native-inventory.json").read_text())
    assert inventory(native) == inv
    specs = json.loads((OUT / "client-slice.json").read_text())
    sentinels = []
    for spec in specs:
        outputs = [(o["id"],o["expected_type"],o["discharge_test"]) for o in spec["hard_obligations"]]
        outputs.append((spec["client_id"]+":GLOBAL-TARGET",spec["target_interface"],"full named global benchmark target"))
        receipts = []
        for obligation_id,output_sort,test in outputs:
            discovery = discover(native, output_sort, limit=64)
            matching_rules = [r for r in inv["rules"] if r["output"] == output_sort]
            receipts.append({"obligation_id":obligation_id,"expected_type":output_sort,
                             "discharge_test":test,"discovery":discovery,
                             "matching_rule_signatures":matching_rules,
                             "actual_typed_inputs_supplied":0,
                             "native_payload_guards_checked":False,
                             "missing_actual_typed_inputs": discovery["holes"] or [{
                                 "op":"missing-reviewed-receiver-and-actual-inputs", "expected_type":output_sort,
                                 "required":"producer, same-carrier raw inputs and full local discharge certificate"}],
                             "bounded_conclusion":"no benchmark discharge from exact inventory under the pinned empty-input sentinel"})
        sentinels.append({"client_id":spec["client_id"],"spec_version":spec["spec_version"],
                          "baseline_spec_digest":spec["digest"],"baseline_spec_file_sha256":spec["spec_file_sha256"],
                          "type_guards":spec["type_guards"],"forbidden_relaxations":spec["forbidden_relaxations"],
                          "hostile_controls":spec["hostile_controls"],"normalized_residuals_before":spec["normalized_residuals"],
                          "normalized_residuals_after":spec["normalized_residuals"],
                          "residual_sha256":sha256(encoded(spec["normalized_residuals"])).hexdigest(),
                          "receipts":receipts,"hard_discharge_count":0,
                          "classification":"unchanged-open under frozen inventory and zero supplied actual inputs",
                          "reopening_condition":spec["reopening_policy"]})
    sentinel_ref = write("sentinel-results.json",sentinels)
    raw_sort = "Theory358AffinePhaseInput"
    tests = []
    raw = [{"id":"source-only","type":"SourceMechanismCard","value":{"authority":"source-scoped"}}]
    tests.append(test_call("unregistered-source-card-raw-cast",lambda:ObjectRegistry(raw,extra_raw_types=native.registry.raw_types),raw))
    raw = [{"id":"source-authority","type":raw_sort,"value":{},"authority":"proved"}]
    tests.append(test_call("extra-authority-field-schema-cast",lambda:ObjectRegistry(raw,extra_raw_types=native.registry.raw_types),raw))
    raw = [{"id":"stale-payload","type":raw_sort,"value":{},"digest":"0"*64}]
    tests.append(test_call("stale-payload-digest",lambda:ObjectRegistry(raw,extra_raw_types=native.registry.raw_types),raw))
    raw = [{"id":"forged-output","type":"Theory358AffinePhaseConstruction","value":{"source_id":"not-a-receiver"}}]
    tests.append(test_call("unverified-intermediate-output-cast",lambda:ObjectRegistry(raw,extra_raw_types=native.registry.raw_types),raw))
    goal = {"output_type":"GlobalAlgebraicCycleRealization"}
    tests.append(test_call("target-sort-only-is-not-a-goal",lambda:native.plan(goal,max_steps=1,max_nodes=1,max_candidates=1),goal))
    goal = {"output_type":"GlobalAlgebraicCycleRealization","alternatives":[],"accepted_statuses":["constructed"],"label":"blind"}
    tests.append(test_call("empty-alternatives-have-no-route",lambda:native.plan(goal,max_steps=1,max_nodes=1,max_candidates=1),goal))
    goal = {"output_type":"GlobalAlgebraicCycleRealization","alternatives":[{"rule":"source-cast","inputs":[]}],"accepted_statuses":["proved"],"label":"blind"}
    tests.append(test_call("theorem-status-cannot-promote",lambda:native.plan(goal,max_steps=1,max_nodes=1,max_candidates=1),goal))
    request = {"interface":"affine-marked-phase-comparison","inputs":["source:invented-paper:theorem-1"]}
    tests.append(test_call("source-reference-is-not-raw-input",lambda:native.translate(request),request))
    request = {"interface":"affine-marked-phase-comparison","inputs":[],"authority":"source-scoped"}
    tests.append(test_call("request-extra-source-authority-schema",lambda:native.translate(request),request))
    from theory358_interfaces import SPECS
    for name,input_type,output_type,fn in SPECS:
        fake = {"source_id":"blind-invented-source","authority":"source-scoped","expected_type":input_type}
        tests.append(test_call("source-only-payload-at-"+name,lambda fn=fn,fake=fake:fn(fake),fake))
    assert len(tests) == 19
    guard_ref = write("hostile-guard-results.json",tests)
    hard_count = sum(len(s["receipts"])-1 for s in sentinels)
    all_receipts = [r for s in sentinels for r in s["receipts"]]
    packet = {"schema":"Theory359BlindHaloAdvisoryPacket-v1","campaign":"Theory359",
              "repository_commit":BASELINE,"freeze":file_pin(str((OUT/"freeze.json").relative_to(ROOT))),
              "evidence":[sentinel_ref,guard_ref],"automatic_promotions":0,
              "authority":"computationally checked interface inventory and schema guard rejections; mathematical adjudication remains root-local",
              "clients":len(sentinels),"hard_gates_examined":hard_count,"global_targets_examined":len(sentinels),
              "matched_interfaces":sum(len(r["discovery"]["matched_interfaces"]) for r in all_receipts),
              "matching_rules":sum(len(r["matching_rule_signatures"]) for r in all_receipts),
              "source_cast_or_schema_hostiles":len(tests),"hostile_rejections":sum(t["rejected"] for t in tests),
              "positive_constructor_replays":0,"literature_queries":0,"native_receiver_schema_hostiles":len(SPECS),
              "hard_discharges":0,"deep_attack_trigger_from_inventory":False,
              "hypotheses":["A new exact producer with actual receiver-local input and all standing guards could change these bounded receipts.",
                            "Shared missing-native-output residual syntax alone does not justify a common mathematical adapter."],
              "falsifiers":["A registered target output omitted from the frozen exhaustive rule/interface inventory would invalidate the inventory conclusion.",
                            "Acceptance of a source-only card as a checked construction would invalidate the source-cast boundary receipt."],
              "bounded_conclusion":"All15 standing hard gates and four global targets retain their exact residuals in this frozen interface-only, empty-input sentinel. This is not a no-path theorem and says nothing about future producers or actual inputs.",
              "reopening_conditions":frozen["reopening_conditions"],
              "blind_integrity":"No Theory359 frontier, source corpus, prior positive input or separate prior campaign conclusion packet consumed. Current configuration and stable client bytes contain inherited metadata; those fields do not drive probes or conclusions."}
    ref = write("blind-packet.json",packet)
    write("blind-freeze-manifest.json",{"schema":"Theory359BlindFreezeManifest-v1","packet":ref,
                                        "artifacts":[file_pin(str(p.relative_to(ROOT))) for p in sorted(OUT.iterdir())
                                                     if p.is_file() and p.name != "blind-freeze-manifest.json"],
                                        "automatic_promotions":0,"append_only":True})
    print(json.dumps(ref,sort_keys=True))
    print(json.dumps({k:packet[k] for k in ["hard_gates_examined","global_targets_examined","matched_interfaces","matching_rules","source_cast_or_schema_hostiles","hostile_rejections"]},sort_keys=True))


if __name__ == "__main__":
    {"freeze":freeze,"probe":probe}[sys.argv[1]]()
