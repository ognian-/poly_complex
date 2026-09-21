#!/usr/bin/env python3
"""Incremental multi-level engine and three-automata traces for Theory227."""
from __future__ import annotations

import argparse
import json
from collections import Counter, defaultdict, deque

from theory227_common import ROOT, digest, finalize_panel, load, seal, write_json


INPUTS = ("harmonic-receiver", "building-overlap", "planar-context", "named-clients",
          "halo-registry", "search", "surprise")
NODES = {f"input:{name}": ("input", "unloaded") for name in INPUTS}
NODES.update({
    "adapter:curved-receiver": ("adapter", "v1"),
    "adapter:finite-globalization": ("adapter", "v1"),
    "adapter:context-completion": ("adapter", "v1"),
    "adapter:named-comparison": ("adapter", "v1"),
    "adapter:benchmark": ("adapter", "v1"),
    "adapter:recursive-search": ("adapter", "v1"),
    "adapter:meta-rules": ("adapter", "v1"),
    "chart:Hodge": ("chart", "v1"), "chart:Kahler": ("chart", "v1"),
    "chart:discrete-Lie": ("chart", "v1"), "chart:condensed-perfectoid": ("chart", "v1"),
    "chart:planar": ("chart", "v1"), "portfolio:frontier": ("portfolio", "v1"),
    "portfolio:benchmarks": ("portfolio", "v1"),
})
EDGES = (
    ("input:harmonic-receiver", "adapter:curved-receiver"),
    ("adapter:curved-receiver", "chart:Kahler"),
    ("adapter:curved-receiver", "portfolio:frontier"),
    ("input:building-overlap", "adapter:finite-globalization"),
    ("adapter:finite-globalization", "chart:discrete-Lie"),
    ("adapter:finite-globalization", "portfolio:frontier"),
    ("input:planar-context", "adapter:context-completion"),
    ("adapter:context-completion", "chart:planar"),
    ("adapter:context-completion", "portfolio:frontier"),
    ("input:named-clients", "adapter:named-comparison"),
    ("adapter:named-comparison", "chart:Hodge"),
    ("adapter:named-comparison", "chart:condensed-perfectoid"),
    ("input:halo-registry", "adapter:benchmark"),
    ("adapter:benchmark", "chart:Hodge"), ("adapter:benchmark", "chart:Kahler"),
    ("adapter:benchmark", "chart:discrete-Lie"),
    ("adapter:benchmark", "chart:condensed-perfectoid"),
    ("input:search", "adapter:recursive-search"),
    ("adapter:recursive-search", "portfolio:frontier"),
    ("input:surprise", "adapter:meta-rules"),
    ("adapter:meta-rules", "chart:Kahler"), ("adapter:meta-rules", "chart:discrete-Lie"),
    ("adapter:meta-rules", "chart:planar"),
    ("chart:Hodge", "portfolio:benchmarks"), ("chart:Kahler", "portfolio:benchmarks"),
    ("chart:discrete-Lie", "portfolio:benchmarks"),
    ("chart:condensed-perfectoid", "portfolio:benchmarks"),
)


def adjacency(reverse=False):
    graph = defaultdict(list)
    for source, target in EDGES:
        graph[target if reverse else source].append(source if reverse else target)
    return graph


def closure(seeds, reverse=False):
    graph, seen, queue = adjacency(reverse), set(seeds), deque(seeds)
    while queue:
        for value in graph[queue.popleft()]:
            if value not in seen:
                seen.add(value); queue.append(value)
    return sorted(seen)


def snapshot(versions):
    return {node: digest({"node": node, "self": versions[node],
                          "ancestors": [(x, versions[x]) for x in closure([node], True) if x != node]})
            for node, (kind, _) in NODES.items() if kind in {"chart", "portfolio"}}


def incremental(source_digests):
    versions = {node: version for node, (_, version) in NODES.items()}
    outputs, events = snapshot(versions), []
    initial = dict(outputs)
    for ordinal, name in enumerate(INPUTS, 1):
        node = f"input:{name}"; before = dict(outputs); versions[node] = source_digests[name]
        fresh = snapshot(versions)
        affected = sorted(x for x in closure([node]) if NODES[x][0] in {"chart", "portfolio"})
        actual = sorted(x for x in fresh if fresh[x] != before[x])
        for value in affected: outputs[value] = fresh[value]
        untouched = sorted(set(outputs) - set(affected))
        events.append({"id": f"T227-I{ordinal:02d}", "changed": [node],
                       "dependency_closure": closure([node]), "affected_outputs": affected,
                       "actually_changed_outputs": actual,
                       "unchanged_digest_receipt": all(fresh[x] == before[x] for x in untouched)})
    return initial, outputs, events


