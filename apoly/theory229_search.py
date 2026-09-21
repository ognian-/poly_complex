#!/usr/bin/env python3
"""Bounded recursive multi-input search over Theory229 adapter realizations."""
from __future__ import annotations

import argparse
import json

from theory229_common import ROOT, finalize_panel, load, seal, write_json


RULES = (
    ("BuildEvenDBSquareZero", ("NamedDBBlowup", "EvenTateWindow"), "EvenDBSquareZero", 2, (), "source-exact"),
    ("TakeRelativeHC0", ("EvenDBSquareZero",), "RelativeHC0", 1, (), "exact"),
    ("ProjectKaroubiDegreeZero", ("RelativeHC0",), "EvenDBRelativeCyclicSurvival", 1, (), "exact"),
    ("DirectEvenDBSurvival", ("NamedDBBlowup", "EvenTateWindow"), "EvenDBRelativeCyclicSurvival", 3, (), "mixed-exact-source"),
    ("BuildDBCocycleBlock", ("EvenDBSquareZero",), "DBCocycleBlock", 2, (), "source-formula-exact"),
    ("ComputeKaroubiGraph", ("DBCocycleBlock",), "DBCocycleKaroubiGraph", 1, (), "exact"),
    ("LiftDBComplexToKoszulMixed", ("NamedDBBlowup", "DBChainMap", "KoszulMixedComplex"), "FullDBRelativeCyclicComparison", 3, ("chain-filtered-compatibility",), "blocked"),
    ("ExtractNormalizerCharacter", ("W33Building",), "FullNormalizerCharacter", 1, (), "finite-exact"),
    ("CompareD8Factorization", ("FullNormalizerCharacter", "BareApartmentHecke"), "NormalizerHeckeSeparator", 1, ("kernel-character-gap",), "finite-exact"),
    ("DirectNormalizerSeparator", ("W33Building", "BareApartmentHecke"), "NormalizerHeckeSeparator", 3, ("kernel-character-gap",), "finite-exact"),
    ("EnrichHeckeByIsotropy", ("NormalizerHeckeSeparator", "ParahoricMotivicEquivalence"), "EnrichedHeckeRepairCandidate", 2, ("native-lift",), "conditional"),
    ("RealizeFullNormalizerHecke", ("EnrichedHeckeRepairCandidate", "NormalizerHeckeLift"), "W33ParahoricPacket", 2, ("panel-descent",), "conditional"),
    ("ConnectParahoricToNewton", ("W33ParahoricPacket", "StableNewtonTrace", "SatakeTraceMap"), "ParahoricNewtonPacket", 3, ("measurable-globalization",), "conditional"),
    ("BuildMFAugmentationTensor", ("SeparatedOcticFourfold",), "PrimitiveMFCoordinateProducer", 2, (), "mixed-exact-source"),
    ("FactorMFRelations", ("PrimitiveMFCoordinateProducer",), "PrimitiveMFRelationPacket", 1, (), "finite-exact"),
    ("PassMFToClassicalChow", ("PrimitiveMFRelationPacket", "ClassicalChowCycleProducer"), "ClassicalPrimitiveCyclePacket", 3, ("cycle-class-matrix", "filtered-period"), "blocked"),
    ("BuildCYMFAugmentationBasis", ("CalabiYauOctic",), "CYPrimitiveMFBasis", 2, (), "mixed-exact-source"),
    ("ApplyOrlovAndChowChern", ("CYPrimitiveMFBasis", "OrlovCYEquivalence", "ChowChernCharacter"), "NamedClassicalChowCycleProducer", 2, ("filtered-period",), "source-construction"),
    ("VerifyNamedCYCycleSpan", ("NamedClassicalChowCycleProducer",), "NamedClassicalCycleSpan", 1, (), "mixed-exact-source"),
    ("ProjectGeneralTypeMF", ("PrimitiveMFRelationPacket", "OrlovMutationMatrices"), "Rank343ChowPacket", 2, ("cycle-class-matrix",), "conditional"),
    ("BuildCyclicCutLocalSystem", ("FourCutCarrier", "LinearMonodromy"), "CyclicCutLocalSystem", 1, (), "finite-exact"),
    ("TestFullTurnMonodromy", ("CyclicCutLocalSystem",), "ChoiceIndependentCutTransport", 1, ("categorical-lift",), "finite-exact"),
    ("DirectCutTransport", ("FourCutCarrier", "LinearMonodromy"), "ChoiceIndependentCutTransport", 3, ("categorical-lift",), "finite-exact"),
    ("StabilizeSchober", ("PrelocalizedSchober",), "LocalizedSchober", 2, (), "source-scoped"),
    ("CategorifyCutTransport", ("ChoiceIndependentCutTransport", "LocalizedSchober", "TraceCotraceRealization", "Receiver24Functor"), "CyclicSchoberTransportPacket", 4, ("Radon-scope",), "conditional"),
    ("EnumerateOpenPositroid", ("OpenPositroidF3",), "OpenPositroidOrbitPacket", 1, (), "finite-exact"),
    ("TakeContragredientCutAction", ("OpenPositroidOrbitPacket",), "ContragredientCutAction", 1, (), "finite-exact"),
    ("LiftContragredientToSchober", ("ContragredientCutAction", "LocalizedSchober", "ContragredientBraidPseudonaturality"), "ContragredientSchoberTransport", 3, ("two-cocycle-coherence",), "conditional"),
    ("BuildQuadraticNonsplitVCover", ("QuadraticFieldExtension",), "NonsplitVCoverDatum", 1, (), "finite-exact"),
    ("ComputeCechEqualizer", ("NonsplitVCoverDatum", "FiniteFreeModule"), "FiniteFreeNonsplitDescent", 1, (), "finite-exact"),
    ("DirectFiniteFreeNonsplitDescent", ("QuadraticFieldExtension", "FiniteFreeModule"), "FiniteFreeNonsplitDescent", 3, (), "finite-exact"),
    ("AttachSenCounterresidual", ("FiniteFreeNonsplitDescent", "PerfectoidSenCounterexample"), "SenAwareDescentSeparation", 2, ("solid-comparison",), "mixed-exact-source"),
    ("SolidifyNonsplitDescent", ("SenAwareDescentSeparation", "SolidBaseChange", "TensorLimitExchange"), "NonsplitSolidDescentPacket", 3, ("perfectoid-realization", "choice-independence"), "blocked"),
    ("FormCuspTorusKummerProduct", ("PerfectoidCuspTower", "PerfectoidTorus", "SolidVDescentTheorem"), "NonsplitPerfectoidSolidSenPacket", 3, ("completed-tensor-limit",), "mixed-exact-source"),
    ("CheckFixedFiniteFreeLimit", ("NonsplitPerfectoidSolidSenPacket", "FiniteFreeModule"), "NamedFiniteFreeSolidDescent", 1, (), "mixed-exact-source"),
    ("CompareObserverKernels", ("EvenDBRelativeCyclicSurvival", "NormalizerHeckeSeparator", "PrimitiveMFRelationPacket", "ChoiceIndependentCutTransport", "SenAwareDescentSeparation"), "ObserverKernelAdapterCriterion", 4, (), "bounded-schema"),
)


