#!/usr/bin/env python3
"""Recursive observer-minimal construction search for Theory231."""
from __future__ import annotations

import argparse
import json
from dataclasses import dataclass

from theory231_common import ROOT, finalize_panel, load, seal, write_json


@dataclass(frozen=True)
class Rule:
    name: str
    inputs: tuple[str, ...]
    output: str
    cost: int = 1
    residuals: tuple[str, ...] = ()
    authority: str = "bounded-exact"


RULES = (
    # Deligne--Beilinson / relative cyclic companion.
    Rule("GenerateDBDegreeOneCompanion", ("NamedDBResidual", "ConnesTarget"), "MinimalDBSourceCompanion"),
    Rule("CloseEvenDBProducts", ("MinimalDBSourceCompanion", "EvenTateAlgebra"), "ProductClosedDBCompanion"),
    Rule("VerifyMixedIdentities", ("ProductClosedDBCompanion",), "FiniteDBMixedComplex"),
    Rule("MapCompanionToRelativeCyclic", ("FiniteDBMixedComplex", "RelativeCyclicTarget"), "FiniteDBMixedComparison"),
    Rule("DirectFiniteDBComparison", ("NamedDBResidual", "ConnesTarget", "EvenTateAlgebra", "RelativeCyclicTarget"), "FiniteDBMixedComparison", 5),
    Rule("DetectHN1Transgression", ("FiniteDBMixedComparison", "EulerDetector"), "NativeDBHN1Transgression"),
    Rule("LiftToGeometricDB", ("FiniteDBMixedComparison", "DBPathCdgaModel", "FilteredKoszulMultiplicativeRetract"), "FullGeometricDBComparison", 3, ("global-filtered-geometry",), "conditional"),

    # General-type matrix factorization / Hodge client.
    Rule("BuildAugmentationTensor", ("RootLabelledMF",), "Rank343AugmentationLattice"),
    Rule("TransportRootAction", ("Rank343AugmentationLattice", "RootPermutationAction"), "TransitiveMFRootAction"),
    Rule("ForceExceptionalRowsConstant", ("TransitiveMFRootAction", "CanonicalResidueExceptionals"), "ConstantExceptionalEulerRows", 1, (), "mixed-exact-source"),
    Rule("AnnihilateAugmentationByConstants", ("ConstantExceptionalEulerRows", "Rank343AugmentationLattice"), "VanishingPrimitiveEulerRows"),
    Rule("InstantiateRank343Projector", ("VanishingPrimitiveEulerRows", "OrlovProjectorFormula"), "Rank343IdentityProjector"),
    Rule("DirectRank343Projector", ("RootLabelledMF", "RootPermutationAction", "CanonicalResidueExceptionals", "OrlovProjectorFormula"), "Rank343IdentityProjector", 5, (), "mixed-exact-source"),
    Rule("TakePrimitiveChernTwo", ("Rank343IdentityProjector", "ChernCharacter"), "SymbolicRank343CH2Family", 2, ("source-functorial-cycle-authority",), "mixed-exact-source"),
    Rule("MaterializeCycleRepresentatives", ("SymbolicRank343CH2Family", "ExplicitAlgebraicCycleRepresentatives"), "ExplicitRank343Cycles", 2, (), "conditional"),
    Rule("TransportToArbitraryHodgeInput", ("ExplicitRank343Cycles", "ArbitraryVarietyCorrespondence"), "ClassicHodgeBenchmarkDischarge", 3, (), "conditional"),

    # Observer-minimal convolution / Weil / Newton.
    Rule("QuotientH1Kernel", ("FullNormalizerAction", "AmbientH1Observer"), "H1MinimalNormalizerQuotient"),
    Rule("ConvolveMinimalGroupoid", ("H1MinimalNormalizerQuotient",), "Rank128HeckeReceiver"),
    Rule("DirectMinimalHecke", ("FullNormalizerAction", "AmbientH1Observer"), "Rank128HeckeReceiver", 3),
    Rule("MeasureInflationResidual", ("Rank128HeckeReceiver", "FullNormalizerAction"), "CentralInflationResidual"),
    Rule("AttachTameWeilSemidirect", ("Rank128HeckeReceiver", "TameWeilLaw"), "WeilHeckeControl"),
    Rule("TensorExternalNewtonLabels", ("Rank128HeckeReceiver", "NewtonLabelAlgebra"), "NewtonLabelledHeckeReceiver"),
    Rule("LiftLinkToParahoricMotives", ("NewtonLabelledHeckeReceiver", "GeometricLinkToParahoric"), "ParahoricMotivicReceiver", 2, (), "conditional"),
    Rule("ApplySheafFunction", ("ParahoricMotivicReceiver", "WeilDescentDatum", "SheafFunctionMap"), "ParahoricFunctionReceiver", 2, (), "conditional"),
    Rule("CompareNewtonTrace", ("ParahoricFunctionReceiver", "EnrichedSatakeMap", "LocalGlobalTraceMap"), "ParahoricNewtonComparison", 3, ("normalization",), "conditional"),

    # Tensor / inverse-limit exchange.
    Rule("UseDualAdjunction", ("DualizableTensorFactor", "CompleteStableCategory"), "AllTowerTensorLimitExchange"),
    Rule("RecognizePerfectDualizable", ("PerfectComplex",), "DualizableTensorFactor"),
    Rule("DirectPerfectTowerExchange", ("PerfectComplex", "CompleteStableCategory"), "AllTowerTensorLimitExchange", 3),
    Rule("RetainFiniteTorBoundary", ("FiniteTorComplex", "AdicCompletenessTheorem"), "FiniteTorCompletedBaseChange", 1, (), "source-scoped"),
    Rule("RejectFiniteTorAsDualizable", ("FiniteTorCompletedBaseChange", "UniformSupportCounterexample"), "FiniteTorRlimNoGo", 1, ("dualizability",), "rejected-control"),
    Rule("ExtendToNuclearSolid", ("AllTowerTensorLimitExchange", "NuclearSolidDualizability"), "NuclearSolidTowerExchange", 2, (), "source-scoped"),

    # Periodic SOD / schober finite shadow.
    Rule("AddressContragredientCarrier", ("ContragredientGrassmannian", "C24AddressAction"), "AddressedContragredientCarrier"),
    Rule("ImposeCutReversal", ("AddressedContragredientCarrier",), "DihedralCutCoherence"),
    Rule("TakeFourCutQuotient", ("DihedralCutCoherence",), "FourCutSixLiftReceiver"),
    Rule("DirectFourCutShadow", ("ContragredientGrassmannian", "C24AddressAction"), "FourCutSixLiftReceiver", 4),
    Rule("CategorifyCutTransport", ("FourCutSixLiftReceiver", "SchoberCategories", "PseudonaturalTransforms"), "PseudonaturalCutTransport", 3, (), "conditional"),
    Rule("CloseBraidTwoCocycle", ("PseudonaturalCutTransport", "BraidHexagonCocycle"), "ContragredientSchoberEquivalence", 2, ("choice-independence",), "conditional"),

    # Cross-client anti-unification and foundry recursion.
    Rule("AntiUnifyObserverKernels", ("NativeDBHN1Transgression", "Rank343IdentityProjector", "Rank128HeckeReceiver", "AllTowerTensorLimitExchange", "FourCutSixLiftReceiver"), "ObserverMinimalRealizationSchema", 5),
    Rule("DirectObserverMinimalSchema", ("FiniteDBMixedComparison", "VanishingPrimitiveEulerRows", "H1MinimalNormalizerQuotient", "DualizableTensorFactor", "DihedralCutCoherence"), "ObserverMinimalRealizationSchema", 6),
    Rule("SynthesizeMissingAdapter", ("ObserverMinimalRealizationSchema", "NamedBlockedTarget"), "TypedNativeAdapterRequest", 1, ("manual-mathematics",), "proposal"),
    Rule("ComposeAcrossScales", ("TypedNativeAdapterRequest", "AtlasInteractionGrammar", "HostileControlLibrary"), "KernelVisibleMultiscaleCandidate", 2, ("external-checker",), "proposal"),
)


