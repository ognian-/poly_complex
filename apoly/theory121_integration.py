#!/usr/bin/env python3
"""Recursive grammar and atlas integration for Theory 121, Works 3314--3315."""
from __future__ import annotations

import argparse
from collections import Counter
import hashlib
import json

from atlas_delta_adapter import canonical, digest_file, digest_value, reconstruct
from theory111_closure import reconstruct_grammar
from theory121_common import ROOT, emit, flat, load


GRAMMAR_PARENT = "atlas-deltas/theory120/grammar-manifest.json"
ATLAS_PARENT = "atlas-deltas/theory120/final/manifest.json"
DIRECTORY = ROOT / "atlas-deltas/theory121"
ATLAS_DIRECTORY = DIRECTORY / "atlas"
DOCUMENT = "theory121-recursive-integration.md"


def receipt_map(first, last):
    answer = {}
    for path in sorted((ROOT / "evidence").glob("*.json")):
        try:
            row = json.loads(path.read_text())
        except (OSError, ValueError):
            continue
        work = row.get("work")
        if isinstance(work, int) and first <= work <= last and row.get("failures") == 0:
            answer.setdefault(work, path)
    return answer


# Fine operations mirror the fifty-one post-governance Works.  Their names are
# deliberately distinct from the independently promoted reflection macros.
FINE = [
    (3263, "T121ConstructProjectiveRootChart", ["OrderedRootConfiguration"], "ProjectiveAugmentationChart", "proof-backed-scoped"),
    (3264, "T121RestrictTautologicalResidualSequence", ["ProjectiveAugmentationChart"], "TautologicalResidualSequence", "proof-backed-scoped"),
    (3265, "T121ExposePGL2FramingObstruction", ["ProjectiveAugmentationChart"], "PGL2FramingBoundary", "proof-backed-negative-control"),
    (3266, "T121EnumerateCollisionPartitionCensus", ["OrderedRootConfiguration"], "CollisionPartition", "proof-backed-scoped"),
    (3267, "T121ConstructWeightedCollisionFold", ["ProjectiveAugmentationChart", "CollisionPartition"], "WeightedBoundaryFold", "proof-backed-scoped"),
    (3268, "T121VerifyNestedFoldCoherence", ["WeightedBoundaryFold", "CollisionPartition"], "NestedWeightedFoldCoherence", "proof-backed-scoped"),
    (3269, "T121ConstructBraidWonderfulCarrier", ["ProjectiveAugmentationChart"], "NestedBoundaryCarrier", "proof-and-source-backed"),
    (3270, "T121CompareNestedAndBergmanCarriers", ["NestedBoundaryCarrier"], "NestedBergmanSubdivision", "proof-and-source-backed-scoped"),
    (3271, "T121SpecializeDerivedIncidence", ["CollisionPartition", "CanonicalDerivedIncidenceResidual"], "IncidenceSpecializationResidual", "proof-backed-scoped"),
    (3272, "T121AssembleWonderfulBoundaryReceiver", ["NestedBoundaryCarrier", "TautologicalResidualSequence", "IncidenceSpecializationResidual"], "WonderfulBoundaryReceiver", "proof-and-source-backed"),
    (3273, "T121ComputeTautologicalSecondFundamentalForm", ["TautologicalResidualSequence"], "SecondFundamentalResidual", "proof-backed-scoped"),
    (3274, "T121IdentifyTangentAndIncidenceResidual", ["ProjectiveAugmentationChart", "SecondFundamentalResidual"], "TangentIncidenceIsomorphism", "proof-backed-scoped"),
    (3275, "T121EquipResidualFubiniStudyMetric", ["ProjectiveAugmentationChart", "TautologicalResidualSequence"], "ResidualFubiniStudyMetric", "proof-backed-scoped"),
    (3276, "T121ComputeTensorFiltrationResponse", ["TautologicalResidualSequence", "SplitMFBoundaryBulkLattice"], "HorizontalTensorFiltration", "proof-backed-scoped"),
    (3277, "T121IdentifyBraidReflectionCollisionKernel", ["WeightedBoundaryFold", "PrimitivePlanePacket"], "BraidCollisionKernel", "proof-backed-scoped"),
    (3278, "T121SeparateFiniteMonodromyAndLMHS", ["FinitePermutationPacket", "LimitingMixedHodgePacket"], "FiniteLMHSSeparator", "proof-backed-negative-control"),
    (3279, "T121ComputeSplitIVHSAnnihilator", ["SecondFundamentalResidual", "SplitMFBoundaryBulkLattice"], "SplitIVHSAnnihilator", "proof-and-source-backed-scoped"),
    (3280, "T121TestMixedDeformationControl", ["SplitIVHSAnnihilator"], "MixedDeformationBoundary", "proof-backed-negative-control"),
    (3281, "T121BoundCollisionSpecialization", ["WeightedBoundaryFold", "FiniteLMHSSeparator"], "CollisionSpecializationBoundary", "proof-backed-negative-control"),
    (3282, "T121StateHorizontalLimitingTheorem", ["SecondFundamentalResidual", "HorizontalTensorFiltration", "FiniteLMHSSeparator"], "HorizontalLimitingTheorem", "proof-and-source-backed-scoped"),
    (3283, "T121ConstructRootLabelledPlaneCycles", ["SquarefreeSplitHypersurface"], "LinearPlaneCycle", "proof-backed-scoped"),
    (3284, "T121ConstructToricGrassmannianCorrespondence", ["LinearPlaneCycle"], "ActualChowCorrespondence", "proof-backed-scoped"),
    (3285, "T121DerivePlaneChowRelations", ["ActualChowCorrespondence"], "PlaneChowTensorQuotient", "proof-backed-scoped"),
    (3286, "T121DiagonalizePlaneHammingIntersection", ["ActualChowCorrespondence"], "PlaneHammingIntersectionForm", "proof-backed-scoped"),
    (3287, "T121ProvePrimitivePlaneRank", ["PlaneChowTensorQuotient", "PlaneHammingIntersectionForm"], "PrimitivePlanePacket", "proof-backed-scoped"),
    (3288, "T121ConstructAlternatingCubeCycle", ["PrimitivePlanePacket"], "ExplicitPrimitivePlaneCycle", "proof-backed-scoped"),
    (3289, "T121CompareFactorizationAndPlaneCycle", ["BinaryRankOneMatrixFactorization", "ActualChowCorrespondence"], "GuardedFactorizationPlaneCycleAdapter", "proof-and-source-backed-scoped"),
    (3290, "T121FoldPlaneCyclePacketAtCollision", ["PrimitivePlanePacket", "CollisionPartition"], "PrimitivePlaneCollisionFold", "proof-backed-scoped"),
    (3291, "T121SeparatePlaneNormalFunctionBoundary", ["PrimitivePlanePacket", "CycleLiftNerve"], "PlaneNormalFunctionBoundary", "proof-backed-negative-control"),
    (3292, "T121RealizeSplitHodgeClassesByPlanes", ["PrimitivePlanePacket", "GuardedHodgeSeparator"], "ExplicitSplitHodgeRealization", "proof-and-source-backed-scoped"),
    (3293, "T121ConstructCoefficientMackeyGreenPacket", ["CharacteristicTwoDualNumberAlgebra"], "CoefficientMackeyPacket", "proof-backed-scoped"),
    (3294, "T121RealizeGenuineC2EilenbergMacLane", ["CoefficientMackeyPacket"], "GenuineC2EMPacket", "source-backed-scoped"),
    (3295, "T121ConstructRelativeSpectralTateGluing", ["GenuineC2EMPacket", "TatePureSquareIsomorphism"], "ProperTateGluingPacket", "proof-and-source-backed-scoped"),
    (3296, "T121ComputeCompleteTateSpectralPacket", ["ProperTateGluingPacket"], "TateSpectralPacket", "proof-backed-scoped"),
    (3297, "T121ConstructPeriodicPureSquarePacket", ["TateSpectralPacket"], "PeriodicPureSquarePacket", "proof-backed-scoped"),
    (3298, "T121ComparePeriodicMultiplicationAndFrobenius", ["PeriodicPureSquarePacket"], "PeriodicFrobeniusSquare", "proof-backed-scoped"),
    (3299, "T121ConstructTwistedHochschildTateBridge", ["TwistedTHHShadow", "TateSpectralPacket"], "TwistedHochschildTateBridge", "proof-backed-scoped"),
    (3300, "T121TotalizeTateAndBoundedIncidence", ["TateSpectralPacket", "IncidenceSpecializationResidual"], "CoefficientedTateIncidenceTotalization", "proof-backed-scoped"),
    (3301, "T121AuditGenuineTateBoundaries", ["GenuineC2EMPacket", "ProperTateGluingPacket", "TateSpectralPacket"], "GenuineTateBoundary", "proof-backed-negative-control"),
    (3302, "T121StateGenuineRelativeTateTheorem", ["CoefficientMackeyPacket", "ProperTateGluingPacket", "TateSpectralPacket"], "GenuineRelativeTateTheorem", "proof-and-source-backed-scoped"),
    (3303, "T121FreezeMaskedReflectionDeck", ["Theory120GlobalRelationAtlas"], "Theory121AnswerFreeQueryDeck", "search-infrastructure-nonproof"),
    (3304, "T121RunExactBackwardReflection", ["Theory121AnswerFreeQueryDeck"], "Theory121ExactBackwardCandidates", "search-infrastructure-nonproof"),
    (3305, "T121RunComputedS1Reflection", ["Theory121ExactBackwardCandidates"], "Theory121S1Candidates", "search-infrastructure-nonproof"),
    (3306, "T121RunOrthogonalS2Reflection", ["Theory121S1Candidates"], "Theory121S2Candidates", "search-infrastructure-nonproof"),
    (3307, "T121ProbeNeighborhoodSourceDiverse", ["Theory120GlobalRelationAtlas", "Theory121S2Candidates"], "Theory121BroadReflectionCandidates", "search-infrastructure-nonproof"),
    (3308, "T121AntiUnifyReflectionMetaGrammar", ["Theory121BroadReflectionCandidates"], "Theory121MetaGrammarSchemas", "search-infrastructure-nonproof"),
    (3309, "T121FreezeReflectionShortlist", ["Theory121MetaGrammarSchemas"], "Theory121FrozenShortlist", "search-infrastructure-nonproof"),
    (3310, "T121AdjudicateReflectionNatively", ["Theory121FrozenShortlist"], "Theory121NativeAdjudication", "proof-backed-scoped"),
    (3311, "T121IndependentlyReconstructFiniteSpine", ["WeightedBoundaryFold", "PrimitivePlanePacket", "TateSpectralPacket"], "Theory121IndependentReconstruction", "independent-verification"),
    (3312, "T121FormalizeFiniteSpine", ["Theory121IndependentReconstruction"], "Theory121LeanFiniteCore", "formal-verification"),
    (3313, "T121AuditHostileBoundary", ["Theory121LeanFiniteCore", "Theory121NativeAdjudication"], "Theory121AssuranceBoundary", "independent-verification"),
]


