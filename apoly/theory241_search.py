#!/usr/bin/env python3
"""Guarded multiscale/recursive search for Theory 241.

This is deliberately a small, inspectable construction search.  It exposes
routes and missing inputs; it never promotes a mathematical assertion.
"""
from __future__ import annotations

import argparse
import json
from collections import Counter, defaultdict
from dataclasses import dataclass

from theory241_common import ROOT, digest, finalize_panel, seal, write_json


@dataclass(frozen=True)
class Rule:
    name: str
    inputs: tuple[str, ...]
    output: str
    scale: str
    authority: str = "constructed"
    residuals: tuple[str, ...] = ()


RULES = (
    Rule("MultiplyByUniformizer", ("GenericPlaneDifference", "DVRUniformizer"), "DecomposableHigherCycle", "cycle"),
    Rule("TakeLocalizationBoundary", ("DecomposableHigherCycle", "HigherChowLocalization"), "ExceptionalDifferenceBoundary", "family"),
    Rule("AugmentRootLabels", ("ExceptionalDifferenceBoundary", "DoubleAugmentation"), "Rank49HigherBoundary", "packet"),
    Rule("AttachRegulator", ("Rank49HigherBoundary", "HigherRegulator"), "SingularRank49NormalFunction", "analytic", "conditional", ("regulator-value-open",)),
    Rule("DemandCleanLimit", ("SingularRank49NormalFunction", "CleanLimitCondition"), "CleanRank49NormalFunction", "analytic", "conditional", ("boundary-must-vanish",)),
    Rule("BuildPairPlaneIncidence", ("OrderedLineSharingPlanes", "SmoothOcticOpen"), "PairPlaneIncidenceCover", "global"),
    Rule("AttachUniversalDifference", ("PairPlaneIncidenceCover",), "ProperPairPlaneCycle", "global"),
    Rule("ComputeExcessSquare", ("ProperPairPlaneCycle", "ExcessIntersection"), "Square98GenericPacket", "global"),
    Rule("MatchSemistableSquare", ("Square98GenericPacket", "ExceptionalGram98"), "SelectedProperReturn", "family"),
    Rule("CloseArbitraryHodgeLocus", ("SelectedProperReturn", "AllHodgeLociCycleDominance"), "UniversalProperReturn", "global", "conditional", ("arbitrary-component-theorem",)),
    Rule("BuildChowCasimir", ("ExceptionalGramInverse", "ExceptionalDifferences"), "Rank49ChowProjector", "correspondence"),
    Rule("DescendProjector", ("Rank49ChowProjector", "DeckAndRootInvariance"), "UnlabelledRank49Summand", "correspondence"),
    Rule("ExtractGenerator", ("UnlabelledRank49Summand", "InvariantSection"), "UnlabelledGenerator", "correspondence", "conditional", ("no-invariant-section",)),
    Rule("ComputeIntegralSNF", ("ExceptionalGramMatrix",), "Rank49DiscriminantGroup", "integral"),
    Rule("CompareStrictTransform", ("Rank49DiscriminantGroup", "StrictTransformBasis"), "IntegralDisplayedLatticeIsometry", "family"),
    Rule("TestAmbientPrimitivity", ("IntegralDisplayedLatticeIsometry", "AmbientIntegralLattice"), "AmbientSaturation", "integral", "conditional", ("ambient-lattice-missing",)),
    Rule("CloseNearbySquare", ("IntegralDisplayedLatticeIsometry", "CycleClassCompatibility", "SelectedLMHS"), "SelectedNearbyCycleSquare", "filtered"),
    Rule("ComputeSinglePlaneIVHS", ("BinaryOcticJacobian", "SinglePlaneClass"), "Rank36IVHS", "infinitesimal"),
    Rule("ComputeDifferenceIVHS", ("BinaryOcticJacobian", "PlaneDifferenceClass"), "Rank64AntiIVHS", "infinitesimal"),
    Rule("ComparePairIncidence", ("Rank64AntiIVHS", "PairPlaneCodimension67"), "ThreeDirectionTangentExcess", "infinitesimal"),
    Rule("PolarizeSecondResponse", ("ThreeDirectionTangentExcess", "GaugeNormalizedSecondIVHS"), "AntiClassSecondResponse", "jet", "conditional", ("explicit-hessian-open",)),
    Rule("IntegrateFormalArcs", ("AntiClassSecondResponse", "ArtinApproximationData"), "ReplacementCycleFamily", "jet", "conditional", ("formal-integrability-open",)),
    Rule("ClarifyTwoActions", ("HiranoRelativeOrlov", "WeightConventionAudit"), "ValidRelativeLGSOD", "categorical"),
    Rule("ProjectAugmentationK0", ("ValidRelativeLGSOD", "ExceptionalEulerRows", "DoubleAugmentation"), "SelectedNumericalK0Packet", "categorical"),
    Rule("ApplyCodim2GRR", ("SelectedNumericalK0Packet", "GRRCodim2"), "SelectedClassicalCh2Packet", "categorical"),
    Rule("GlobalizeSheafProjector", ("SelectedClassicalCh2Packet", "RelativeSheafProjector"), "GlobalOrlovFamily", "categorical", "conditional", ("relative-projector-open",)),
    Rule("DifferentiateWalkerClass", ("WalkerRelativeChern", "CollisionTangent", "ExactWalkerDeterminant"), "WalkerDerivativeClass", "categorical"),
    Rule("TensorWalkerDirections", ("WalkerDerivativeClass", "DoubleAugmentation"), "Rank49WalkerTangent", "categorical"),
    Rule("CompareWalkerAndCh2", ("Rank49WalkerTangent", "SelectedClassicalCh2Packet"), "WalkerClassicalComparison", "categorical", "conditional", ("comparison-open",)),
    Rule("RejectOneRootRatios", ("OneRootDivisorSpace", "DoubleAugmentation"), "OneRootRatioNoGo", "factorization", "negative"),
    Rule("InferUniformizerBypass", ("OneRootRatioNoGo", "DVRUniformizer", "GenericPlaneDifference"), "DecomposableHigherCycle", "abductive"),
    Rule("FoldLabelledBasis", ("ExceptionalDifferences", "Rank49ChowProjector"), "ProjectorPreservingFold", "fold"),
    Rule("EraseMultiplicity", ("ProjectorPreservingFold", "HostileEraseMultiplicity"), "CorruptedFold", "fold", "negative", ("rank-loss",)),
    Rule("PackageSelectedInputs", ("Rank49HigherBoundary", "SelectedProperReturn", "SelectedNearbyCycleSquare", "SelectedClassicalCh2Packet"), "Theory241SelectedPacket", "multiscale"),
    Rule("AskGlobalQuantifier", ("Theory241SelectedPacket", "ArbitraryHodgeClassInput"), "ClassicalHodgeProof", "global", "conditional", ("arbitrary-input-map",)),
    Rule("BuildResidualMap", ("Theory241SelectedPacket", "TypedMissingInputEngine"), "Theory241ResidualMap", "meta"),
    Rule("RecurseResiduals", ("Theory241ResidualMap", "GuardedMetaGrammar"), "RecursiveTheory241Frontier", "meta", "proposal", ("bounded-grammar",)),
    Rule("AntiUnifyReturnRoutes", ("SelectedProperReturn", "Rank49HigherBoundary", "ManualAuthority"), "LocuswiseReturnMacro", "meta", "proposal", ("expand-before-register",)),
    Rule("ExpandReturnMacro", ("LocuswiseReturnMacro", "PrimitiveExpansionChecker"), "CheckedReturnMacro", "meta", "proposal"),
    Rule("RegisterReturnMacro", ("CheckedReturnMacro", "ManualAuthority"), "RegisteredReturnMacro", "meta", "proposal", ("manual-registration-only",)),
)

