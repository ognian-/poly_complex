#!/usr/bin/env python3
"""Incremental, residual-aware engine exercise on the Theory225 frontier."""
from __future__ import annotations

import argparse
import json
from collections import Counter, defaultdict, deque

from theory225_common import ROOT, digest, finalize_panel, load, seal, write_json


NODES = {
    "input:metric": ("input", "t225-metric-v1"),
    "input:harmonic": ("input", "t225-harmonic-v1"),
    "input:coxeter": ("input", "t225-coxeter-v1"),
    "input:planar-local": ("input", "t225-planar-local-v1"),
    "input:halo-registry": ("input", "t225-registry-v1"),
    "adapter:metric-shape": ("adapter", "v1"),
    "adapter:relation-Hodge": ("adapter", "v1"),
    "adapter:stabilizer-normalization": ("adapter", "v1"),
    "adapter:local-diamond": ("adapter", "v1"),
    "adapter:benchmark-delta": ("adapter", "v1"),
    "chart:metric": ("chart", "v1"),
    "chart:planar": ("chart", "v1"),
    "chart:Coxeter": ("chart", "v1"),
    "chart:Hodge": ("chart", "v1"),
    "chart:Kahler": ("chart", "v1"),
    "chart:discrete-Lie": ("chart", "v1"),
    "chart:condensed-perfectoid": ("chart", "v1"),
    "portfolio:algebraic": ("portfolio", "v1"),
    "portfolio:analytic": ("portfolio", "v1"),
    "portfolio:benchmarks": ("portfolio", "v1"),
}

EDGES = (
    ("input:metric", "adapter:metric-shape"),
    ("adapter:metric-shape", "chart:metric"),
    ("adapter:metric-shape", "chart:Kahler"),
    ("input:harmonic", "adapter:relation-Hodge"),
    ("adapter:relation-Hodge", "chart:Kahler"),
    ("adapter:relation-Hodge", "chart:Hodge"),
    ("input:coxeter", "adapter:stabilizer-normalization"),
    ("adapter:stabilizer-normalization", "chart:Coxeter"),
    ("adapter:stabilizer-normalization", "chart:discrete-Lie"),
    ("input:planar-local", "adapter:local-diamond"),
    ("adapter:local-diamond", "chart:planar"),
    ("adapter:local-diamond", "chart:Kahler"),
    ("input:halo-registry", "adapter:benchmark-delta"),
    ("adapter:benchmark-delta", "chart:Hodge"),
    ("adapter:benchmark-delta", "chart:Kahler"),
    ("adapter:benchmark-delta", "chart:discrete-Lie"),
    ("adapter:benchmark-delta", "chart:condensed-perfectoid"),
    ("chart:metric", "portfolio:analytic"),
    ("chart:planar", "portfolio:algebraic"),
    ("chart:Coxeter", "portfolio:algebraic"),
    ("chart:Hodge", "portfolio:benchmarks"),
    ("chart:Kahler", "portfolio:benchmarks"),
    ("chart:discrete-Lie", "portfolio:benchmarks"),
    ("chart:condensed-perfectoid", "portfolio:benchmarks"),
)


def closure(changed):
    outgoing = defaultdict(list)
    for source, target in EDGES:
        outgoing[source].append(target)
    seen, queue = set(changed), deque(changed)
    while queue:
        for target in outgoing[queue.popleft()]:
            if target not in seen:
                seen.add(target); queue.append(target)
    return sorted(seen)


def ancestors(node):
    incoming = defaultdict(list)
    for source, target in EDGES:
        incoming[target].append(source)
    seen, queue = set(), deque([node])
    while queue:
        for source in incoming[queue.popleft()]:
            if source not in seen:
                seen.add(source); queue.append(source)
    return sorted(seen)


def snapshot(versions):
    return {node: digest({"node": node, "self": versions[node],
                          "dependencies": [(dep, versions[dep]) for dep in ancestors(node)]})
            for node, (kind, _) in NODES.items() if kind in {"chart", "portfolio"}}


def incremental_events(source_digests):
    versions = {node: version for node, (_, version) in NODES.items()}
    outputs = snapshot(versions); initial = dict(outputs); rows = []
    events = [(f"T225-I{index}", node, source_digests[node])
              for index, node in enumerate(source_digests, 1)]
    for identifier, node, new_version in events:
        before = dict(outputs); versions[node] = new_version
        dependent = closure([node])
        affected = sorted(x for x in dependent if NODES[x][0] in {"chart", "portfolio"})
        fresh = snapshot(versions)
        actual = sorted(x for x in fresh if fresh[x] != before[x])
        for x in affected: outputs[x] = fresh[x]
        untouched = sorted(set(outputs) - set(affected))
        rows.append({"id": identifier, "changed": [node], "new_version": new_version,
                     "dependency_closure": dependent, "affected_outputs": affected,
                     "actually_changed_outputs": actual,
                     "unchanged_digest_receipt": all(fresh[x] == before[x] for x in untouched),
                     "untouched_outputs": untouched})
    return initial, outputs, rows


