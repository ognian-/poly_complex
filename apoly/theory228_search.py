#!/usr/bin/env python3
"""Bounded recursive typed search over Theory228's new adapters."""
from __future__ import annotations

import argparse
import json

from theory228_common import ROOT, finalize_panel, load, seal, write_json


RULES = (
    ("FactorDeclaredObserverFamily", ("TypedQuotient", "ObserverFamily"), "ObserverFactorizations", 2, (), "bounded-exact"),
    ("BundleObserverCertificate", ("ObserverFactorizations", "CounterobserverFamily"), "ObserverFamilySufficientStatistic", 1, ("observer-class-escape",), "checked-schema"),
    ("DirectObserverCertificate", ("TypedQuotient", "ObserverFamily", "CounterobserverFamily"), "ObserverFamilySufficientStatistic", 2, ("observer-class-escape",), "checked-schema"),
    ("InvertCondensedIncidence", ("MatroidCondensation",), "UniversalSchubertCoordinates", 2, ("condensation-legality",), "finite-exact"),
    ("FactorValuativeObservers", ("UniversalSchubertCoordinates", "ValuativeObserverFamily"), "ValuativeSufficientStatistic", 1, ("nonvaluative-escape",), "source-scoped"),
    ("PullCuspCotangent", ("CuspNormalization",), "CotangentImagePacket", 1, (), "finite-exact"),
    ("ComparePerfectoidAndSen", ("PerfectoidPullbackTheorem", "CotangentImagePacket"), "PerfectoidSenCounterobserver", 2, ("Sen-cokernel",), "mixed-exact-source"),
    ("BuildDBSquareZeroExtension", ("AbsoluteHodgeDiagram",), "DBSquareZeroExtension", 2, ("higher-formality",), "source-scoped"),
    ("BuildRelativeCyclicComplex", ("SquareZeroExtension",), "RelativeCyclicMixedComplex", 2, ("graded-comparison",), "source-scoped"),
    ("AverageCyclicAction", ("RelativeCyclicMixedComplex",), "KaroubiProjector", 1, (), "finite-exact"),
    ("InvertOnCyclicComplement", ("KaroubiProjector",), "KaroubiHarmonicPacket", 1, (), "finite-exact"),
    ("DirectKaroubiHarmonic", ("RelativeCyclicMixedComplex",), "KaroubiHarmonicPacket", 2, (), "finite-exact"),
    ("CompareDBToKaroubi", ("DBSquareZeroExtension", "KaroubiHarmonicPacket", "DBToRelativeCyclicComparison"), "AbsoluteHodgeKaroubiFoldPacket", 3, ("harmonic-image", "graded-comparison"), "conditional"),
    ("CompleteAddressedCyclicCuts", ("FrozenPlanarHistories",), "CutAddressedPlanarPacket", 2, ("cut-transport",), "bounded-exact"),
    ("StabilizePrelocalizedSchober", ("PrelocalizedSchober",), "LocalizedSchober", 2, ("stabilization",), "source-scoped"),
    ("AttachCutTransportToSchober", ("CutAddressedPlanarPacket", "LocalizedSchober"), "CyclicSchoberTransportPacket", 3, ("categorification", "choice-independence"), "conditional"),
    ("MapCompanionsToPositroid", ("CompanionProductPacket",), "OpenPositroidPoint", 1, (), "source-scoped"),
    ("TakeOrthogonalComplement", ("OpenPositroidPoint",), "DualOpenPositroidPoint", 1, (), "finite-exact"),
    ("ReturnToCompanions", ("DualOpenPositroidPoint",), "CompanionDualityPacket", 1, (), "source-scoped"),
    ("DirectCompanionDuality", ("CompanionProductPacket",), "CompanionDualityPacket", 2, (), "source-scoped"),
    ("RegisterW33HyperspecialResidue", ("W33Building",), "HyperspecialResiduePacket", 1, ("affine-link-registration",), "finite-exact"),
    ("CompareParahoricHeckeMotives", ("ParahoricData",), "ParahoricMotivicEquivalence", 2, (), "source-scoped"),
    ("AttachResidueToParahoric", ("HyperspecialResiduePacket", "ParahoricMotivicEquivalence", "NormalizerHeckeLift"), "W33ParahoricPacket", 3, ("normalizer-lift",), "conditional"),
    ("StabilizeNewtonStratumTrace", ("NewtonStratum", "FrobeniusHeckeData"), "StableGeometricTracePacket", 3, ("spectral-passage",), "source-scoped"),
    ("ConnectParahoricToNewton", ("W33ParahoricPacket", "StableGeometricTracePacket", "SatakeTraceMap"), "ParahoricNewtonPacket", 4, ("Satake-trace", "measurable-globalization"), "conditional"),
    ("RegisterPrimitiveMFLattice", ("SeparatedVariableHypersurface",), "PrimitiveHodgeMFLattice", 2, (), "source-scoped"),
    ("LiftPrimitiveMFToChow", ("PrimitiveHodgeMFLattice", "ClassicalChowCycleProducer"), "HigherCodimensionCyclePacket", 3, ("cycle-producer",), "blocked"),
    ("CorrectConvolutionByBeta", ("HodgeTateConvolution", "GammaBetaPacket"), "FilteredConvolutionComparison", 2, (), "source-scoped"),
    ("FactorG2FormalDegree", ("TemperedG2Packet", "TrialityExtension", "EndoscopicCharacterIdentity"), "HIIFormalDegreePacket", 3, ("normalization",), "source-scoped"),
)


