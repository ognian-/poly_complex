#!/usr/bin/env python3
"""Guarded multiscale search over the Theory240 Hodge wall slice.

The search deliberately distinguishes a constructed receiver from a discharged
interface.  Its output is an agenda for receiver-local adjudication, never a
proof or an atlas promotion.
"""
from __future__ import annotations

import argparse
import json
from collections import Counter, defaultdict
from dataclasses import dataclass

from theory240_common import ROOT, digest, finalize_panel, load, seal, write_json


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
    Rule("InstantiateWeightedCollision", ("SplitOcticCollision", "WeightedSmoothnessCheck"), "QuasiHomogeneousCollision", "local", "exact"),
    Rule("BuildDegree8Model", ("QuasiHomogeneousCollision", "MotivicPLTheorem"), "Degree8SemistableModel", "family", "mixed-source", 2),
    Rule("IdentifyFiniteLMHS", ("Degree8SemistableModel", "FiniteMonodromyLMHS", "MHMThomSebastiani"), "SameCollisionLMHSInstantiation", "family", "mixed-source", 2),
    Rule("SelectSignPacket", ("SameCollisionLMHSInstantiation", "Rank49CollisionKernel", "RationalDeckSignProjector"), "SelectedRank49LMHSPacket", "family", "mixed-source"),
    Rule("BuildPrelogSpecialization", ("Degree8SemistableModel", "PrelogSpecializationTheorem", "ExceptionalPlaneGramTheorem"), "RelativeChowSpecialization", "family", "mixed-source", 2),
    Rule("ConstructExceptionalPlanes", ("Degree8SemistableModel", "SplitBinaryRootLabels"), "ExceptionalPlaneCandidate", "component", "exact"),
    Rule("CancelDoubleLocus", ("ExceptionalPlaneCandidate", "DoubleLocusRestriction"), "PrelogCompatibleRank49Candidate", "component", "exact"),
    Rule("CompareExceptionalGram", ("PrelogCompatibleRank49Candidate", "Rank49VanishingGram", "ExceptionalPlaneGramTheorem"), "ExceptionalVanishingGramComparison", "component", "exact", 2),
    Rule("IdentifyExceptionalCycleClass", ("ExceptionalVanishingGramComparison", "SelectedRank49LMHSPacket", "SpecializationCycleClassCompatibility"), "SameReceiverExceptionalVanishingIdentification", "family", "mixed-source", 2),
    Rule("CompleteSpecializationSquare", ("RelativeChowSpecialization", "SameReceiverExceptionalVanishingIdentification"), "MonodromyEquivariantSpecializationSquare", "family", "mixed-source", 2, ("integral-saturation-open",)),
    Rule("ApplyInvariantCycles", ("SameCollisionLMHSInstantiation", "LocalInvariantCycleTheorem"), "CentralCohomologicalLift", "family", "source-scoped"),
    Rule("RejectAlgebraicityFromInvariantCycles", ("CentralCohomologicalLift", "AlgebraicityGuard"), "CohomologyChowSeparator", "family", "negative-exact"),
    Rule("TypeOrdinaryBoundary", ("HigherChowLocalization", "DegreeTwistGuard"), "CH3U1ToCH2Boundary", "family", "exact"),
    Rule("TypeWeightMinusOneGluing", ("DoubleLocusC", "HigherChowLocalization"), "CH2C1GluingInterface", "component", "source-scoped"),
    Rule("BuildExceptionalPrecycle", ("PrelogCompatibleRank49Candidate", "CH2C1GluingInterface", "ExplicitBlochFunctions"), "AdmissibleExceptionalHigherCycle", "component", "conditional", 3, ("face-properness", "tame-symbol-cancellation")),
    Rule("RecognizeAdmissibleHigherCycle", ("AdmissibleExceptionalHigherCycle", "ModulusAdmissibilityContract"), "AdmissibleHigherChowCycle", "family", "conditional", 2, ("wall-admissibility",)),
    Rule("ComputeHigherBoundary", ("AdmissibleExceptionalHigherCycle", "CH3U1ToCH2Boundary"), "Rank49HigherChowBoundary", "family", "conditional", 2),
    Rule("CompareRegulatorResidue", ("Rank49HigherChowBoundary", "SelectedRank49LMHSPacket"), "FilteredRank49RegulatorSquare", "family", "conditional", 3, ("regulator-nonvanishing",)),
    Rule("SeparateBoundaryAndCleanLimit", ("HigherChowLimitTheorem", "CH3U1ToCH2Boundary"), "BoundaryLimitBifurcation", "family", "negative-source"),
    Rule("CorrectBoundaryWithCompanion", ("BoundaryLimitBifurcation", "SingularityCancellingCompanion"), "CleanCorrectedHigherCycle", "family", "conditional", 3, ("companion-not-constructed",)),
    Rule("InstantiateRelativeLGSOD", ("SplitOcticTotalSpaceLG", "HiranoRelativeOrlov"), "RelativeTotalSpaceLGSOD", "categorical", "source-scoped", 2),
    Rule("RetainTwoBaseComplements", ("RelativeTotalSpaceLGSOD", "GeneralTypeDegreeGuard"), "GuardedRelativeOrlovPacket", "categorical", "mixed-source"),
    Rule("AttachRelativeMFChern", ("GuardedRelativeOrlovPacket", "WalkerRelativeChern"), "RelativeMFChernObserver", "categorical", "source-scoped", 2, ("ad-hoc-HH-target",)),
    Rule("CompareMFToClassicalCh2", ("RelativeMFChernObserver", "ClassicalCh2Comparison"), "GlobalOrlovFamily", "categorical", "conditional", 4, ("sheaf-side-projector", "classical-ch2-comparison")),
    Rule("RejectFixedFibreGlobalization", ("FixedFibreOrlovSOD", "FamilyBaseChangeGuard"), "FixedFibreOrlovFirewall", "categorical", "negative-source"),
    Rule("ComputePlaneWall", ("PlaneHilbertProfile", "OcticParameterProfile"), "LiteralPlaneWallCodimension36", "global", "exact"),
    Rule("SeparateDominanceAndNovelty", ("LiteralPlaneWallCodimension36", "AmbientLinearSectionProfile"), "DominanceNoveltySeparator", "global", "exact"),
    Rule("BuildKElevatorTemplate", ("KElevatorSource", "DegreeTwistGuard"), "OcticKElevatorTemplate", "global", "source-scoped", 2, ("dimension-shift",)),
    Rule("ReturnElevatedCycle", ("OcticKElevatorTemplate", "DegreeCorrectReturnCorrespondence"), "ProperRelativeCycleCorrespondence", "global", "conditional", 4, ("proper-return-not-constructed",)),
    Rule("SpreadGenericCorrespondence", ("GenericFibreCorrespondence", "VoisinSpreadLemma"), "OpenBaseRelativeCorrespondence", "global", "source-scoped", 2, ("collision-extension-open",)),
    Rule("ExtendAcrossCollision", ("OpenBaseRelativeCorrespondence", "PrelogCompatibleRank49Candidate"), "CollisionExtendedCorrespondence", "family", "conditional", 3, ("proper-closure", "double-stratum-compatibility")),
    Rule("CloseReturnAdapter", ("CollisionExtendedCorrespondence", "DegreeCorrectGysinMap"), "ProperRelativeCycleCorrespondence", "global", "conditional", 3, ("nonzero-primitive-image",)),
    Rule("BuildModulusGuard", ("CyclesWithModulus", "DiscriminantDivisor"), "ModulusAdmissibilityContract", "family", "source-scoped"),
    Rule("GuardHigherCycleAtWall", ("AdmissibleExceptionalHigherCycle", "ModulusAdmissibilityContract"), "WallAdmissibleHigherCycle", "family", "conditional", 2),
    Rule("SearchPersistentSupports", ("PersistentSupportTemplate", "OcticIncidenceCarrier"), "NonlinearReplacementSupport", "global", "proposal", 3, ("flat-support", "dimension-check")),
    Rule("BuildFiveInputPacket", ("SameCollisionLMHSInstantiation", "RelativeChowSpecialization", "GlobalOrlovFamily", "AdmissibleExceptionalHigherCycle", "ProperRelativeCycleCorrespondence"), "CompleteFiveInputPacket", "global", "conditional", 6),
    Rule("BuildCurrentFrontier", ("SelectedRank49LMHSPacket", "PrelogCompatibleRank49Candidate", "GuardedRelativeOrlovPacket", "BoundaryLimitBifurcation", "DominanceNoveltySeparator"), "Theory240HodgeFrontier", "multiscale", "mixed-source", 3),
    Rule("AttachExactResidualMap", ("Theory240HodgeFrontier", "FiveInputTypeChart"), "Theory240AbductiveResidualMap", "meta", "schema"),
    Rule("RecurseOnResiduals", ("Theory240AbductiveResidualMap", "GuardedMetaGrammar"), "RecursiveWallCompletionFrontier", "meta", "proposal", 2, ("bounded-grammar",)),
    Rule("AntiUnifyCollisionPaths", ("MonodromyEquivariantSpecializationSquare", "FilteredRank49RegulatorSquare", "ManualAdjudicationAuthority"), "CollisionComparisonMacro", "meta", "proposal", 2, ("expand-before-register",)),
    Rule("ExpandCollisionMacro", ("CollisionComparisonMacro", "PrimitiveRuleExpansionChecker"), "ExpandedCollisionMacroCheck", "meta", "proposal"),
    Rule("RegisterCollisionMacro", ("ExpandedCollisionMacroCheck", "ManualAdjudicationAuthority"), "CheckedCollisionMacro", "meta", "proposal", 2, ("proposal-not-promotion",)),
)


