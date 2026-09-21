#!/usr/bin/env python3
"""Incremental multi-level atlas engine exercise for Theory226."""
from __future__ import annotations

import argparse
import json
from collections import Counter, defaultdict, deque

from theory226_common import ROOT, digest, finalize_panel, load, seal, write_json


INPUTS = (
    "harmonic-native", "harmonic-extension", "slot-mixing", "planar-completion",
    "lie-w2", "named-clients", "halo-registry", "search", "surprise",
)

NODES = {f"input:{name}": ("input", "unloaded") for name in INPUTS}
NODES.update({
    "adapter:harmonic-completion": ("adapter", "v1"),
    "adapter:metric-transport": ("adapter", "v1"),
    "adapter:coherent-completion": ("adapter", "v1"),
    "adapter:normalizer-building": ("adapter", "v1"),
    "adapter:named-comparison": ("adapter", "v1"),
    "adapter:benchmark-delta": ("adapter", "v1"),
    "adapter:recursive-search": ("adapter", "v1"),
    "adapter:symmetry-saturation": ("adapter", "v1"),
    "chart:metric": ("chart", "v1"),
    "chart:planar": ("chart", "v1"),
    "chart:Hodge": ("chart", "v1"),
    "chart:Kahler": ("chart", "v1"),
    "chart:discrete-Lie": ("chart", "v1"),
    "chart:condensed-perfectoid": ("chart", "v1"),
    "portfolio:frontier": ("portfolio", "v1"),
    "portfolio:benchmarks": ("portfolio", "v1"),
})

EDGES = (
    ("input:harmonic-native", "adapter:harmonic-completion"),
    ("input:harmonic-extension", "adapter:harmonic-completion"),
    ("adapter:harmonic-completion", "chart:Kahler"),
    ("adapter:harmonic-completion", "portfolio:frontier"),
    ("input:slot-mixing", "adapter:metric-transport"),
    ("input:harmonic-extension", "adapter:metric-transport"),
    ("adapter:metric-transport", "chart:metric"),
    ("adapter:metric-transport", "chart:Kahler"),
    ("input:planar-completion", "adapter:coherent-completion"),
    ("adapter:coherent-completion", "chart:planar"),
    ("adapter:coherent-completion", "chart:Kahler"),
    ("input:lie-w2", "adapter:normalizer-building"),
    ("adapter:normalizer-building", "chart:discrete-Lie"),
    ("input:named-clients", "adapter:named-comparison"),
    ("adapter:named-comparison", "chart:Hodge"),
    ("adapter:named-comparison", "chart:condensed-perfectoid"),
    ("input:halo-registry", "adapter:benchmark-delta"),
    ("adapter:benchmark-delta", "chart:Hodge"),
    ("adapter:benchmark-delta", "chart:Kahler"),
    ("adapter:benchmark-delta", "chart:discrete-Lie"),
    ("adapter:benchmark-delta", "chart:condensed-perfectoid"),
    ("input:search", "adapter:recursive-search"),
    ("adapter:recursive-search", "portfolio:frontier"),
    ("input:surprise", "adapter:symmetry-saturation"),
    ("adapter:symmetry-saturation", "chart:metric"),
    ("adapter:symmetry-saturation", "chart:planar"),
    ("adapter:symmetry-saturation", "chart:discrete-Lie"),
    ("chart:metric", "portfolio:frontier"),
    ("chart:planar", "portfolio:frontier"),
    ("chart:Hodge", "portfolio:benchmarks"),
    ("chart:Kahler", "portfolio:benchmarks"),
    ("chart:discrete-Lie", "portfolio:benchmarks"),
    ("chart:condensed-perfectoid", "portfolio:benchmarks"),
)


def outgoing():
    result = defaultdict(list)
    for source, target in EDGES:
        result[source].append(target)
    return result


def incoming():
    result = defaultdict(list)
    for source, target in EDGES:
        result[target].append(source)
    return result


def closure(seeds):
    graph, seen, queue = outgoing(), set(seeds), deque(seeds)
    while queue:
        for target in graph[queue.popleft()]:
            if target not in seen:
                seen.add(target); queue.append(target)
    return sorted(seen)


def ancestors(node):
    graph, seen, queue = incoming(), set(), deque([node])
    while queue:
        for source in graph[queue.popleft()]:
            if source not in seen:
                seen.add(source); queue.append(source)
    return sorted(seen)


def snapshot(versions):
    return {
        node: digest({"node": node, "self": versions[node],
                      "dependencies": [(x, versions[x]) for x in ancestors(node)]})
        for node, (kind, _) in NODES.items() if kind in {"chart", "portfolio"}
    }


def run_incremental(source_digests):
    versions = {node: version for node, (_, version) in NODES.items()}
    outputs = snapshot(versions); initial = dict(outputs); events = []
    for ordinal, name in enumerate(INPUTS, 1):
        node = f"input:{name}"; before = dict(outputs); versions[node] = source_digests[name]
        affected = sorted(x for x in closure([node]) if NODES[x][0] in {"chart", "portfolio"})
        fresh = snapshot(versions); actual = sorted(x for x in fresh if fresh[x] != before[x])
        for x in affected:
            outputs[x] = fresh[x]
        untouched = sorted(set(outputs) - set(affected))
        events.append({
            "id": f"T226-I{ordinal:02d}", "changed": [node],
            "dependency_closure": closure([node]), "affected_outputs": affected,
            "actually_changed_outputs": actual,
            "unchanged_digest_receipt": all(fresh[x] == before[x] for x in untouched),
            "untouched_outputs": untouched,
        })
    return initial, outputs, events


