#!/usr/bin/env python3
"""Strict, relaxed, recursive, and meta search around the native Fuss receiver."""
from __future__ import annotations

import argparse
import itertools
import json
from collections import Counter

from theory221_common import ROOT, finalize_panel, load, seal, write_json


RULES = (
    ("EncodeFussPartition", ("TernaryFussCarrier",), "EvenNoncrossingFussCarrier", "finite-exact"),
    ("DecodeFussPartition", ("EvenNoncrossingFussCarrier",), "TernaryFussCarrier", "finite-exact"),
    ("ExposeTwoDyckProfile", ("EvenNoncrossingFussCarrier",), "TwoDyckProfile", "finite-exact"),
    ("SpliceFussProfiles", ("EvenNoncrossingFussCarrier", "ProfileSpliceAction"), "TernaryOperadAction", "finite-exact"),
    ("DihedralizeFussCarrier", ("EvenNoncrossingFussCarrier",), "FussDihedralAction", "finite-exact"),
    ("AttachFussCapCup", ("EvenNoncrossingFussCarrier",), "FussCapCupAction", "finite-exact"),
    ("BuildEvenNCJoin", ("EvenNoncrossingFussCarrier",), "EvenNCJoinSemilattice", "finite-bounded"),
    ("BuildFussGram", ("EvenNCJoinSemilattice",), "FiniteFussGramReceiver", "finite-exact"),
    ("CompleteFussGramAtFour", ("FiniteFussGramReceiver",), "PositiveFiniteReceiver", "finite-exact"),
    ("TestNativeCapAdjoint", ("PositiveFiniteReceiver", "FussCapCupAction"), "CapAdjointObstruction", "finite-exact"),
    ("FreePlanarEnvelope", ("FussCapCupAction", "FussDihedralAction"), "FormalPlanarEnvelope", "formal-only"),
    ("RequestStandardInvariant", ("FormalPlanarEnvelope", "PositiveFiniteReceiver", "FullPlanarTangleAction", "PositiveMarkovTrace"), "StandardInvariant", "conditional-blocked"),
    ("BuildFussTubeShadow", ("FussDihedralAction", "PositiveFiniteReceiver"), "FussDihedralTubeShadow", "finite-exact"),
    ("ExtractRotationSpectrum", ("FussDihedralTubeShadow",), "TraceSpectralMeasure", "finite-exact"),
    ("TakeReducedDeterminant", ("TraceSpectralMeasure",), "DegreewiseReducedDeterminant", "finite-exact"),
    ("RequestL2Torsion", ("DegreewiseReducedDeterminant", "HilbertChainComplex"), "L2Torsion", "conditional-blocked"),
    ("CompleteNativeTube", ("StandardInvariant", "SymmetricEnvelope"), "TubeCompletion", "conditional-blocked"),
    ("FactorJoinSemilattice", ("EvenNCJoinSemilattice", "FactorizationPacket"), "MobiusFactorization", "proposal"),
    ("CompareDiscriminantAtom", ("GramDiscriminant5", "L2BettiAtomSqrt5"), "ArithmeticBridgeCandidate", "analogy-only"),
    ("TransportRootCut", ("FussDihedralAction", "RootCutResidual"), "RootCutCorrectedAction", "finite-exact"),
)


RELAX = {
    "FullPlanarTangleAction": "FussCapCupAction",
    "PositiveMarkovTrace": "PositiveFiniteReceiver",
    "SymmetricEnvelope": "VonNeumannCompletion",
    "HilbertChainComplex": "DegreewiseReducedDeterminant",
    "FactorizationPacket": "EvenNCJoinSemilattice",
}


def closure(initial, max_depth=8):
    available = set(initial); derivations = {}; layers = []
    for depth in range(1, max_depth + 1):
        added = []
        for name, inputs, output, status in RULES:
            if output not in available and set(inputs) <= available:
                available.add(output); derivations[output] = {"rule": name, "inputs": inputs,
                    "depth": depth, "status": status}; added.append(output)
        layers.append(tuple(sorted(added)))
        if not added:
            return available, derivations, layers, depth
    return available, derivations, layers, max_depth


def missing(rule, ports):
    return tuple(value for value in rule[1] if value not in ports)