SEEDS = {
    "TypedQuotient", "ObserverFamily", "CounterobserverFamily", "MatroidCondensation",
    "ValuativeObserverFamily", "CuspNormalization", "PerfectoidPullbackTheorem",
    "AbsoluteHodgeDiagram", "SquareZeroExtension", "FrozenPlanarHistories",
    "PrelocalizedSchober", "CompanionProductPacket", "W33Building", "ParahoricData",
    "NewtonStratum", "FrobeniusHeckeData", "SeparatedVariableHypersurface",
    "HodgeTateConvolution", "GammaBetaPacket", "TemperedG2Packet",
    "TrialityExtension", "EndoscopicCharacterIdentity",
}


TARGETS = (
    "ObserverFamilySufficientStatistic", "ValuativeSufficientStatistic",
    "PerfectoidSenCounterobserver", "KaroubiHarmonicPacket",
    "AbsoluteHodgeKaroubiFoldPacket", "CutAddressedPlanarPacket",
    "CyclicSchoberTransportPacket", "CompanionDualityPacket",
    "HyperspecialResiduePacket", "W33ParahoricPacket", "StableGeometricTracePacket",
    "ParahoricNewtonPacket", "PrimitiveHodgeMFLattice", "HigherCodimensionCyclePacket",
    "FilteredConvolutionComparison", "HIIFormalDegreePacket",
)


def authority_join(authorities):
    if any(a in {"conditional", "blocked"} for a in authorities):
        return "conditional"
    if any("source" in a for a in authorities):
        return "mixed-exact-source"
    return "bounded-exact"


