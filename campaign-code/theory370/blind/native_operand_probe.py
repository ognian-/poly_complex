#!/usr/bin/env python3
"""Bounded receiver-local sentinel; no atlas engine or literature calls."""
from copy import deepcopy
from hashlib import sha256
from pathlib import Path
import importlib
import json
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT / "apoly"))

PROBES = {
    "classical-hodge": ("theory315_services", "hodge", "search-examples/t315-supplied-isogeny-cycle-inputs.json", "SuppliedIsogenyCycleInput", "NativeCertificateParametricNonTateCycleRecipe", ["left_map", "receiver", "coefficient"]),
    "categorical-kahler": ("theory347_services", "actions", "search-examples/t347-actions-moment-inputs.json", "Theory347ActionCorrespondenceInput-v1", "NativeHamiltonianAndLatticeCorrespondenceTests", ["moment_receiver", "cotangent_sign", "negative_generator"]),
    "discrete-lie": ("theory347_services", "actions", "search-examples/t347-actions-lattice-inputs.json", "Theory347ActionCorrespondenceInput-v1", "NativeHamiltonianAndLatticeCorrespondenceTests", ["lattice_receiver", "module_trace", "cocycle_claim"]),
    "condensed-perfectoid": ("theory331_services", "completion", "search-examples/t331-completion-finite-free-sections-inputs.json", "ContinuousFractureInput", "NativeContinuousFracture", ["tensor_category", "topology", "site"]),
}

def digest(value):
    return sha256(json.dumps(value, sort_keys=True, separators=(",", ":")).encode()).hexdigest()

