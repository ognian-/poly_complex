#!/usr/bin/env python3
"""Typed recursive construction search on the Theory226 frontier."""
from __future__ import annotations

import argparse
import json

from theory223_search import Rule, synthesize
from theory225_search import RULES225
from theory226_common import ROOT, finalize_panel, load, seal, write_json


NEW_RULES = (
    Rule("ProveSameCarrierHarmonicNoGo", ("RelationHarmonicCarrier", "NativeCap"),
         "HarmonicNaturalityObstruction", "failed-square", "reverse-leakage",
         ("same-carrier", "full-harmonic-image", "x=4"), "bounded-exact", 1, 0, "adapter"),
    Rule("BuildMinimalLeakageCompletion", ("ReverseLeakageCone",),
         "MinimalLeakageCompletion", "rank-factorization", "occurrence-leakage",
         ("image-carrier-retained", "rank-minimal"), "bounded-exact", 1, 0, "adapter"),
    Rule("DirectMinimalLeakageCompletion", ("RelationHarmonicCarrier", "NativeCap"),
         "MinimalLeakageCompletion", "rank-factorization", "occurrence-leakage",
         ("same-Gram-carrier", "image-carrier-retained", "rank-minimal"),
         "bounded-exact", 1, 0, "expression"),
    Rule("SaturateRelationEnergyByRotation", ("RelationHarmonicCarrier", "RotationAction"),
         "RotationSaturatedGreenTransgression", "orbit-ideal", "relation-energy",
         ("finite-rotation-orbit", "not-a-chain-homotopy"), "bounded-exact", 2, 1, "adapter"),
    Rule("BuildTwoSlotMetricConnection", ("CupLineCorrelation", "ParameterChamber"),
         "SlotMixingConnection", "metric-bundle", "angle-transport",
         ("two-addressed-slots", "x>1"), "symbolic-exact", 1, 0, "adapter"),
    Rule("DilateAddressedCupTargets", ("MetricConnection", "CupShapeTensor",
                                        "MultipleAddressedCupSlots"),
         "AddressedMetricLift", "addressed-direct-sum", "non-native-dilation",
         ("one-target-copy-per-slot", "folding-restores-obstruction"),
         "all-degree-conditional-exact", 2, 1, "adapter"),
    Rule("CompleteLicensedCriticalPairs", ("LocalDiamondAudit", "LocalPlanarRuleLedger"),
         "BoundedConfluentOrientation", "Squier-three-cells", "local-confluence",
         ("length-three", "licensed-common-predecessor"), "bounded-exact", 1, 0, "adapter"),
    Rule("DirectLicensedCriticalPairCompletion", ("BoundedPlanarReceiver", "LocalPlanarRuleLedger"),
         "BoundedConfluentOrientation", "Squier-three-cells", "local-confluence",
         ("length-three", "licensed-common-predecessor"), "bounded-exact", 1, 0, "expression"),
    Rule("ReadCompletionAsHigherCells", ("BoundedConfluentOrientation",),
         "ScopedSquier3CellFamily", "higher-cell-family", "coherence",
         ("three-shape-schemas", "not-unbounded-FDT"), "bounded-exact", 1, 0, "meta"),
    Rule("ConstructW2IncidenceBuilding", ("SymplecticFourSpaceF2",),
         "ThickB2Building", "incidence-complex", "thickness",
         ("W(3,2)", "isotropic-two-planes"), "bounded-exact", 1, 0, "expression"),
    Rule("ComputeApartmentNormalizer", ("SymplecticFourSpaceF2", "BuildingApartment"),
         "NormalizerAction", "group-action", "isotropy",
         ("setwise-normalizer", "faithful-D8"), "bounded-exact", 1, 0, "adapter"),
    Rule("IncludeNormalizerApartment", ("ThickB2Building", "BuildingApartment", "NormalizerAction"),
         "NormalizerEquivariantApartmentInclusion", "cellular-inclusion", "thickness",
         ("W(3,2)", "integral", "D8"), "bounded-exact", 1, 0, "adapter"),
    Rule("DirectNormalizerApartment", ("SymplecticFourSpaceF2", "BuildingApartment"),
         "NormalizerEquivariantApartmentInclusion", "cellular-inclusion", "thickness",
         ("W(3,2)", "integral", "D8"), "bounded-exact", 1, 0, "expression"),
    Rule("RestrictSteinbergToNormalizer", ("NormalizerEquivariantApartmentInclusion",),
         "NormalizerSteinbergPacket", "representation-restriction", "relative-homology",
         ("character-checked", "finite-spherical-only"), "bounded-exact", 1, 0, "adapter"),
    Rule("ConstructF1CyclePeriod", ("NamedHirzebruchSurface", "ComparisonChernClassTheorem"),
         "F1CyclePeriodPacket", "same-object-square", "cycle-period",
         ("Q-coefficients", "Tate-normalized", "one-surface"), "bounded-source-exact", 1, 0, "adapter"),
    Rule("ConstructPerfectoidFiniteFreeLimit", ("IntegralPerfectoidRootRing", "FiniteFreePair",
                                                  "SurjectiveQuotientTower"),
         "PerfectoidFiniteFreeTensorLimit", "derived-limit-square", "completion",
         ("A-linear", "fixed-rank", "ML", "no-descent-claim"), "bounded-source-exact", 1, 0, "adapter"),
    Rule("GreenMetricToKahlerAuxiliary", ("RotationSaturatedGreenTransgression", "AddressedMetricLift"),
         "KahlerAuxiliaryReceiverCandidate", "residual-corrected-higher-square", "native",
         ("geometric-license-missing", "nonlinear-moment-missing"), "proposal", 3, 2, "expression"),
    Rule("ApartmentToGlobalLieCandidate", ("NormalizerEquivariantApartmentInclusion",
                                            "MeasurableBoundaryData"),
         "LieGlobalizationCandidate", "relative-Kan-gluing", "native",
         ("all-panel-overlaps", "measurability", "ambient-rigidity"), "proposal", 3, 3, "expression"),
    Rule("F1ToNonTateHodgeCandidate", ("F1CyclePeriodPacket", "NonTatePrimitiveHodgeClass"),
         "NonTateCycleCandidate", "span", "algebraicity",
         ("new-cycle-producer", "same-object"), "proposal", 3, 2, "expression"),
    Rule("FiniteFreeToPerfectoidDescentCandidate", ("PerfectoidFiniteFreeTensorLimit", "VDescentDatum"),
         "PerfectoidGlobalComparisonCandidate", "descent-square", "effective-descent",
         ("named-v-cover", "Cech-coherence", "almost-solid-receiver"), "proposal", 3, 3, "expression"),
    Rule("AntiUnifyCompletionMechanisms", ("MinimalLeakageCompletion", "ScopedSquier3CellFamily"),
         "TypedCompletionAnalogy", "heterogeneous-cospan", "heterogeneous",
         ("observer-level-only", "no-object-identification"), "analogy", 2, 1, "meta"),
)