def build(write=False):
    interfaces = load("theory221-interfaces.json")
    nodes = interfaces["typed_index"]
    strict = []; one_axis = []; two_axis = []
    for left_index, left in enumerate(nodes):
        for right in nodes[left_index:]:
            sources = (left["id"],) if left["id"] == right["id"] else (left["id"], right["id"])
            ports = set(left["ports"]) | set(right["ports"])
            available, derivations, layers, fixed = closure(ports)
            for output, derivation in derivations.items():
                strict.append({"id": f"T221-S-{len(strict)+1:05d}", "sources": sources,
                    "output": output, **derivation})
            for rule in RULES:
                debt = missing(rule, available)
                if len(debt) == 1 and debt[0] in RELAX and RELAX[debt[0]] in available:
                    one_axis.append({"id": f"T221-R1-{len(one_axis)+1:05d}", "sources": sources,
                        "rule": rule[0], "output": rule[2], "missing": debt,
                        "proxy": RELAX[debt[0]], "status": "quarantined-one-axis"})
                elif len(debt) == 2 and all(value in RELAX and RELAX[value] in available for value in debt):
                    two_axis.append({"id": f"T221-R2-{len(two_axis)+1:05d}", "sources": sources,
                        "rule": rule[0], "output": rule[2], "missing": debt,
                        "proxies": [RELAX[value] for value in debt], "status": "quarantined-two-axis"})
    # Deduplicate only exact semantic tuples; aliases/source positions remain.
    def portfolio(rows, limit):
        seen = set(); answer = []
        for row in rows:
            key = (row.get("rule"), row.get("output"), tuple(row.get("missing", ())))
            if key not in seen:
                seen.add(key); answer.append(row)
            if len(answer) == limit:
                break
        return answer
    strict_portfolio = portfolio(strict, 24)
    relaxed_portfolio = portfolio(one_axis, 12) + portfolio(two_axis, 8)
    live_ports = set().union(*(set(row["ports"]) for row in nodes if row["id"].startswith("t221-")))
    available, derivations, layers, fixed_depth = closure(live_ports)
    meta = [
        {"name": "StandardInvariantCompletion", "required": ["FussCapCupAction",
            "FussDihedralAction", "PositiveFiniteReceiver", "FullPlanarTangleAction",
            "PositiveMarkovTrace", "SymmetricEnvelope"],
         "supported": [value for value in ("FussCapCupAction", "FussDihedralAction",
            "PositiveFiniteReceiver", "FullPlanarTangleAction", "PositiveMarkovTrace", "SymmetricEnvelope")
            if value in available],
         "obstruction": "CapAdjointObstruction", "status": "partial-support"},
        {"name": "L2TorsionCompletion", "required": ["DegreewiseReducedDeterminant", "HilbertChainComplex"],
         "supported": [value for value in ("DegreewiseReducedDeterminant", "HilbertChainComplex") if value in available],
         "obstruction": "signed native caps have d^2 nonzero", "status": "partial-support"},
        {"name": "FussArithmeticComparison", "required": ["GramDiscriminant5", "L2BettiAtomSqrt5"],
         "supported": [value for value in ("GramDiscriminant5", "L2BettiAtomSqrt5") if value in available],
         "obstruction": "native trace-preserving comparison map absent", "status": "analogy-support"},
        {"name": "BuildingNativeLift", "required": ["BuildingMorphism", "MeasurableBoundaryMap", "ApartmentGlobalization"],
         "supported": [], "obstruction": "no new discrete-Lie adapter", "status": "zero-support-retained"},
    ]
    masked = [
        {"name": "tree-partition", "inputs": ["TernaryFussCarrier"], "target": "EvenNoncrossingFussCarrier"},
        {"name": "partition-Gram", "inputs": ["EvenNoncrossingFussCarrier"], "target": "FiniteFussGramReceiver"},
        {"name": "Gram-positive", "inputs": ["FiniteFussGramReceiver"], "target": "PositiveFiniteReceiver"},
        {"name": "tube-spectrum", "inputs": ["FussDihedralAction", "PositiveFiniteReceiver"], "target": "TraceSpectralMeasure"},
        {"name": "spectrum-determinant", "inputs": ["TraceSpectralMeasure"], "target": "DegreewiseReducedDeterminant"},
        {"name": "root-cut", "inputs": ["FussDihedralAction", "RootCutResidual"], "target": "RootCutCorrectedAction"},
    ]
    for row in masked:
        row["recovered"] = row["target"] in closure(row["inputs"])[0]
    hostiles = [
        {"name": "positive-is-standard", "inputs": ["PositiveFiniteReceiver"], "target": "StandardInvariant"},
        {"name": "tube-shadow-is-tube", "inputs": ["FussDihedralTubeShadow"], "target": "TubeCompletion"},
        {"name": "determinant-is-torsion", "inputs": ["DegreewiseReducedDeterminant"], "target": "L2Torsion"},
        {"name": "capcup-is-full-planar", "inputs": ["FussCapCupAction"], "target": "FullPlanarTangleAction"},
        {"name": "discriminant-is-L2", "inputs": ["GramDiscriminant5"], "target": "L2BettiProfile"},
        {"name": "formal-is-native", "inputs": ["FormalPlanarEnvelope"], "target": "StandardInvariant"},
    ]
    for row in hostiles:
        row["rejected"] = row["target"] not in closure(row["inputs"])[0]
    result = seal({
        "schema": "Theory221-native-Fuss-recursive-search-v1",
        "parent": interfaces["digest"],
        "rule_count": len(RULES), "typed_nodes": len(nodes),
        "strict_total": len(strict), "one_axis_relaxed_total": len(one_axis),
        "two_axis_relaxed_total": len(two_axis),
        "strict_portfolio": strict_portfolio, "relaxed_portfolio": relaxed_portfolio,
        "live_recursive": {"seed_sorts": sorted(live_ports), "derived": derivations,
            "layers": layers, "fixed_point_depth": fixed_depth, "available": sorted(available)},
        "meta_patterns": meta,
        "masked_recovery": masked, "hostile_controls": hostiles,
        "policy": "search exposes typed routes and debts; it does not discharge mathematical guards",
        "automatic_promotions": 0,
    })
    checks = {
        "twenty_rules": len(RULES) == 20,
        "all_search_modes_nonempty": len(strict) > 0 and len(one_axis) > 0 and len(two_axis) > 0,
        "recursive_fixed_point": fixed_depth < 8 and not layers[-1],
        "all_six_masked_links_recovered": all(row["recovered"] for row in masked),
        "all_six_hostiles_rejected": all(row["rejected"] for row in hostiles),
        "standard_invariant_partial_not_complete": meta[0]["status"] == "partial-support"
            and len(meta[0]["supported"]) == 3,
        "building_zero_support_retained": meta[-1]["status"] == "zero-support-retained",
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory221-native-Fuss-search-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory221-search.json", result)
        write_json(ROOT / "theory221-search-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "strict": result["strict_total"],
                      "one_axis": result["one_axis_relaxed_total"],
                      "two_axis": result["two_axis_relaxed_total"],
                      "fixed": result["live_recursive"]["fixed_point_depth"],
                      "meta": result["meta_patterns"]}, indent=2))
    if panel["failures"]:
        print({key: value for key, value in panel["checks"].items() if not value})
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