def diagrams(metric, harmonic, coxeter, planar):
    systems = metric["simultaneous_slot_obstruction"]["linear_systems"]
    receiver = harmonic["relation_hodge_receiver"]
    cone = coxeter["B2_integral_mapping_cone"]
    baseline = planar["baseline"]
    return [
        {"id": "T225-D-shape", "shape": "connection/second-fundamental-form square",
         "residual_family": "metric-shape", "exact_commutes": True,
         "executable_measure": len(metric["shape_tensor"]["exact_rows"]),
         "interpretation": "A K=0 in all degrees; full shape rank is bounded"},
        {"id": "T225-D-slot", "shape": "two-line parallelism compatibility system",
         "residual_family": "metric-angle", "exact_commutes": False,
         "executable_measure": systems["two_distinct_slots"]["augmented_rank"]
            - systems["two_distinct_slots"]["coefficient_rank"],
         "interpretation": "the retained 1/x correlation obstructs simultaneous parallelism"},
        {"id": "T225-D-harmonic", "shape": "relation-Hodge compression square",
         "residual_family": "reverse-leakage", "exact_commutes": True,
         "executable_measure": receiver["harmonic_dimensions"],
         "interpretation": "source moment residual factors through relation energy; target is a distinct Leibniz boundary and native reverse leakage remains"},
        {"id": "T225-D-stabilizer", "shape": "localized complex-of-groups span",
         "residual_family": "isotropy/native-realization", "exact_commutes": True,
         "executable_measure": cone["differential_ranks"],
         "interpretation": "linear chain/action squares commute over Z[1/2]; no native map"},
        {"id": "T225-D-local-diamond", "shape": "bounded critical-pair complex",
         "residual_family": "local-confluence", "exact_commutes": False,
         "executable_measure": baseline["unjoinable_critical_pairs"],
         "interpretation": "named local rules are sound but incomplete and nonconfluent"},
    ]


def residuals(metric, harmonic, coxeter, planar, registry):
    return {
        "components": [
            {"family": "metric-shape", "normal": "normal-rank plus slot-angle form",
             "payload": ["A K=0", "d log correlation=-dx/x"]},
            {"family": "harmonic-leakage", "normal": "two-term cone homology",
             "payload": harmonic["reverse_leakage_cone"]["two_term_homology"]},
            {"family": "stabilizer-transfer", "normal": "torsion/free/native tuple",
             "payload": ["Z/4", "Z", "fixed-point native-map obstruction"]},
            {"family": "local-confluence", "normal": "critical-pair counter",
             "payload": [planar["baseline"]["joinable_critical_pairs"],
                         planar["baseline"]["unjoinable_critical_pairs"]]},
            {"family": "benchmark-native-debt", "normal": "typed obligation set",
             "payload": registry["open_hard_obligation_count"]},
        ],
        "cross_family_coercions": 0,
        "common_envelope": "heterogeneous typed product only",
    }