RULES226 = RULES225 + NEW_RULES

PILOTS = (
    ("harmonic-no-go", ("RelationHarmonicCarrier", "NativeCap"), "HarmonicNaturalityObstruction"),
    ("minimal-leakage", ("RelationHarmonicCarrier", "NativeCap"), "MinimalLeakageCompletion"),
    ("Green-transgression", ("RelationHarmonicCarrier", "RotationAction"), "RotationSaturatedGreenTransgression"),
    ("slot-mixing", ("CupLineCorrelation", "ParameterChamber"), "SlotMixingConnection"),
    ("addressed-metric-lift", ("PositiveJoinGram", "ParameterChamber", "CupAction",
                                "MultipleAddressedCupSlots"), "AddressedMetricLift"),
    ("planar-completion", ("DirectedCapHistory", "CupAction", "OccurrenceAddress",
                            "PlanarRelationLedger", "PlanarAction", "LocalPlanarRuleLedger"),
                           "BoundedConfluentOrientation"),
    ("Squier-cells", ("BoundedPlanarReceiver", "LocalPlanarRuleLedger"), "ScopedSquier3CellFamily"),
    ("thick-B2", ("SymplecticFourSpaceF2", "BuildingApartment"), "NormalizerEquivariantApartmentInclusion"),
    ("Steinberg-normalizer", ("SymplecticFourSpaceF2", "BuildingApartment"), "NormalizerSteinbergPacket"),
    ("F1-Hodge", ("NamedHirzebruchSurface", "ComparisonChernClassTheorem"), "F1CyclePeriodPacket"),
    ("perfectoid-finite-free", ("IntegralPerfectoidRootRing", "FiniteFreePair",
                                 "SurjectiveQuotientTower"), "PerfectoidFiniteFreeTensorLimit"),
    ("Kahler-auxiliary", ("RelationHarmonicCarrier", "RotationAction", "PositiveJoinGram",
                           "ParameterChamber", "CupAction", "MultipleAddressedCupSlots"),
                          "KahlerAuxiliaryReceiverCandidate"),
    ("Lie-globalization", ("SymplecticFourSpaceF2", "BuildingApartment"), "LieGlobalizationCandidate"),
    ("nonTate-Hodge", ("NamedHirzebruchSurface", "ComparisonChernClassTheorem"), "NonTateCycleCandidate"),
    ("perfectoid-descent", ("IntegralPerfectoidRootRing", "FiniteFreePair",
                             "SurjectiveQuotientTower"), "PerfectoidGlobalComparisonCandidate"),
    ("completion-analogy", ("RelationHarmonicCarrier", "NativeCap",
                             "BoundedPlanarReceiver", "LocalPlanarRuleLedger"), "TypedCompletionAnalogy"),
)


