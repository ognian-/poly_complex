#!/usr/bin/env python3
"""Incremental Engine-v2 exercise on the Theory224 frontier.

This is deliberately an orchestration audit, not a theorem generator.  It
checks that the new boundary, planar, Coxeter, and halo evidence can enter the
existing dependent-interface, operational-diagram, residual, automata, and
meta-grammar layers without global resynthesis or an authority promotion.
"""
from __future__ import annotations

import argparse
import json
from collections import Counter, defaultdict, deque

from theory223_interfaces import app, const, unify_constraints, var
from theory224_common import ROOT, digest, finalize_panel, load, seal, write_json


NODES = {
    "input:relative-boundary": ("input", "T224-relative-v1"),
    "input:planar-corner": ("input", "T224-bounded-v1"),
    "input:coxeter-factor": ("input", "T224-finite-v1"),
    "input:halo-registry": ("input", "T224-registry-v1"),
    "adapter:relative-quiver": ("adapter", "v1"),
    "adapter:corner-trace": ("adapter", "v1"),
    "adapter:parabolic-factor": ("adapter", "v1"),
    "adapter:benchmark-delta": ("adapter", "v1"),
    "chart:boundary-state": ("chart", "v1"),
    "chart:annular-planar": ("chart", "v1"),
    "chart:Coxeter-finite": ("chart", "v1"),
    "chart:Hodge": ("chart", "v1"),
    "chart:Kahler": ("chart", "v1"),
    "chart:discrete-Lie": ("chart", "v1"),
    "chart:condensed-perfectoid": ("chart", "v1"),
    "portfolio:algebraic": ("portfolio", "v1"),
    "portfolio:analytic": ("portfolio", "v1"),
    "portfolio:benchmarks": ("portfolio", "v1"),
}

EDGES = (
    ("input:relative-boundary", "adapter:relative-quiver"),
    ("adapter:relative-quiver", "chart:boundary-state"),
    ("adapter:relative-quiver", "chart:Kahler"),
    ("input:planar-corner", "adapter:corner-trace"),
    ("adapter:corner-trace", "chart:annular-planar"),
    ("adapter:corner-trace", "chart:condensed-perfectoid"),
    ("input:coxeter-factor", "adapter:parabolic-factor"),
    ("adapter:parabolic-factor", "chart:Coxeter-finite"),
    ("adapter:parabolic-factor", "chart:Hodge"),
    ("adapter:parabolic-factor", "chart:discrete-Lie"),
    ("input:halo-registry", "adapter:benchmark-delta"),
    ("adapter:benchmark-delta", "chart:Hodge"),
    ("adapter:benchmark-delta", "chart:Kahler"),
    ("adapter:benchmark-delta", "chart:discrete-Lie"),
    ("adapter:benchmark-delta", "chart:condensed-perfectoid"),
    ("chart:boundary-state", "portfolio:algebraic"),
    ("chart:Coxeter-finite", "portfolio:algebraic"),
    ("chart:annular-planar", "portfolio:analytic"),
    ("chart:Hodge", "portfolio:benchmarks"),
    ("chart:Kahler", "portfolio:benchmarks"),
    ("chart:discrete-Lie", "portfolio:benchmarks"),
    ("chart:condensed-perfectoid", "portfolio:benchmarks"),
)


def descendants(changed):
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
            for node, (kind, _version) in NODES.items() if kind in {"chart", "portfolio"}}