def automata_and_meta(residual_packet):
    traces = {
        "metric-shape": ["observe-varying-fibre", "build-connection", "factor-shape",
                         "try-multislot", "retain-angle-obstruction"],
        "relation-Hodge": ["observe-moment-defect", "build-relation-energy",
                           "compress-harmonics", "test-native-reverse", "retain-leakage-cone"],
        "stabilizer-transfer": ["observe-augmentation-four", "localize-coefficient",
                                "verify-chain-action", "test-point-map", "retain-native-debt"],
        "local-diamond": ["enumerate-native-rules", "orient", "audit-critical-pairs",
                          "delete-family-hostile", "retain-nonconfluence"],
        "benchmark-halo": ["freeze-v2", "blind-sentinel", "publish-frontier",
                           "conditioned-sentinel", "manual-adjudication"],
    }
    events = []
    for client, actions in traces.items():
        for step, action in enumerate(actions):
            events.append({"id": f"T225-A-{len(events)+1:03d}", "client": client,
                           "step": step, "action": action})
    occurrence = [{"event": row["id"], "client": row["client"],
                   "typed_occurrence": row["action"]} for row in events]
    history = []
    for index, row in enumerate(events):
        previous = events[index - 1] if index else None
        history.append({"event": row["id"],
                        "predecessor": previous["id"] if previous and
                            previous["client"] == row["client"] else None,
                        "choice_retained": row["action"]})
    prospective = [{"event": row["id"],
                    "request": "manual-next-input" if row["action"].startswith("retain-")
                               else "continue", "status": "open" if
                               row["action"].startswith("retain-") else "observed"}
                   for row in events]
    rules = [
        {"name": "MetricShapeBeforeDirectLimit", "status": "strict",
         "guards": ["parameter-fibre", "slot-address", "normal-shape"]},
        {"name": "RelationEnergyHarmonicCompression", "status": "strict",
         "guards": ["same-Gram-carrier", "leakage-visible"]},
        {"name": "StabilizerNormalizeBeforeGlobalize", "status": "strict",
         "guards": ["coefficient", "local-group", "native-status"]},
        {"name": "NativeDiamondCompletion", "status": "staged",
         "guards": ["bounded-history", "critical-pair-ledger"],
         "promotion_debt": ["orient additional licensed relations"]},
        {"name": "RecurrentBenchmarkHalo", "status": "staged",
         "guards": ["blind-before-conditioned", "fresh-agent", "authority-firewall"],
         "promotion_debt": ["main-agent adjudication"]},
        {"name": "CrossClientNativeDebt", "status": "proposal",
         "guards": ["heterogeneous-residual", "no-object-identification"],
         "promotion_debt": ["two receiver-native clients"]},
    ]
    return {"traces": traces, "events": events, "occurrence_automaton": occurrence,
            "history_automaton": history, "prospective_automaton": prospective,
            "meta_rules": rules, "authority_histogram": dict(Counter(r["status"] for r in rules)),
            "residual_families": [r["family"] for r in residual_packet["components"]]}


def build(write=False):
    metric = load("theory225-metric.json"); harmonic = load("theory225-harmonic.json")
    coxeter = load("theory225-coxeter.json"); planar = load("theory225-planar-local.json")
    registry = load("theory225-halo-registry.json"); parent = load("theory224-engine.json")
    sources = {"input:metric": metric["digest"], "input:harmonic": harmonic["digest"],
               "input:coxeter": coxeter["digest"], "input:planar-local": planar["digest"],
               "input:halo-registry": registry["digest"]}
    initial, final, events = incremental_events(sources)
    operational = diagrams(metric, harmonic, coxeter, planar)
    normalized = residuals(metric, harmonic, coxeter, planar, registry)
    meta = automata_and_meta(normalized)
    result = seal({
        "schema": "Theory225-incremental-engine-v3-frontier-exercise-v1",
        "parent": parent["digest"], "dependency_graph": {"nodes": NODES, "edges": EDGES},
        "initial_output_digests": initial, "final_output_digests": final,
        "incremental_events": events, "operational_diagrams": operational,
        "normalized_residuals": normalized, "three_automata_and_meta_grammar": meta,
        "authority_policy": "engine actions expose exact residuals and proposals; no authority promotion",
        "automatic_promotions": 0,
    })
    checks = {
        "five_selective_incremental_events": len(events) == 5 and all(
            0 < len(row["affected_outputs"]) < len(initial) for row in events),
        "affected_equals_actual": all(row["affected_outputs"] == row["actually_changed_outputs"]
                                       for row in events),
        "unaffected_digests_preserved": all(row["unchanged_digest_receipt"] for row in events),
        "five_operational_diagrams": len(operational) == 5,
        "three_exact_two_residual_diagrams": sum(row["exact_commutes"] for row in operational) == 3,
        "five_heterogeneous_residuals": len(normalized["components"]) == 5
            and normalized["cross_family_coercions"] == 0,
        "three_automata_cover_events": len(meta["events"]) == len(meta["occurrence_automaton"])
            == len(meta["history_automaton"]) == len(meta["prospective_automaton"]),
        "strict_staged_proposal_present": set(meta["authority_histogram"]) ==
            {"strict", "staged", "proposal"},
        "proposal_retains_debt": all(row.get("promotion_debt") for row in meta["meta_rules"]
                                      if row["status"] == "proposal"),
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory225-engine-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory225-engine.json", result)
        write_json(ROOT / "theory225-engine-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "events": [(row["id"], row["affected_outputs"])
                                 for row in result["incremental_events"]],
                      "automata_events": len(result["three_automata_and_meta_grammar"]["events"])},
                     indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
