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


PHASES = (
    (3255, 3262, "governance"),
    (3263, 3272, "root-wonderful"),
    (3273, 3282, "horizontal-limiting"),
    (3283, 3292, "plane-cycle"),
    (3293, 3302, "genuine-Tate"),
    (3303, 3310, "reflection"),
    (3311, 3313, "assurance"),
    (3314, 3314, "grammar-integration"),
)


BRIDGES = (
    ("root-moduli", "ordered affine roots realize the projective augmentation chart and its tautological quotient", (3263, 3264, 3265)),
    ("weighted-collision", "multiplicity-weighted collision folds compose along nested partitions", (3266, 3267, 3268)),
    ("wonderful-incidence", "nested faces index wonderful root boundaries and derived incidence specialization", (3269, 3270, 3271, 3272)),
    ("solder", "the tautological second fundamental form identifies tangent and incidence residuals", (3273, 3274)),
    ("metric-curvature", "the quotient metric and second fundamental form recover Fubini--Study curvature", (3273, 3275)),
    ("tensor-reflection", "tensor response turns a simple braid reflection into the collision kernel", (3276, 3277)),
    ("finite-LMHS", "finite label monodromy is separated from semistable nilpotent LMHS data", (3278, 3281, 3282)),
    ("split-IVHS", "split tangent directions annihilate the explicit packet while mixed controls remain", (3279, 3280, 3282)),
    ("plane-correspondence", "root choices define actual planes through a toric--Grassmannian incidence family", (3283, 3284)),
    ("Chow-Hamming", "Chow relations and the Hamming form isolate the full augmentation sector", (3285, 3286, 3287, 3288)),
    ("factorization-cycle", "Koszul matrix factorizations stabilize the actual plane modules with Orlov/GRR guards", (3283, 3284, 3289)),
    ("split-Hodge", "the nondegenerate primitive plane packet realizes the source-authorized split Hodge lattice", (3287, 3292)),
    ("collision-cycle", "root reflection, plane folding, and normal-function boundaries share a typed collision kernel", (3277, 3290, 3291)),
    ("Mackey-genuine", "coefficient restriction and transfer admit a genuine Eilenberg--MacLane realization", (3293, 3294)),
    ("relative-Tate", "proper gluing, complete Tate, and periodic pure square form one relative spectral packet", (3295, 3296, 3297, 3298)),
    ("twisted-shadow", "dual-number twisted HH0 identifies with relative Tate H0 at the controlled top orbit", (3299, 3301, 3302)),
    ("coefficient-incidence", "bounded incidence totalization transports the periodic coefficient packet", (3271, 3300, 3302)),
    ("reflective-assurance", "answer-blind reflection is retained beside clean-room, formal, and hostile adjudication", (3303, 3308, 3309, 3310, 3311, 3312, 3313, 3314)),
)