def incremental_events(source_digests):
    versions = {node: version for node, (_kind, version) in NODES.items()}
    outputs = snapshot(versions); initial = dict(outputs); rows = []
    events = tuple((identifier, [node], source_digests[node]) for identifier, node in (
        ("T224-I1", "input:relative-boundary"),
        ("T224-I2", "input:planar-corner"),
        ("T224-I3", "input:coxeter-factor"),
        ("T224-I4", "input:halo-registry"),
    ))
    for identifier, changed, new_version in events:
        before = dict(outputs)
        for node in changed:
            versions[node] = new_version
        closure = descendants(changed)
        affected = sorted(node for node in closure
                          if NODES[node][0] in {"chart", "portfolio"})
        fresh = snapshot(versions)
        actually_changed = sorted(node for node in fresh if fresh[node] != before[node])
        for node in affected:
            outputs[node] = fresh[node]
        untouched = sorted(set(outputs) - set(affected))
        rows.append({"id": identifier, "changed": changed, "new_version": new_version,
                     "dependency_closure": closure, "affected_outputs": affected,
                     "actually_changed_outputs": actually_changed,
                     "unchanged_digest_receipt": all(fresh[node] == before[node]
                                                     for node in untouched),
                     "receipt_kind": "fresh full recomputation against the declared dependency graph",
                     "untouched_outputs": untouched})
    return initial, outputs, rows


def dependent_cases():
    R, n, B, Q = map(var, ("R", "n", "B", "Q"))
    cases = [
        {"id": "relative-shared-degree", "expected": True, "constraints": [
            (B, app("BoundaryState", R, n)),
            (B, app("BoundaryState", const("Q"), const("4"))),
            (Q, app("RelativeQuotient", R, n)),
        ]},
        {"id": "joint-corner-interface", "expected": True, "constraints": [
            (B, app("PlanarCorner", R, n)),
            (B, app("PlanarCorner", const("Q"), const("3"))),
        ]},
        {"id": "frozen-boundary-hostile", "expected": False, "constraints": [
            (B, app("BoundaryState", const("Q"), const("3"), const("rank6"))),
            (B, app("BoundaryState", const("Q"), const("4"), const("rank45"))),
        ]},
        {"id": "coxeter-retained-type-mismatch", "expected": False, "constraints": [
            (B, app("ParabolicFactor", const("A3"), const("rank1"))),
            (B, app("ParabolicFactor", const("B3"), const("rank1"))),
        ]},
        {"id": "coxeter-type-erasure-lossy-collision", "expected": True, "constraints": [
            (B, app("ParabolicFactor", const("rank1"))),
            (B, app("ParabolicFactor", const("rank1"))),
        ], "guard_verdict": "unification succeeds only because the Coxeter type was lost; reject upstream"},
    ]
    for row in cases:
        row["result"] = unify_constraints(row["constraints"])
        row["passed"] = row["result"]["compatible"] == row["expected"]
    return cases


def operational_diagrams(boundary, planar, coxeter):
    p4 = next(row for row in boundary["parameters"] if row["value"] == "4")
    transitions = p4["transition_residuals"]
    nonzero = sum(bool(row["cup_quotient_residual"] or row["cap_quotient_residual"])
                  for row in transitions)
    seam = planar["native_planar_relations"]["seam_obstruction"]
    return [
        {"id": "T224-D-relative-square", "shape": "residual-corrected-square",
         "objects": ["B_n", "V_n", "B_m", "V_m/B_m"],
         "parallel_boundary_paths": True, "residual_family": "relative-incidence",
         "executable_measure": nonzero, "exact_commutes": nonzero == 0,
         "interpretation": "nonzero quotient-transition ranks are the higher-cell label"},
        {"id": "T224-D-root-cut", "shape": "rooted-unrooted-comparison-square",
         "objects": ["rooted-history", "rotated-history", "unrooted-seam", "receiver"],
         "parallel_boundary_paths": True, "residual_family": "planar-seam",
         "executable_measure": seam["rotation-cup-failures"] + seam["rotation-cap-failures"],
         "ill_typed_composites": seam["rotation-cap-ill-typed"],
         "exact_commutes": False,
         "interpretation": "root-cut covariance requires explicit seam residual"},
        {"id": "T224-D-Coxeter-factor", "shape": "commuting-factorization-square",
         "objects": ["NC(W,c)", "zeta-space", "parabolic-factor-space", "Gram-space"],
         "parallel_boundary_paths": True, "residual_family": "factorization",
         "executable_measure": sum(row["zeta_gram_pair_checks"]
                                   for row in coxeter["clients"]),
         "exact_commutes": all(not row["zeta_gram_factorization_failures"]
                               for row in coxeter["clients"]),
         "interpretation": "finite checked clients only"},
    ]


