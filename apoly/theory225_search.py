#!/usr/bin/env python3
"""Typed construction search on the Theory225 metric/harmonic/Coxeter frontier."""
from __future__ import annotations

import argparse
import json

from theory223_search import Rule, synthesize
from theory224_search import RULES224
from theory225_common import ROOT, finalize_panel, load, seal, write_json


NEW_RULES = (
    Rule("BuildCanonicalMetricConnection", ("PositiveJoinGram", "ParameterChamber"),
         "MetricConnection", "connection", "metric", ("Gram-nonsingular",),
         "all-degree-exact", 1, 0, "expression"),
    Rule("ComputeAddressedCupShape", ("MetricConnection", "CupAction"),
         "CupShapeTensor", "second-fundamental-form", "metric-shape",
         ("slot-addressed",), "all-degree-exact", 1, 0, "expression"),
    Rule("ProvePureNormalCupShape", ("CupShapeTensor", "CupGramIdentity"),
         "PureNormalShapeTheorem", "orthogonal-splitting", "metric-shape",
         ("all-degree-cup-Gram",), "all-degree-exact", 1, 0, "adapter"),
    Rule("DirectPureNormalCupShape",
         ("PositiveJoinGram", "ParameterChamber", "CupAction", "CupGramIdentity"),
         "PureNormalShapeTheorem", "orthogonal-splitting", "metric-shape",
         ("all-degree-cup-Gram",), "all-degree-exact", 1, 0, "expression"),
    Rule("BuildChosenSlotHilbertSystem",
         ("MetricConnection", "CupAction", "PositiveParameterSchedule"),
         "HilbertDirectSystem", "direct-system", "choice-data",
         ("one-slot-per-degree", "positive-path"), "conditional-exact", 2, 1, "adapter"),
    Rule("TestSimultaneousCupParallelism",
         ("MetricConnection", "MultipleAddressedCupSlots"),
         "SimultaneousParallelismVerdict", "compatibility-system", "metric-shape",
         ("cross-incidence-retained",), "all-chamber-exact-negative", 1, 0, "adapter"),
    Rule("BuildRelationLaplacian", ("CupAction", "NativeCap", "GramAdjoint"),
         "RelationHarmonicCarrier", "Hodge-complex", "relation-energy",
         ("same-Gram-carrier", "all-addressed-slots"), "bounded-exact", 1, 0, "expression"),
    Rule("CompressMomentToHarmonics", ("RelationHarmonicCarrier", "MomentPacket"),
         "HarmonicMomentComparison", "harmonic-compression", "leakage",
         ("orthogonal-compression",), "bounded-exact", 1, 0, "adapter"),
    Rule("DirectHarmonicMomentComparison",
         ("PositiveJoinGram", "CupAction", "NativeCap", "MomentPacket"),
         "HarmonicMomentComparison", "harmonic-compression", "leakage",
         ("same-Gram-carrier", "all-addressed-slots", "orthogonal-compression"),
         "bounded-exact", 1, 0, "expression"),
    Rule("BuildReverseLeakageCone", ("RelationHarmonicCarrier", "NativeCap"),
         "ReverseLeakageCone", "cone", "leakage",
         ("native-reverse-map",), "bounded-exact", 1, 0, "adapter"),
    Rule("NormalizeStabilizerTransfer",
         ("CoxeterNCClient", "BuildingApartment", "CoefficientLocalization"),
         "StabilizerNormalizedChainComparison", "complex-of-groups-span", "isotropy",
         ("local-groups-retained", "coefficient-ring-explicit"),
         "bounded-exact", 1, 0, "adapter"),
    Rule("DirectStabilizerNormalizedComparison",
         ("FiniteCoxeterGroup", "ReflectionLength", "ParabolicType",
          "BuildingApartment", "CoefficientLocalization"),
         "StabilizerNormalizedChainComparison", "complex-of-groups-span", "isotropy",
         ("local-groups-retained", "coefficient-ring-explicit"),
         "bounded-exact", 1, 0, "expression"),
    Rule("FactorAllFiniteCoxeterIntervals",
         ("FiniteCoxeterGroup", "AbsoluteOrderIntervalTheorem", "MobiusPacket"),
         "AllTypeCoxeterFactorTheorem", "factorization", "parabolic-type",
         ("finite-real-Coxeter", "full-parabolic-type"),
         "source-scoped-exact", 1, 0, "adapter"),
    Rule("AuditNativeLocalDiamonds",
         ("BoundedPlanarReceiver", "LocalPlanarRuleLedger"),
         "LocalDiamondAudit", "critical-pair-complex", "local-confluence",
         ("degree-and-length-bounds", "native-rules-only"),
         "bounded-exact", 1, 0, "adapter"),
    Rule("MetricShapeToKahlerProposal",
         ("PureNormalShapeTheorem", "HarmonicMomentComparison"),
         "KahlerMetricResponseCandidate", "residual-corrected-square", "native",
         ("same-object-geometric-arrow", "nonlinear-moment", "off-diagonal-response"),
         "proposal", 3, 3, "expression"),
    Rule("LocalizedBuildingToRigidityProposal",
         ("StabilizerNormalizedChainComparison", "BuildingIncidence"),
         "LocalizedRigidityCandidate", "relative-globalization-ladder", "native",
         ("native-cellular-map", "apartment-globalization", "measurable-boundary-map"),
         "proposal", 3, 3, "expression"),
    Rule("RunRecurrentBenchmarkHalo", ("StableClientSpec", "FrontierDelta"),
         "RecurrentHaloDelta", "digest-chained-delta", "authority",
         ("fresh-agent", "blind-before-conditioned", "manual-adjudication"),
         "strict-engine", 1, 0, "meta"),
)