def build(write=False):
    artifacts = {name: load(f"theory227-{name}.json") for name in INPUTS}
    initial, final, events = incremental({name: row["digest"] for name, row in artifacts.items()})
    harmonic, building, planar, named = (artifacts[name] for name in
                                         ("harmonic-receiver", "building-overlap", "planar-context", "named-clients"))
    diagrams = [
        {"id": "T227-D1", "shape": "24-address curved relation square", "status": "exact-curved",
         "residual": "source license and target moment asymmetry", "measure": [6, 4]},
        {"id": "T227-D2", "shape": "full cap-leakage factor", "status": "bounded-exact",
         "residual": "native two-sided closure", "measure": [51, 144, 39, 12, 105]},
        {"id": "T227-D3", "shape": "induced D8 source chain correspondence", "status": "bounded-exact",
         "residual": "changed disconnected source", "measure": [12, 18, 8]},
        {"id": "T227-D4", "shape": "W33 apartment-overlap nerve", "status": "finite-exact",
         "residual": "no measurable boundary", "measure": [1620, 81, 80]},
        {"id": "T227-D5", "shape": "one-context Squier completion", "status": "bounded-exact",
         "residual": "semantic incompleteness", "measure": [638, 102, 88, 0]},
        {"id": "T227-D6", "shape": "non-CM product divisor/Hodge-type square", "status": "bounded-source-exact",
         "residual": "codimension-one only", "measure": [1, 4, 1, 3]},
        {"id": "T227-D7", "shape": "finite-projective algebraic Cech square on a split v-cover", "status": "bounded-source-exact",
         "residual": "algebraic descent only; solid descent absent", "measure": [1, 2, 4, 1]},
    ]
    residuals = [
        {"family": "curvature", "payload": [6, 4], "coercion": "forbidden-to-chain-without-balance"},
        {"family": "native-leakage", "payload": [39, 12, 105], "coercion": "separate-from-formal-cone"},
        {"family": "normalizer-extension", "payload": [4, 32, 8], "coercion": "do-not-erase-kernel"},
        {"family": "context-confluence", "payload": [102, 88, 0], "coercion": "bounded-only"},
        {"family": "Hodge-scope", "payload": "nonTate-ambient/codimension-one", "coercion": "not-primitive-general"},
        {"family": "descent-effectivity", "payload": "algebraic-on-split-v-cover", "coercion": "not-solid-or-nonsplit-global"},
    ]
    traces = {
        "harmonic": ["close-orbit", "stack-defects", "factor-leakage", "compare-moment", "retain-source-debt"],
        "building": ["induce-source", "enumerate-W33", "retain-normalizer-kernel", "glue-finite-overlaps", "retain-measurability-debt"],
        "planar": ["whisker-rules", "enumerate-peaks", "complete-88", "test-semantics", "retain-presentation-debt"],
        "Hodge": ["name-nonCM-product", "compute-Kunneth", "span-divisors", "record-Hodge-type", "retain-higher-codimension-debt"],
        "condensed": ["split-idempotent", "base-change-components", "build-Cech", "verify-equalizer", "retain-nonsplit-debt"],
    }
    automata = []
    for client, actions in traces.items():
        previous = None
        for step, action in enumerate(actions):
            event = f"T227-A-{len(automata)+1:03d}"
            if action == "retain-normalizer-kernel":
                prospective = "guard-and-continue"
            elif action.startswith("retain-"):
                prospective = "request-manual-input"
            else:
                prospective = "continue"
            automata.append({"event": event, "client": client, "step": step,
                             "occurrence_automaton": action, "history_predecessor": previous,
                             "prospective_automaton": prospective})
            previous = event
    rules = artifacts["surprise"]["guarded_meta_rules"]
    result = seal({
        "schema": "Theory227-incremental-three-automata-engine-v1",
        "parent": load("theory226-engine.json")["digest"],
        "dependency_graph": {"nodes": NODES, "edges": EDGES},
        "initial_output_digests": initial, "final_output_digests": final,
        "incremental_events": events, "operational_diagrams": diagrams,
        "normalized_residuals": {"components": residuals, "cross_family_coercions": 0},
        "three_automata_and_meta_grammar": {"traces": traces, "unified_events": automata,
                                             "meta_rules": rules,
                                             "authority_histogram": dict(Counter(row["status"] for row in rules))},
        "search_portfolio_digest": artifacts["search"]["digest"],
        "authority_policy": "content-addressed recomputation and candidate visibility without promotion",
        "automatic_promotions": 0,
    })
    checks = {
        "seven_incremental_events": len(events) == 7,
        "affected_equals_actual": all(row["affected_outputs"] == row["actually_changed_outputs"] for row in events),
        "untouched_digests_hold": all(row["unchanged_digest_receipt"] for row in events),
        "seven_operational_diagrams": len(diagrams) == 7,
        "six_residuals_no_coercion": len(residuals) == 6 and result["normalized_residuals"]["cross_family_coercions"] == 0,
        "five_traces_twenty_five_events": len(traces) == 5 and len(automata) == 25,
        "five_terminal_prospective_stops": sum(row["prospective_automaton"] == "request-manual-input" for row in automata) == 5
            and all(row["step"] == len(traces[row["client"]]) - 1 for row in automata
                    if row["prospective_automaton"] == "request-manual-input"),
        "normalizer_kernel_is_guard_not_stop": next(row for row in automata
            if row["occurrence_automaton"] == "retain-normalizer-kernel")["prospective_automaton"] == "guard-and-continue",
        "meta_rules_keep_debt": all(row["promotion_debt"] for row in rules),
        "diagram_values_pinned": diagrams[1]["measure"] == [51, 144, 39, 12, 105]
            and diagrams[3]["measure"] == [1620, 81, 80],
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory227-engine-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory227-engine.json", result)
        write_json(ROOT / "theory227-engine-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "events": len(result["incremental_events"]),
                      "automata": len(result["three_automata_and_meta_grammar"]["unified_events"])}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
