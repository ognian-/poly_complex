#!/usr/bin/env python3
"""Recursive typed construction search on the Theory227 frontier."""
from __future__ import annotations

import argparse
import json

from theory223_search import Rule, synthesize
from theory226_search import RULES226
from theory227_common import ROOT, finalize_panel, load, seal, write_json


NEW_RULES = (
    Rule("CloseFullRotationAddressOrbit", ("RelationHarmonicCarrier", "RotationAction"),
         "Full24AddressRelationPacket", "orbit-closure", "address-occurrence",
         ("lcm-6-8", "retain-24-occurrences", "x=4"), "bounded-exact", 1, 0, "adapter"),
    Rule("BuildCurvedRelationDirac", ("Full24AddressRelationPacket",),
         "CurvedRelationDiracPacket", "odd-block-totalization", "curvature",
         ("curvature-ranks-6-4", "not-a-differential"), "bounded-exact", 1, 0, "adapter"),
    Rule("StackAddressedRelationDefects", ("Full24AddressRelationPacket",),
         "StackedRelationDefectFamily", "occurrence-stack", "curvature",
         ("retain-addresses", "adjoints-retained"), "bounded-exact", 1, 0, "adapter"),
    Rule("TotalizeStackedRelationDefects", ("StackedRelationDefectFamily",),
         "CurvedRelationDiracPacket", "odd-block-totalization", "curvature",
         ("curvature-ranks-6-4", "not-a-differential"), "bounded-exact", 1, 0, "adapter"),
    Rule("FactorFullCapLeakage", ("Full24AddressRelationPacket", "RelationHarmonicCarrier"),
         "Leakage24Packet", "occurrence-factorization", "native-leakage",
         ("51-to-144", "rank-39", "kernel-12", "cokernel-105"), "bounded-exact", 1, 0, "adapter"),
    Rule("CompleteFullLeakageFormally", ("Leakage24Packet",),
         "FormalLeakage156Completion", "formal-cone", "native-realization-debt",
         ("add-domain-105", "add-codomain-12", "not-source-native"), "formal-exact", 2, 1, "adapter"),
    Rule("ProveSixIntoFourReceiverObstruction", ("CurvedRelationDiracPacket", "Leakage24Packet"),
         "SameCarrierNativeReceiverObstruction", "rank-obstruction", "native",
         ("source-correction-6", "target-correction-4", "cap-cup-4I"), "bounded-exact", 1, 0, "adapter"),
    Rule("AttachNonlinearMomentToCurvature", ("CurvedRelationDiracPacket", "MidpointArrowFamily"),
         "MomentCurvatureComparison", "odd-anticommutator", "endpoint-asymmetry",
         ("source-equals-negative-curvature", "target-rank-8", "target-not-signed-curvature"), "bounded-exact", 1, 0, "adapter"),
    Rule("ProposeUpstreamDoubledQuiverReceiver", ("MomentCurvatureComparison", "SourcePresentationLicense"),
         "HarmonicReceiverCandidateRequiringSourceLicense", "relative-presentation", "source-license",
         ("theta", "star", "positive-completion", "native-all-addresses"), "proposal", 4, 3, "expression"),
    Rule("InduceC4SourceToD8", ("FrozenC4Source", "D8ApartmentAction"),
         "InducedD8SourceSpan", "group-induction", "changed-source",
         ("integral", "two-components", "old-source-one-coset"), "bounded-exact", 1, 0, "adapter"),
    Rule("ConstructW33Building", ("SymplecticFourSpaceF3",),
         "W33ThickBuilding", "isotropic-incidence", "finite-spherical",
         ("40-points", "40-lines", "160-chambers", "1620-apartments"), "bounded-exact", 1, 0, "expression"),
    Rule("ResolveW33NormalizerExtension", ("W33ThickBuilding", "BuildingApartment"),
         "NonsplitApartmentNormalizerPacket", "group-extension", "isotropy",
         ("kernel-C2xC2", "quotient-D8", "retain-ambient-action"), "bounded-exact", 1, 0, "adapter"),
    Rule("GlueFiniteApartmentOverlapNerve", ("W33ThickBuilding", "InducedD8SourceSpan"),
         "FiniteApartmentOverlapPacket", "overlap-nerve", "globalization-debt",
         ("all-1620-apartments", "connected-nerve", "not-measurable"), "bounded-exact", 2, 1, "adapter"),
    Rule("EnumerateW33ApartmentNerve", ("W33ThickBuilding",),
         "W33ApartmentNerve", "overlap-enumeration", "globalization-debt",
         ("all-1620-apartments", "connected-nerve"), "bounded-exact", 1, 0, "adapter"),
    Rule("AttachInducedSourceToApartmentNerve", ("W33ApartmentNerve", "InducedD8SourceSpan"),
         "FiniteApartmentOverlapPacket", "equivariant-span-gluing", "globalization-debt",
         ("finite-spherical", "not-measurable"), "bounded-exact", 1, 0, "adapter"),
    Rule("ProposeMeasuredBuildingGlobalization", ("FiniteApartmentOverlapPacket", "MeasurableBoundaryData"),
         "LieGlobalizationCandidate227", "relative-Kan-gluing", "native",
         ("measurability", "all-apartment-coherence", "ambient-rigidity"), "proposal", 4, 3, "expression"),
    Rule("WhiskerLicensedPlanarCompletion", ("BoundedConfluentOrientation", "OneContextLedger"),
         "OneContextPlanarSystem", "literal-whiskering", "context",
         ("length-four", "all-fifty-rules", "638-occurrences"), "bounded-exact", 1, 0, "adapter"),
    Rule("CompleteOneContextResidualPeaks", ("OneContextPlanarSystem",),
         "OneContextConfluentOrientation", "normal-form-completion", "bounded-confluence",
         ("102-peaks", "88-new-edges", "not-semantic-completeness"), "bounded-exact", 1, 0, "adapter"),
    Rule("ExtractOneContextCriticalLedger", ("OneContextPlanarSystem",),
         "OneContextCriticalLedger", "critical-pair-audit", "bounded-confluence",
         ("102-peaks", "exact-normal-forms"), "bounded-exact", 1, 0, "adapter"),
    Rule("CompleteCriticalLedgerByNormalForms", ("OneContextCriticalLedger",),
         "OneContextConfluentOrientation", "normal-form-completion", "bounded-confluence",
         ("88-new-edges", "not-semantic-completeness"), "bounded-exact", 1, 0, "adapter"),
    Rule("GuardSymmetrySaturationByCommonKernel", ("FiniteSymmetryAction", "PositiveOrbitEnergy"),
         "ConditionalSymmetryCompletionSchema", "orbit-saturation", "kernel-change",
         ("register-action-first", "common-kernel-required", "residual-retained"), "bounded-exact", 1, 0, "meta"),
    Rule("ConstructNonCMEProductDivisors", ("NamedNonCMEllipticCurve", "Lefschetz11Source"),
         "NonTateAmbientDivisorPacket", "same-object-cycle-span", "codimension-one",
         ("Q-coefficients", "E-times-E", "three-divisors"), "bounded-source-exact", 1, 0, "adapter"),
    Rule("ComputeNonCMEProductKunnethPacket", ("NamedNonCMEllipticCurve",),
         "NonCMEProductKunnethPacket", "Kunneth-decomposition", "codimension-one",
         ("E-times-E", "nonTate-ambient"), "bounded-exact", 1, 0, "adapter"),
    Rule("SpanProductDivisorsByLefschetz11", ("NonCMEProductKunnethPacket", "Lefschetz11Source"),
         "NonTateAmbientDivisorPacket", "same-object-cycle-span", "codimension-one",
         ("Q-coefficients", "three-divisors"), "bounded-source-exact", 1, 0, "adapter"),
    Rule("ConstructFiniteProjectiveSplitVDescent", ("IntegralPerfectoidRootRing", "IdempotentProjective", "SplitFiniteVCover"),
         "FiniteProjectiveAlgebraicDescentOnVCoverPacket", "Cech-equalizer", "algebraic-effective-descent",
         ("component-rank-retained", "dualizable", "one-split-cover"), "bounded-source-exact", 1, 0, "adapter"),
    Rule("RegisterIdempotentDualizablePacket", ("IntegralPerfectoidRootRing", "IdempotentProjective"),
         "DualizableProjectivePacket", "idempotent-splitting", "finite-projective",
         ("component-rank-retained", "dualizable"), "bounded-source-exact", 1, 0, "adapter"),
    Rule("DescendDualizablePacketAlongSplitV", ("DualizableProjectivePacket", "SplitFiniteVCover"),
         "FiniteProjectiveAlgebraicDescentOnVCoverPacket", "Cech-equalizer", "algebraic-effective-descent",
         ("one-split-cover", "identity-cocycle"), "bounded-source-exact", 1, 0, "adapter"),
    Rule("ProposeHigherCodimensionHodgeAttack", ("NonTateAmbientDivisorPacket", "HigherCodimensionPrimitiveInput"),
         "HigherCodimensionCycleCandidate", "cycle-period-span", "algebraicity",
         ("same-object", "cycle-producer", "primitive-nonTate"), "proposal", 4, 3, "expression"),
    Rule("ProposeNonsplitSolidDescent", ("FiniteProjectiveAlgebraicDescentOnVCoverPacket", "NonsplitVCoverDatum"),
         "NonsplitPerfectoidComparisonCandidate", "solid-Cech-descent", "effectivity",
         ("solid-base-change", "choice-independence", "higher-Cech-coherence"), "proposal", 4, 3, "expression"),
)

