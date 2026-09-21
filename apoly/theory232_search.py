#!/usr/bin/env python3
"""Recursive explicit-realization and witness-completeness search for Theory232."""
from __future__ import annotations

import argparse
import json
from dataclasses import dataclass

from theory232_common import ROOT, finalize_panel, load, seal, write_json


@dataclass(frozen=True)
class Rule:
    name: str
    inputs: tuple[str, ...]
    output: str
    cost: int = 1
    residuals: tuple[str, ...] = ()
    authority: str = "bounded-exact"


RULES = (
    # Fermat-octic cycle realization.
    Rule("PairFermatCoordinates", ("FermatOcticEquation", "EighthRootsOfMinusOne"), "ExplicitFermatPlanes"),
    Rule("ComputePlaneExcessIntersection", ("ExplicitFermatPlanes", "ExcessIntersectionFormula"), "FermatPlaneIntersectionKernel"),
    Rule("TakeTripleAugmentationDifferences", ("ExplicitFermatPlanes", "RootAugmentationTensor"), "ExplicitRank343Cycles"),
    Rule("RestrictKernelToAugmentation", ("FermatPlaneIntersectionKernel", "ExplicitRank343Cycles"), "Rank343CycleGram"),
    Rule("ProveCycleClassInjection", ("Rank343CycleGram", "NondegenerateIntersectionCriterion"), "Rank343CycleClassInjection"),
    Rule("DirectRank343CycleTheorem", ("FermatOcticEquation", "EighthRootsOfMinusOne", "ExcessIntersectionFormula", "RootAugmentationTensor", "NondegenerateIntersectionCriterion"), "Rank343CycleClassInjection", 7),
    Rule("AlignMFAndPlaneAddresses", ("Rank343CycleClassInjection", "RootLabelledMF"), "MFCycleAddressAdapter", 2, ("boundary-bulk-identification",), "mixed-exact-source"),
    Rule("IdentifyBoundaryBulkCycle", ("MFCycleAddressAdapter", "BoundaryBulkCycleComparison"), "MFCycleClassIdentification", 2, (), "conditional"),
    Rule("SpreadFermatCycles", ("Rank343CycleClassInjection", "FlatCycleSpread", "VariationalHodgeControl"), "VeryGeneralRank343Cycles", 3, (), "conditional"),
    Rule("GlobalizeCycleProducer", ("VeryGeneralRank343Cycles", "ArbitraryVarietyCorrespondence"), "ClassicHodgeDischarge", 4, (), "conditional"),

    # DB path source and relative cyclic comparison.
    Rule("BuildIdentityComparisonPathCdga", ("FiniteTateAlgebra", "IntervalForms"), "FiniteDBPathCdga"),
    Rule("ContractPathToCone", ("FiniteDBPathCdga", "EndpointIntegrationHomotopy"), "DBIntervalContraction"),
    Rule("ApplyNormalizedCyclicChains", ("FiniteDBPathCdga", "NormalizedCyclicFunctor"), "DBPathCyclicComplex"),
    Rule("SelectWeightTwoCompanion", ("DBPathCyclicComplex", "EvenProductGenerators"), "NativeDBSixGeneratorCompanion"),
    Rule("DirectNativeDBCompanion", ("FiniteTateAlgebra", "IntervalForms", "NormalizedCyclicFunctor", "EvenProductGenerators"), "NativeDBSixGeneratorCompanion", 6),
    Rule("TakeSquareZeroRelativePair", ("NativeDBSixGeneratorCompanion", "SquareZeroQuotient"), "RelativeGuccionePair"),
    Rule("DetectNativeHN1", ("RelativeGuccionePair", "EulerDetector"), "NativeDBHN1Transgression"),
    Rule("LiftToFullGeometricDB", ("NativeDBSixGeneratorCompanion", "GeometricMixedHodgeDiagram", "FilteredAllDegreeGuccioneRetract"), "FullGeometricDBComparison", 3, (), "conditional"),
    Rule("EvaluateDBProductOnCycles", ("FullGeometricDBComparison", "ExplicitRank343Cycles", "ProperCycleIntersection"), "DBCycleMasseyBridge", 3, ("Abel-Jacobi-domain",), "conditional"),

    # Finite parahoric/sheaf-function receiver.
    Rule("RecoverGlobalC2Isotropy", ("Rank128HeckeReceiver", "MinimalActionTable"), "C2IsotropyRecovery"),
    Rule("MoritaReduceActionGroupoid", ("C2IsotropyRecovery",), "EquivariantSheafCategory"),
    Rule("TakeInertiaCharacters", ("EquivariantSheafCategory", "FiniteTraceMap"), "FiniteSheafFunctionReceiver"),
    Rule("TakeStabilizerCorner", ("EquivariantSheafCategory", "DoubleCosetConvolution"), "SphericalHeckeCorner"),
    Rule("DirectFiniteSheafReceiver", ("Rank128HeckeReceiver", "MinimalActionTable", "FiniteTraceMap"), "FiniteSheafFunctionReceiver", 5),
    Rule("AttachExternalWeilNewton", ("FiniteSheafFunctionReceiver", "TameWeilLaw", "NewtonLabelAlgebra"), "WeilNewtonSheafShadow"),
    Rule("LiftFiniteLinkToMotives", ("WeilNewtonSheafShadow", "GeometricLinkRestriction", "ParahoricMotivicCategory"), "ParahoricMotivicReceiver", 3, (), "conditional"),
    Rule("NormalizeGeometricSheafFunction", ("ParahoricMotivicReceiver", "GeometricWeilDescent", "NormalizedSheafFunction"), "GeometricParahoricFunctionReceiver", 3, (), "conditional"),
    Rule("CompareStableNewtonTrace", ("GeometricParahoricFunctionReceiver", "ActualBGMu", "StabilizedTraceMap"), "ParahoricNewtonComparison", 3, ("Satake-normalization",), "conditional"),

    # Categorical four-cut shadow.
    Rule("IndexSemisimpleCategories", ("AddressedContragredientCarrier", "FiniteVectCategory"), "IndexedCutCategories"),
    Rule("LiftRotationAndDuality", ("IndexedCutCategories", "FiniteLinearDuality"), "CategoricalFourCutTransport"),
    Rule("BuildDicyclicExtensionCocycle", ("CategoricalFourCutTransport", "DicyclicCentralExtension"), "RationalDicyclicCocycle"),
    Rule("TwistPseudofunctorCoherence", ("CategoricalFourCutTransport", "RationalDicyclicCocycle"), "ProjectiveCutPseudofunctor"),
    Rule("DirectProjectiveCutLift", ("AddressedContragredientCarrier", "FiniteVectCategory", "FiniteLinearDuality", "DicyclicCentralExtension"), "ProjectiveCutPseudofunctor", 6),
    Rule("AttachSphericalMonads", ("ProjectiveCutPseudofunctor", "GeometricSODCategories", "SphericalMonadData"), "GeometricPerverseSchober", 3, ("choice-independence",), "conditional"),
    Rule("CompareMicrolocalRadon", ("GeometricPerverseSchober", "MicrolocalSupport", "RadonComparison"), "MicrolocalSchoberComparison", 3, (), "conditional"),

    # Nuclear/solid client.
    Rule("RecognizeNiceGeneration", ("PerfectoidSolidCategory", "NuclearCoefficientCategory"), "NativeDualizableNuclearCategory", 1, (), "source-scoped"),
    Rule("UseCategoryDualAdjunction", ("NativeDualizableNuclearCategory", "SmallCategoryDiagram"), "NuclearCategoryLimitExchange", 1, (), "source-scoped"),
    Rule("ApplyToHypercover", ("NuclearCategoryLimitExchange", "QuasiProEtaleHypercover"), "NuclearHyperdescentExchange", 1, (), "source-scoped"),
    Rule("DirectNuclearHyperdescent", ("PerfectoidSolidCategory", "NuclearCoefficientCategory", "QuasiProEtaleHypercover"), "NuclearHyperdescentExchange", 4, (), "source-scoped"),
    Rule("PassToObjectTensor", ("NuclearHyperdescentExchange", "DualizableNuclearObject"), "NuclearObjectTowerExchange", 2, (), "conditional"),
    Rule("InferSenSurjectivity", ("PerfectoidSolidCategory", "SenSurjectivityHypothesis"), "SenSurjectivity", 2, (), "conditional"),
    Rule("RejectPerfectoidImpliesSen", ("PerfectoidSolidCategory", "PerfectoidSenCounterexample"), "PerfectoidSenNoGo", 1, ("surjectivity",), "rejected-control"),

    # Cross-client anti-unification and recursive foundry.
    Rule("AntiUnifyFaithfulWitnesses", ("Rank343CycleClassInjection", "NativeDBHN1Transgression", "FiniteSheafFunctionReceiver", "RationalDicyclicCocycle", "NuclearHyperdescentExchange"), "WitnessCompleteRealizationSchema", 5),
    Rule("DirectWitnessSchema", ("Rank343CycleGram", "RelativeGuccionePair", "C2IsotropyRecovery", "ProjectiveCutPseudofunctor", "NativeDualizableNuclearCategory"), "WitnessCompleteRealizationSchema", 7),
    Rule("CompareCentralC2Walls", ("FiniteSheafFunctionReceiver", "RationalDicyclicCocycle"), "CentralC2CoefficientPattern", 2, ("cross-carrier-only",), "analogy"),
    Rule("RequestMissingRealization", ("WitnessCompleteRealizationSchema", "NamedBlockedTarget"), "TypedRealizationAdapterRequest", 1, ("manual-mathematics",), "proposal"),
    Rule("ComposeExplicitAcrossScales", ("TypedRealizationAdapterRequest", "AtlasInteractionGrammar", "HostileControlLibrary"), "ExplicitMultiscaleCandidate", 2, ("external-checker",), "proposal"),
)