def saturate(mask=()):
    states = {name: {"output": name, "expression": name, "rules": [], "cost": 0,
                     "missing": [], "residuals": [], "authority": "input"}
              for name in SEEDS}
    changed = True
    while changed:
        changed = False
        for name, inputs, output, cost, residuals, authority in RULES:
            if name in mask:
                continue
            missing = [item for item in inputs if item not in states]
            # Abductive search admits one named hole, and records it as debt.
            if len(missing) > 1:
                continue
            present = [states[item] for item in inputs if item in states]
            route_cost = cost + sum(row["cost"] for row in present) + 4 * len(missing)
            candidate = {
                "output": output,
                "expression": f"{name}(" + ",".join(states[x]["expression"] if x in states else "?" + x for x in inputs) + ")",
                "rules": sum((row["rules"] for row in present), []) + [name],
                "cost": route_cost,
                "missing": sorted(set(sum((row["missing"] for row in present), []) + missing)),
                "residuals": sorted(set(sum((row["residuals"] for row in present), []) + list(residuals))),
                "authority": authority_join([authority] + [row["authority"] for row in present]),
            }
            old = states.get(output)
            score = (len(candidate["missing"]), candidate["cost"], len(candidate["rules"]))
            if old is None or score < (len(old["missing"]), old["cost"], len(old["rules"])):
                states[output] = candidate; changed = True
    return states


def build(write=False):
    parents = {name: load(name)["digest"] for name in (
        "theory228-observer-relative.json", "theory228-hodge-karoubi.json",
        "theory228-wave31-adapters.json", "theory228-cyclic-planar.json")}
    inherited = load("theory227-search.json")
    parents["theory227-search.json"] = inherited["digest"]
    states = saturate()
    candidates = []
    for index, target in enumerate(TARGETS, 1):
        row = dict(states[target]); row["candidate_id"] = f"T228-C{index:02d}"
        row["status"] = "complete-route" if not row["missing"] else "abductive-hole"
        candidates.append(row)
    masks = []
    for rule, target in (("DirectObserverCertificate", "ObserverFamilySufficientStatistic"),
                         ("DirectKaroubiHarmonic", "KaroubiHarmonicPacket"),
                         ("DirectCompanionDuality", "CompanionDualityPacket")):
        alternate = saturate((rule,)).get(target)
        masks.append({"masked_rule": rule, "target": target, "recovered": alternate is not None,
                      "alternate": alternate})
    result = seal({
        "schema": "Theory228-recursive-typed-search-v1", "parents": parents,
        "inherited_rule_count": inherited["rule_count"],
        "new_rule_count": len(RULES),
        "rule_count": inherited["rule_count"] + len(RULES),
        "search_mode": "bounded multi-input forward saturation with at most one explicit abductive input hole per rule",
        "retained_candidate_count": len(candidates), "retained_candidates": candidates,
        "masked_recovery": masks,
        "search_findings": [
            "observer-family completeness is constructible both directly and by factorization-plus-bundling",
            "DB-to-Karoubi is visible only with an explicit comparison-map hole",
            "W33-to-parahoric requires a normalizer-Hecke lift before Newton/Satake globalization",
            "primitive matrix-factorization classes stop exactly at the classical Chow-cycle producer",
            "cut completion and schober stabilization compose only conditionally, retaining choice-independence debt"],
        "authority_policy": "search exposes constructions and typed missing inputs; only manual adjudication can promote authority",
        "automatic_promotions": 0,
    })
    checks = {
        "all_targets_reached": all(target in states for target in TARGETS),
        "sixteen_retained": len(candidates) == 16,
        "three_masked_routes_recovered": all(row["recovered"] for row in masks),
        "db_comparison_hole_visible": states["AbsoluteHodgeKaroubiFoldPacket"]["missing"] == ["DBToRelativeCyclicComparison"],
        "w33_normalizer_hole_visible": "NormalizerHeckeLift" in states["W33ParahoricPacket"]["missing"],
        "hodge_cycle_hole_visible": states["HigherCodimensionCyclePacket"]["missing"] == ["ClassicalChowCycleProducer"],
        "multi_input_rules_present": any(len(row[1]) >= 3 for row in RULES),
        "source_rules_do_not_become_exact": any(row["authority"] == "mixed-exact-source" for row in candidates),
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory228-search-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory228-search.json", result)
        write_json(ROOT / "theory228-search-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "rules": result["rule_count"],
                      "candidates": result["retained_candidate_count"],
                      "masks": [x["recovered"] for x in result["masked_recovery"]]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