RULES227 = RULES226 + NEW_RULES

PILOTS = (
    ("harmonic-curvature", ("RelationHarmonicCarrier", "RotationAction"), "CurvedRelationDiracPacket"),
    ("harmonic-obstruction", ("RelationHarmonicCarrier", "RotationAction", "MidpointArrowFamily"), "SameCarrierNativeReceiverObstruction"),
    ("harmonic-source", ("RelationHarmonicCarrier", "RotationAction", "MidpointArrowFamily"), "HarmonicReceiverCandidateRequiringSourceLicense"),
    ("formal-completion", ("RelationHarmonicCarrier", "RotationAction"), "FormalLeakage156Completion"),
    ("D8-source", ("FrozenC4Source", "D8ApartmentAction"), "InducedD8SourceSpan"),
    ("W33-overlap", ("SymplecticFourSpaceF3", "BuildingApartment", "FrozenC4Source", "D8ApartmentAction"), "FiniteApartmentOverlapPacket"),
    ("Lie-globalization", ("SymplecticFourSpaceF3", "BuildingApartment", "FrozenC4Source", "D8ApartmentAction"), "LieGlobalizationCandidate227"),
    ("planar-context", ("BoundedPlanarReceiver", "LocalPlanarRuleLedger", "OneContextLedger"), "OneContextConfluentOrientation"),
    ("symmetry-schema", ("FiniteSymmetryAction", "PositiveOrbitEnergy"), "ConditionalSymmetryCompletionSchema"),
    ("nonTate-Hodge", ("NamedNonCMEllipticCurve", "Lefschetz11Source"), "NonTateAmbientDivisorPacket"),
    ("higher-Hodge", ("NamedNonCMEllipticCurve", "Lefschetz11Source"), "HigherCodimensionCycleCandidate"),
    ("projective-v-descent", ("IntegralPerfectoidRootRing", "IdempotentProjective", "SplitFiniteVCover"), "FiniteProjectiveAlgebraicDescentOnVCoverPacket"),
    ("nonsplit-descent", ("IntegralPerfectoidRootRing", "IdempotentProjective", "SplitFiniteVCover"), "NonsplitPerfectoidComparisonCandidate"),
)