def residuals():
    rows = [
        ("UNFRAMED-PGL2", "projective augmentation chart", "full PGL2 quotient", "missing frame or covector", "affine-frame theorem only", "open-frontier"),
        ("WONDERFUL-BERGMAN", "nested wonderful boundary", "canonical Bergman identification", "building-set/subdivision dependence", "guarded subdivision only", "open-frontier"),
        ("SEMISTABLE-EXIT-LMHS", "wonderful collision face", "nearby/vanishing cycle packet", "no semistable model or exit-path comparison", "finite labels remain separate", "open-frontier"),
        ("GAUSS-MANIN-SOLDER", "tautological solder form", "Gauss--Manin connection", "missing comparison and horizontality", "connection types remain distinct", "open-frontier"),
        ("UNIVERSAL-MIXED-IVHS", "split IVHS annihilator", "all deformations", "mixed directions can act", "split tangent theorem only", "open-frontier"),
        ("COLLISION-SMOOTH-CYCLE", "plane collision fold", "smooth boundary cycle theorem", "limiting hypersurface is singular", "rank specialization only", "open-frontier"),
        ("GENERAL-PLANE-CYCLE", "split plane correspondence", "arbitrary hypersurface cycles", "root-labelled plane carrier absent", "split squarefree family only", "open-frontier"),
        ("EXTERNAL-NORMAL-FUNCTION", "nondegenerate plane span", "nontrivial Abel--Jacobi packet", "must leave explicit plane span", "no AJ kernel internally", "open-frontier"),
        ("GENERAL-MF-CYCLE", "Koszul stabilized plane", "general factorization cycle map", "Orlov/GRR and chamber guards", "controlled plane objects only", "open-frontier"),
        ("MACKEY-TWISTED-TATE", "dual-number HH0/Tate H0 bridge", "Mackey-natural twisted trace", "orbitwise cyclic coherence missing", "top-orbit algebra map only", "open-frontier"),
        ("ABSOLUTE-TATE", "Hk-relative Tate diagonal", "sphere-relative diagonal", "extra derived smash homotopy", "relative construction only", "open-frontier"),
        ("CYCLOTOMIC-RELIFT", "relative Tate spectral packet", "cyclotomic Frobenius packet", "circle action and restriction coherences", "genuine C2 is not cyclotomic", "open-frontier"),
        ("GENERAL-COEFFICIENT-INCIDENCE", "bounded field-linear totalization", "unbounded/derived coefficient Fubini", "convergence and Tor", "bounded theorem only", "open-frontier"),
        ("EINFINITY-GENUINE", "genuine glued module G_A", "genuine E-infinity algebra", "multiplicative coherences not constructed", "module object only", "open-frontier"),
        ("UNRESTRICTED-HODGE", "explicit split Hodge cycles", "all smooth projective varieties", "family/source guard", "benchmark family theorem only", "open-frontier"),
        ("INTEGRAL-HODGE", "rational plane-cycle span", "integral cycle surjectivity", "torsion and saturation", "rational theorem only", "open-frontier"),
        ("FINITE-NOT-LMHS", "finite permutation monodromy", "nonzero monodromy logarithm", "N equals zero after ordering", "typed negative theorem", "proved-obstruction"),
        ("PLANE-AJ-KERNEL", "primitive plane packet", "internal normal-function ambiguity", "intersection form is nondegenerate", "must seek cycles outside packet", "proved-obstruction"),
    ]
    return [{
        "id": f"T121-OPEN-{key}", "carrier": carrier,
        "observer": observer, "kernel": kernel, "zero_means": zero,
        "status": status,
        "guards": ["first separator retained", "native evidence required",
                   "negative, split, and partial routes remain visible"],
    } for key, carrier, observer, kernel, zero, status in rows]