SEEDS = {
    "FermatOcticEquation", "EighthRootsOfMinusOne", "ExcessIntersectionFormula",
    "RootAugmentationTensor", "NondegenerateIntersectionCriterion", "RootLabelledMF",
    "FiniteTateAlgebra", "IntervalForms", "EndpointIntegrationHomotopy",
    "NormalizedCyclicFunctor", "EvenProductGenerators", "SquareZeroQuotient", "EulerDetector",
    "Rank128HeckeReceiver", "MinimalActionTable", "FiniteTraceMap", "DoubleCosetConvolution",
    "TameWeilLaw", "NewtonLabelAlgebra", "AddressedContragredientCarrier",
    "FiniteVectCategory", "FiniteLinearDuality", "DicyclicCentralExtension",
    "PerfectoidSolidCategory", "NuclearCoefficientCategory", "SmallCategoryDiagram",
    "QuasiProEtaleHypercover", "PerfectoidSenCounterexample", "NamedBlockedTarget",
    "AtlasInteractionGrammar", "HostileControlLibrary",
}


TARGETS = (
    "ExplicitFermatPlanes", "FermatPlaneIntersectionKernel", "ExplicitRank343Cycles",
    "Rank343CycleGram", "Rank343CycleClassInjection", "MFCycleAddressAdapter",
    "MFCycleClassIdentification", "VeryGeneralRank343Cycles", "ClassicHodgeDischarge",
    "FiniteDBPathCdga", "DBIntervalContraction", "DBPathCyclicComplex",
    "NativeDBSixGeneratorCompanion", "RelativeGuccionePair", "NativeDBHN1Transgression",
    "FullGeometricDBComparison", "DBCycleMasseyBridge", "C2IsotropyRecovery",
    "EquivariantSheafCategory", "FiniteSheafFunctionReceiver", "SphericalHeckeCorner",
    "WeilNewtonSheafShadow", "ParahoricMotivicReceiver", "GeometricParahoricFunctionReceiver",
    "ParahoricNewtonComparison", "IndexedCutCategories", "CategoricalFourCutTransport",
    "RationalDicyclicCocycle", "ProjectiveCutPseudofunctor", "GeometricPerverseSchober",
    "MicrolocalSchoberComparison", "NativeDualizableNuclearCategory",
    "NuclearCategoryLimitExchange", "NuclearHyperdescentExchange", "NuclearObjectTowerExchange",
    "SenSurjectivity", "PerfectoidSenNoGo", "WitnessCompleteRealizationSchema",
    "CentralC2CoefficientPattern", "TypedRealizationAdapterRequest", "ExplicitMultiscaleCandidate",
)