def masked(name, removed, seeds, target):
    rows = synthesize(target, frozenset(seeds),
                      tuple(rule for rule in RULES226 if rule.name != removed),
                      depth=11, latent_budget=3)
    exact = [row for row in rows if row["rules"] and not row["missing"]
             and removed not in row["rules"]]
    return {"name": name, "masked_rule": removed, "recovered": bool(exact),
            "best": exact[0] if exact else None,
            "interpretation": "route visibility calibration, not independent rediscovery"}


def build(write=False):
    parents = {name: load(f"theory226-{name}.json") for name in (
        "harmonic-native", "harmonic-extension", "slot-mixing", "planar-completion",
        "lie-w2", "named-clients", "halo-registry")}
    pilots = []
    for name, seeds, target in PILOTS:
        rows = synthesize(target, frozenset(seeds), RULES226, depth=11, latent_budget=3)
        pilots.append({"name": name, "seeds": list(seeds), "target": target,
                       "candidate_count": len(rows), "pareto": rows})
    masks = [
        masked("minimal-leakage", "DirectMinimalLeakageCompletion", PILOTS[1][1], PILOTS[1][2]),
        masked("planar-completion", "DirectLicensedCriticalPairCompletion", PILOTS[5][1], PILOTS[5][2]),
        masked("thick-B2", "DirectNormalizerApartment", PILOTS[7][1], PILOTS[7][2]),
    ]
    by_name = {row["name"]: row for row in pilots}
    retained = []
    for pilot in pilots:
        for ordinal, candidate in enumerate(pilot["pareto"], 1):
            retained.append({"candidate_id": f"T226-{pilot['name']}-{ordinal:02d}",
                             "pilot": pilot["name"], **candidate})
    result = seal({
        "schema": "Theory226-benchmark-completion-construction-search-v1",
        "parents": {name: row["digest"] for name, row in parents.items()},
        "inherited_rule_count": len(RULES225), "new_rule_count": len(NEW_RULES),
        "rule_count": len(RULES226), "pilots": pilots,
        "retained_candidates": retained, "retained_candidate_count": len(retained),
        "masked_recovery": masks,
        "new_capabilities": [
            "exact obstruction outputs alongside positive constructions",
            "minimal occurrence-resolved and formal acyclic completion syntax",
            "addressed metric dilation and rotation-saturated Green transgression",
            "licensed critical-pair completion and higher-cell reading",
            "normalizer-equivariant thick-building and restricted-Steinberg packets",
            "named same-object Hodge and finite-free perfectoid comparison packets",
            "partial-similarity output guarded from object identification",
        ],
        "authority_policy": "search increases visibility; every retained candidate requires manual adjudication",
        "automatic_promotions": 0,
    })
    checks = {
        "twenty_one_new_rules": len(NEW_RULES) == 21,
        "sixteen_nonempty_pilots": len(pilots) == 16 and all(row["candidate_count"] for row in pilots),
        "three_decomposed_masked_routes": len(masks) == 3 and all(row["recovered"] for row in masks),
        "every_candidate_addressed": len({row["candidate_id"] for row in retained}) == len(retained),
        "no_go_is_exact_negative": any(row["authority"] == "bounded-exact"
            for row in by_name["harmonic-no-go"]["pareto"]),
        "Kahler_proposal_keeps_license_debt": any("geometric-license-missing" in row["guards"]
            for row in by_name["Kahler-auxiliary"]["pareto"]),
        "Lie_proposal_keeps_global_debt": any("measurability" in row["guards"]
            for row in by_name["Lie-globalization"]["pareto"]),
        "Hodge_proposal_requests_new_cycle": any("new-cycle-producer" in row["guards"]
            for row in by_name["nonTate-Hodge"]["pareto"]),
        "condensed_proposal_requests_descent": any("Cech-coherence" in row["guards"]
            for row in by_name["perfectoid-descent"]["pareto"]),
        "completion_similarity_stays_analogy": all(row["authority"] in {"analogy", "open"}
            for row in by_name["completion-analogy"]["pareto"]),
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory226-search-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory226-search.json", result)
        write_json(ROOT / "theory226-search-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "rules": result["rule_count"],
                      "retained": result["retained_candidate_count"],
                      "pilots": [(row["name"], row["candidate_count"]) for row in result["pilots"]],
                      "masks": [(row["name"], row["recovered"]) for row in result["masked_recovery"]]}, indent=2))
    if panel["failures"]:
        print({key: value for key, value in panel["checks"].items() if not value})
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