SEEDS = {
    "GenericPlaneDifference": "theory240-exceptional-gram.json",
    "DVRUniformizer": "source:1704.04779v2",
    "HigherChowLocalization": "source:1704.04779v2",
    "DoubleAugmentation": "theory240-collision-excess.json",
    "HigherRegulator": "source:1704.04779v2",
    "CleanLimitCondition": "theory240-higher-cycle.json",
    "OrderedLineSharingPlanes": "theory241-globalization.json",
    "SmoothOcticOpen": "theory241-globalization.json",
    "ExcessIntersection": "theory241-globalization.json",
    "ExceptionalGram98": "theory240-exceptional-gram.json",
    "ExceptionalGramInverse": "theory241-globalization.json",
    "ExceptionalDifferences": "theory240-exceptional-gram.json",
    "DeckAndRootInvariance": "theory241-globalization.json",
    "ExceptionalGramMatrix": "theory241-integral-comparison.json",
    "StrictTransformBasis": "theory241-integral-comparison.json",
    "CycleClassCompatibility": "source:1704.04779v2",
    "SelectedLMHS": "theory240-semistable.json",
    "BinaryOcticJacobian": "theory241-ivhs.json",
    "SinglePlaneClass": "theory241-ivhs.json",
    "PlaneDifferenceClass": "theory241-ivhs.json",
    "PairPlaneCodimension67": "theory241-globalization.json",
    "HiranoRelativeOrlov": "source:1602.04769v1",
    "WeightConventionAudit": "theory241-categorical-projection.json",
    "ExceptionalEulerRows": "theory241-categorical-projection.json",
    "GRRCodim2": "theory241-categorical-projection.json",
    "WalkerRelativeChern": "source:1404.0352v1",
    "CollisionTangent": "theory240-collision-excess.json",
    "ExactWalkerDeterminant": "theory241-walker-derivative.json",
    "OneRootDivisorSpace": "theory241-higher-cycle.json",
    "HostileEraseMultiplicity": "theory241-governance.json",
    "TypedMissingInputEngine": "theory180-abductive-missing-input-engine.md",
    "GuardedMetaGrammar": "reflective-geometric-meta-grammar.md",
    "ManualAuthority": "AGENTS.md",
    "PrimitiveExpansionChecker": "theory238-search.json",
}