SEEDS = {
    "SplitOcticCollision": "theory240-collision-mathematics.json",
    "WeightedSmoothnessCheck": "theory240-semistable.json",
    "MotivicPLTheorem": "source:2510.12762v1",
    "FiniteMonodromyLMHS": "source:2306.13038v2",
    "MHMThomSebastiani": "source:2605.05782v1",
    "Rank49CollisionKernel": "theory240-collision-excess.json",
    "RationalDeckSignProjector": "theory240-semistable.json",
    "PrelogSpecializationTheorem": "source:1911.08930v3",
    "SplitBinaryRootLabels": "theory240-collision-mathematics.json",
    "DoubleLocusRestriction": "theory240-semistable.json",
    "Rank49VanishingGram": "theory240-collision-mathematics.json",
    "ExceptionalPlaneGramTheorem": "theory240-exceptional-gram.json",
    "SpecializationCycleClassCompatibility": "source:1704.04779v2",
    "LocalInvariantCycleTheorem": "source:2509.00984v1",
    "AlgebraicityGuard": "theory240-semistable.json",
    "HigherChowLocalization": "source:1704.04779v2",
    "DegreeTwistGuard": "theory240-enriched-boundary.json",
    "DoubleLocusC": "theory240-semistable.json",
    "HigherChowLimitTheorem": "source:1704.04779v2",
    "SplitOcticTotalSpaceLG": "theory240-collision-mathematics.json",
    "HiranoRelativeOrlov": "source:1602.04769v1",
    "GeneralTypeDegreeGuard": "source:math-0503632v3",
    "WalkerRelativeChern": "source:1404.0352v1",
    "FixedFibreOrlovSOD": "source:math-0503632v3",
    "FamilyBaseChangeGuard": "theory240-governance.json",
    "PlaneHilbertProfile": "theory240-wall-funnel.json",
    "OcticParameterProfile": "theory240-wall-funnel.json",
    "AmbientLinearSectionProfile": "theory240-wall-funnel.json",
    "KElevatorSource": "source:1704.04779v2",
    "VoisinSpreadLemma": "source:1403.3904v1",
    "CyclesWithModulus": "source:1412.0385v3",
    "DiscriminantDivisor": "theory240-wall-funnel.json",
    "PersistentSupportTemplate": "source:2604.02628v1",
    "FiveInputTypeChart": "theory240-governance.json",
    "GuardedMetaGrammar": "reflective-geometric-meta-grammar.md",
    "ManualAdjudicationAuthority": "AGENTS.md",
    "PrimitiveRuleExpansionChecker": "theory238-search.json",
}

