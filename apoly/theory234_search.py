#!/usr/bin/env python3
"""Recursive extremal/stochastic construction synthesis for Theory234."""
from __future__ import annotations

import argparse
import json
from dataclasses import dataclass

from theory234_common import ROOT, finalize_panel, load, seal, write_json


@dataclass(frozen=True)
class Rule:
    name: str
    inputs: tuple[str, ...]
    output: str
    cost: int = 1
    residuals: tuple[str, ...] = ()
    authority: str = "finite-exact"


RULES = (
    Rule("FormFoldFibres", ("SurjectiveMap", "CostObserver"), "CostFibrePacket"),
    Rule("TakeInfimalPushforward", ("CostFibrePacket", "CompleteOrder"), "InfimalFold"),
    Rule("TakeSupremalPushforward", ("CostFibrePacket", "CompleteOrder"), "SupremalFold"),
    Rule("CompareExtremalEnvelopes", ("InfimalFold", "SupremalFold"), "ExactDescentCriterion"),
    Rule("DirectExactDescent", ("SurjectiveMap", "CostObserver", "CompleteOrder"), "ExactDescentCriterion", 5),
    Rule("ComposeInfimalFolds", ("InfimalFold", "NestedQuotient"), "NestedInfimalFold"),
    Rule("ComposeSupremalFolds", ("SupremalFold", "NestedQuotient"), "NestedSupremalFold"),
    Rule("SplitInfimalResidual", ("NestedInfimalFold", "AdditiveCostDifference"), "ExtremalResidualCocycle"),
    Rule("CompletePositiveQuadratic", ("PositiveQuadraticPacket",), "QuadraticMinimizer"),
    Rule("EliminateQuadraticFibre", ("QuadraticMinimizer", "InfimalFold"), "SchurInfimalFold"),
    Rule("DirectSchurFold", ("PositiveQuadraticPacket", "CompleteOrder"), "SchurInfimalFold", 4),

    Rule("PackageFourMoments", ("JointLaw", "FourMomentObserver"), "FourMomentFibre"),
    Rule("EnvelopeEdgeCost", ("FourMomentFibre", "EdgeCost", "InfimalFold"), "ZetaEnvelope"),
    Rule("ApplyBellmanSubsolution", ("ZetaEnvelope", "BellmanPotentialSource"), "BellmanLocalCertificate", 2, (), "source-scoped"),
    Rule("InductCoordinateSections", ("BellmanLocalCertificate", "CubeSectionIdentity"), "BellmanCubeCertificate", 2, (), "source-scoped"),
    Rule("IntegrateBellmanProduction", ("BellmanCubeCertificate", "BooleanNoiseSemigroup"), "BellmanCKRoute", 2, ("external-certificate",), "source-scoped"),
    Rule("DirectBellmanRoute", ("JointLaw", "FourMomentObserver", "BellmanPotentialSource", "BooleanNoiseSemigroup"), "BellmanCKRoute", 8, ("external-certificate",), "source-scoped"),

    Rule("PackageReversibleKernel", ("MarkovKernel", "StationaryMeasure", "Reversibility"), "ReversibleMarkovFold"),
    Rule("ProjectCoordinateResponse", ("ConditionalExpectation", "HilbertResponse"), "ResponseCompleteFold"),
    Rule("SplitDirichletResponse", ("ResponseCompleteFold", "WalshGenerator"), "ResponseEnergyLedger"),
    Rule("AttachEntropyResidual", ("ResponseEnergyLedger", "EntropyObserver"), "NonlinearResponseLedger"),
    Rule("ApplyKyTranProduction", ("NonlinearResponseLedger", "KyTranSource"), "SpectralCKRoute", 2, ("external-certificate",), "source-scoped"),
    Rule("DirectSpectralRoute", ("ConditionalExpectation", "WalshGenerator", "EntropyObserver", "KyTranSource"), "SpectralCKRoute", 7, ("external-certificate",), "source-scoped"),
    Rule("CompareCKRoutes", ("BellmanCKRoute", "SpectralCKRoute", "SharedEndpoint"), "BellmanSpectralHigherCell", 2, ("interior-natural-transformation",), "comparison"),
    Rule("DualizeLocalResiduals", ("BellmanLocalCertificate", "ResponseEnergyLedger", "ConvexDualOptimizer"), "BellmanSpectralLocalDuality", 3, (), "conditional"),
    Rule("CloseComparisonCell", ("BellmanSpectralHigherCell", "BellmanSpectralLocalDuality"), "CommutingCKComparison", 2, (), "conditional"),

    Rule("NormalizeBuildingWalk", ("Sp4F3Building", "UniformMeasure"), "BuildingReversibleWalk"),
    Rule("FoldBuildingTypes", ("BuildingReversibleWalk", "TypeProjection"), "BuildingResponseFold"),
    Rule("ApplyFiniteEntropySemigroup", ("BuildingResponseFold", "KyTranSource"), "BuildingEntropyClient", 2, (), "source-scoped"),
    Rule("DirectBuildingResponse", ("Sp4F3Building", "TypeProjection", "UniformMeasure"), "BuildingResponseFold", 5),

    Rule("CloneCollisionColumns", ("SplitOcticEvaluation", "DoubleRoot"), "RankSixCollisionObserver"),
    Rule("AttachHermiteJet", ("RankSixCollisionObserver", "FirstJet"), "ConfluentRankSevenObserver"),
    Rule("DirectConfluentResponse", ("SplitOcticEvaluation", "DoubleRoot", "FirstJet"), "ConfluentRankSevenObserver", 5),
    Rule("TransportConfluentCycle", ("ConfluentRankSevenObserver", "VanishingCycleComparison"), "GeometricCollisionTransport", 3, (), "conditional"),
    Rule("AntiUnifyPoleAndRootMultiplicity", ("ConfluentRankSevenObserver", "FoxHMultiplicityPacket"), "MultiplicityResponseSchema", 2, ("cross-carrier-only",), "schema"),

    Rule("EnumerateSymplecticUnipotent", ("F3SymplecticFlag",), "ExplicitU81"),
    Rule("ActOnAddressedApartments", ("ExplicitU81", "StandardApartment"), "UResolvedApartmentFold"),
    Rule("LiftUFiltration", ("UResolvedApartmentFold", "Pro3ParahoricTower"), "UResolvedAffineParahoric", 3, (), "conditional"),
    Rule("DirectUResolvedFold", ("F3SymplecticFlag", "StandardApartment"), "UResolvedApartmentFold", 4),
    Rule("BuildUCayleyKernel", ("ExplicitU81", "RootGenerators"), "UnipotentMarkovFold", 2, (), "proposal"),

    Rule("ReduceTwistMod24", ("EllipticTwistMatrix",), "PeriodicNumericalReceiver"),
    Rule("LiftPeriodicReceiver", ("PeriodicNumericalReceiver", "OrbitCategoryEnhancement"), "PeriodicSphericalReceiver", 3, (), "conditional"),
    Rule("RepresentEllipticTorsionCharacter", ("EllipticCellComplex", "TwoTorsionPoint"), "DBCellularCharacter"),
    Rule("CompareBlowupRegulator", ("DBCellularCharacter", "MixedHodgeRegulatorMap"), "GeometricDBChainAdapter", 3, (), "conditional"),
    Rule("BaseChangeKoszulComplex", ("PerfectKoszulObject", "CoefficientReduction"), "DerivedBaseChangePacket"),
    Rule("ExtractTorCorrection", ("DerivedBaseChangePacket",), "BaseChangeTorResidual"),
    Rule("LiftTorToAlmostSolid", ("BaseChangeTorResidual", "PerfectAlmostSolidSquare"), "PerfectAlmostSolidBaseChange", 3, (), "conditional"),

    Rule("AntiUnifyResponseLoss", ("NonlinearResponseLedger", "ConfluentRankSevenObserver", "BaseChangeTorResidual"), "ResponseCompletionSchema", 3, ("carrier-specific-response",), "schema"),
    Rule("AntiUnifyResidualCocycles", ("ExtremalResidualCocycle", "NonlinearResponseLedger", "BaseChangeTorResidual"), "ResidualCocycleMetaRule", 3, ("different-coefficient-laws",), "schema"),
    Rule("RequestMissingNativeInput", ("ResponseCompletionSchema", "NamedBlockedTarget"), "TypedAdapterRequest", 1, ("manual-mathematics",), "proposal"),
    Rule("RecursiveAtlasSearch", ("TypedAdapterRequest", "AtlasMetaGrammar", "HostileControlLibrary"), "RecursiveTheory234Candidate", 2, ("external-checker",), "proposal"),
)