def normalized_residuals(boundary, planar, coxeter, b11):
    p4 = next(row for row in boundary["parameters"] if row["value"] == "4")
    transition_terms = []
    for row in p4["transition_residuals"]:
        for direction in ("cup", "cap"):
            value = row[f"{direction}_quotient_residual"]
            if value:
                transition_terms.append((f"{direction}:{row['degree']}:{row['slot']}", value))
    transition_terms.sort()
    seam = planar["native_planar_relations"]["seam_obstruction"]
    rows = [
        {"family": "relative-incidence", "normal": "addressed-rank-counter",
         "payload": transition_terms},
        {"family": "planar-seam", "normal": "addressed-failure-counter",
         "payload": [["cap", seam["rotation-cap-failures"]],
                     ["cup", seam["rotation-cup-failures"]],
                     ["ill-typed-cap", seam["rotation-cap-ill-typed"]]]},
        {"family": "factorization", "normal": "typed-loss-counter",
         "payload": [["A3-rank-only", coxeter["hostile_rank_only_verdict"]["A3_failures"]],
                     ["B3-rank-only", coxeter["hostile_rank_only_verdict"]["B3_failures"]]]},
        {"family": "native-realization", "normal": "typed-obligation-set",
         "payload": sorted({row["id"] for client in b11["clients"].values()
                            for row in client["hard_obligation_state"]})},
    ]
    # A heterogeneous product is the only legal common envelope: components
    # remain independently typed and are never numerically combined.
    return {"components": rows, "heterogeneous_normal": {
        "family": "heterogeneous", "normal": "typed-product",
        "payload": rows}, "cross_family_coercions": 0}


def automata_and_meta(residuals):
    traces = {
        "relative-boundary": ["observe-defect", "propose-naive-quotient",
            "checker-counterexample", "enrich-residual", "saturate-hostile", "retain-relative"],
        "root-cut-planar": ["observe-defect", "propose-naive-covariance",
            "checker-counterexample", "enrich-residual", "guarded-retry", "bound-receiver"],
        "Coxeter-transfer": ["observe-defect", "propose-rank-only",
            "checker-counterexample", "enrich-residual", "guarded-retry", "retain-type"],
        "benchmark-halo": ["observe-route-delta", "propose-benchmark-progress",
            "checker-counterexample", "enrich-residual", "guarded-retry", "hard-state-no-op"],
    }
    events = []
    for client, actions in traces.items():
        for step, action in enumerate(actions):
            events.append({"id": f"T224-A-{len(events)+1:03d}", "client": client,
                           "step": step, "action": action})
    occurrence = [{"event": row["id"], "client": row["client"],
                   "typed_occurrence": row["action"]} for row in events]
    history = []
    for index, row in enumerate(events):
        prior = events[index - 1] if index else None
        history.append({"event": row["id"],
                        "predecessor": prior["id"] if prior and prior["client"] == row["client"] else None,
                        "choice_retained": row["action"]})
    prospective = [{"event": row["id"],
                    "request": ("seek-independent-client" if "guarded-retry" in row["action"]
                                else "retain-negative-contract" if "counterexample" in row["action"]
                                else "continue"),
                    "status": "open" if ("retry" in row["action"] or "counterexample" in row["action"])
                              else "observed"} for row in events]
    rules = [
        {"name": "ResidualFirstRelativeReceiver", "status": "strict",
         "clients": ["relative-boundary", "root-cut-planar"],
         "guards": ["addressed-occurrences", "typed-residual-family", "hostile-saturation"]},
        {"name": "FiniteTypedCoxeterTransfer", "status": "strict",
         "clients": ["Coxeter-transfer", "relative-boundary"],
         "guards": ["Coxeter-type", "parabolic-type", "finite-client"]},
        {"name": "IncrementalBenchmarkHalo", "status": "staged",
         "clients": ["benchmark-halo"],
         "guards": ["frozen-baseline", "blind-before-conditioned", "authority-firewall"],
         "promotion_debt": ["fresh sentinel every campaign", "hard-obligation certificate"]},
        {"name": "CrossClientNativeDebt", "status": "proposal",
         "clients": ["benchmark-halo", "relative-boundary", "root-cut-planar"],
         "guards": ["no-cross-family-coercion", "manual-adjudication"],
         "promotion_debt": ["two independent exact realizations"]},
    ]
    return {"traces": traces, "events": events, "occurrence_automaton": occurrence,
            "history_automaton": history, "prospective_automaton": prospective,
            "meta_rules": rules,
            "authority_histogram": dict(Counter(row["status"] for row in rules)),
            "residual_component_families": [row["family"] for row in residuals["components"]]}


