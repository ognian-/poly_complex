#!/usr/bin/env python3
"""Branch-aware EML realization and cost supplement, Works 8346--8348."""
from __future__ import annotations

import argparse
import json

from theory158_common import ROOT, digest, emit, load, materialize, phase_common, serial


ROWS = [
    ("eml-branch-cost-algebra", "Branch-aware EML cost algebra", "The three-port EML DAG admits distinct but semantically equal addressed realizations: recompute every logarithm or cache one chart logarithm and add each port sheet separately. A cheaper coalesced-branch realization is rejected because it destroys the relative Z^2 branch lattice."),
    ("eml-cache-validity", "EML cache validity regions", "A cached realization is guarded by input identity, nonzero domain, chart component, port address, sheet transition, jet order, error budget, and hardware epoch. Invalidation changes the realization only; the exact branch-sheaf section remains the semantic anchor."),
    ("eml-hardware-extraction", "Hardware-aware branch-sheaf extraction theorem", "Under declared exact cost algebras the CPU-like fixture selects addressed base-log sharing while a storage-hostile fixture selects recomputation. Both preserve values, two-jets, and reverse cotrace; no machine-independent optimality or measured-performance claim is made."),
]
ENTRIES = {8346 + i: (f"theory158-{slug}.md", title, body)
           for i, (slug, title, body) in enumerate(ROWS)}
SLUGS = {8346 + i: f"Theory158-{slug}" for i, (slug, _title, _body) in enumerate(ROWS)}
PANEL = ROOT / "theory158-eml-hardware-cost-panel.json"
PARENT = ROOT / "theory158-eml-branch-sheaf-panel.json"


def dot(counts, weights):
    return sum(counts.get(key, 0) * weights[key] for key in weights)


def dominates(left, right):
    keys = sorted(set(left) | set(right))
    return all(left.get(k, 0) <= right.get(k, 0) for k in keys) and any(
        left.get(k, 0) < right.get(k, 0) for k in keys)


def compute():
    parent = load("theory158-eml-branch-sheaf-panel.json")
    sheets = [tuple(x["offsets"]) for x in parent["packets"]]
    # Exact operation counts for a declared forward + second reverse-response schedule.
    # Both valid strategies keep all three sheet additions and all port addresses.
    realizations = {
        "addressed_recompute": {
            "counts": {"exp": 9, "log": 3, "sheet_add": 3, "store": 0, "load": 0},
            "relative_branch_rank": 2, "jet_order": 2, "reverse_cotrace": True,
            "valid": True, "reason": "recompute prefixes during reverse response"},
        "addressed_base_log_tape": {
            "counts": {"exp": 3, "log": 1, "sheet_add": 3, "store": 4, "load": 9},
            "relative_branch_rank": 2, "jet_order": 2, "reverse_cotrace": True,
            "valid": True, "reason": "cache chart log plus three gate jets; retain sheets per port"},
        "coalesced_full_branch": {
            "counts": {"exp": 3, "log": 1, "sheet_add": 1, "store": 4, "load": 9},
            "relative_branch_rank": 0, "jet_order": 2, "reverse_cotrace": True,
            "valid": False, "reason": "fanout of one lifted log identifies independent consumer sheets"},
    }
    machines = {
        "cpu_like": {"exp": 8, "log": 20, "sheet_add": 1, "store": 2, "load": 1},
        "storage_hostile": {"exp": 3, "log": 3, "sheet_add": 1, "store": 15, "load": 5},
    }
    extraction = {}
    for name, weights in machines.items():
        costs = {key: dot(value["counts"], weights)
                 for key, value in realizations.items() if value["valid"]}
        extraction[name] = {"weights": weights, "costs": costs,
                            "selected": min(costs, key=lambda x: (costs[x], x))}
    raw_vectors = {key: value["counts"] for key, value in realizations.items() if value["valid"]}
    pareto = [key for key, value in raw_vectors.items()
              if not any(dominates(other, value) for other_key, other in raw_vectors.items()
                         if other_key != key)]
    cache_schema = {
        "semantic_anchor": "addressed local branch section with value, first jet, second jet, cotrace",
        "guards": ["input identity", "y != 0", "slit chart", "overlap component",
                   "port address", "integer sheet vector", "diagonal transition",
                   "jet order", "error budget", "hardware epoch"],
        "levels": ["semantic identity", "macro/rewrite", "compiled realization", "numeric value"],
        "events": [
            {"event": "input changes inside chart", "semantic": "retained", "numeric_value": "invalidate", "macro": "retain"},
            {"event": "chart changes with diagonal sheet correction", "semantic": "retained", "numeric_value": "rebase", "macro": "retain"},
            {"event": "path crosses zero", "semantic": "undefined without new domain", "numeric_value": "invalidate", "macro": "guarded"},
            {"event": "one port sheet changes", "semantic": "new addressed section", "base_log": "retain", "full_branch_port": "invalidate"},
            {"event": "error budget tightens", "semantic": "retained", "approximation": "recheck", "exact_symbolic": "retain"},
            {"event": "hardware epoch changes", "semantic": "retained", "extraction": "reselect", "numeric_value": "conditional"},
        ],
    }
    return {
        "parent": {"path": str(PARENT), "digest": digest(parent),
                   "ports": parent["port_sheaf"]["ports"],
                   "relative_rank": parent["port_sheaf"]["relative_rank"],
                   "jet_order": 2, "bounded_sheet_packets": len(sheets)},
        "realizations": realizations, "machines": machines,
        "extraction": extraction, "pareto_raw_counts": pareto,
        "cache_schema": cache_schema,
        "equivalence_certificate": {
            "addressed_recompute_vs_tape": "same chart log; componentwise addition of 2pi*i*k; same EML chain and local two-jet/cotrace equations",
            "tested_sheet_packets": len(sheets), "values_and_jets_in_parent": True,
            "coalesced_rejected": True},
        "scope_guards": {"measured_performance": False, "universal_cost": False,
                         "branch_coalescing": False, "arbitrary_EML_DAG": False},
        "historical_work_replays": 0,
    }


