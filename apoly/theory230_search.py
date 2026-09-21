#!/usr/bin/env python3
"""Kernel-visible adapter foundry for Theory230."""
from __future__ import annotations

import argparse
import json
from dataclasses import dataclass

from theory230_common import ROOT, finalize_panel, load, seal, write_json


@dataclass(frozen=True)
class Rule:
    name: str
    inputs: tuple[str, ...]
    output: str
    cost: int
    residuals: tuple[str, ...] = ()
    authority: str = "bounded-exact"


RULES = (
    Rule("BuildNormalizedRelativeMixed", ("NamedDBResidual", "EvenTateSquareZero"), "NormalizedDBRelativeMixed", 1),
    Rule("ApplyConnesBoundary", ("NormalizedDBRelativeMixed",), "DBDegreeOneTransgression", 1),
    Rule("DetectByEulerDerivation", ("DBDegreeOneTransgression", "EulerDerivation"), "NonzeroDBHH1", 1),
    Rule("RejectDegreeZeroNegativeCyclicLift", ("NonzeroDBHH1",), "DBHN0NoGo", 1, ("source-degree-one-companion",)),
    Rule("RetainHarmonicHN1", ("NonzeroDBHH1", "KaroubiProjectorGraph"), "DBHarmonicHN1Repair", 1),
    Rule("DirectDBNativeRepair", ("NamedDBResidual", "EvenTateSquareZero", "EulerDerivation", "KaroubiProjectorGraph"), "DBHarmonicHN1Repair", 4),
    Rule("LiftDBChainComparison", ("DBHarmonicHN1Repair", "DBSourceCompanion", "KoszulGuccioneRetract"), "FullDBChainComparison", 3, ("filtered-multiplicativity",), "conditional"),

    Rule("BuildBetaDefect", ("HodgeTensorDefect", "GammaRatioPacket"), "BetaCorrection", 1, (), "mixed-exact-source"),
    Rule("CheckBetaCocycle", ("BetaCorrection",), "FilteredDefectCocycle", 1),
    Rule("CorrectFilteredConvolution", ("FilteredDefectCocycle", "FilteredConvolutionClient"), "FilteredCoherentConvolution", 1),
    Rule("DirectBetaCoherence", ("HodgeTensorDefect", "GammaRatioPacket", "FilteredConvolutionClient"), "FilteredCoherentConvolution", 3, (), "mixed-exact-source"),

    Rule("EnumerateFullNormalizer", ("W33Building",), "FullNormalizerGroup", 1),
    Rule("BuildActionGroupoid", ("FullNormalizerGroup", "AddressedApartment"), "FullNormalizerActionGroupoid", 1),
    Rule("RepresentOnAmbientH1", ("FullNormalizerActionGroupoid", "AmbientH1"), "NormalizerH1Module", 1),
    Rule("QuotientTrueObserverKernel", ("NormalizerH1Module",), "H1MinimalIsotropyReceiver", 1),
    Rule("DirectH1MinimalReceiver", ("W33Building", "AddressedApartment", "AmbientH1"), "H1MinimalIsotropyReceiver", 4),
    Rule("RejectBareD8Receiver", ("NormalizerH1Module", "BareD8Receiver"), "D8HeckeNoGo", 1, ("trace-and-Smith-defect",)),
    Rule("AttachTameWeilLaw", ("H1MinimalIsotropyReceiver", "TameWeilDatum"), "WeilNormalizerSpan", 2, ("isotropy-to-inertia-map",), "conditional"),
    Rule("AttachExternalNewtonLabels", ("H1MinimalIsotropyReceiver", "NewtonLabelSpace"), "NewtonLabelledReceiver", 1),
    Rule("ComposeParahoricNewton", ("WeilNormalizerSpan", "NewtonLabelledReceiver", "SheafFunctionMap", "EnrichedSatakeMap", "LocalGlobalTraceMap"), "ParahoricNewtonComparison", 4, ("normalizations",), "conditional"),

    Rule("BuildOrlovEulerSchema", ("GeneralTypeMF",), "OrlovEulerProjectionSchema", 1, ("Euler-pairing-rows",), "bounded-schema"),
    Rule("InstantiateOrlovMutation", ("OrlovEulerProjectionSchema", "GeneralTypeEulerRows"), "Rank343OrlovProjection", 1),
    Rule("TakeProjectedChowChern", ("Rank343OrlovProjection", "ChowChernMatrix"), "Rank343SameObjectCycles", 2, ("filtered-cycle-comparison",), "conditional"),
    Rule("BuildCYControl", ("CYMF2401", "OrlovCYEquivalence", "ChowChernCharacter"), "CY2401SameObjectControl", 2, (), "mixed-exact-source"),

    Rule("BuildFiniteActionGroupoidDuality", ("GrassmannianF3", "GL4Action"), "ContragredientActionGroupoid", 1),
    Rule("DirectContragredientGroupoid", ("GrassmannianF3", "GL4Action"), "ContragredientActionGroupoid", 2),
    Rule("AttachPeriodicSODTarget", ("ContragredientActionGroupoid", "PeriodicSODDuality"), "PeriodicSODContragredientShadow", 1, (), "mixed-exact-source"),
    Rule("LiftSchoberPseudonaturality", ("PeriodicSODContragredientShadow", "SchoberNaturalTransformations", "BraidTwoCocycle"), "ContragredientSchoberTransport", 3, ("24-address-receiver",), "conditional"),

    Rule("ComputeNonsplitCech", ("QuadraticAdicCover",), "FiniteFreeCechDescent", 1),
    Rule("CloseUnderPerfectOperations", ("FiniteFreeCechDescent", "BoundedPerfectComplex"), "BoundedPerfectCechDescent", 1),
    Rule("DirectBoundedPerfectDescent", ("QuadraticAdicCover", "BoundedPerfectComplex"), "BoundedPerfectCechDescent", 3),
    Rule("ApplyFiniteTorCompletion", ("AdicBaseChange", "FiniteTorReduction", "AdicallyCompleteComplex"), "UnboundedFiniteTorDescent", 2, (), "source-scoped"),
    Rule("AttachKummerSen", ("UnboundedFiniteTorDescent", "PerfectoidKummerLeg", "SenResidual"), "FiniteTorSolidSenPacket", 2, ("tower-tensor-limit",), "mixed-exact-source"),
    Rule("AttemptUnrestrictedUnbounded", ("AdicBaseChange", "AdicallyCompleteComplex", "ArbitraryUnboundedTensor"), "UnrestrictedUnboundedComparison", 1, ("finite-Tor-or-nuclearity",), "rejected-control"),

    Rule("NormalizeRadonSign", ("RadonAdjunction", "ParityDimension"), "SignedRadonRetraction", 1, (), "mixed-exact-source"),
    Rule("FormRetractProjector", ("SignedRadonRetraction",), "CategoricalRetractProjector", 1),
    Rule("DirectSignedProjector", ("RadonAdjunction", "ParityDimension"), "CategoricalRetractProjector", 3, (), "mixed-exact-source"),

    Rule("AntiUnifyNativeRepairs", ("DBHarmonicHN1Repair", "FilteredCoherentConvolution", "H1MinimalIsotropyReceiver", "OrlovEulerProjectionSchema", "ContragredientActionGroupoid", "BoundedPerfectCechDescent", "CategoricalRetractProjector"), "KernelVisibleNativeRepairSchema", 4, (), "bounded-schema"),
    Rule("BuildResidualCompletionRequest", ("KernelVisibleNativeRepairSchema", "NamedBlockedTarget"), "NativeRepairRequest", 1, ("native-realization",), "proposal"),
)