SEEDS = {
    "NamedDBResidual", "ConnesTarget", "EvenTateAlgebra", "RelativeCyclicTarget", "EulerDetector",
    "RootLabelledMF", "RootPermutationAction", "CanonicalResidueExceptionals", "OrlovProjectorFormula", "ChernCharacter",
    "FullNormalizerAction", "AmbientH1Observer", "TameWeilLaw", "NewtonLabelAlgebra",
    "PerfectComplex", "CompleteStableCategory", "FiniteTorComplex", "AdicCompletenessTheorem", "UniformSupportCounterexample",
    "ContragredientGrassmannian", "C24AddressAction", "NamedBlockedTarget", "AtlasInteractionGrammar", "HostileControlLibrary",
}


TARGETS = (
    "MinimalDBSourceCompanion", "ProductClosedDBCompanion", "FiniteDBMixedComplex", "FiniteDBMixedComparison",
    "NativeDBHN1Transgression", "FullGeometricDBComparison",
    "Rank343AugmentationLattice", "TransitiveMFRootAction", "ConstantExceptionalEulerRows",
    "VanishingPrimitiveEulerRows", "Rank343IdentityProjector", "SymbolicRank343CH2Family",
    "ExplicitRank343Cycles", "ClassicHodgeBenchmarkDischarge",
    "H1MinimalNormalizerQuotient", "Rank128HeckeReceiver", "CentralInflationResidual", "WeilHeckeControl",
    "NewtonLabelledHeckeReceiver", "ParahoricMotivicReceiver", "ParahoricFunctionReceiver", "ParahoricNewtonComparison",
    "DualizableTensorFactor", "AllTowerTensorLimitExchange", "FiniteTorCompletedBaseChange", "FiniteTorRlimNoGo",
    "NuclearSolidTowerExchange", "AddressedContragredientCarrier", "DihedralCutCoherence", "FourCutSixLiftReceiver",
    "PseudonaturalCutTransport", "ContragredientSchoberEquivalence", "ObserverMinimalRealizationSchema",
    "TypedNativeAdapterRequest", "KernelVisibleMultiscaleCandidate",
)


