#!/usr/bin/env python3
"""Frozen blind native-interface sentinel; no queries or source intake.

Run with the installed Sage Python and apoly/tests on PYTHONPATH, as in
search-manual.md. This script writes advisory artifacts only beside itself.
"""
from __future__ import annotations

from copy import deepcopy
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent
BASELINE = "16952bedd1a1fac8336b15a09edff81786710b05"


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"))


def digest(value):
    return sha256(canonical(value).encode()).hexdigest()


def file_sha(path):
    return sha256((ROOT / path).read_bytes()).hexdigest()


def read(path):
    return json.loads((ROOT / path).read_text())


def write(name, value):
    (OUT / name).write_text(json.dumps(value, indent=2, sort_keys=True) + "\n")


def main():
    from theory357_interfaces import engine, SPECS
    from theory269_live_search import catalogue
    from theory269_search import discover

    registry_manifest = read("benchmark-clients/manifest-v31.json")
    halo = read("halo-deltas/theory357/manifest.json")
    previous = {c["client_id"]: c for c in halo["clients"]}
    native = engine(catalogue())
    snapshot = native.registry.snapshot()
    source_pins = dict(native._pins)
    explicit_pins = [
        "AGENTS.md", "benchmark-halo-protocol.md", "search-current.json",
        "search-manual.md", "atlas-deltas/theory357/atlas/manifest.json",
        "atlas-deltas/theory357/grammar-manifest.json",
        "benchmark-clients/manifest-v31.json", "halo-deltas/theory357/manifest.json",
        "adjudication/theory357/manifest.json", "apoly/theory357_search.py",
        "apoly/theory269_search.py", "apoly/theory269_live_search.py",
    ] + [c["path"] for c in registry_manifest["clients"]]
    pins = {**source_pins, **{p: file_sha(p) for p in explicit_pins}}
    resume = "--resume" in sys.argv
    cached_pins = json.loads((OUT / "baseline-pins.json").read_text()) if resume else None
    baseline_byte_checks = cached_pins["baseline_byte_checks"] if resume else []
    inherited_external_digest_pins = cached_pins["inherited_external_digest_pins"] if resume else []
    cached_all = ({r["path"]: r["sha256"] for r in baseline_byte_checks + inherited_external_digest_pins}
                  if resume else {})
    if resume:
        assert cached_all == pins, "resume changed frozen dependency pins"
        assert all(file_sha(p) == pins[p] for p in explicit_pins)
    for path, expected in ([] if resume else sorted(pins.items())):
        if not (ROOT / path).resolve().is_relative_to(ROOT):
            # Native verification hashes inherited named source dependencies.
            # Their contents are never exposed or interpreted in this lane.
            inherited_external_digest_pins.append({"path": path, "sha256": expected})
            continue
        old = subprocess.run(["git", "show", BASELINE + ":" + path], cwd=ROOT,
                             check=True, capture_output=True).stdout
        actual = sha256(old).hexdigest()
        assert actual == expected == file_sha(path), "changed baseline dependency: " + path
        baseline_byte_checks.append({"path": path, "sha256": actual})
    write("baseline-pins.json", {
        "schema": "Theory358BlindPins-v1", "repository_commit": BASELINE,
        "atlas_semantic_digest": read("atlas-deltas/theory357/atlas/manifest.json")["target_semantic_digest"],
        "grammar_semantic_digest": read("atlas-deltas/theory357/grammar-manifest.json")["target_digest"],
        "native_source_pins": source_pins, "baseline_byte_checks": baseline_byte_checks,
        "inherited_external_digest_pins": inherited_external_digest_pins,
        "external_source_policy": "Native guard verification only; no corpus content exposed, read semantically, queried or interpreted.",
        "automatic_promotions": 0,
    })
    signatures = {
        "rules": [{"name": n, "inputs": list(r.inputs), "output": r.output,
                   "contract_id": r.contract_id} for n, r in sorted(native._rules.items())],
        "interfaces": [{"name": n, "inputs": list(s.input_types), "output": s.output_type}
                       for n, s in sorted(native._interfaces.items())],
    }
    write("native-signatures.json", signatures)
    write("baseline-catalogue.json", snapshot)

    # This is only sort-level overapproximation. It neither executes payloads
    # nor proves that any syntactically available construction is applicable.
    visible = {r["type"] for r in snapshot["objects"].values()}
    layers = [sorted(visible)]
    for _ in range(4):
        new = {r.output for r in native._rules.values() if set(r.inputs) <= visible} - visible
        layers.append(sorted(new))
        visible |= new
    scans = json.loads((OUT / "interface-probes.json").read_text()) if resume else {}
    clients = []
    for entry in registry_manifest["clients"]:
        spec = read(entry["path"])
        old = previous[entry["client_id"]]
        guard_digest = digest(spec["type_guards"])
        residual_digest = digest(spec["normalized_residuals"])
        assert guard_digest == old["guard_digest_after"]
        assert residual_digest == old["residual_digest_after"]
        targets = [spec["target_interface"]] + [g["expected_type"] for g in spec["hard_obligations"]]
        for sort_name in targets + spec["initial_interfaces"]:
            if sort_name not in scans:
                scans[sort_name] = discover(native, sort_name, limit=4)
                scans[sort_name]["registered_rule_producers"] = [
                    r.name for r in native._rules.values() if r.output == sort_name]
                scans[sort_name]["sort_closure_visible_at_depth_4"] = sort_name in visible
        assert all(not scans[s]["matched_interfaces"] and not scans[s]["registered_rule_producers"] for s in targets)
        clients.append({
            "client_id": entry["client_id"], "spec_version": entry["spec_version"],
            "spec_path": entry["path"], "spec_canonical_self_digest": entry["digest"],
            "target_type": spec["target_interface"], "initial_interfaces": spec["initial_interfaces"],
            "guards": spec["type_guards"], "guard_digest_before": guard_digest,
            "guard_digest_after": guard_digest, "residual_digest_before": residual_digest,
            "residual_digest_after": residual_digest,
            "normalized_residuals": spec["normalized_residuals"],
            "gates": [{**deepcopy(g), "concrete_missing_input": next(
                h["concrete_missing_input"] for h in old["gates"] if h["id"] == g["id"]),
                "probe_ref": "interface-probes.json#/" + g["expected_type"]}
                for g in spec["hard_obligations"]],
            "hard_discharges": [], "candidate_references": [],
            "typed_delta": [], "status": "blind-baseline-open-no-change",
            "conclusion": "No registered macro interface or primitive rule produces the exact standing target/gate types in this frozen native registry.",
            "conclusion_class": "no progress under pinned grammar, atlas, guards, and bounds",
            "authority": "computationally checked interface inventory; advisory sentinel",
            "falsifiers": spec["forbidden_relaxations"],
            "hostile_controls": spec["hostile_controls"],
            "reopening_conditions": [
                "Review a native producer for an exact named gate output type with its receiver-local discharge certificate.",
                "Supply the concrete missing native input on the declared receiver; scoped constructor output alone is insufficient.",
                spec["reopening_policy"],
            ],
            "automatic_promotions": 0,
        })
    write("interface-probes.json", scans)

    ports = json.loads((OUT / "new-port-discovery.json").read_text()) if resume else []
    for name, input_sort, output_sort, _ in ([] if resume else SPECS):
        scan = discover(native, output_sort, limit=4)
        ports.append({"interface": name, "input_sort": input_sort, "output_sort": output_sort,
                      "baseline_discovery": scan})
    write("new-port-discovery.json", ports)

    # Synthetic metadata has no source identity or literature content. Claimed
    # raw sort matching must still fail the actual receiver ingress schema.
    metadata = {"schema": "Theory358SyntheticMetadata-v1", "description": "metadata only",
                "automatic_promotions": 0}
    given = catalogue() + [{"id": "blind-metadata-" + str(i), "type": ins,
                            "value": deepcopy(metadata)}
                           for i, (_, ins, _, _) in enumerate(SPECS)]
    hostile_native = engine(given)
    controls = []
    for i, (name, _, output_sort, _) in enumerate(SPECS):
        request = {"interface": name, "inputs": ["blind-metadata-" + str(i)]}
        binding = hostile_native.translate(request)
        assert binding["status"] == "bound"
        goal = binding["goal"]
        plan = hostile_native.plan(goal, max_steps=1, max_nodes=1, max_candidates=1)
        execution = hostile_native.execute(
            plan, goal=goal, reviewer="Theory358 blind sentinel; advisory guard check",
            evidence="Synthetic metadata-only packet; schema rejection only, no positive construction",
            checker_budget=1)
        assert execution["certificate"] is None
        assert execution["checker_calls"] == 1
        assert len(execution["events"]) == 1
        assert execution["events"][0]["result"]["status"] == "rejected"
        assert execution["automatic_promotions"] == 0
        controls.append({"interface": name, "request": request, "goal": goal,
                         "plan_digest": plan["digest"], "execution": execution,
                         "interpretation": "Receiver-local rejection of this synthetic metadata packet; not a no-path or impossibility theorem."})
    write("ingress-controls.json", controls)

    write("sentinel-packet.json", {
        "schema": "Theory358BlindBenchmarkSentinel-v1", "campaign": 358,
        "role": "fresh blind sentinel", "repository_commit": BASELINE,
        "exposure": {"new_campaign_scope_read": False, "successor_prose_read": False,
                     "new_campaign_conclusions_read": False, "mirrored_literature_read": False,
                     "inherited_source_dependencies_hashed_by_native_guard": True,
                     "query_federation_called": False, "mechanism_proposal_service_called": False},
        "baseline_native_registry": {"rule_count": len(native._rules),
            "interface_count": len(native._interfaces), "object_count": len(snapshot["objects"]),
            "registry_digest": native.registry.digest, "rules_digest": native._rules_digest,
            "signature_digest": digest(signatures)},
        "bounds": {"direct_interface_scan": "all 398 registered macro signatures and 386 primitive output signatures",
                   "per_sort_request_limit": 4, "sort_closure_depth": 4,
                   "positive_constructor_calls": 0, "synthetic_ingress_checker_calls": 4,
                   "ingress_plan_max_steps": 1, "ingress_plan_max_nodes": 1,
                   "ingress_plan_max_candidates": 1, "ingress_checker_budget_per_port": 1},
        "sort_closure_layers": layers, "clients": clients,
        "all_four_clients_received_sentinel": True, "standing_hard_gates": 15,
        "standing_hard_discharges": 0, "all_guard_and_residual_digests_unchanged": True,
        "main_agent_manual_adjudication_required": True,
        "authority_mutations": [], "automatic_promotions": 0,
        "nonclaims": ["No mathematical impossibility is inferred from absent registered producers.",
                      "No whole-atlas semantic route search or literature theorem matching was performed.",
                      "Scoped native partials from the inherited halo were not erased or reclassified.",
                      "Sort-closure visibility would be only a necessary syntactic condition; payload guards and receiver proofs remain independent."],
        "artifacts": ["baseline-pins.json", "baseline-catalogue.json", "native-signatures.json",
                      "interface-probes.json", "new-port-discovery.json", "ingress-controls.json"],
    })
    lines = ["# Theory358 blind benchmark sentinel", "",
             "Frozen before campaign scope, successor prose, new conclusions or mirrored literature were read.", "",
             f"Baseline `{BASELINE}`. The native registry contains {len(native._rules)} primitive rules, {len(native._interfaces)} macro interfaces and {len(snapshot['objects'])} supplied catalogue objects. Repository-local dependencies were compared with their exact bytes at the baseline commit. Inherited external source dependencies were hashed by the native guard only; their contents were never exposed or interpreted.", "",
             "All four clients retain their 15 open hard gates and their exact guard/residual digests. The actual signature scan found no registered native producer for any exact standing target or gate type. This is a bounded native-registry result, with no mathematical impossibility claim.", "",
             "| Client | Open gates | Exact native producer | Receipt |",
             "|---|---:|---|---|"]
    for c in clients:
        lines.append(f"| {c['client_id']} | {len(c['gates'])} | none registered | digest-preserving no change |")
    lines += ["", "The four new Theory357 ports retain explicit raw input holes in the baseline catalogue. A separate metadata-only packet, claimed under each port's raw sort, passed nominal translation and was rejected by each actual receiver schema with one checker call per port. No positive constructor was replayed, and no theorem, atlas, grammar or client authority changed.", "",
              "The packet preserves coefficient, domain, branch, grading, variance and native receiver guards; all concrete missing inputs and forbidden relaxations are in `sentinel-packet.json`. Reopen on a reviewed exact-type producer or a supplied native receiver certificate, a strict residual reduction, an exact obstruction, or a matching source theorem with its hypotheses intact.", "",
              "Bounds: direct scan of the complete frozen native signature inventory; four rounds of sort-only closure; at most four sort-matching requests; four one-step synthetic ingress checks. No federated query, mechanism proposal, whole-atlas semantic search or source intake ran. `automatic_promotions = 0`."]
    (OUT / "sentinel-packet.md").write_text("\n".join(lines) + "\n")
    paths = sorted(p for p in OUT.iterdir() if p.is_file() and p.name != "manifest.json")
    write("manifest.json", {"schema": "Theory358BlindArtifactManifest-v1", "campaign": 358,
        "repository_commit": BASELINE, "frozen_blind": True, "automatic_promotions": 0,
        "files": [{"path": str(p.relative_to(ROOT)), "sha256": sha256(p.read_bytes()).hexdigest()}
                  for p in paths]})
    print(canonical({"frozen": True, "packet_sha256": file_sha(str((OUT / "sentinel-packet.json").relative_to(ROOT))),
                     "clients": 4, "hard_gates": 15, "hard_discharges": 0,
                     "ingress_rejections": len(controls), "automatic_promotions": 0}))


if __name__ == "__main__":
    main()