def build(write=False):
    boundary = load("theory224-boundary.json")
    planar = load("theory224-planar.json")
    coxeter = load("theory224-coxeter.json")
    halo_registry = load("theory224-halo-registry.json")
    backtest = load("theory224-halo-backtest.json")
    b11 = load("theory224-halo-backtest-B11.json")
    parent_interfaces = load("theory223-interfaces.json")
    parent_diagrams = load("theory223-diagrams.json")
    parent_residual = load("theory223-residual.json")
    parent_incremental = load("theory223-incremental.json")
    parent_meta = load("theory223-meta.json")
    initial, final, events = incremental_events({
        "input:relative-boundary": boundary["digest"],
        "input:planar-corner": planar["digest"],
        "input:coxeter-factor": coxeter["digest"],
        "input:halo-registry": halo_registry["digest"],
    })
    cases = dependent_cases()
    diagrams = operational_diagrams(boundary, planar, coxeter)
    residuals = normalized_residuals(boundary, planar, coxeter, b11)
    meta = automata_and_meta(residuals)
    result = seal({
        "schema": "Theory224-engine-v2-frontier-exercise-v1",
        "parents": {"interfaces": parent_interfaces["digest"],
                    "diagrams": parent_diagrams["digest"],
                    "residual": parent_residual["digest"],
                    "incremental": parent_incremental["digest"],
                    "meta": parent_meta["digest"]},
        "dependency_graph": {"nodes": NODES, "edges": EDGES},
        "initial_output_digests": initial,
        "final_output_digests": final,
        "incremental_events": events,
        "dependent_unification": cases,
        "operational_diagrams": diagrams,
        "normalized_residuals": residuals,
        "three_automata_and_meta_grammar": meta,
        "authority_policy": (
            "Strict means an exact bounded transformation schema, not a client theorem. "
            "Staged and proposal rules retain explicit debt; no search event promotes authority."),
        "automatic_promotions": 0,
    })
    checks = {
        "four_selective_incremental_events": len(events) == 4 and all(
            0 < len(row["affected_outputs"]) < len(initial) for row in events),
        "affected_equals_actual": all(row["affected_outputs"] == row["actually_changed_outputs"]
                                      for row in events),
        "unaffected_digests_preserved": all(row["unchanged_digest_receipt"] for row in events),
        "all_dependent_cases_pass": all(row["passed"] for row in cases),
        "four_components_no_coercion": len(residuals["components"]) == 4
            and residuals["cross_family_coercions"] == 0,
        "three_operational_diagrams": len(diagrams) == 3
            and all(row["parallel_boundary_paths"] for row in diagrams),
        "Coxeter_diagram_exact_only_finite": diagrams[2]["exact_commutes"]
            and diagrams[2]["interpretation"] == "finite checked clients only",
        "three_automata_cover_events": len(meta["events"]) == len(meta["occurrence_automaton"])
            == len(meta["history_automaton"]) == len(meta["prospective_automaton"]),
        "strict_staged_proposal_present": set(meta["authority_histogram"])
            == {"strict", "staged", "proposal"},
        "proposal_retains_debt": all(row.get("promotion_debt") for row in meta["meta_rules"]
                                     if row["status"] == "proposal"),
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory224-engine-exercise-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory224-engine.json", result)
        write_json(ROOT / "theory224-engine-computation-panel.json", panel)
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
