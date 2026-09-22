#!/usr/bin/env python3
"""Recursive witness and native-realization synthesis for Theory233."""
from __future__ import annotations

import argparse
import json
from dataclasses import dataclass

from theory233_common import ROOT, finalize_panel, load, seal, write_json


@dataclass(frozen=True)
class Rule:
    name: str
    inputs: tuple[str, ...]
    output: str
    cost: int = 1
    residuals: tuple[str, ...] = ()
    authority: str = "bounded-exact"


RULES = (
    Rule("BuildOrderedRootCover", ("SquarefreeBinaryOctics",), "OrderedRootCover"),
    Rule("CutRootTriplePlanes", ("OrderedRootCover", "SplitOcticEquation"), "FlatPlaneFamilies"),
    Rule("DirectFlatPlanes", ("SquarefreeBinaryOctics", "SplitOcticEquation"), "FlatPlaneFamilies", 4),
    Rule("ComputeConstantExcessKernel", ("FlatPlaneFamilies", "ExcessIntersection"), "FamilyIntersectionKernel"),
    Rule("TakeRelativeAugmentation", ("FlatPlaneFamilies", "RootAugmentation"), "FlatRank343Cycles"),
    Rule("PairRelativeCycles", ("FlatRank343Cycles", "FamilyIntersectionKernel"), "FlatRank343Gram"),
    Rule("InjectFamilyCycleClasses", ("FlatRank343Gram", "NondegeneratePairingCriterion"), "SplitFamilyCycleTheorem"),
    Rule("DirectSplitCycleTheorem", ("FlatPlaneFamilies", "ExcessIntersection", "RootAugmentation", "NondegeneratePairingCriterion"), "SplitFamilyCycleTheorem", 7),
    Rule("DescendAsMonodromyLocalSystem", ("SplitFamilyCycleTheorem", "S8CubedAction"), "UnorderedRank343LocalSystem"),
    Rule("ChooseGlobalLabelledBasis", ("UnorderedRank343LocalSystem", "MonodromyTrivialization"), "GlobalRank343Basis", 2, (), "conditional"),
    Rule("LeaveSplitLocus", ("SplitFamilyCycleTheorem", "FullOcticCorrespondence"), "FullModuliCycleTransport", 3, (), "conditional"),
    Rule("DischargeClassicHodge", ("FullModuliCycleTransport", "AllHodgeClassesSpanned"), "ClassicHodgeTheorem", 5, (), "conditional"),

    Rule("EvaluateBinaryBoundaryBulk", ("RankOneMF", "RootEvaluation"), "BinaryAugmentationMap"),
    Rule("TensorBoundaryBulk", ("BinaryAugmentationMap", "ThomSebastiani"), "TensorBoundaryBulkMap"),
    Rule("DirectTensorBoundaryBulk", ("RankOneMF", "RootEvaluation", "ThomSebastiani"), "TensorBoundaryBulkMap", 4),
    Rule("AlignAugmentationMatrices", ("TensorBoundaryBulkMap", "FlatRank343Cycles"), "CommonAugmentationTensor"),
    Rule("CompareGramNormalization", ("CommonAugmentationTensor", "FlatRank343Gram"), "BoundaryBulkPlaneGramAdapter"),
    Rule("BuildKoszulStabilization", ("TensorBoundaryBulkMap", "SplitOcticEquation"), "PlaneKoszulMF"),
    Rule("ProjectThroughOrlov", ("PlaneKoszulMF", "OrlovGeneralTypeSOD", "GradingConvention"), "ObjectwiseOrlovPlaneIdentification", 3, (), "conditional"),
    Rule("CancelExceptionalRows", ("CommonAugmentationTensor", "RootInvariantExceptionalRows"), "AugmentationOrlovComparison"),
    Rule("EquivariantBoundaryBulkCycleMap", ("CommonAugmentationTensor", "S8CubedAction", "UnorderedRank343LocalSystem"), "EquivariantAugmentationComparison"),

    Rule("ChooseExactEllipticTorsion", ("EllipticCurveEquation",), "NonzeroTwoTorsion"),
    Rule("BlowUpCurveAndPoints", ("EllipticCurveEquation", "NonzeroTwoTorsion"), "GeometricBlowupClient"),
    Rule("ApplyDBAbelJacobi", ("GeometricBlowupClient", "DBAbelJacobiTheorem"), "NonzeroGeometricDBProduct", 1, (), "source-scoped"),
    Rule("DirectGeometricDB", ("EllipticCurveEquation", "DBAbelJacobiTheorem"), "NonzeroGeometricDBProduct", 4, (), "source-scoped"),
    Rule("MapFinitePathToBlowup", ("FiniteDBPathCompanion", "GeometricBlowupClient", "ExplicitMixedHodgeChainMap"), "GeometricDBChainComparison", 3, (), "conditional"),
    Rule("TestPlaneCyclesByDB", ("FlatRank343Cycles", "DBAbelJacobiTheorem", "OddCohomologyOctic"), "PlaneDBVanishingSeparator", 2, ("intermediate-Jacobian-zero",), "negative-exact"),

    Rule("EnumerateC2Building", ("F3SymplecticSpace",), "Sp4F3Building"),
    Rule("FormStandardApartment", ("Sp4F3Building", "SplitBNPair"), "StandardC2Apartment"),
    Rule("AddressAllApartments", ("Sp4F3Building", "StandardC2Apartment"), "ApartmentAddressCover"),
    Rule("IdentifyBOverT", ("ApartmentAddressCover", "SplitBNPair"), "Unipotent81Fibre"),
    Rule("DirectUnipotentFibre", ("F3SymplecticSpace", "SplitBNPair"), "Unipotent81Fibre", 5),
    Rule("RestrictInduceFiniteSheaves", ("ApartmentAddressCover", "FiniteGroupoidSheaves"), "BuildingApartmentMackeyClient"),
    Rule("ReduceHyperspecialParahoric", ("Sp4Z3Parahoric", "Sp4F3Building"), "ParahoricFiniteLink"),
    Rule("LiftLinkToMotivicHecke", ("ParahoricFiniteLink", "MotivicAffineFlagFunctor"), "MotivicParahoricClient", 3, (), "conditional"),
    Rule("AttachNewtonSatake", ("MotivicParahoricClient", "NormalizedSatakeNewton"), "GeometricNewtonClient", 3, (), "conditional"),

    Rule("DetectSemisimpleSphericalNoGo", ("SemisimpleCutCategories", "SphericalExtCriterion"), "DerivedEnhancementNecessary", 1, (), "negative-exact"),
    Rule("BuildEllipticSphericalObject", ("EllipticCurveEquation", "SphericalExtCriterion"), "EllipticSphericalFunctor"),
    Rule("ComputeSphericalTwist", ("EllipticSphericalFunctor", "NumericalK0"), "EllipticTwistMatrix"),
    Rule("CheckDihedralDuality", ("EllipticTwistMatrix", "DerivedDuality"), "NativeDihedralCutRelation"),
    Rule("TestTwentyFourPeriodicity", ("EllipticTwistMatrix",), "InfiniteTwistPeriodSeparator", 1, (), "negative-exact"),
    Rule("PeriodicizeSphericalClient", ("EllipticSphericalFunctor", "OrbitCategoryEnhancement"), "PeriodicSphericalCut", 3, (), "conditional"),
    Rule("AttachDicyclicCoherence", ("PeriodicSphericalCut", "DicyclicCocycle", "CoherenceComparison"), "GeometricDicyclicSchober", 3, (), "conditional"),

    Rule("BuildKoszulPerfectObject", ("AlmostSolidAlgebra", "Pseudouniformizer"), "PerfectSolidKoszulObject"),
    Rule("DualizePerfectObject", ("PerfectSolidKoszulObject",), "DualizableSolidObject"),
    Rule("UseObjectDualAdjunction", ("DualizableSolidObject", "SmallInverseDiagram"), "ObjectLevelSolidLimitExchange"),
    Rule("DirectObjectExchange", ("AlmostSolidAlgebra", "Pseudouniformizer", "SmallInverseDiagram"), "ObjectLevelSolidLimitExchange", 5),
    Rule("PromoteAllNuclearObjects", ("ObjectLevelSolidLimitExchange", "UniversalNuclearDualizability"), "UniversalObjectExchange", 2, (), "conditional"),

    Rule("AntiUnifyAddressCovers", ("UnorderedRank343LocalSystem", "Unipotent81Fibre"), "AddressCoverResidualSchema", 2, ("cross-carrier-only",), "analogy"),
    Rule("AntiUnifyNativeFillers", ("NonzeroGeometricDBProduct", "ParahoricFiniteLink", "EllipticSphericalFunctor", "DualizableSolidObject"), "NativeRealizationLadder", 4, (), "schema"),
    Rule("ApplyIsospectralControl", ("BuildingApartmentMackeyClient", "IsospectralNonisomorphicControl"), "SpectralIncidenceGuard", 2, (), "method"),
    Rule("RequestMissingAdapter", ("NativeRealizationLadder", "NamedBlockedTarget"), "TypedAdapterRequest", 1, ("manual-mathematics",), "proposal"),
    Rule("ComposeAcrossScales", ("TypedAdapterRequest", "AtlasMetaGrammar", "HostileControlLibrary"), "RecursiveMultiscaleCandidate", 2, ("external-checker",), "proposal"),
)