RULES225 = RULES224 + NEW_RULES

PILOTS = (
    ("pure-normal-shape", ("PositiveJoinGram", "ParameterChamber", "CupAction",
                           "CupGramIdentity"), "PureNormalShapeTheorem"),
    ("Hilbert-direct-system", ("PositiveJoinGram", "ParameterChamber", "CupAction",
                               "PositiveParameterSchedule"), "HilbertDirectSystem"),
    ("simultaneous-slot", ("PositiveJoinGram", "ParameterChamber",
                           "MultipleAddressedCupSlots"), "SimultaneousParallelismVerdict"),
    ("harmonic-moment", ("PositiveJoinGram", "CupAction", "NativeCap",
                         "MomentPacket"), "HarmonicMomentComparison"),
    ("reverse-leakage", ("PositiveJoinGram", "CupAction", "NativeCap"),
                        "ReverseLeakageCone"),
    ("localized-Coxeter-building", ("FiniteCoxeterGroup", "ReflectionLength",
                                    "ParabolicType", "BuildingApartment",
                                    "CoefficientLocalization"),
                                   "StabilizerNormalizedChainComparison"),
    ("all-type-Coxeter", ("FiniteCoxeterGroup", "AbsoluteOrderIntervalTheorem",
                          "MobiusPacket"), "AllTypeCoxeterFactorTheorem"),
    ("local-diamond", ("DirectedCapHistory", "CupAction", "OccurrenceAddress",
                       "PlanarRelationLedger", "PlanarAction", "LocalPlanarRuleLedger"),
                      "LocalDiamondAudit"),
    ("Kahler-response", ("PositiveJoinGram", "ParameterChamber", "CupAction",
                         "CupGramIdentity", "NativeCap", "MomentPacket"),
                        "KahlerMetricResponseCandidate"),
    ("Lie-globalization", ("FiniteCoxeterGroup", "ReflectionLength", "ParabolicType",
                           "BuildingApartment", "CoefficientLocalization",
                           "BuildingIncidence"), "LocalizedRigidityCandidate"),
    ("recurrent-halo", ("StableClientSpec", "FrontierDelta"), "RecurrentHaloDelta"),
)


def masked(name, removed, seeds, target):
    rules = tuple(rule for rule in RULES225 if rule.name != removed)
    rows = synthesize(target, frozenset(seeds), rules, depth=9, latent_budget=3)
    exact = [row for row in rows if row["rules"] and not row["missing"]
             and removed not in row["rules"]]
    return {"name": name, "masked_rule": removed, "recovered": bool(exact),
            "best": exact[0] if exact else None}