def main(client):
    outpath = HERE / (client + "-native-probe-v1.json")
    if outpath.exists():
        raise SystemExit("append-only probe already exists")
    module, function, rel, insort, outsort, fields = PROBES[client]
    fixture_path = ROOT / rel
    given = json.loads(fixture_path.read_text())
    assert len(given) == 1 and given[0]["type"] == insort
    packet = given[0]["value"]
    fn = getattr(importlib.import_module(module), function)
    try:
        accepted = fn(deepcopy(packet))
    except ValueError as error:
        # Preserve fail-stop before testing receiver mathematics. Do not
        # monkeypatch verification or re-label a rejected operation as live.
        if client != "classical-hodge" or str(error) != "changed runtime dependency: AGENTS.md":
            raise
        deps_path = ROOT / "theory315-runtime-dependencies.json"
        deps = json.loads(deps_path.read_text())
        expected_agents = next(r["sha256"] for r in deps["pins"] if r["path"] == "AGENTS.md")
        actual_agents = sha256((ROOT / "AGENTS.md").read_bytes()).hexdigest()
        assert expected_agents != actual_agents
        required_fields = {"coefficient", "receiver", "beta", "left_map", "right_map", "left_channel", "right_channel", "native_degree"}
        assert set(packet) == required_fields
        assert packet["coefficient"] == "Q" and packet["receiver"] == "native-N2222-supplied-isogeny-maps"
        result = {
            "schema": "Theory370BlindNativeOperandProbe-v1", "client_id": client,
            "module": module, "function": function, "input_path": rel,
            "input_bytes": fixture_path.stat().st_size,
            "input_sha256": sha256(fixture_path.read_bytes()).hexdigest(),
            "input_sort": insort, "declared_output_sort": outsort,
            "actual_serialized_output_sort": None,
            "positive_supplied_receiver_accepted": False,
            "positive_execution_status": "fail-stop at historical dependency verifier before native receiver",
            "exception": "ValueError", "reason": str(error),
            "dependency_manifest_path": str(deps_path.relative_to(ROOT)),
            "dependency_manifest_sha256": sha256(deps_path.read_bytes()).hexdigest(),
            "mismatched_dependency": {"path": "AGENTS.md", "expected_sha256": expected_agents, "actual_sha256": actual_agents},
            "static_operand_checks": {"exact_required_field_set": True, "declared_coefficient": "Q", "same_native_receiver": True,
                                      "required_fields": sorted(required_fields), "checked_map_operands_present": True,
                                      "source_receiver_function": "apoly/theory315_hodge.py:receive_packet"},
            "hostile_operand_checks": [], "hostile_checks_rejected": 0,
            "hostile_checks_status": "not executed after positive fail-stop; dependency failure is not receiver operand rejection",
            "standing_expected_output_types": [o["expected_type"] for o in json.loads((ROOT / "benchmark-clients" / (client + "-v31.json")).read_text())["hard_obligations"]],
            "exact_standing_type_matches": [],
            "authority": "exact direct-service fail-stop and static literal contract check only",
            "scope": "direct inherited wrapper; full current backend not initialized or diagnosed; no theorem revalidation",
            "reopening_condition": "main agent verifies the actual current frontend's inherited verifier policy; any repair requires a reviewed dependency closure, never suppression of a failed guard",
            "new_native_discharges": 0, "automatic_promotions": 0,
        }
        outpath.write_text(json.dumps(result, sort_keys=True, indent=2) + "\n")
        print(json.dumps({"client": client, "positive": False, "fail_stop": str(error), "output": str(outpath.relative_to(ROOT)), "sha256": sha256(outpath.read_bytes()).hexdigest()}))
        return
    assert accepted.get("automatic_promotions") == 0
    actual_sort = accepted.get("output_sort", accepted.get("output_kind"))
    # The completion service returns its analysis directly; its output sort
    # is the independently pinned interface declaration, not an inferred cast.
    if client == "condensed-perfectoid":
        assert actual_sort is None
    else:
        assert actual_sort == outsort
    hostile = []
    for key in fields:
        bad = deepcopy(packet)
        del bad[key]
        try:
            fn(bad)
        except ValueError as error:
            hostile.append({"mutation": "delete required field", "field": key,
                            "rejected": True, "exception": "ValueError", "reason": str(error)})
        else:
            raise AssertionError("missing operand was accepted: " + key)
    # A nominal standing type cannot substitute for the supplied receiver packet.
    try:
        fn({"type": json.loads((ROOT / "benchmark-clients" / (client + "-v31.json")).read_text())["target_interface"]})
    except ValueError as error:
        hostile.append({"mutation": "standalone target type label", "rejected": True,
                        "exception": "ValueError", "reason": str(error)})
    else:
        raise AssertionError("target label was accepted as native input")
    expected = [o["expected_type"] for o in json.loads((ROOT / "benchmark-clients" / (client + "-v31.json")).read_text())["hard_obligations"]]
    assert outsort not in expected
    summary = {}
    if client == "classical-hodge":
        summary = {k: accepted[k] for k in ["receiver", "coefficient", "receiver_rank", "middle_Hodge_rank", "cycle_rank", "new_uniform_rank", "root_cover"]}
    elif client in ["categorical-kahler", "discrete-lie"]:
        result = accepted["analysis"]["result"]
        summary = {k: result[k] for k in ["mode", "native_output_sort"]}
        for k in ["indices", "groups", "negative_generator", "geometric_receiver", "scope", "global_benchmark_claimed"]:
            if k in result: summary[k] = result[k]
    else:
        summary = {k: accepted[k] for k in ["receiver", "tensor_map_injective", "tensor_map_surjective", "solid_tensor_or_perfectoid_identification", "derived_x_completion_of_tensor"] if k in accepted}
    result = {
        "schema": "Theory370BlindNativeOperandProbe-v1", "client_id": client,
        "module": module, "function": function, "input_path": rel,
        "input_bytes": fixture_path.stat().st_size,
        "input_sha256": sha256(fixture_path.read_bytes()).hexdigest(),
        "input_sort": insort, "declared_output_sort": outsort,
        "actual_serialized_output_sort": actual_sort,
        "standing_expected_output_types": expected,
        "exact_standing_type_matches": [],
        "positive_supplied_receiver_accepted": True,
        "positive_output_canonical_sha256": digest(accepted), "positive_output": accepted,
        "positive_summary": summary,
        "hostile_operand_checks": hostile, "hostile_checks_rejected": len(hostile),
        "authority": "exact receiver-local execution only; full mathematical proof authority is not revalidated",
        "scope": "one supplied fixture and four malformed/type-label packets; no full atlas route enumeration",
        "new_native_discharges": 0, "automatic_promotions": 0,
    }
    outpath.write_text(json.dumps(result, sort_keys=True, indent=2) + "\n")
    print(json.dumps({"client": client, "positive": True, "rejections": len(hostile), "output": str(outpath.relative_to(ROOT)), "sha256": sha256(outpath.read_bytes()).hexdigest()}))

if __name__ == "__main__":
    main(sys.argv[1])