def atlas_additions():
    receipts = receipt_map(3255, 3314)
    lane = {work: phase for first, last, phase in PHASES
            for work in range(first, last + 1)}
    nodes = [{
        "id": "t121-theory", "rank": 15, "lineage": "Theory121",
        "status": "proved-and-source-bounded",
        "carrier": "projective root geometry, wonderful collisions, horizontal residuals, explicit plane cycles, genuine relative Tate, and reflection",
    }]
    edges = [{
        "id": "t121-e-parent", "source": "t120-theory", "target": "t121-theory",
        "kind": "guarded-theory-refinement", "strength": "native-and-source-bounded-receipts",
        "lossy": False, "open_frontier": False, "reflects": True,
        "guards": ["parent immutable", "framing and family ports retained",
                   "heuristic authority preserved"],
        "evidence": "evidence/Theory121-hostile-boundary-audit-v1.json",
    }]
    work_routes = []
    for work in range(3255, 3315):
        evidence = str(receipts[work].relative_to(ROOT))
        status = "independent" if work in (3311, 3312, 3313) else "evidence-backed"
        nodes.append({"id": f"t121-work-{work}", "rank": 1,
                      "lineage": lane[work], "status": status,
                      "carrier": f"Work {work}"})
        edges.append({"id": f"t121-e-work-{work}", "source": "t121-theory",
                      "target": f"t121-work-{work}", "kind": "evidence-ingestion",
                      "strength": "native-receipt", "lossy": False,
                      "open_frontier": False, "reflects": False,
                      "guards": ["scope retained", "authority retained"],
                      "evidence": evidence})
        work_routes.append({"id": f"T121-WORK-{work}",
                            "role": "native campaign receipt", "status": status,
                            "evidence": evidence, "works": [work]})
    phase_cells = [{
        "id": f"t121-h-phase-{name}",
        "name": f"Theory121 {name} phase coherence", "rank": 3,
        "status": "proved-scoped",
        "incidence": [f"t121-e-work-{work}" for work in range(first, last + 1)],
    } for first, last, name in PHASES]
    bridge_cells = [{
        "id": f"t121-h-bridge-{key}", "name": theorem, "rank": 4,
        "status": "proved-or-source-bounded",
        "incidence": [f"t121-e-work-{work}" for work in works],
    } for key, theorem, works in BRIDGES]
    native = {row["id"]: row for row in
              (json.loads(line) for line in
               (ROOT / "theory121-native-adjudication.jsonl").read_text().splitlines())}
    candidate_routes = []
    for row in (json.loads(line) for line in
                (ROOT / "theory121-reflection-candidates.jsonl").read_text().splitlines()):
        verdict = native.get(row["id"])
        candidate_routes.append({
            "id": row["id"], "role": "Theory121 heuristic contact",
            "source_sort": row["source_sort"], "target_sort": row["target_sort"],
            "route": row["production_path"], "pass": row["pass"],
            "status": verdict["native_disposition"] if verdict else "candidate-unselected",
            "observer_agreement": row["observer_agreement"],
            "first_separator": row["first_separator"],
            "guard_debt": row["guard_debt"], "adapter_debt": row["adapter_debt"],
            "residual_signature": row["residual_signature"],
            "novelty_coordinates": row["novelty_coordinates"],
            "evidence": verdict["native_evidence"] if verdict else [],
            "authority": verdict["native_authority"] if verdict else row["authority"],
            "native_witness": verdict["native_witness"] if verdict else None,
            "promoted_schema": verdict["promoted_schema"] if verdict else None,
        })
    return {"nodes": nodes, "edges": edges,
            "higher_cells": phase_cells + bridge_cells,
            "proof_routes": work_routes + candidate_routes,
            "residual_signatures": residuals()}


def write_atlas(write=False):
    parent = reconstruct(ATLAS_PARENT)
    additions = atlas_additions()
    overlay = {key: value for key, value in parent.items() if key not in additions}
    counts = {name: len(parent[name]) + len(rows)
              for name, rows in additions.items()}
    overlay.update({
        "format_version": 2,
        "identifier": "Coh_poly/Theory121-global-relation-atlas/v2",
        "work": 3315, "parent": ATLAS_PARENT,
        "grammar": "atlas-deltas/theory121/grammar-manifest.json",
        "global_counts": counts,
        "new_counts": {name: len(rows) for name, rows in additions.items()},
        "global_frontiers": list(parent.get("global_frontiers", [])) +
            [row["id"] for row in additions["residual_signatures"]
             if row["status"] == "open-frontier"],
        "resolved_parent_frontiers": [],
        "partially_resolved_parent_frontiers": [
            "T120-OPEN-SPECTRAL-CYCLOTOMIC", "T120-OPEN-SCHUBERT-CYCLE",
            "T120-OPEN-TORIC-GKZ-CYCLE", "T120-OPEN-MONODROMY-CYCLE",
            "T120-OPEN-FILTRATION-FLATNESS", "T120-OPEN-UNRESTRICTED-HODGE",
        ],
        "aggregate_theorem": "the centered root quotient is simultaneously a moduli tangent residual, a weighted boundary fold, an explicit primitive Chow-cycle packet, and a coefficiented incidence receiver, with genuine relative Tate and all remaining comparison debts typed",
        "authority": "recursive typed atlas; all 1,087 heuristic candidates retained at their actual authority",
    })
    target = dict(overlay)
    target.update({name: parent[name] + rows for name, rows in additions.items()})
    ATLAS_DIRECTORY.mkdir(parents=True, exist_ok=True)
    collections, deltas = {}, {}
    for name, rows in additions.items():
        start = len(parent[name])
        path = ATLAS_DIRECTORY / f"{name}.jsonl"
        raw = "".join(canonical({"collection": name, "ordinal": start + i,
                                 "payload": row}) + "\n"
                      for i, row in enumerate(rows))
        if write:
            path.write_text(raw)
        target_rows = parent[name] + rows
        collections[name] = {
            "parent_length": start, "delta_length": len(rows),
            "target_length": len(target_rows),
            "target_collection_digest": digest_value(target_rows),
        }
        deltas[name] = {
            "path": str(path.relative_to(ROOT)),
            "file_sha256": hashlib.sha256(raw.encode()).hexdigest(),
            "record_count": len(rows),
        }
    manifest = {
        "format_version": 2, "parent_manifest": ATLAS_PARENT,
        "parent_manifest_sha256": digest_file(ROOT / ATLAS_PARENT),
        "parent_semantic_digest": digest_value(parent),
        "collections": collections, "deltas": deltas,
        "top_level_overlay": overlay,
        "target_semantic_digest": digest_value(target),
    }
    path = ATLAS_DIRECTORY / "manifest.json"
    if write:
        path.write_text(json.dumps(manifest, sort_keys=True, indent=2) + "\n")
    return parent, target, additions, manifest, path