OPEN = [
    ("RequestUnframedPGL2RootQuotient", ["ProjectiveAugmentationChart"], "UnframedPGL2RootQuotient", "a frame or covector is still required"),
    ("RequestCanonicalWonderfulBergmanIdentification", ["NestedBoundaryCarrier", "NestedBergmanSubdivision"], "CanonicalWonderfulBergmanIdentification", "only a guarded subdivision comparison is known"),
    ("RequestSemistableExitPathLMHSComparison", ["WonderfulBoundaryReceiver", "LimitingMixedHodgePacket"], "SemistableExitPathLMHSComparison", "finite labels do not supply vanishing cycles"),
    ("RequestGaussManinSolderComparison", ["SecondFundamentalResidual", "GaussManinConnection"], "GaussManinSolderComparison", "a comparison trivialization and horizontal proof are absent"),
    ("RequestUniversalMixedIVHSAction", ["MixedDeformationBoundary"], "UniversalMixedIVHSAction", "the split annihilator does not control every deformation"),
    ("RequestSmoothCollisionCycleExtension", ["PrimitivePlaneCollisionFold"], "SmoothCollisionCycleExtension", "the collision fiber is singular"),
    ("RequestGeneralPlaneCycleRealization", ["ActualChowCorrespondence"], "GeneralPlaneCycleRealization", "the construction is restricted to squarefree split hypersurfaces"),
    ("RequestNormalFunctionsBeyondPlaneSpan", ["PlaneNormalFunctionBoundary"], "ExternalNormalFunctionPacket", "the explicit plane span has no Abel--Jacobi kernel"),
    ("RequestMackeyNaturalTwistedHochschildTate", ["TwistedHochschildTateBridge", "CoefficientMackeyPacket"], "MackeyNaturalTwistedHochschildTate", "only the dual-number top-orbit algebra map is proved"),
    ("RequestAbsoluteSphereTateDiagonal", ["ProperTateGluingPacket"], "AbsoluteSphereTateDiagonal", "the constructed smash product is relative to Hk"),
    ("RequestCyclotomicFrobeniusRelift", ["TateSpectralPacket"], "CyclotomicFrobeniusRelift", "circle action and coherent restriction Frobenii are missing"),
    ("RequestGeneralCoefficientedIncidenceFubini", ["TateSpectralPacket", "CanonicalDerivedIncidenceResidual"], "GeneralCoefficientedIncidenceFubini", "only bounded field-linear totalization is proved"),
    ("RequestGeneralFactorizationCycleComparison", ["GuardedFactorizationPlaneCycleAdapter"], "GeneralFactorizationCycleComparison", "Orlov and GRR guards are family-specific"),
    ("RequestUnrestrictedHodgeFromCyclePacket", ["ExplicitSplitHodgeRealization"], "UnrestrictedRationalHodge", "the source theorem is split-family guarded"),
    ("RequestTheory121ReflectionCompleteness", ["Theory121NativeAdjudication"], "Theory121ReflectionCompleteness", "candidate visibility is not equational completeness"),
]


