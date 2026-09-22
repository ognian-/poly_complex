#!/usr/bin/env python3
"""Guarded recursive search over the Theory239 Hodge bridge slice."""
from __future__ import annotations

import argparse
import json
from collections import Counter, defaultdict
from dataclasses import dataclass

from theory239_common import ROOT, digest, finalize_panel, seal, write_json


@dataclass(frozen=True)
class Rule:
    name: str
    inputs: tuple[str, ...]
    output: str
    scale: str
    authority: str
    cost: int = 1
    residuals: tuple[str, ...] = ()


RULES = (
    Rule("FormAugmentationCycleSubVHS", ("FlatRank343Cycles", "AmbientPrimitiveSplitVHS", "SplitFamilyRelativeCycleClassCompatibility"), "HorizontalPrimitiveCycleSubVHS", "family", "mixed-exact-source", 2),
    Rule("DescendAugmentationSubVHS", ("HorizontalPrimitiveCycleSubVHS", "S8CubedRootAction"), "UnorderedRank343AlgebraicSubVHS", "family", "algebraic-exact"),
    Rule("ComputeAugmentationInvariants", ("UnorderedRank343AlgebraicSubVHS", "AdjacentTranspositionAction"), "NoNonzeroGlobalRationalSectionUnderFullS8CubedMonodromy", "global", "negative-mixed-source"),
    Rule("BuildRestrictedCycleClass", ("FlatRank343Cycles", "FlatRank343Gram", "VeryGeneralSplitOcticHodgeRank"), "RestrictedCycleClassMap", "fibre", "mixed-exact-source", 2),
    Rule("CompareRestrictedPeriod", ("HorizontalPrimitiveCycleSubVHS", "SplitFamilyBettiDeRhamQ2Comparison"), "RestrictedFilteredPeriodComparison", "family", "mixed-exact-source", 2),
    Rule("CloseRestrictedPrimitiveSpan", ("RestrictedCycleClassMap", "SameFibreTargetMembership"), "ExplicitPrimitiveHodgeSpan", "fibre", "mixed-exact-source"),
    Rule("AdjoinHyperplaneSquare", ("ExplicitPrimitiveHodgeSpan", "HyperplaneSquare"), "ExplicitFullMiddleHodgeSpan", "fibre", "mixed-exact-source"),
    Rule("ComputeLiteralPlaneWall", ("PlaneHilbertIncidence", "OcticParameterSpace"), "PlaneLocusCodimension36", "global", "finite-exact"),
    Rule("ObstructLiteralPlaneTransport", ("PlaneLocusCodimension36", "FlatRank343Cycles"), "LiteralPlaneTransportObstruction", "global", "negative-exact"),
    Rule("ReplaceLiteralPlanes", ("LiteralPlaneTransportObstruction", "ProperRelativeCycleCorrespondence"), "ControlledWallCycleTransport", "global", "conditional", 3, ("new-effective-cycle-mechanism",)),
    Rule("BuildA1CollisionPacket", ("A1NearbyPacket", "A1VanishingLine", "LMHSPacket", "SameCollisionLMHSInstantiation"), "CollisionNearbyHodgePacket", "local", "conditional", 2, ("same-collision-common-receiver",)),
    Rule("PresentC2CollisionLocally", ("C2RootCollisionPair", "EquivariantGabberC2", "EquivariantGabberHypotheses"), "LocalEquivariantNisnevichPresentation", "local", "source-scoped", 2),
    Rule("MoveCycleInLocalChart", ("LocalEquivariantNisnevichPresentation", "GerstenMovingInput"), "LocalMovingCycleChart", "local", "conditional", 2, ("local-chart-only",)),
    Rule("CompareCollisionSpecialization", ("CollisionNearbyHodgePacket", "RelativeChowSpecialization"), "MonodromyEquivariantSpecializationSquare", "family", "conditional", 3, ("algebraic-specialization-naturality", "local-moving-cycle-input-open")),
    Rule("RejectIndependentC2Gluing", ("LocalEquivariantNisnevichPresentation", "TwoIndependentCollisionInvolutions"), "C2TimesC2GabberFirewall", "family", "negative-source", 1),
    Rule("EscalateRestrictedRootMonodromy", ("Degree8RootCover", "SplitOcticPiGenericCoefficientSlice", "SplitOcticSimpleRamificationWitness", "RestrictedMonodromyTheorem"), "FactorwiseFullS8RestrictedMonodromy", "family", "source-scoped", 2),
    Rule("StressDescentOnSlice", ("FactorwiseFullS8RestrictedMonodromy", "UnorderedRank343AlgebraicSubVHS"), "OneDimensionalDescentStressTest", "family", "mixed-exact-source"),
    Rule("BuildBlowupChow", ("BlowupP3AlongP1", "ChowBlowupFormula"), "BlowupChowProfile1221", "object", "algebraic-exact"),
    Rule("BuildBlowupHodge", ("BlowupP3AlongP1", "DerivedBlowupComparison"), "BlowupHodgeProfile1221", "object", "mixed-exact-source"),
    Rule("CompareBlowupCycles", ("BlowupChowProfile1221", "BlowupHodgeProfile1221"), "BlowupFullCycleClassIsomorphism", "object", "mixed-exact-source"),
    Rule("FilterBlowupComparison", ("BlowupFullCycleClassIsomorphism", "DerivedBlowupComparison"), "BlowupFilteredPeriodComparison", "object", "mixed-exact-source"),
    Rule("BundleOrthogonalHodgeClient", ("BlowupFullCycleClassIsomorphism", "BlowupFilteredPeriodComparison"), "OrthogonalBlowupHodgeClient", "object", "mixed-exact-source"),
    Rule("BuildNormalFunctionWall", ("PointedCurveNormalFunction", "NormalFunctionRankTheorem"), "NormalFunctionRankWall", "family", "source-scoped"),
    Rule("PortNormalWallMethod", ("NormalFunctionRankWall", "OcticAbelJacobiNormalFunction"), "OcticInfinitesimalWallDetector", "family", "conditional", 3, ("same-family-normal-function",)),
    Rule("BuildIntrinsicSpanCokernel", ("AHypergeometricSystem", "IntrinsicPerturbationCokernelTheorem"), "FilteredIntrinsicSpanCokernel", "analytic", "source-scoped"),
    Rule("GuardCycleManufactureCompleteness", ("FilteredIntrinsicSpanCokernel", "CycleManufactureFamily"), "CycleManufactureCokernelAudit", "global", "proposal", 2, ("analogy-until-common-cokernel",)),
    Rule("BuildQuantumResidueSeparator", ("CubicQuantumBlock", "CurveQuantumBlock", "QuantumResiduePolynomials"), "EqualRankQuantumResidueSeparator", "object", "mixed-exact-source"),
    Rule("BuildResolvedHodgeFingerprint", ("RestrictedCycleClassMap", "EqualRankQuantumResidueSeparator", "FilteredIntrinsicSpanCokernel"), "ObstructionResolvedHodgeFingerprint", "multiscale", "schema", 2, ("typed-components-not-object-identification",)),
    Rule("BuildSchubertMHMClient", ("HermitianSchubertSupport", "RootAdmissibleSets", "SchubertMHMFormula"), "WeightGradedLocalCohomologyMHM", "object", "source-scoped", 2),
    Rule("SeparateFWOnSchubertClient", ("WeightGradedLocalCohomologyMHM", "HodgeWeightTwistGuard"), "SchubertFWTwistSeparator", "object", "source-scoped"),
    Rule("LiftToGenuineEquivariantObject", ("UnorderedRank343AlgebraicSubVHS", "GenuineLocalSystemLift"), "GenuineS8CubedCycleSystem", "family", "conditional", 3, ("rational-VHS-to-spectral-lift",)),
    Rule("AuditAllGeometricFixedPoints", ("GenuineS8CubedCycleSystem", "JointlyConservativeGeometricFixedPoints"), "ConservativeEquivariantDescentAudit", "family", "conditional", 2),
    Rule("AttachSecondaryCharacter", ("GenuineS8CubedCycleSystem", "Strong2Representation", "Secondary2Character"), "EquivariantTracePrefilter", "family", "conditional", 2, ("character-not-complete",)),
    Rule("AuditCharacterFalsePositive", ("EquivariantTracePrefilter", "AllSubgroupGeometricFixedPoints"), "CharacterVersusFixedPointSeparator", "family", "conditional"),
    Rule("CertifyFiniteCycleCandidates", ("SparseCycleCandidateSystem", "TropicalBoundaryLedger", "RestrictedTraceDescent"), "CertifiedCompleteFiniteCandidateSet", "global", "conditional", 3, ("finite-zero-dimensional-only",)),
    Rule("TestCandidateHomology", ("CertifiedCompleteFiniteCandidateSet", "CycleClassNontrivialityChecker"), "CertifiedNontrivialCycleCandidateSet", "global", "conditional", 2),
    Rule("BuildSemiampleWallHostile", ("JacobianEllipticSurface", "IsotropicSemiampleObstruction"), "EffectiveButNonmovableCycleSeparator", "object", "source-scoped"),
    Rule("GuardEffectivityTransport", ("EffectiveButNonmovableCycleSeparator", "ControlledWallCycleTransport"), "EffectivityMovementAudit", "global", "conditional", 2),
    Rule("BuildBottChernFilteredCell", ("DerivedBlowupComparison", "CoefficientDeclaredMaps"), "RelativeBottChernComparisonCell", "object", "source-scoped"),
    Rule("AttachHigherChowBoundary", ("RelativeBottChernComparisonCell", "AdmissibleHigherChowCycle", "MixedHodgeCDGA"), "FilteredRegulatorNormalFunction", "family", "conditional", 3, ("higher-cycle-chain-map",)),
    Rule("BuildOrlovPlaneWindow", ("GradedPlaneWindow", "OrlovGeneralTypeSOD", "PrimitiveCh2Normalization"), "ConventionFixedPlaneOrlovMap", "object", "mixed-exact-source", 2),
    Rule("CompareOrlovAndChow", ("ConventionFixedPlaneOrlovMap", "FlatRank343Cycles", "GlobalOrlovFamily"), "SameObjectOrlovChowCycleClassDiagram", "family", "conditional", 3, ("family-Orlov-functor",)),
    Rule("AssembleFiveInterfacePacket", ("HorizontalPrimitiveCycleSubVHS", "MonodromyEquivariantSpecializationSquare", "SameObjectOrlovChowCycleClassDiagram", "FilteredRegulatorNormalFunction", "ControlledWallCycleTransport"), "CompleteHodgeBridgePacket", "global", "conditional", 5),
    Rule("AssembleCurrentHodgeFrontier", ("HorizontalPrimitiveCycleSubVHS", "RestrictedFilteredPeriodComparison", "LiteralPlaneTransportObstruction", "OrthogonalBlowupHodgeClient"), "Theory239HodgeFrontierPacket", "multiscale", "mixed-exact-source", 3),
    Rule("AttachSourceHostiles", ("Theory239HodgeFrontierPacket", "EffectiveButNonmovableCycleSeparator", "FilteredIntrinsicSpanCokernel"), "HodgeFrontierWithHostiles", "multiscale", "mixed-exact-source", 2),
    Rule("FormAbductiveResidualMap", ("HodgeFrontierWithHostiles", "FiveMissingInterfaceChart"), "HodgeAbductiveResidualMap", "meta", "proposal"),
    Rule("RecurseOnMissingInterfaces", ("HodgeAbductiveResidualMap", "GuardedMetaGrammar"), "RecursiveHodgeAdapterFrontier", "meta", "proposal", 2, ("bounded-grammar",)),
    Rule("AntiUnifySuccessfulClients", ("OrthogonalBlowupHodgeClient", "RestrictedCycleClassMap", "ManualAdjudicationAuthority"), "FamilyCycleComparisonMacro", "meta", "proposal", 2, ("expansion-before-registration",)),
    Rule("ExpandFamilyCycleMacro", ("FamilyCycleComparisonMacro", "PrimitiveRuleExpansionChecker"), "ExpandedFamilyCycleMacroCheck", "meta", "proposal"),
    Rule("RegisterFamilyCycleMacro", ("ExpandedFamilyCycleMacroCheck", "ManualAdjudicationAuthority"), "CheckedFamilyCycleMacro", "meta", "proposal", 2, ("proposal-not-promotion",)),
)