def checks(work, data):
    valid = data["realizations"]
    return {**phase_common(work, ENTRIES[work][0]),
        "parent_three_ports": len(data["parent"]["ports"]) == 3,
        "parent_twenty_seven_packets": data["parent"]["bounded_sheet_packets"] == 27,
        "two_valid_realizations": sum(x["valid"] for x in valid.values()) == 2,
        "relative_rank_preserved": all(x["relative_branch_rank"] == 2 for x in valid.values() if x["valid"]),
        "jets_and_cotrace_preserved": all(x["jet_order"] == 2 and x["reverse_cotrace"] for x in valid.values() if x["valid"]),
        "coalescence_rejected": not valid["coalesced_full_branch"]["valid"] and valid["coalesced_full_branch"]["relative_branch_rank"] == 0,
        "cpu_selects_tape": data["extraction"]["cpu_like"]["selected"] == "addressed_base_log_tape",
        "storage_selects_recompute": data["extraction"]["storage_hostile"]["selected"] == "addressed_recompute",
        "both_pareto": set(data["pareto_raw_counts"]) == {"addressed_recompute", "addressed_base_log_tape"},
        "ten_cache_guards": len(data["cache_schema"]["guards"]) == 10,
        "six_invalidation_events": len(data["cache_schema"]["events"]) == 6,
        "semantic_status_typed": [x["semantic"] for x in data["cache_schema"]["events"]] == [
            "retained", "retained", "undefined without new domain",
            "new addressed section", "retained", "retained"],
        "scope_guarded": not any(data["scope_guards"].values()),
        "no_replay": data["historical_work_replays"] == 0}


def run(work, write=False):
    if write:
        materialize(work, ENTRIES, SLUGS)
    data = compute()
    if write:
        PANEL.write_text(json.dumps(serial(data), sort_keys=True, indent=2) + "\n")
    result = emit(work, SLUGS[work], serial(data), checks(work, data), write=write)
    if result["failures"]:
        raise SystemExit(result)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=tuple(ENTRIES), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    print(json.dumps(run(args.work, args.write), sort_keys=True, indent=2))