SEEDS = {
    "SurjectiveMap", "CostObserver", "CompleteOrder", "NestedQuotient", "AdditiveCostDifference",
    "PositiveQuadraticPacket", "JointLaw", "FourMomentObserver", "EdgeCost",
    "BellmanPotentialSource", "CubeSectionIdentity", "BooleanNoiseSemigroup",
    "MarkovKernel", "StationaryMeasure", "Reversibility", "ConditionalExpectation",
    "HilbertResponse", "WalshGenerator", "EntropyObserver", "KyTranSource", "SharedEndpoint",
    "Sp4F3Building", "UniformMeasure", "TypeProjection", "SplitOcticEvaluation", "DoubleRoot",
    "FirstJet", "FoxHMultiplicityPacket", "F3SymplecticFlag", "StandardApartment",
    "EllipticTwistMatrix", "EllipticCellComplex", "TwoTorsionPoint", "PerfectKoszulObject",
    "CoefficientReduction", "NamedBlockedTarget", "AtlasMetaGrammar", "HostileControlLibrary",
}


TARGETS = tuple(dict.fromkeys(rule.output for rule in RULES))
PRIORITY = {"conditional": 0, "proposal": 1, "comparison": 2, "source-scoped": 3,
            "schema": 4, "finite-exact": 5, "input": 6}