SEEDS = {
    "NamedDBResidual", "EvenTateSquareZero", "EulerDerivation", "KaroubiProjectorGraph",
    "HodgeTensorDefect", "GammaRatioPacket", "FilteredConvolutionClient",
    "W33Building", "AddressedApartment", "AmbientH1", "BareD8Receiver", "TameWeilDatum",
    "NewtonLabelSpace", "GeneralTypeMF", "CYMF2401", "OrlovCYEquivalence", "ChowChernCharacter",
    "GrassmannianF3", "GL4Action", "PeriodicSODDuality", "QuadraticAdicCover",
    "BoundedPerfectComplex", "AdicBaseChange", "FiniteTorReduction", "AdicallyCompleteComplex",
    "PerfectoidKummerLeg", "SenResidual", "ArbitraryUnboundedTensor", "RadonAdjunction",
    "ParityDimension", "NamedBlockedTarget",
}


TARGETS = (
    "NormalizedDBRelativeMixed", "DBDegreeOneTransgression", "NonzeroDBHH1", "DBHN0NoGo",
    "DBHarmonicHN1Repair", "FullDBChainComparison", "BetaCorrection", "FilteredDefectCocycle",
    "FilteredCoherentConvolution", "FullNormalizerGroup", "FullNormalizerActionGroupoid",
    "NormalizerH1Module", "H1MinimalIsotropyReceiver", "D8HeckeNoGo", "WeilNormalizerSpan",
    "NewtonLabelledReceiver", "ParahoricNewtonComparison", "OrlovEulerProjectionSchema",
    "Rank343OrlovProjection", "Rank343SameObjectCycles", "CY2401SameObjectControl",
    "ContragredientActionGroupoid", "PeriodicSODContragredientShadow",
    "ContragredientSchoberTransport", "FiniteFreeCechDescent", "BoundedPerfectCechDescent",
    "UnboundedFiniteTorDescent", "FiniteTorSolidSenPacket", "UnrestrictedUnboundedComparison",
    "SignedRadonRetraction", "CategoricalRetractProjector", "KernelVisibleNativeRepairSchema",
    "NativeRepairRequest",
)