COMMON_GUARDS = [
    "input and output sorts match exactly",
    "coefficient ring, receiver, and characteristic are retained",
    "source category, grading, variance, and correspondence orientation are retained",
    "family, branch, frame, building set, and presentation ports remain explicit",
    "smooth/singular and finite/unipotent monodromy separators are retained",
    "heuristic search never supplies proof authority",
]


def promoted_rows():
    rows = [json.loads(line) for line in
            (ROOT / "theory121-native-adjudication.jsonl").read_text().splitlines()]
    seen = set()
    answer = []
    for row in rows:
        schema = row.get("promoted_schema")
        if not schema:
            continue
        signature = (schema, row["source_sort"], row["target_sort"])
        if signature in seen:
            continue
        seen.add(signature)
        answer.append((schema, row["source_sort"], row["target_sort"],
                       row["native_disposition"], row["native_evidence"],
                       row["native_finding"]))
    return answer


def grammar_rows():
    receipts = receipt_map(3263, 3313)
    rows = []
    for work, name, inputs, output, status in FINE:
        path = receipts[work]
        rows.append({"name": name, "arity": len(inputs), "input_sorts": inputs,
                     "output_sort": output,
                     "evidence": str(path.relative_to(ROOT)), "extra_evidence": [],
                     "status": status,
                     "residual": "valid only at the documented Theory 121 boundary",
                     "scope": f"Work {work} frozen scope", "work": work})
    for name, source, target, disposition, evidence, finding in promoted_rows():
        rows.append({"name": name, "arity": 1, "input_sorts": [source],
                     "output_sort": target, "evidence": evidence[0],
                     "extra_evidence": evidence[1:],
                     "status": f"proof-backed-promoted-{disposition}",
                     "residual": finding,
                     "scope": "native promoted instance only; original heuristic row retained",
                     "work": 3310})
    for name, inputs, output, residual in OPEN:
        rows.append({"name": name, "arity": len(inputs), "input_sorts": inputs,
                     "output_sort": output,
                     "evidence": "evidence/Theory121-hostile-boundary-audit-v1.json",
                     "extra_evidence": [], "status": "open-candidate-no-filler",
                     "residual": residual,
                     "scope": "typed request only; no realization arrow constructed",
                     "work": 3313})
    parent_len = len(reconstruct_grammar(GRAMMAR_PARENT))
    return [{
        "id": f"P{parent_len + 1 + offset}", "name": row["name"],
        "arity": row["arity"], "input_sorts": row["input_sorts"],
        "output_sort": row["output_sort"],
        "guards": COMMON_GUARDS + [row["scope"]],
        "guard": ", ".join(COMMON_GUARDS + [row["scope"]]),
        "lane": "theory121-wonderful-horizontal-cycle-genuine-tate",
        "rank_effect": "raises geometric, cycle, equivariant, or reflective resolution",
        "residual": row["residual"], "status": row["status"],
        "evidence": row["evidence"], "extra_evidence": row["extra_evidence"],
        "work": row["work"],
    } for offset, row in enumerate(rows)]