AUTHORITY = {"exact": 0, "negative-exact": 0, "mixed-source": 2, "negative-source": 2,
             "source-scoped": 3, "schema": 4, "conditional": 5, "proposal": 6, "input": 0}


def joined(values):
    return max(values, key=lambda value: AUTHORITY.get(value, 9))


def key(row):
    return digest({k: row[k] for k in ("output", "route", "missing", "residuals", "authority", "scale_path")})


def dominates(left, right):
    return (set(left["missing"]) <= set(right["missing"]) and
            set(left["residuals"]) <= set(right["residuals"]) and
            AUTHORITY.get(left["authority"], 9) <= AUTHORITY.get(right["authority"], 9) and
            left["cost"] <= right["cost"] and
            (left["missing"] != right["missing"] or left["residuals"] != right["residuals"] or
             left["authority"] != right["authority"] or left["cost"] != right["cost"]))


def saturate(missing_cap=2, rounds_cap=24):
    states = defaultdict(list)
    for seed, evidence in SEEDS.items():
        states[seed].append({"output": seed, "route": [], "missing": [], "residuals": [],
                             "authority": "input", "cost": 0, "depth": 0, "scale_path": [],
                             "evidence": [evidence], "status": "grounded-input"})
    rounds = []
    for round_number in range(1, rounds_cap + 1):
        added = 0
        for rule in RULES:
            parents = [states[item][0] for item in rule.inputs if states.get(item)]
            direct_missing = [item for item in rule.inputs if not states.get(item)]
            if not parents or len(direct_missing) > missing_cap:
                continue
            route, evidence, scales, authorities = [], [], [], [rule.authority]
            residuals, missing = set(rule.residuals), set(direct_missing)
            cost, depth = rule.cost, 0
            for parent in parents:
                route += parent["route"]; evidence += parent["evidence"]; scales += parent["scale_path"]
                authorities.append(parent["authority"]); residuals.update(parent["residuals"])
                missing.update(parent["missing"]); cost += parent["cost"]; depth = max(depth, parent["depth"])
            if len(missing) > missing_cap:
                continue
            row = {"output": rule.output, "route": route + [rule.name], "missing": sorted(missing),
                   "residuals": sorted(residuals), "authority": joined(authorities),
                   "cost": cost + 8 * len(missing), "depth": depth + 1,
                   "scale_path": scales + [rule.scale], "evidence": sorted(set(evidence)),
                   "guards": ["same collision/family", "Q coefficients and Tate twist", "F/W/T/N",
                              "properness/effectivity", "authority and native realization"],
                   "status": "abductive-hole" if missing else ("conditional-route" if residuals else "grounded-route")}
            row["state_key"] = key(row)
            frontier = states[rule.output]
            if any(old.get("state_key") == row["state_key"] or dominates(old, row) for old in frontier):
                continue
            frontier[:] = [old for old in frontier if not dominates(row, old)]
            frontier.append(row)
            frontier.sort(key=lambda x: (len(x["missing"]), len(x["residuals"]), AUTHORITY.get(x["authority"], 9), x["cost"], x["state_key"]))
            del frontier[3:]
            added += 1
        rounds.append({"round": round_number, "added": added, "state_count": sum(map(len, states.values()))})
        if not added:
            break
    return states, rounds