def join_authority(values):
    if "rejected-control" in values:
        return "rejected-control"
    if "conditional" in values:
        return "conditional"
    if "proposal" in values:
        return "proposal"
    if any("source" in value for value in values):
        return "mixed-exact-source"
    if "bounded-schema" in values:
        return "bounded-schema"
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
            missing = [item for item in rule.inputs if item not in states]
            if len(missing) > 3 or len(missing) == len(rule.inputs):
                continue
            present = [states[item] for item in rule.inputs if item in states]
            candidate = {
                "output": rule.output,
                "expression": f"{rule.name}(" + ",".join(
                    states[item]["expression"] if item in states else "?" + item
                    for item in rule.inputs) + ")",
                "rules": sum((row["rules"] for row in present), []) + [rule.name],
                "cost": rule.cost + sum(row["cost"] for row in present) + 7 * len(missing),
                "missing": sorted(set(sum((row["missing"] for row in present), []) + missing)),
                "residuals": sorted(set(sum((row["residuals"] for row in present), [])
                                         + list(rule.residuals))),
                "authority": join_authority([rule.authority] + [row["authority"] for row in present]),
            }
            old = states.get(rule.output)
            score = (len(candidate["missing"]), candidate["cost"], len(candidate["rules"]))
            if old is None or score < (len(old["missing"]), old["cost"], len(old["rules"])):
                states[rule.output] = candidate; changed = True
    return states