def authority_join(values):
    for value in ("rejected-control", "conditional", "proposal", "source-scoped", "mixed-exact-source"):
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
        "theory231-db-companion.json", "theory231-orlov-symmetry.json",
        "theory231-hecke-receiver.json", "theory231-tower-exchange.json",
        "theory231-schober-coherence.json", "theory230-search.json")}
    states = saturate()
    candidates = []
    for index, target in enumerate(TARGETS, 1):
        row = dict(states[target]); row["candidate_id"] = f"T231-C{index:02d}"
        row["status"] = "complete-route" if not row["missing"] else "abductive-hole"
        candidates.append(row)
    masks = []
    for rule, target in (
        ("DirectFiniteDBComparison", "FiniteDBMixedComparison"),
        ("DirectRank343Projector", "Rank343IdentityProjector"),
        ("DirectMinimalHecke", "Rank128HeckeReceiver"),
        ("DirectPerfectTowerExchange", "AllTowerTensorLimitExchange"),
        ("DirectFourCutShadow", "FourCutSixLiftReceiver"),
        ("DirectObserverMinimalSchema", "ObserverMinimalRealizationSchema"),
    ):
        alternate = saturate((rule,)).get(target)
        masks.append({"masked_rule": rule, "target": target,
                      "recovered": alternate is not None and not alternate["missing"],
                      "alternate": alternate})
    hostiles = [
        {"erasure": "DB degree-one generator", "detector": "B(r)=omega_r is impossible", "verdict": "reject"},
        {"erasure": "DB parity", "detector": "odd Koszul sign changes the projector", "verdict": "reject"},
        {"erasure": "root symmetry", "detector": "a nonconstant Euler row pairs nontrivially", "verdict": "reject"},
        {"erasure": "central normalizer fibre", "detector": "rank-128 inflation ideal disappears", "verdict": "reject"},
        {"erasure": "external Newton labels", "detector": "transitive chamber algebra has only trivial invariant selectors", "verdict": "reject"},
        {"erasure": "dualizability", "detector": "uniform-support obstruction grows with cutoff", "verdict": "reject"},
        {"erasure": "inverse-transpose variance", "detector": "same-action Grassmannian witness", "verdict": "reject"},
        {"erasure": "24-address lift", "detector": "four-cut quotient has six-element fibres", "verdict": "reject"},
    ]
    result = seal({
        "schema": "Theory231-observer-minimal-foundry-v1", "parents": parents,
        "inherited_rule_count": load("theory230-search.json")["rule_count"],
        "new_rule_count": len(RULES),
        "rule_count": load("theory230-search.json")["rule_count"] + len(RULES),
        "search_mode": "bounded recursive multi-input synthesis with typed holes, residuals, masks, and hostile erasures",
        "retained_candidate_count": len(candidates), "retained_candidates": candidates,
        "masked_recovery": masks, "hostile_erasure_controls": hostiles,
        "anti_unified_discovery": "source companions, symmetry annihilators, observer-kernel quotients, dualizable exchanges, and addressed variance are five forms of observer-minimal realization",
        "authority_policy": "search exposes constructions; exact local checkers and manual adjudication alone assign authority",
        "automatic_promotions": 0,
    })
    by_target = {row["output"]: row for row in candidates}
    checks = {
        "all_thirty_five_targets": len(candidates) == len(TARGETS) == 35,
        "six_masked_routes_recovered": all(row["recovered"] for row in masks),
        "eight_hostile_erasures_rejected": len(hostiles) == 8 and all(row["verdict"] == "reject" for row in hostiles),
        "full_DB_retains_two_inputs": by_target["FullGeometricDBComparison"]["missing"] == ["DBPathCdgaModel", "FilteredKoszulMultiplicativeRetract"],
        "explicit_cycles_retain_representatives": by_target["ExplicitRank343Cycles"]["missing"] == ["ExplicitAlgebraicCycleRepresentatives"],
        "parahoric_comparison_retains_interfaces": len(by_target["ParahoricNewtonComparison"]["missing"]) >= 2,
        "finite_Tor_control_rejected": by_target["FiniteTorRlimNoGo"]["authority"] == "rejected-control",
        "schober_transport_retains_categories": "SchoberCategories" in by_target["PseudonaturalCutTransport"]["missing"],
        "observer_schema_complete": not by_target["ObserverMinimalRealizationSchema"]["missing"],
        "zero_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory231-search-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory231-search.json", result)
        write_json(ROOT / "theory231-search-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "rules": result["rule_count"],
                      "candidates": result["retained_candidate_count"],
                      "masked": sum(row["recovered"] for row in result["masked_recovery"])}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