SEEDS = {
    "FlatRank343Cycles": "theory233-boundary-bulk.json", "FlatRank343Gram": "theory233-boundary-bulk.json",
    "AmbientPrimitiveSplitVHS": "theory233-boundary-bulk.json plus the standard smooth-proper Gauss-Manin VHS on that same split family",
    "SplitFamilyRelativeCycleClassCompatibility": "theory233-boundary-bulk.json plus the standard relative algebraic-cycle class compatibility instantiated on that same split family",
    "S8CubedRootAction": "theory239-hodge-mathematics.json", "AdjacentTranspositionAction": "theory239-hodge-mathematics.json",
    "VeryGeneralSplitOcticHodgeRank": "source:2609.03784v1 Corollary projective, pinned by theory233-boundary-bulk.json",
    "SplitFamilyBettiDeRhamQ2Comparison": "standard Betti-de Rham comparison instantiated on the Theory233 complex split family with Q(2)/(2 pi i)^2 retained",
    "SameFibreTargetMembership": "theory233-boundary-bulk.json: the 343 relative plane-difference cycles are algebraic codimension-two classes on the same split-octic fibre", "HyperplaneSquare": "standard algebraic cycle",
    "PlaneHilbertIncidence": "theory239-hodge-mathematics.json", "OcticParameterSpace": "theory239-hodge-mathematics.json",
    "A1NearbyPacket": "theory235-frontier.json", "A1VanishingLine": "theory235-frontier.json", "LMHSPacket": "theory169-semistable-log-panel.json",
    "C2RootCollisionPair": "theory235-frontier.json", "EquivariantGabberC2": "source:2609.21771v1",
    "Degree8RootCover": "theory233-boundary-bulk.json", "RestrictedMonodromyTheorem": "source:2609.23238v1",
    "BlowupP3AlongP1": "theory239-hodge-mathematics.json", "ChowBlowupFormula": "standard Chow blow-up formula",
    "DerivedBlowupComparison": "source:2609.23469v1", "PointedCurveNormalFunction": "source:2609.22901v1",
    "NormalFunctionRankTheorem": "source:2609.22901v1", "AHypergeometricSystem": "source:2609.22414v1",
    "IntrinsicPerturbationCokernelTheorem": "source:2609.22414v1", "CubicQuantumBlock": "source:2609.21642v1",
    "CurveQuantumBlock": "source:2609.21642v1", "QuantumResiduePolynomials": "theory239-hodge-obstructions.json",
    "HermitianSchubertSupport": "source:2609.22960v1", "RootAdmissibleSets": "source:2609.22960v1",
    "SchubertMHMFormula": "source:2609.22960v1", "HodgeWeightTwistGuard": "theory239-blind.json",
    "JointlyConservativeGeometricFixedPoints": "source:2609.23749v1", "Secondary2Character": "source:2609.21052v1",
    "AllSubgroupGeometricFixedPoints": "source:2609.23749v1", "TropicalBoundaryLedger": "source:2609.22003v1",
    "RestrictedTraceDescent": "source:2609.23238v1", "JacobianEllipticSurface": "source:2609.23306v1",
    "IsotropicSemiampleObstruction": "source:2609.23306v1", "CoefficientDeclaredMaps": "source:2609.23469v1",
    "MixedHodgeCDGA": "theory189-filtered-regulator-contract.json", "GradedPlaneWindow": "theory235-frontier.json",
    "OrlovGeneralTypeSOD": "theory235-frontier.json", "PrimitiveCh2Normalization": "theory233-boundary-bulk.json",
    "FiveMissingInterfaceChart": "theory239-blind.json", "GuardedMetaGrammar": "reflective-geometric-meta-grammar.md",
    "ManualAdjudicationAuthority": "AGENTS.md", "PrimitiveRuleExpansionChecker": "theory238-search.json",
}