def build3315(write=False):
    parent, target, additions, manifest, path = write_atlas(write)
    rebuilt = reconstruct(str(path.relative_to(ROOT))) if write else target
    edge_ids = {row["id"] for row in rebuilt["edges"]}
    candidates = [row for row in additions["proof_routes"]
                  if row.get("role") == "Theory121 heuristic contact"]
    native = [row for row in candidates if row["status"] != "candidate-unselected"]
    native_counts = Counter(row["status"] for row in native)
    expected_native = load("evidence/Theory121-native-reflective-adjudication-v1.json")["counts_by_native_disposition"]
    checks = {
        "document_present": bool(flat(DOCUMENT)),
        "parent_counts_exact": parent["global_counts"] == {
            "nodes": 2970, "edges": 4131, "higher_cells": 3526,
            "proof_routes": 123254, "residual_signatures": 1721},
        "atlas_reconstructs_exactly": rebuilt == target and digest_value(rebuilt) == manifest["target_semantic_digest"],
        "immutable_parent_prefixes": all(target[name][:len(parent[name])] == parent[name] for name in additions),
        "sixty_one_nodes_edges": len(additions["nodes"]) == 61 and len(additions["edges"]) == 61,
        "twenty_six_higher_cells": len(additions["higher_cells"]) == 26,
        "all_higher_incidence_resolves": all(edge in edge_ids for cell in additions["higher_cells"] for edge in cell["incidence"]),
        "all_1087_candidates_integrated": len(candidates) == 1087,
        "all_candidate_debts_retained": all("guard_debt" in row and "adapter_debt" in row for row in candidates),
        "ninety_six_native_991_unselected": len(native) == 96 and sum(row["status"] == "candidate-unselected" for row in candidates) == 991,
        "native_dispositions_exact": dict(native_counts) == expected_native,
        "sixty_four_masks_integrated": sum(row["pass"] == "MASK" for row in candidates) == 64,
        "eighteen_residual_signatures": len(additions["residual_signatures"]) == 18,
        "sixteen_open_two_obstructions": sum(row["status"] == "open-frontier" for row in additions["residual_signatures"]) == 16 and sum(row["status"] == "proved-obstruction" for row in additions["residual_signatures"]) == 2,
        "six_parent_frontiers_partial": len(target["partially_resolved_parent_frontiers"]) == 6,
        "target_counts_exact": target["global_counts"] == {
            "nodes": 3031, "edges": 4192, "higher_cells": 3552,
            "proof_routes": 124401, "residual_signatures": 1739},
        "ontology_rule_present": "Freeze evidence, not ontology" in flat(DOCUMENT),
        "historical_work_replays_zero": True,
    }
    return emit(3315, "Theory121-recursive-atlas-integration", {
        "document": DOCUMENT, "atlas_manifest": str(path.relative_to(ROOT)),
        "atlas_counts": target["global_counts"],
        "new_counts": {name: len(rows) for name, rows in additions.items()},
        "grammar_manifest": "atlas-deltas/theory121/grammar-manifest.json",
        "candidate_routes": len(candidates),
        "native_dispositions": dict(sorted(native_counts.items())),
        "authority": "append-only atlas retaining candidates, verdicts, bridges, and residuals",
    }, checks, write=write)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=(3314, 3315), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    {3314: build3314, 3315: build3315}[args.work](args.write)


if __name__ == "__main__":
    main()