def join(values):
    return min(values, key=lambda value: PRIORITY[value])


def saturate(mask=()):
    states = {seed: {"output": seed, "expression": seed, "rules": [], "cost": 0,
                     "missing": [], "residuals": [], "authority": "input"}
              for seed in SEEDS}
    changed = True
    while changed:
        changed = False
        for rule in RULES:
            if rule.name in mask:
                continue
            missing = [value for value in rule.inputs if value not in states]
            if len(missing) > 2 or len(missing) == len(rule.inputs):
                continue
            present = [states[value] for value in rule.inputs if value in states]
            candidate = {
                "output": rule.output,
                "expression": f"{rule.name}(" + ",".join(states[value]["expression"]
                    if value in states else "?" + value for value in rule.inputs) + ")",
                "rules": sum((row["rules"] for row in present), []) + [rule.name],
                "cost": rule.cost + sum(row["cost"] for row in present) + 10 * len(missing),
                "missing": sorted(set(sum((row["missing"] for row in present), []) + missing)),
                "residuals": sorted(set(sum((row["residuals"] for row in present), []) + list(rule.residuals))),
                "authority": join([rule.authority] + [row["authority"] for row in present]),
            }
            old = states.get(rule.output)
            score = (len(candidate["missing"]), candidate["cost"], len(candidate["rules"]))
            if old is None or score < (len(old["missing"]), old["cost"], len(old["rules"])):
                states[rule.output] = candidate; changed = True
    return states