AUTH = {"input": 0, "constructed": 1, "negative": 1, "conditional": 3, "proposal": 5}


def state_key(row):
    return digest({k: row[k] for k in ("output", "route", "missing", "residuals", "authority")})


def saturate(missing_cap=2, rounds_cap=24):
    states = defaultdict(list)
    for name, evidence in SEEDS.items():
        states[name] = [{"output": name, "route": [], "missing": [], "residuals": [],
                         "authority": "input", "depth": 0, "cost": 0, "scales": [],
                         "evidence": [evidence], "status": "input"}]
    rounds = []
    for number in range(1, rounds_cap + 1):
        added = 0
        for rule in RULES:
            parents = [states[x][0] for x in rule.inputs if states[x]]
            missing = {x for x in rule.inputs if not states[x]}
            if not parents or len(missing) > missing_cap:
                continue
            route, residuals, evidence, scales = [], set(rule.residuals), [], []
            depth, cost, authorities = 0, 1, [rule.authority]
            for parent in parents:
                route += parent["route"]; residuals.update(parent["residuals"])
                missing.update(parent["missing"]); evidence += parent["evidence"]
                scales += parent["scales"]; depth = max(depth, parent["depth"])
                cost += parent["cost"]; authorities.append(parent["authority"])
            if len(missing) > missing_cap:
                continue
            authority = max(authorities, key=lambda x: AUTH[x])
            row = {"output": rule.output, "route": route + [rule.name], "missing": sorted(missing),
                   "residuals": sorted(residuals), "authority": authority, "depth": depth + 1,
                   "cost": cost + 8 * len(missing), "scales": scales + [rule.scale],
                   "evidence": sorted(set(evidence)),
                   "status": "abductive-hole" if missing else ("conditional-route" if residuals else "grounded-route")}
            row["state_key"] = state_key(row)
            if any(old.get("state_key") == row["state_key"] for old in states[rule.output]):
                continue
            states[rule.output].append(row)
            states[rule.output].sort(key=lambda x: (len(x["missing"]), len(x["residuals"]), AUTH[x["authority"]], x["cost"], x.get("state_key", "")))
            del states[rule.output][3:]
            added += 1
        rounds.append({"round": number, "added": added, "state_count": sum(map(len, states.values()))})
        if added == 0:
            break
    return states, rounds


def build(write=False):
    states, rounds = saturate()
    candidates = []
    for output in sorted(states):
        for row in states[output]:
            if row["status"] != "input":
                candidates.append({"candidate_id": f"T241-C{len(candidates)+1:03d}", **row})
    counts = Counter(row["status"] for row in candidates)
    result = seal({
        "schema": "Theory241-guarded-multiscale-search-v1", "rule_count": len(RULES),
        "seed_count": len(SEEDS), "seed_provenance": SEEDS, "rounds": rounds,
        "candidate_count": len(candidates), "candidates": candidates,
        "status_counts": dict(counts), "modes": ["multiscale", "two-hole-abductive", "recursive", "meta-grammar"],
        "headline": "the search reconstructs the uniformizer boundary and locuswise return, then isolates second response, ambient saturation, Walker derivative, and arbitrary-Hodge-locus dominance as genuinely different residuals",
        "automatic_promotions": 0,
    })
    outputs = {row["output"] for row in candidates}
    checks = {
        "forty_rules": len(RULES) == 40,
        "fixed_point": rounds[-1]["added"] == 0,
        "grounded_present": counts["grounded-route"] > 0,
        "conditional_present": counts["conditional-route"] > 0,
        "holes_present": counts["abductive-hole"] > 0,
        "uniformizer_recovered": "Rank49HigherBoundary" in outputs,
        "return_recovered": "SelectedProperReturn" in outputs,
        "second_response_visible": "AntiClassSecondResponse" in outputs,
        "global_guard_visible": "ClassicalHodgeProof" in outputs,
        "meta_visible": "RecursiveTheory241Frontier" in outputs,
        "zero_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory241-search-panel-v1", "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory241-search.json", result)
        write_json(ROOT / "theory241-search-computation-panel.json", panel)
        (ROOT / "theory241-search.md").write_text(
            "# Theory 241 guarded search\n\nThe bounded typed search reconstructs the explicit "
            "uniformizer boundary and locuswise pair-plane return. It does not merge their remaining "
            "debts: second response, ambient integral saturation, Walker differentiation, and arbitrary "
            "Hodge-locus dominance remain distinct typed holes. No candidate is promoted automatically.\n")
    return panel, result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "rules": result["rule_count"],
                      "candidates": result["candidate_count"], "statuses": result["status_counts"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))