def masked(name, removed, seeds, target):
    rows = synthesize(target, frozenset(seeds),
                      tuple(rule for rule in RULES227 if rule.name != removed),
                      depth=13, latent_budget=3)
    exact = [row for row in rows if row["rules"] and not row["missing"] and removed not in row["rules"]]
    return {"name": name, "masked_rule": removed, "recovered": bool(exact),
            "best": exact[0] if exact else None,
            "interpretation": "route visibility calibration, not rediscovery"}


def build(write=False):
    parents = {name: load(name) for name in (
        "theory227-harmonic-receiver.json", "theory227-building-overlap.json",
        "theory227-planar-context.json", "theory227-named-clients.json")}
    pilots = []
    for name, seeds, target in PILOTS:
        rows = synthesize(target, frozenset(seeds), RULES227, depth=13, latent_budget=3)
        pilots.append({"name": name, "seeds": list(seeds), "target": target,
                       "candidate_count": len(rows), "pareto": rows})
    masks = [
        masked("harmonic-curvature", "BuildCurvedRelationDirac", PILOTS[0][1], PILOTS[0][2]),
        masked("W33-overlap", "GlueFiniteApartmentOverlapNerve", PILOTS[5][1], PILOTS[5][2]),
        masked("planar-context", "CompleteOneContextResidualPeaks", PILOTS[7][1], PILOTS[7][2]),
        masked("nonTate-Hodge", "ConstructNonCMEProductDivisors", PILOTS[9][1], PILOTS[9][2]),
        masked("projective-v-descent", "ConstructFiniteProjectiveSplitVDescent", PILOTS[11][1], PILOTS[11][2]),
    ]
    retained = []
    for pilot in pilots:
        for ordinal, candidate in enumerate(pilot["pareto"], 1):
            retained.append({"candidate_id": f"T227-{pilot['name']}-{ordinal:02d}",
                             "pilot": pilot["name"], **candidate})
    result = seal({
        "schema": "Theory227-recursive-benchmark-construction-search-v1",
        "parents": {name: row["digest"] for name, row in parents.items()},
        "inherited_rule_count": len(RULES226), "new_rule_count": len(NEW_RULES),
        "rule_count": len(RULES227), "pilots": pilots,
        "retained_candidates": retained, "retained_candidate_count": len(retained),
        "masked_recovery": masks,
        "authority_policy": "search exposes constructions, missing inputs, and separators; manual mathematics alone changes authority",
        "automatic_promotions": 0,
    })
    by_name = {row["name"]: row for row in pilots}
    checks = {
        "twenty_nine_new_rules": len(NEW_RULES) == 29,
        "thirteen_nonempty_pilots": len(pilots) == 13 and all(row["candidate_count"] for row in pilots),
        "candidate_ids_unique": len({row["candidate_id"] for row in retained}) == len(retained),
        "source_candidate_keeps_missing_license": any("SourcePresentationLicense" in row["missing"] for row in by_name["harmonic-source"]["pareto"]),
        "Lie_candidate_keeps_measurability": any("MeasurableBoundaryData" in row["missing"] for row in by_name["Lie-globalization"]["pareto"]),
        "higher_Hodge_keeps_primitive_input": any("HigherCodimensionPrimitiveInput" in row["missing"] for row in by_name["higher-Hodge"]["pareto"]),
        "nonsplit_descent_keeps_cover_input": any("NonsplitVCoverDatum" in row["missing"] for row in by_name["nonsplit-descent"]["pareto"]),
        "at_least_three_masked_routes_recovered": sum(row["recovered"] for row in masks) >= 3,
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory227-search-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory227-search.json", result)
        write_json(ROOT / "theory227-search-computation-panel.json", panel)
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