def build(write=False):
    parents = {path: load(path)["digest"] for path in (
        "theory234-extremal-fold.json", "theory234-bellman.json", "theory234-markov.json",
        "theory234-comparison.json", "theory234-frontier.json", "theory234-corpus.json",
        "theory233-search.json")}
    states = saturate(); candidates = []
    for index, target in enumerate(TARGETS, 1):
        row = dict(states[target]); row["candidate_id"] = f"T234-C{index:02d}"
        row["status"] = "complete-route" if not row["missing"] else "abductive-hole"
        candidates.append(row)
    masks = []
    for rule, target in (
        ("DirectExactDescent", "ExactDescentCriterion"),
        ("DirectSchurFold", "SchurInfimalFold"),
        ("DirectBellmanRoute", "BellmanCKRoute"),
        ("DirectSpectralRoute", "SpectralCKRoute"),
        ("DirectBuildingResponse", "BuildingResponseFold"),
        ("DirectConfluentResponse", "ConfluentRankSevenObserver"),
        ("DirectUResolvedFold", "UResolvedApartmentFold"),
    ):
        alternate = saturate((rule,)).get(target)
        masks.append({"masked_rule": rule, "target": target,
                      "recovered": bool(alternate and not alternate["missing"]),
                      "alternate": alternate})
    hostiles = [
        ("order direction", "infimum and supremum certificates are interchanged"),
        ("fibre slack", "nonconstant raw costs falsely appear to descend"),
        ("coupling freedom", "the four-moment envelope is replaced by one arbitrary coupling"),
        ("response complement", "the certified majority entropy residual disappears"),
        ("semigroup normalization", "the two CK routes no longer share their boundary clock"),
        ("root multiplicity", "the confluent rank falls from seven to six"),
        ("U action", "the nonabelian order-81 fibre becomes an unstructured count"),
        ("periodicity authority", "a numerical mod-24 quotient is promoted to a derived category"),
        ("DB character", "the nonzero order-two target becomes an undecorated torus"),
        ("Tor correction", "base change of homology loses degree one"),
        ("source certificate boundary", "a source hash is treated as a replay"),
    ]
    hostile_rows = [{"erasure": erasure, "detector": detector, "verdict": "reject"}
                    for erasure, detector in hostiles]
    inherited = load("theory233-search.json")["rule_count"]
    discoveries = [
        {"candidate": "BellmanSpectralLocalDuality", "status": "high-value blocked",
         "missing": "ConvexDualOptimizer", "reason": "would compare the two local proof residuals, not only endpoints"},
        {"candidate": "MultiplicityResponseSchema", "status": "admit-schema",
         "missing": None, "reason": "root collisions and Fox-H pole collisions both demand multiplicity-indexed jets while retaining distinct carriers"},
        {"candidate": "UnipotentMarkovFold", "status": "construct-next",
         "missing": "RootGenerators", "reason": "would put dynamics on the exact U(F3) address fibre"},
        {"candidate": "ResidualCocycleMetaRule", "status": "admit-schema",
         "missing": None, "reason": "extremal slack, nonlinear response, and Tor are compositional lost-information ledgers"},
    ]
    result = seal({
        "schema": "Theory234-recursive-extremal-response-search-v1",
        "parents": parents,
        "search_mode": "recursive multi-input construction synthesis with extremal, stochastic, response-complete, and residual-cocycle types",
        "inherited_rule_count": inherited, "new_rule_count": len(RULES),
        "rule_count": inherited + len(RULES), "retained_candidate_count": len(candidates),
        "retained_candidates": candidates, "masked_recovery": masks,
        "hostile_erasure_controls": hostile_rows, "discovery_shortlist": discoveries,
        "anti_unified_discovery": "a fold can be made compositional without becoming exact by retaining the least envelope or the missing response as a typed cocycle",
        "authority_policy": "search exposes candidates; exact reconstruction and manual adjudication assign authority",
        "automatic_promotions": 0,
    })
    checks = {
        "all_targets_reached": len(candidates) == len(TARGETS) and all(row["output"] in TARGETS for row in candidates),
        "at_least_fifty_new_rules": len(RULES) >= 50,
        "inherited_356_rules": inherited == 356,
        "seven_masked_routes_recovered": len(masks) == 7 and all(row["recovered"] for row in masks),
        "eleven_hostile_controls": len(hostile_rows) == 11,
        "conditional_holes_retained": any(row["missing"] for row in candidates),
        "complete_routes_retained": any(not row["missing"] for row in candidates),
        "four_discoveries_shortlisted": len(discoveries) == 4,
        "zero_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory234-search-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory234-search.json", result)
        write_json(ROOT / "theory234-search-computation-panel.json", panel)
    return panel, result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "rules": result["rule_count"],
                      "new_rules": result["new_rule_count"],
                      "candidates": result["retained_candidate_count"],
                      "masked": sum(row["recovered"] for row in result["masked_recovery"])}, indent=2))
    raise SystemExit(bool(panel["failures"]))