SEEDS = {
    "NamedDBBlowup", "EvenTateWindow", "W33Building", "BareApartmentHecke",
    "ParahoricMotivicEquivalence", "StableNewtonTrace", "SeparatedOcticFourfold",
    "FourCutCarrier", "LinearMonodromy", "PrelocalizedSchober",
    "QuadraticFieldExtension", "FiniteFreeModule", "PerfectoidSenCounterexample",
    "CalabiYauOctic", "OrlovCYEquivalence", "ChowChernCharacter", "OpenPositroidF3",
    "PerfectoidCuspTower", "PerfectoidTorus", "SolidVDescentTheorem",
}


TARGETS = (
    "EvenDBSquareZero", "RelativeHC0", "EvenDBRelativeCyclicSurvival",
    "DBCocycleKaroubiGraph", "FullDBRelativeCyclicComparison",
    "FullNormalizerCharacter", "NormalizerHeckeSeparator", "EnrichedHeckeRepairCandidate",
    "W33ParahoricPacket", "ParahoricNewtonPacket",
    "PrimitiveMFCoordinateProducer", "PrimitiveMFRelationPacket", "ClassicalPrimitiveCyclePacket",
    "NamedClassicalChowCycleProducer", "NamedClassicalCycleSpan", "Rank343ChowPacket",
    "ChoiceIndependentCutTransport", "LocalizedSchober", "CyclicSchoberTransportPacket",
    "ContragredientCutAction", "ContragredientSchoberTransport",
    "FiniteFreeNonsplitDescent", "SenAwareDescentSeparation", "NonsplitSolidDescentPacket",
    "NonsplitPerfectoidSolidSenPacket", "NamedFiniteFreeSolidDescent",
    "ObserverKernelAdapterCriterion",
)