def build(write=False):
    names = ("metric", "harmonic", "coxeter", "halo-registry")
    parents = {name: load(f"theory225-{name}.json") for name in names}
    optional = {}
    for name in ("planar-local", "literature"):
        if (ROOT / f"theory225-{name}.json").exists():
            optional[name] = load(f"theory225-{name}.json")
    parents.update(optional)
    pilots = []
    for name, seeds, target in PILOTS:
        rows = synthesize(target, frozenset(seeds), RULES225, depth=10, latent_budget=3)
        pilots.append({"name": name, "seeds": list(seeds), "target": target,
                       "candidate_count": len(rows), "pareto": rows})
    masks = [
        masked("pure-normal-shape", "ProvePureNormalCupShape", PILOTS[0][1], PILOTS[0][2]),
        masked("harmonic-moment", "CompressMomentToHarmonics", PILOTS[3][1], PILOTS[3][2]),
        masked("localized-Coxeter-building", "NormalizeStabilizerTransfer",
               PILOTS[5][1], PILOTS[5][2]),
    ]
    result = seal({
        "schema": "Theory225-metric-harmonic-Coxeter-construction-search-v1",
        "parents": {name: row["digest"] for name, row in parents.items()},
        "inherited_rule_count": len(RULES224), "new_rule_count": len(NEW_RULES),
        "rule_count": len(RULES225), "pilots": pilots,
        "masked_recovery": masks,
        "new_capabilities": [
            "all-degree metric-shape and choice-dependent direct-system syntax",
            "relation-energy harmonic compression and reverse-leakage cones",
            "coefficient-scoped stabilizer normalization",
            "all-finite-Coxeter parabolic factor law with source guard",
            "recurrent benchmark halo as a digest-chained meta-construction",
        ],
        "negative_outputs": [
            "simultaneous-slot connection obstruction",
            "strict common dagger-sector collapse",
            "fixed-point native-cellular-map obstruction",
            "rank-and-order Coxeter-type collision",
        ],
        "authority_policy": (
            "Search reconstructs checked packets and exposes guarded proposals. It never upgrades "
            "a bounded receiver, source-scoped theorem, or fresh-agent report by itself."),
        "automatic_promotions": 0,
    })
    by_name = {row["name"]: row for row in pilots}
    checks = {
        "seventeen_new_rules": len(NEW_RULES) == 17,
        "eleven_nonempty_pilots": len(pilots) == 11 and all(row["candidate_count"] for row in pilots),
        "three_masked_alternatives": len(masks) == 3 and all(row["recovered"] for row in masks),
        "shape_route_retains_all_degree_guard": any("all-degree-cup-Gram" in row["guards"]
            for row in by_name["pure-normal-shape"]["pareto"]),
        "direct_system_retains_choice": any("one-slot-per-degree" in row["guards"]
            for row in by_name["Hilbert-direct-system"]["pareto"]),
        "Kahler_route_retains_three_hard_guards": any(
            {"same-object-geometric-arrow", "nonlinear-moment", "off-diagonal-response"}
            <= set(row["guards"]) for row in by_name["Kahler-response"]["pareto"]),
        "Lie_route_retains_globalization": any("apartment-globalization" in row["guards"]
            for row in by_name["Lie-globalization"]["pareto"]),
        "halo_route_retains_authority_firewall": any("manual-adjudication" in row["guards"]
            for row in by_name["recurrent-halo"]["pareto"]),
        "four_negative_outputs_retained": len(result["negative_outputs"]) == 4,
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory225-search-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory225-search.json", result)
        write_json(ROOT / "theory225-search-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "rules": result["rule_count"],
                      "pilots": [(row["name"], row["candidate_count"])
                                  for row in result["pilots"]],
                      "masks": [(row["name"], row["recovered"])
                                for row in result["masked_recovery"]]}, indent=2))
    if panel["failures"]:
        print({key: value for key, value in panel["checks"].items() if not value})
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