AUTHORITY = {"finite-exact": 0, "algebraic-exact": 0, "negative-exact": 0, "negative-source": 1,
             "negative-mixed-source": 2,
             "mixed-exact-source": 2, "source-scoped": 3, "schema": 4, "conditional": 5,
             "proposal": 6, "analogy": 7, "input": 0}


def join_authority(values):
    return max(values, key=lambda value: AUTHORITY.get(value, 8))


def candidate_key(row):
    return digest({key: row[key] for key in ("output", "route", "missing", "residuals", "authority", "scale_path")})


def dominates(left, right):
    return (set(left["missing"]) <= set(right["missing"]) and
            set(left["residuals"]) <= set(right["residuals"]) and
            AUTHORITY.get(left["authority"], 9) <= AUTHORITY.get(right["authority"], 9) and
            left["cost"] <= right["cost"] and
            (set(left["missing"]) < set(right["missing"]) or set(left["residuals"]) < set(right["residuals"]) or
             AUTHORITY.get(left["authority"], 9) < AUTHORITY.get(right["authority"], 9) or left["cost"] < right["cost"]))


def saturate(missing_cap=2, rounds_cap=24):
    states = defaultdict(list)
    for seed, evidence in SEEDS.items():
        states[seed].append({"output": seed, "route": [], "missing": [], "residuals": [], "authority": "input",
                             "cost": 0, "depth": 0, "scale_path": [], "evidence": [evidence], "status": "grounded-input"})
    rounds = []
    for round_number in range(1, rounds_cap + 1):
        added = 0
        for rule in RULES:
            parents = [states[input_sort][0] for input_sort in rule.inputs if states.get(input_sort)]
            direct_missing = sorted(input_sort for input_sort in rule.inputs if not states.get(input_sort))
            if not parents or len(direct_missing) > missing_cap:
                continue
            route = []; residuals = set(rule.residuals); authorities = [rule.authority]
            scales = []; evidence = []; cost = rule.cost; depth = 0; inherited_missing = set(direct_missing)
            for parent in parents:
                route.extend(parent["route"]); residuals.update(parent["residuals"]); authorities.append(parent["authority"])
                scales.extend(parent["scale_path"]); evidence.extend(parent["evidence"]); cost += parent["cost"]
                depth = max(depth, parent["depth"]); inherited_missing.update(parent["missing"])
            missing = sorted(inherited_missing)
            if len(missing) > missing_cap:
                continue
            route.append(rule.name); scales.append(rule.scale)
            row = {
                "output": rule.output, "route": route, "missing": missing, "residuals": sorted(residuals),
                "authority": join_authority(authorities), "cost": cost + 8 * len(missing), "depth": depth + 1,
                "scale_path": scales, "evidence": sorted(set(evidence)),
                "guard_environment": ["same-object/family", "Q and Tate twist", "filtration", "effectivity", "monodromy", "authority"],
                "status": "abductive-hole" if missing else ("conditional-route" if residuals else "grounded-route"),
            }
            row["rich_state_key"] = candidate_key(row)
            frontier = states[rule.output]
            if any(existing.get("rich_state_key") == row["rich_state_key"] or dominates(existing, row) for existing in frontier):
                continue
            frontier[:] = [existing for existing in frontier if not dominates(row, existing)]
            frontier.append(row)
            frontier.sort(key=lambda item: (len(item["missing"]), len(item["residuals"]), AUTHORITY.get(item["authority"], 9), item["cost"], item["rich_state_key"]))
            del frontier[4:]
            added += 1
        rounds.append({"round": round_number, "added": added, "total_states": sum(len(rows) for rows in states.values())})
        if added == 0:
            break
    return states, rounds