def authority_join(authorities):
    if any(value == "blocked" for value in authorities):
        return "blocked"
    if any(value == "conditional" for value in authorities):
        return "conditional"
    if any("source" in value for value in authorities):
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
            # Theory229 intentionally admits at most two typed holes.  This
            # increases reach while preserving a small, interpretable debt.
            if len(missing) > 2:
                continue
            present = [states[item] for item in inputs if item in states]
            candidate = {
                "output": output,
                "expression": f"{name}(" + ",".join(
                    states[item]["expression"] if item in states else "?" + item
                    for item in inputs) + ")",
                "rules": sum((row["rules"] for row in present), []) + [name],
                "cost": cost + sum(row["cost"] for row in present) + 5 * len(missing),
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
    parents = {path: load(path)["digest"] for path in
               ("theory229-db-cyclic.json", "theory229-frontiers.json",
                "theory229-deep-adapters.json", "theory228-search.json")}
    inherited = load("theory228-search.json")
    states = saturate()
    candidates = []
    for index, target in enumerate(TARGETS, 1):
        row = dict(states[target]); row["candidate_id"] = f"T229-C{index:02d}"
        row["status"] = "complete-route" if not row["missing"] else "abductive-hole"
        candidates.append(row)
    masks = []
    for rule, target in (("DirectEvenDBSurvival", "EvenDBRelativeCyclicSurvival"),
                         ("DirectNormalizerSeparator", "NormalizerHeckeSeparator"),
                         ("DirectCutTransport", "ChoiceIndependentCutTransport"),
                         ("DirectFiniteFreeNonsplitDescent", "FiniteFreeNonsplitDescent")):
        alternate = saturate((rule,)).get(target)
        masks.append({"masked_rule": rule, "target": target,
                      "recovered": alternate is not None, "alternate": alternate})
    result = seal({
        "schema": "Theory229-recursive-multi-input-search-v1", "parents": parents,
        "inherited_rule_count": inherited["rule_count"], "new_rule_count": len(RULES),
        "rule_count": inherited["rule_count"] + len(RULES),
        "search_mode": "bounded recursive typed saturation with up to two named abductive holes",
        "retained_candidate_count": len(candidates), "retained_candidates": candidates,
        "masked_recovery": masks,
        "discoveries": [
            "the DB frontier splits into an exact even-postcohomology comparison and a still-missing full Koszul mixed-complex lift",
            "the W33 failure is a character-theoretic impossibility for any D8-factored Hecke receiver, suggesting isotropy enrichment before Satake transport",
            "the 512 MF labels compress to 343 primitive coordinates with a 169-dimensional relation budget, but the Chow producer remains a genuine hole",
            "the Calabi-Yau m=3,d=8 member supplies a named 2401-class symbolic Chow producer, while the rank-343 general-type return isolates explicit Orlov mutation matrices",
            "cut choice-independence is equivalent to trivial full-turn monodromy in the finite local-system pilot",
            "orthogonal-complement transport is contragredient; same-action transport fails inside the 28-point open positroid locus",
            "nonsplit finite-free descent and Sen non-surjectivity coexist, separating descent effectivity from observer surjectivity",
            "a reopened perfectoid Kummer torsor combines source-backed completed-solid descent with a Sen cokernel that survives faithful base change",
            "all five lanes instantiate an observer-kernel adapter criterion without identifying their carriers"],
        "authority_policy": "search exposes interpretable constructions and holes; manual adjudication is mandatory",
        "automatic_promotions": 0,
    })
    by_target = {row["output"]: row for row in candidates}
    checks = {
        "all_twenty_seven_targets_reached": len(candidates) == len(TARGETS) == 27,
        "four_masked_routes_recovered": all(row["recovered"] for row in masks),
        "full_DB_retains_two_holes": by_target["FullDBRelativeCyclicComparison"]["missing"]
            == ["DBChainMap", "KoszulMixedComplex"],
        "normalizer_lift_hole_retained": by_target["W33ParahoricPacket"]["missing"]
            == ["NormalizerHeckeLift"],
        "classical_Chow_hole_retained": by_target["ClassicalPrimitiveCyclePacket"]["missing"]
            == ["ClassicalChowCycleProducer"],
        "named_CY_Chow_producer_complete": not by_target["NamedClassicalChowCycleProducer"]["missing"],
        "rank343_projection_hole_retained": by_target["Rank343ChowPacket"]["missing"]
            == ["OrlovMutationMatrices"],
        "categorical_transport_two_holes": by_target["CyclicSchoberTransportPacket"]["missing"]
            == ["Receiver24Functor", "TraceCotraceRealization"],
        "solid_packet_two_holes": by_target["NonsplitSolidDescentPacket"]["missing"]
            == ["SolidBaseChange", "TensorLimitExchange"],
        "contragredient_categorical_hole_retained": by_target["ContragredientSchoberTransport"]["missing"]
            == ["ContragredientBraidPseudonaturality"],
        "named_solid_Sen_packet_complete": not by_target["NonsplitPerfectoidSolidSenPacket"]["missing"],
        "five_input_rule_present": any(len(inputs) == 5 for _, inputs, *_ in RULES),
        "zero_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory229-search-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory229-search.json", result)
        write_json(ROOT / "theory229-search-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "rules": result["rule_count"],
                      "candidates": result["retained_candidate_count"],
                      "masked": [row["recovered"] for row in result["masked_recovery"]]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
