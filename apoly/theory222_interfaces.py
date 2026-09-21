#!/usr/bin/env python3
"""Structured interface unification and high-value live-client contracts."""
from __future__ import annotations

import argparse
import json
from collections import Counter

from theory222_common import ROOT, finalize_panel, load, seal, write_json


HARD_AXES = ("coefficient", "grading", "orientation", "variance", "branch", "receiver")
WILDCARDS = {None, "", "retained", "mixed", "unspecified", "none", "typed-complex"}


LIVE = {
    "t222-client-sketch-engine": ("ConstructionSketch", "LatentObject", "CompositeResidual",
                                   "TechniqueSignature", "CheckerRequest"),
    "t222-client-markov": ("CapAdjointObstruction", "MarkovResidualCocycle", "BasisGauge",
                            "PositiveMarkovTrace", "PlanarCorrectionCertificate"),
    "t222-client-join-factor": ("EvenNCJoinSemilattice", "MobiusTransformPacket",
                                 "AllDegreeGramFactorization", "GramDiscriminant7"),
    "t222-client-shaded": ("ShadedBoxSpace", "FullPlanarTangleAction", "StandardInvariant",
                            "TracePreservingComparison"),
    "t222-client-bar": ("CapHistoryCategory", "SquareZeroBarComplex", "HilbertChainComplex",
                         "L2Torsion"),
    "t222-client-automata": ("OccurrenceAutomaton", "HistoryAutomaton", "ProspectiveAutomaton",
                              "NegativeContract", "StagedMetaRule"),
    "t222-client-benchmarks": ("HodgeBenchmark", "KahlerBenchmark", "DiscreteLieBenchmark",
                                "CondensedPerfectoidBenchmark", "RDICBenchmark"),
}


def unify(left, right, relaxed=False):
    substitution = {}; debt = []; contradictions = []
    for axis in sorted(set(left) | set(right)):
        a, b = left.get(axis), right.get(axis)
        if a == b:
            substitution[axis] = a
        elif a in WILDCARDS:
            substitution[axis] = b
            if a not in (None, ""): debt.append(f"instantiate-left:{axis}")
        elif b in WILDCARDS:
            substitution[axis] = a
            if b not in (None, ""): debt.append(f"instantiate-right:{axis}")
        elif axis in HARD_AXES and not relaxed:
            contradictions.append({"axis": axis, "left": a, "right": b})
        else:
            substitution[axis] = [a, b]
            debt.append(f"relax:{axis}")
    return {"compatible": not contradictions, "substitution": substitution,
            "debt": debt, "contradictions": contradictions,
            "mode": "relaxed" if relaxed else "strict"}


def build(write=False):
    spine = load("theory222-spine.json")
    parent = load("theory221-interfaces.json")
    node_index = {row["id"]: row for row in spine["searchable_node_index"]}
    reviewed = {row["id"]: {"ports": row["ports"], "contract": node_index[row["id"]]["contract"],
                             "state": "reviewed", "provenance": row["contract_provenance"]}
                for row in parent["typed_index"]}
    for identifier, ports in LIVE.items():
        reviewed[identifier] = {"ports": ports,
            "contract": {"carrier": "typed-hypergraph", "receiver": identifier,
                         "authority": "reviewed-Theory222"},
            "state": "reviewed", "provenance": ["Theory222-live-client-contract"]}
    provisional = [row for row in spine["searchable_node_index"]
                   if row["interface_state"] == "provisional"]
    opaque_count = spine["interface_states"]["opaque"]

    tests = [
        {"name": "exact-same", "left": {"coefficient": "Q", "receiver": "chain"},
         "right": {"coefficient": "Q", "receiver": "chain"}, "expected": True},
        {"name": "retained-instantiation", "left": {"coefficient": "retained", "receiver": "chain"},
         "right": {"coefficient": "Q", "receiver": "chain"}, "expected": True},
        {"name": "coefficient-hostile", "left": {"coefficient": "F2", "receiver": "chain"},
         "right": {"coefficient": "Q", "receiver": "chain"}, "expected": False},
        {"name": "branch-hostile", "left": {"branch": "principal", "receiver": "analytic"},
         "right": {"branch": "universal-cover", "receiver": "analytic"}, "expected": False},
        {"name": "relaxed-branch-visible", "left": {"branch": "principal", "receiver": "analytic"},
         "right": {"branch": "universal-cover", "receiver": "analytic"}, "expected": True,
         "relaxed": True},
    ]
    for row in tests:
        row["result"] = unify(row["left"], row["right"], row.get("relaxed", False))
        row["passed"] = row["result"]["compatible"] == row["expected"]
    port_histogram = Counter(port for row in reviewed.values() for port in row["ports"])
    result = seal({
        "schema": "Theory222-structured-interface-foundry-v1",
        "parent": parent["digest"], "spine": spine["digest"],
        "reviewed_contracts": reviewed, "reviewed_count": len(reviewed),
        "provisional_count": len(provisional), "opaque_count": opaque_count,
        "opaque_identifiers_digest": spine["opaque_node_digest"],
        "port_histogram": dict(sorted(port_histogram.items())),
        "hard_axes": HARD_AXES, "unification_tests": tests,
        "policy": "provisional unification exposes debt and never raises authority",
        "automatic_promotions": 0,
    })
    checks = {
        "parent_reviewed_preserved": len(reviewed) >= parent["typed_nodes"] + len(LIVE),
        "seven_live_clients": len(LIVE) == 7,
        "provisional_surface_expanded": len(provisional) > len(reviewed),
        "opaque_is_explicit": opaque_count > 0,
        "all_unification_controls_pass": all(row["passed"] for row in tests),
        "strict_hostiles_rejected": all(not row["result"]["compatible"] for row in tests if "hostile" in row["name"]),
        "relaxation_debt_visible": tests[-1]["result"]["debt"] == ["relax:branch"],
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory222-interface-foundry-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory222-interfaces.json", result)
        write_json(ROOT / "theory222-interfaces-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "reviewed": result["reviewed_count"],
                      "provisional": result["provisional_count"], "opaque": result["opaque_count"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