def build(write=False):
    states, rounds = saturate()
    candidates = []
    for output in sorted(states):
        for variant, row in enumerate(states[output], 1):
            if row["status"] != "grounded-input":
                candidates.append({"candidate_id": f"T240-C{len(candidates)+1:03d}", "variant": variant, **row})
    targets = ["SameCollisionLMHSInstantiation", "RelativeChowSpecialization", "GlobalOrlovFamily",
               "AdmissibleHigherChowCycle", "ProperRelativeCycleCorrespondence"]
    target_rows = {target: [row for row in candidates if row["output"] == target] for target in targets}
    counts = Counter(row["status"] for row in candidates)
    scale_counts = Counter(scale for row in candidates for scale in set(row["scale_path"]))
    result = seal({
        "schema": "Theory240-guarded-multiscale-wall-search-v1",
        "rule_count": len(RULES), "seed_count": len(SEEDS), "seed_provenance": SEEDS,
        "rounds": rounds, "candidate_count": len(candidates), "retained_candidates": candidates,
        "status_counts": dict(counts), "scale_counts": dict(scale_counts), "target_interfaces": targets,
        "target_frontiers": {target: [{k: row[k] for k in ("candidate_id", "status", "missing", "residuals", "authority", "route")} for row in rows] for target, rows in target_rows.items()},
        "strongest_new_candidate": "the prelog-compatible rank-49 exceptional Q_plus-Q_minus packet on the native degree-eight semistable model",
        "search_modes": ["exact", "one/two-hole abductive", "multiscale", "recursive", "meta-grammar"],
        "automatic_promotions": 0,
    })
    checks = {
        "at_least_forty_rules": len(RULES) >= 40,
        "all_seeds_provenanced": all(SEEDS.values()),
        "fixed_point": rounds[-1]["added"] == 0,
        "all_statuses_present": all(counts[k] for k in ("grounded-route", "conditional-route", "abductive-hole")),
        "all_targets_visible": all(target_rows.values()),
        "same_collision_grounded": any(not row["missing"] and not row["residuals"] for row in target_rows[targets[0]]),
        "same_collision_and_selected_specialization_grounded": all(any(not row["missing"] and not row["residuals"] for row in target_rows[t]) for t in targets[:2]),
        "remaining_targets_guarded": all(any(row["missing"] or row["residuals"] for row in target_rows[t]) for t in targets[2:]),
        "multiscale_and_meta": scale_counts["multiscale"] > 0 and scale_counts["meta"] > 0,
        "zero_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory240-search-panel-v1", "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory240-search.json", result)
        write_json(ROOT / "theory240-search-computation-panel.json", panel)
        (ROOT / "theory240-search.md").write_text(
            "# Theory 240 guarded multiscale search\n\n"
            "The search reconstructs the same-collision LMHS receiver and exposes four still-guarded "
            "completion interfaces. Its strongest new construction shape is the explicit rank-49 "
            "exceptional-plane packet on the native semistable model. No route is promoted by search.\n"
        )
    return panel, result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "rules": result["rule_count"],
                      "candidates": result["candidate_count"], "statuses": result["status_counts"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))