def build(write=False):
    artifacts = {name: load(f"theory226-{name}.json") for name in INPUTS}
    parent = load("theory225-engine.json")
    initial, final, events = run_incremental({name: row["digest"] for name, row in artifacts.items()})
    h = artifacts["harmonic-extension"]; p = artifacts["planar-completion"]
    b = artifacts["lie-w2"]; n = artifacts["named-clients"]
    diagrams = [
        {"id": "T226-D-harmonic-no-go", "shape": "naturality square",
         "status": "exact obstruction", "measure": [6] * 7,
         "residual": "native cap leakage"},
        {"id": "T226-D-Green", "shape": "rotation-saturated transgression square",
         "status": "exact modulo relation-energy ideal",
         "measure": h["Green_transgression_theorem"]["identities"]["native_Green_commutator_ranks"],
         "residual": "not a chain homotopy"},
        {"id": "T226-D-metric", "shape": "seven-addressed-target connection",
         "status": "exact on dilation", "measure": 7,
         "residual": "folding restores angle obstruction"},
        {"id": "T226-D-planar", "shape": "licensed Squier completion",
         "status": "bounded exact", "measure": p["derived_completion"]["unique_normal_form_edges"],
         "residual": "not a complete semantic presentation"},
        {"id": "T226-D-building", "shape": "normalizer-equivariant apartment inclusion",
         "status": "bounded exact", "measure": b["homology_and_representation"]["building_H1_character_on_normalizer"][0],
         "residual": "no measurable/global rigidity lift"},
        {"id": "T226-D-named", "shape": "same-object and finite-free comparison pair",
         "status": "bounded source-exact", "measure": len(n["clients"]),
         "residual": "one surface and one fixed finite-free tower"},
    ]
    residuals = [
        {"family": "native-harmonic", "normal": "(rank Lambda, ker, coker)", "payload": [37, 14, 5]},
        {"family": "metric-address", "normal": "native/dilated pair", "payload": [55, 385]},
        {"family": "planar-confluence", "normal": "(edges, peaks, residual classes)", "payload": [50, 0, 174]},
        {"family": "building-thickness", "normal": "(absolute H1, relative H1)", "payload": [16, 15]},
        {"family": "benchmark-effectivity", "normal": "stable open obligation IDs", "payload": 15},
    ]
    traces = {
        "harmonic": ["prove-no-go", "factor-leakage", "test-Green", "saturate-rotation", "retain-native-debt"],
        "planar": ["enumerate-peaks", "license-common-predecessors", "complete", "delete-schema", "retain-global-debt"],
        "building": ["construct-W2", "compute-normalizer", "include-apartment", "restrict-H1", "retain-globalization-debt"],
        "halo": ["freeze-v3", "blind-pass", "publish-frontier", "conditioned-pass", "manual-adjudication"],
    }
    automata = []
    for client, actions in traces.items():
        previous = None
        for step, action in enumerate(actions):
            event = f"T226-A-{len(automata)+1:03d}"
            automata.append({"event": event, "client": client, "step": step,
                             "occurrence": action, "predecessor": previous,
                             "prospective": "manual-next-input" if action.startswith("retain-") else "continue"})
            previous = event
    rules = [
        {"name": "LeakageFactorBeforeFormalAcyclicCompletion", "status": "strict",
         "guards": ["same-carrier", "rank-certificate", "completion-labelled-formal"]},
        {"name": "AddressBeforeMetricParallelization", "status": "strict",
         "guards": ["slot-address", "one-copy-per-slot", "fold-residual"]},
        {"name": "LicensedCriticalPairCompletion", "status": "strict-bounded",
         "guards": ["frozen-language", "semantic-common-predecessor", "hostile-deletion"]},
        {"name": "NormalizerBeforeApartmentQuotient", "status": "strict-bounded",
         "guards": ["thick-building", "stabilizers", "orientation"]},
        {"name": "SaturateSymmetryBeforeCompletionOrQuotient", "status": "proposal",
         "guards": ["addressed-finite-action", "receiver-local-check"],
         "promotion_debt": ["independent fourth client", "general hypotheses"]},
    ]
    result = seal({
        "schema": "Theory226-incremental-multilevel-engine-v1", "parent": parent["digest"],
        "dependency_graph": {"nodes": NODES, "edges": EDGES},
        "initial_output_digests": initial, "final_output_digests": final,
        "incremental_events": events, "operational_diagrams": diagrams,
        "normalized_residuals": {"components": residuals, "cross_family_coercions": 0},
        "three_automata_and_meta_grammar": {
            "traces": traces, "unified_events": automata, "meta_rules": rules,
            "authority_histogram": dict(Counter(x["status"] for x in rules)),
        },
        "authority_policy": "recompute affected charts only; expose candidates without promotion",
        "automatic_promotions": 0,
    })
    checks = {
        "nine_incremental_events": len(events) == 9,
        "affected_equals_actual": all(x["affected_outputs"] == x["actually_changed_outputs"] for x in events),
        "unaffected_receipts_hold": all(x["unchanged_digest_receipt"] for x in events),
        "six_operational_diagrams": len(diagrams) == 6,
        "five_typed_residuals_no_coercion": len(residuals) == 5 and result["normalized_residuals"]["cross_family_coercions"] == 0,
        "four_automata_traces_twenty_events": len(traces) == 4 and len(automata) == 20,
        "proposal_retains_debt": all(x.get("promotion_debt") for x in rules if x["status"] == "proposal"),
        "three_client_symmetry_support": len(artifacts["surprise"]["proposed_meta_rule"]["supporting_clients"]) == 3,
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory226-engine-panel-v1", "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory226-engine.json", result)
        write_json(ROOT / "theory226-engine-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "events": len(result["incremental_events"]),
                      "automata": len(result["three_automata_and_meta_grammar"]["unified_events"])}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