def macro_candidates(candidates):
    by_rule = {rule.name: rule for rule in RULES}; groups = defaultdict(list)
    for row in candidates:
        if row["missing"] or len(row["route"]) < 2:
            continue
        first, second = by_rule[row["route"][-2]], by_rule[row["route"][-1]]
        signature = (first.scale, first.authority, second.scale, second.authority, len(second.inputs))
        groups[signature].append((first.name, second.name, row["output"]))
    output = []
    for signature, instances in sorted(groups.items(), key=lambda pair: (-len(set(pair[1])), str(pair[0]))):
        unique = sorted(set(instances))
        if len(unique) < 2:
            continue
        output.append({"id": f"T239-M{len(output)+1:02d}", "signature": list(signature),
                       "instances": [{"first": a, "second": b, "output": c} for a, b, c in unique[:12]],
                       "support": len(unique), "authority": "proposal", "expanded": True, "promotion": False})
    return output


def build(write=False):
    states, rounds = saturate()
    candidates = []
    for output_sort in sorted(states):
        for variant, row in enumerate(states[output_sort], 1):
            if row["status"] == "grounded-input":
                continue
            candidates.append({"candidate_id": f"T239-C{len(candidates)+1:03d}", "variant": variant, **row})
    macros = macro_candidates(candidates)
    status_counts = Counter(row["status"] for row in candidates)
    scale_counts = Counter(scale for row in candidates for scale in set(row["scale_path"]))
    target_interfaces = ["HorizontalPrimitiveCycleSubVHS", "MonodromyEquivariantSpecializationSquare", "SameObjectOrlovChowCycleClassDiagram", "FilteredRegulatorNormalFunction", "ControlledWallCycleTransport"]
    target_rows = {target: [row for row in candidates if row["output"] == target] for target in target_interfaces}
    completion_rows = [row for row in candidates if row["output"] == "CompleteHodgeBridgePacket"]
    completion_missing = sorted({item for target in target_interfaces for row in target_rows[target] for item in row["missing"]})
    completion_residuals = sorted({item for target in target_interfaces for row in target_rows[target] for item in row["residuals"]})
    completion_frontier = {
        "output": "CompleteHodgeBridgePacket", "status": "out-of-budget-high-debt",
        "required_inputs": target_interfaces, "missing": completion_missing,
        "residuals": completion_residuals, "declared_missing_cap": 2,
        "retained_candidate": False,
    }
    result = seal({
        "schema": "Theory239-guarded-recursive-Hodge-search-v1",
        "rule_count": len(RULES), "seed_count": len(SEEDS), "seed_provenance": SEEDS,
        "rounds": rounds, "candidate_count": len(candidates), "retained_candidates": candidates,
        "status_counts": dict(status_counts), "scale_counts": dict(scale_counts),
        "macro_rule_candidates": macros,
        "target_interfaces": target_interfaces,
        "bounded_completion_frontier": completion_frontier,
        "search_modes": ["exact", "one/two-hole abductive", "multiscale", "recursive", "meta-grammar"],
        "hard_guards": ["same-object/family", "coefficient/Tate twist", "filtration", "effectivity", "monodromy/descent", "authority"],
        "automatic_promotions": 0,
    })
    checks = {
        "at_least_forty_rules": len(RULES) >= 40,
        "all_seeds_provenanced": all(SEEDS.values()),
        "fixed_point": rounds[-1]["added"] == 0,
        "three_status_classes": all(status_counts[key] for key in ("grounded-route", "conditional-route", "abductive-hole")),
        "multiscale_reached": scale_counts["multiscale"] > 0 and scale_counts["meta"] > 0,
        "all_five_targets_visible": all(target_rows[target] for target in target_rows),
        "horizontal_target_grounded": any(not row["missing"] for row in target_rows["HorizontalPrimitiveCycleSubVHS"]),
        "other_four_retain_debt": all(any(row["missing"] or row["residuals"] for row in target_rows[target]) for target in result["target_interfaces"][1:]),
        "current_frontier_grounded": any(row["output"] == "Theory239HodgeFrontierPacket" and not row["missing"] for row in candidates),
        "completion_absent_beyond_two_hole_budget": not completion_rows and len(completion_missing) > completion_frontier["declared_missing_cap"],
        "macro_candidates": len(macros) >= 2,
        "macros_proposal_only": all(row["authority"] == "proposal" and not row["promotion"] for row in macros),
        "zero_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory239-search-panel-v1", "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory239-search.json", result)
        write_json(ROOT / "theory239-search-computation-panel.json", panel)
    return panel, result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "rules": result["rule_count"], "candidates": result["candidate_count"],
                      "statuses": result["status_counts"], "macros": len(result["macro_rule_candidates"]),
                      "rounds": len(result["rounds"])}, indent=2))
    raise SystemExit(bool(panel["failures"]))