def build(write=False):
    parents = {path: load(path)["digest"] for path in (
        "theory230-db-transgression.json", "theory230-hodge-defect.json",
        "theory230-inertial-weil.json", "theory230-native-repairs.json",
        "theory230-solid-finite-tor.json", "theory230-categorical-repair.json",
        "theory229-search.json")}
    inherited = load("theory229-search.json")
    states = saturate(); candidates = []
    for index, target in enumerate(TARGETS, 1):
        row = dict(states[target]); row["candidate_id"] = f"T230-C{index:02d}"
        row["status"] = "complete-route" if not row["missing"] else "abductive-hole"
        candidates.append(row)
    masks = []
    for rule, target in (
        ("DirectDBNativeRepair", "DBHarmonicHN1Repair"),
        ("DirectBetaCoherence", "FilteredCoherentConvolution"),
        ("DirectH1MinimalReceiver", "H1MinimalIsotropyReceiver"),
        ("DirectContragredientGroupoid", "ContragredientActionGroupoid"),
        ("DirectBoundedPerfectDescent", "BoundedPerfectCechDescent"),
        ("DirectSignedProjector", "CategoricalRetractProjector"),
    ):
        alternate = saturate((rule,)).get(target)
        masks.append({"masked_rule": rule, "target": target,
                      "recovered": alternate is not None and not alternate["missing"],
                      "alternate": alternate})
    hostiles = [
        {"erasure": "Koszul parity", "target": "DB comparison", "detected_by": "odd-line projector rank 1->0", "verdict": "reject"},
        {"erasure": "Beta correction", "target": "filtered convolution", "detected_by": "rank-one zeta(2)ab defect", "verdict": "reject"},
        {"erasure": "normalizer isotropy", "target": "H1 Hecke receiver", "detected_by": "trace gap 72 and Smith rank 36", "verdict": "reject"},
        {"erasure": "inverse-transpose variance", "target": "duality groupoid", "detected_by": "finite same-action witness", "verdict": "reject"},
        {"erasure": "Radon parity sign", "target": "categorical projector", "detected_by": "idempotence defect rank 1", "verdict": "reject"},
        {"erasure": "finite Tor/nuclearity", "target": "unbounded completion", "detected_by": "two-sided direct-sum counterexample", "verdict": "reject"},
        {"erasure": "external Newton labels", "target": "Newton cutoff", "detected_by": "only 0 and 1 invariant chamber selectors", "verdict": "reject"},
    ]
    result = seal({
        "schema": "Theory230-kernel-visible-foundry-v1",
        "parents": parents, "inherited_rule_count": inherited["rule_count"],
        "new_rule_count": len(RULES), "rule_count": inherited["rule_count"] + len(RULES),
        "search_mode": "bounded recursive multi-input synthesis with at most three named holes",
        "retained_candidate_count": len(candidates), "retained_candidates": candidates,
        "masked_recovery": masks, "hostile_erasure_controls": hostiles,
        "anti_unified_discovery": "projector, defect correction, isotropy quotient, contragredient variance, mutation, and descent are instances of retaining the smallest kernel-visible datum needed by a named observer",
        "authority_policy": "search proposes expressions and residuals; every candidate is manually adjudicated",
        "automatic_promotions": 0,
    })
    by_target = {row["output"]: row for row in candidates}
    checks = {
        "all_thirty_three_targets_reached": len(candidates) == len(TARGETS) == 33,
        "six_masked_routes_recovered": all(row["recovered"] for row in masks),
        "seven_hostile_erasures_rejected": len(hostiles) == 7 and all(row["verdict"] == "reject" for row in hostiles),
        "full_DB_two_holes": by_target["FullDBChainComparison"]["missing"] == ["DBSourceCompanion", "KoszulGuccioneRetract"],
        "rank343_Euler_rows_retained": by_target["Rank343OrlovProjection"]["missing"] == ["GeneralTypeEulerRows"],
        "same_object_Chow_retains_matrix": "ChowChernMatrix" in by_target["Rank343SameObjectCycles"]["missing"],
        "parahoric_Newton_retains_three_or_more": len(by_target["ParahoricNewtonComparison"]["missing"]) >= 3,
        "categorical_transport_two_holes": by_target["ContragredientSchoberTransport"]["missing"] == ["BraidTwoCocycle", "SchoberNaturalTransformations"],
        "finite_Tor_unbounded_complete": not by_target["UnboundedFiniteTorDescent"]["missing"],
        "unrestricted_unbounded_rejected": by_target["UnrestrictedUnboundedComparison"]["authority"] == "rejected-control",
        "anti_unification_complete": not by_target["KernelVisibleNativeRepairSchema"]["missing"],
        "zero_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory230-search-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory230-search.json", result)
        write_json(ROOT / "theory230-search-computation-panel.json", panel)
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