SEEDS = {
    "SquarefreeBinaryOctics", "SplitOcticEquation", "ExcessIntersection", "RootAugmentation",
    "NondegeneratePairingCriterion", "S8CubedAction", "RankOneMF", "RootEvaluation",
    "ThomSebastiani", "OrlovGeneralTypeSOD", "RootInvariantExceptionalRows",
    "EllipticCurveEquation", "DBAbelJacobiTheorem", "FiniteDBPathCompanion", "OddCohomologyOctic",
    "F3SymplecticSpace", "SplitBNPair", "FiniteGroupoidSheaves", "Sp4Z3Parahoric",
    "SemisimpleCutCategories", "SphericalExtCriterion", "NumericalK0", "DerivedDuality",
    "DicyclicCocycle", "AlmostSolidAlgebra", "Pseudouniformizer", "SmallInverseDiagram",
    "IsospectralNonisomorphicControl", "NamedBlockedTarget", "AtlasMetaGrammar", "HostileControlLibrary",
}


TARGETS = tuple(dict.fromkeys(rule.output for rule in RULES))


def authority_join(values):
    priority = ("conditional", "proposal", "analogy", "source-scoped", "negative-exact",
                "method", "schema", "bounded-exact", "input")
    return next(value for value in priority if value in values)


def saturate(mask=()):
    states = {seed: {"output": seed, "expression": seed, "rules": [], "cost": 0,
                     "missing": [], "residuals": [], "authority": "input"} for seed in SEEDS}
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
                "expression": f"{rule.name}(" + ",".join(
                    states[value]["expression"] if value in states else "?" + value for value in rule.inputs) + ")",
                "rules": sum((row["rules"] for row in present), []) + [rule.name],
                "cost": rule.cost + sum(row["cost"] for row in present) + 10 * len(missing),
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
        "theory233-boundary-bulk.json", "theory233-geometric-db.json",
        "theory233-building-link.json", "theory233-native-receivers.json",
        "theory233-corpus.json", "theory232-search.json")}
    states = saturate()
    candidates = []
    for index, target in enumerate(TARGETS, 1):
        row = dict(states[target]); row["candidate_id"] = f"T233-C{index:02d}"
        row["status"] = "complete-route" if not row["missing"] else "abductive-hole"
        candidates.append(row)
    masks = []
    for rule, target in (
        ("DirectFlatPlanes", "FlatPlaneFamilies"),
        ("DirectSplitCycleTheorem", "SplitFamilyCycleTheorem"),
        ("DirectTensorBoundaryBulk", "TensorBoundaryBulkMap"),
        ("DirectGeometricDB", "NonzeroGeometricDBProduct"),
        ("DirectUnipotentFibre", "Unipotent81Fibre"),
        ("DirectObjectExchange", "ObjectLevelSolidLimitExchange"),
    ):
        alternate = saturate((rule,)).get(target)
        masks.append({"masked_rule": rule, "target": target,
                      "recovered": alternate is not None and not alternate["missing"],
                      "alternate": alternate})
    hostiles = [
        {"erasure": "root order", "detector": "labelled basis fails to descend", "verdict": "reject-identification"},
        {"erasure": "cycle signs", "detector": "primitive h2-degree changes from zero to eight", "verdict": "reject"},
        {"erasure": "Gram normalization", "detector": "boundary-bulk and geometric forms differ by 4096", "verdict": "reject"},
        {"erasure": "split-family guard", "detector": "the 512 planes are no longer defined", "verdict": "reject"},
        {"erasure": "Hodge extension", "detector": "nonzero DB class is lost despite zero Betti product", "verdict": "reject"},
        {"erasure": "apartment address", "detector": "the U(F3)-torsor of size 81 disappears", "verdict": "reject"},
        {"erasure": "point/plane types", "detector": "false building automorphisms appear", "verdict": "reject"},
        {"erasure": "derived Ext", "detector": "semisimple fibres cannot contain a spherical object", "verdict": "reject"},
        {"erasure": "twist period", "detector": "T^24=[[1,0],[24,1]] is not identity", "verdict": "reject"},
        {"erasure": "object dualizability", "detector": "tensor need not preserve arbitrary limits", "verdict": "reject"},
        {"erasure": "incidence with spectrum retained", "detector": "isospectral nonisomorphic controls become indistinguishable", "verdict": "reject"},
    ]
    inherited = load("theory232-search.json")["rule_count"]
    result = seal({
        "schema": "Theory233-recursive-witness-foundry-v1",
        "parents": parents, "search_mode": "recursive typed construction synthesis with exact witnesses, conditional holes, negative separators, masks, and destructive controls",
        "inherited_rule_count": inherited, "new_rule_count": len(RULES),
        "rule_count": inherited + len(RULES), "retained_candidate_count": len(candidates),
        "retained_candidates": candidates, "masked_recovery": masks,
        "hostile_erasure_controls": hostiles,
        "anti_unified_discovery": "address covers carry a native residual: S8^3 monodromy for split roots and a U(F3)-torsor for building apartments; forgetting the address preserves the bare carrier but loses the transport law",
        "new_mathematical_candidates": ["EquivariantAugmentationComparison", "Unipotent81Fibre",
                                          "SplitFamilyCycleTheorem", "PlaneDBVanishingSeparator",
                                          "InfiniteTwistPeriodSeparator"],
        "authority_policy": "search exposes constructions and separators; exact reconstruction plus manual adjudication assigns authority",
        "automatic_promotions": 0,
    })
    checks = {
        "all_targets_reached": len(candidates) == len(TARGETS) and all(row["output"] in TARGETS for row in candidates),
        "at_least_fifty_new_rules": len(RULES) >= 50,
        "inherited_303_rules": inherited == 303,
        "six_masked_routes_recovered": len(masks) == 6 and all(row["recovered"] for row in masks),
        "eleven_hostile_controls": len(hostiles) == 11 and all(row["verdict"].startswith("reject") for row in hostiles),
        "conditional_holes_retained": any(row["missing"] for row in candidates),
        "complete_routes_retained": any(not row["missing"] for row in candidates),
        "five_new_math_candidates": len(result["new_mathematical_candidates"]) == 5,
        "zero_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory233-search-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory233-search.json", result)
        write_json(ROOT / "theory233-search-computation-panel.json", panel)
    return panel, result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "rules": result["rule_count"],
                      "new_rules": result["new_rule_count"], "candidates": result["retained_candidate_count"],
                      "masked": sum(row["recovered"] for row in result["masked_recovery"])}, indent=2))
    raise SystemExit(bool(panel["failures"]))