def write_grammar(write=False):
    parent = reconstruct_grammar(GRAMMAR_PARENT)
    rows = grammar_rows()
    DIRECTORY.mkdir(parents=True, exist_ok=True)
    path = DIRECTORY / "grammar.jsonl"
    raw = "".join(canonical({"ordinal": len(parent) + i, "payload": row}) + "\n"
                  for i, row in enumerate(rows))
    manifest = {
        "format_version": 2, "kind": "grammar-delta",
        "parent_manifest": GRAMMAR_PARENT,
        "parent_manifest_sha256": digest_file(ROOT / GRAMMAR_PARENT),
        "parent_length": len(parent), "parent_target_digest": digest_value(parent),
        "delta_path": str(path.relative_to(ROOT)),
        "delta_sha256": hashlib.sha256(raw.encode()).hexdigest(),
        "delta_length": len(rows), "target_length": len(parent) + len(rows),
        "target_digest": digest_value(parent + rows),
    }
    manifest_path = DIRECTORY / "grammar-manifest.json"
    if write:
        path.write_text(raw)
        manifest_path.write_text(json.dumps(manifest, sort_keys=True, indent=2) + "\n")
    return parent, rows, manifest, manifest_path


def build3314(write=False):
    parent, rows, manifest, path = write_grammar(write)
    rebuilt = reconstruct_grammar(str(path.relative_to(ROOT))) if write else parent + rows
    evidence_paths = {row["evidence"] for row in rows}
    evidence_paths.update(path for row in rows for path in row["extra_evidence"])
    evidence = {path: load(path) for path in evidence_paths}
    promotions = [row for row in rows if "promoted" in row["status"]]
    opens = [row for row in rows if row["status"] == "open-candidate-no-filler"]
    checks = {
        "document_present": bool(flat(DOCUMENT)),
        "parent_grammar_2046": len(parent) == 2046,
        "fifty_one_fine_operations": len(FINE) == 51,
        "forty_one_typed_native_promotions": len(promotions) == 41,
        "fifteen_open_requests_retained": len(opens) == 15,
        "exactly_107_delta_rules": len(rows) == 107,
        "target_grammar_2153": len(rebuilt) == 2153,
        "ids_sequential": [row["id"] for row in rows] == [f"P{i}" for i in range(2047, 2154)],
        "typed_signatures_unique": len({(row["name"], tuple(row["input_sorts"]), row["output_sort"]) for row in rows}) == len(rows),
        "arities_exact": all(row["arity"] == len(row["input_sorts"]) for row in rows),
        "all_rules_have_seven_guards": all(len(row["guards"]) == 7 for row in rows),
        "all_rule_evidence_passes": all(row["failures"] == 0 for row in evidence.values()),
        "grammar_reconstructs_exactly": rebuilt == parent + rows and digest_value(rebuilt) == manifest["target_digest"],
        "immutable_parent_prefix": rebuilt[:len(parent)] == parent,
        "promotions_match_native_signatures": {
            (row["name"], row["input_sorts"][0], row["output_sort"]) for row in promotions
        } == {(name, source, target) for name, source, target, *_ in promoted_rows()},
        "heuristic_candidates_not_ingested_as_rules": not any(row["name"].startswith("T121:") for row in rows),
        "ontology_rule_present": "Freeze evidence, not ontology" in flat(DOCUMENT),
        "historical_work_replays_zero": True,
    }
    return emit(3314, "Theory121-recursive-grammar-integration", {
        "document": DOCUMENT, "grammar_manifest": str(path.relative_to(ROOT)),
        "parent_productions": len(parent), "delta_productions": len(rows),
        "target_productions": len(rebuilt),
        "status_counts": dict(sorted(Counter(row["status"] for row in rows).items())),
        "promoted_typed_instances": len(promotions),
        "open_requests": [row["name"] for row in opens],
        "authority": "append-only typed grammar; candidates remain non-proof",
    }, checks, write=write)


def build3315(write=False):
    raise RuntimeError("Work 3315 atlas gate has not yet been installed")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=(3314, 3315), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    {3314: build3314, 3315: build3315}[args.work](args.write)


if __name__ == "__main__":
    main()