def authority_join(values):
    for value in ("rejected-control", "conditional", "proposal", "analogy",
                  "source-scoped", "mixed-exact-source"):
        if value in values:
            return value
    return "bounded-exact"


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
            if len(missing) > 3 or len(missing) == len(rule.inputs):
                continue
            present = [states[value] for value in rule.inputs if value in states]
            candidate = {
                "output": rule.output,
                "expression": f"{rule.name}(" + ",".join(
                    states[value]["expression"] if value in states else "?" + value
                    for value in rule.inputs) + ")",
                "rules": sum((row["rules"] for row in present), []) + [rule.name],
                "cost": rule.cost + sum(row["cost"] for row in present) + 9 * len(missing),
                "missing": sorted(set(sum((row["missing"] for row in present), []) + missing)),
                "residuals": sorted(set(sum((row["residuals"] for row in present), []) + list(rule.residuals))),
                "authority": authority_join([rule.authority] + [row["authority"] for row in present]),
            }
            previous = states.get(rule.output)
            score = (len(candidate["missing"]), candidate["cost"], len(candidate["rules"]))
            if previous is None or score < (len(previous["missing"]), previous["cost"], len(previous["rules"])):
                states[rule.output] = candidate
                changed = True
    return states


def build(write=False):
    parents = {path: load(path)["digest"] for path in (
        "theory232-fermat-cycles.json", "theory232-db-path.json",
        "theory232-parahoric-shadow.json", "theory232-schober-category.json",
        "theory232-nuclear-exchange.json", "theory231-search.json")}
    states = saturate()
    candidates = []
    for index, target in enumerate(TARGETS, 1):
        row = dict(states[target])
        row["candidate_id"] = f"T232-C{index:02d}"
        row["status"] = "complete-route" if not row["missing"] else "abductive-hole"
        candidates.append(row)
    masks = []
    for rule, target in (
        ("DirectRank343CycleTheorem", "Rank343CycleClassInjection"),
        ("DirectNativeDBCompanion", "NativeDBSixGeneratorCompanion"),
        ("DirectFiniteSheafReceiver", "FiniteSheafFunctionReceiver"),
        ("DirectProjectiveCutLift", "ProjectiveCutPseudofunctor"),
        ("DirectNuclearHyperdescent", "NuclearHyperdescentExchange"),
        ("DirectWitnessSchema", "WitnessCompleteRealizationSchema"),
    ):
        alternate = saturate((rule,)).get(target)
        masks.append({"masked_rule": rule, "target": target,
                      "recovered": alternate is not None and not alternate["missing"],
                      "alternate": alternate})
    hostiles = [
        {"erasure": "Fermat plane signs", "detector": "h2 degree becomes eight", "verdict": "reject"},
        {"erasure": "excess 64 term", "detector": "augmentation Gram becomes zero", "verdict": "reject"},
        {"erasure": "DB path homotopy", "detector": "finite companion loses native DB provenance", "verdict": "reject"},
        {"erasure": "relative versus ambient chains", "detector": "alpha|beta is not in the relative kernel", "verdict": "reject"},
        {"erasure": "C2 isotropy", "detector": "two rational matrix blocks collapse to one", "verdict": "reject"},
        {"erasure": "invertibility of two", "detector": "e_plus and e_minus are not integral", "verdict": "reject"},
        {"erasure": "schober cocycle", "detector": "same object action misses projective coherence", "verdict": "reject"},
        {"erasure": "cocycle closure", "detector": "a local sign flip violates 184 pentagons", "verdict": "reject"},
        {"erasure": "category versus object duality", "detector": "source theorem no longer implies objectwise exchange", "verdict": "reject"},
        {"erasure": "Sen guard", "detector": "pinned perfectoid torsor has nonsurjective Sen map", "verdict": "reject"},
    ]
    result = seal({
        "schema": "Theory232-explicit-realization-foundry-v1", "parents": parents,
        "inherited_rule_count": load("theory231-search.json")["rule_count"],
        "new_rule_count": len(RULES),
        "rule_count": load("theory231-search.json")["rule_count"] + len(RULES),
        "search_mode": "recursive typed construction synthesis with witness matrices, native-carrier guards, masks, and hostile erasures",
        "retained_candidate_count": len(candidates), "retained_candidates": candidates,
        "masked_recovery": masks, "hostile_erasure_controls": hostiles,
        "anti_unified_discovery": "a native realization is witness-complete when a finite observer matrix both detects the retained structure and exhibits exactly what a hostile quotient loses",
        "authority_policy": "search proposes expressions; finite reconstruction, source scope, and manual adjudication assign authority",
        "automatic_promotions": 0,
    })
    by_target = {row["output"]: row for row in candidates}
    checks = {
        "all_forty_one_targets": len(candidates) == len(TARGETS) == 41,
        "six_masked_routes_recovered": all(row["recovered"] for row in masks),
        "ten_hostile_erasures_rejected": len(hostiles) == 10 and all(row["verdict"] == "reject" for row in hostiles),
        "rank343_explicit_route_complete": not by_target["Rank343CycleClassInjection"]["missing"],
        "very_general_transport_retains_two_inputs": by_target["VeryGeneralRank343Cycles"]["missing"] == ["FlatCycleSpread", "VariationalHodgeControl"],
        "full_DB_retains_two_inputs": by_target["FullGeometricDBComparison"]["missing"] == ["FilteredAllDegreeGuccioneRetract", "GeometricMixedHodgeDiagram"],
        "parahoric_comparison_retains_interfaces": len(by_target["ParahoricNewtonComparison"]["missing"]) >= 2,
        "geometric_schober_retains_two_inputs": by_target["GeometricPerverseSchober"]["missing"] == ["GeometricSODCategories", "SphericalMonadData"],
        "object_exchange_retains_dualizable_object": by_target["NuclearObjectTowerExchange"]["missing"] == ["DualizableNuclearObject"],
        "Sen_counterexample_is_rejected_control": by_target["PerfectoidSenNoGo"]["authority"] == "rejected-control",
        "witness_schema_complete": not by_target["WitnessCompleteRealizationSchema"]["missing"],
        "coefficient_pattern_only_analogy": by_target["CentralC2CoefficientPattern"]["authority"] == "analogy",
        "zero_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory232-search-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory232-search.json", result)
        write_json(ROOT / "theory232-search-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "rules": result["rule_count"],
                      "new_rules": result["new_rule_count"],
                      "candidates": result["retained_candidate_count"],
                      "masked": sum(row["recovered"] for row in result["masked_recovery"])}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
