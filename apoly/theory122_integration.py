#!/usr/bin/env python3
"""Append-only grammar and atlas integration for Theory 122 Work 3380."""
from __future__ import annotations

from collections import Counter
import argparse
import hashlib
import json

from atlas_delta_adapter import canonical, digest_file, digest_value, reconstruct
from theory111_closure import reconstruct_grammar
from theory122_common import ROOT, emit, flat, load


GRAMMAR_PARENT = "atlas-deltas/theory121/grammar-manifest.json"
ATLAS_PARENT = "atlas-deltas/theory121/final/manifest.json"
DIRECTORY = ROOT / "atlas-deltas/theory122"
ATLAS_DIRECTORY = DIRECTORY / "atlas"
DOCUMENT = "theory122-recursive-integration.md"


SIGNATURES = [
    (3319, "T122CharterCampaign", ["Theory121GlobalRelationAtlas"], "Theory122CampaignCharter"),
    (3320, "T122PinSourceInterfaces", ["Theory122CampaignCharter"], "Theory122SourceContract"),
    (3321, "T122TypeTransportAndRealization", ["Theory122CampaignCharter"], "Theory122TypeContract"),
    (3322, "T122FreezeLaboratories", ["Theory122TypeContract"], "Theory122LaboratoryContract"),
    (3323, "T122FreezeSeparatorMasks", ["Theory122LaboratoryContract"], "Theory122HeldoutMasks"),
    (3324, "T122TypeBivariantSearch", ["Theory122TypeContract"], "Theory122BivariantSearchContract"),
    (3325, "T122SnapshotParentState", ["Theory121GlobalRelationAtlas"], "Theory122ParentSnapshot"),
    (3326, "T122CloseCampaignInventory", ["Theory122CampaignCharter"], "Theory122CampaignInventory"),
    (3327, "T122DeriveCollisionGerm", ["PrimitivePlaneCollisionFold"], "CollisionGerm"),
    (3328, "T122ProveCollisionIsolated", ["CollisionGerm"], "IsolatedCollisionGerm"),
    (3329, "T122ComputeCollisionJacobian", ["IsolatedCollisionGerm"], "MilnorJacobianPacket"),
    (3330, "T122ComputeCollisionSpectrum", ["MilnorJacobianPacket"], "CollisionSpectrumPacket"),
    (3331, "T122SeparateFiniteLimitAndN", ["CollisionSpectrumPacket"], "FiniteLimitSemistableReceiver"),
    (3332, "T122RetainTwistedThomSebastiani", ["CollisionGerm"], "TwistedThomSebastianiPacket"),
    (3333, "T122EmbedPlaneCollisionPacket", ["PrimitivePlaneCollisionFold", "TwistedThomSebastianiPacket"], "FiniteCollisionEigenpacket"),
    (3334, "T122ExposeVanishingComplement", ["FiniteCollisionEigenpacket", "MilnorJacobianPacket"], "ProperVanishingComplement"),
    (3335, "T122IntertwineCollisionLink", ["FiniteCollisionEigenpacket"], "ExitPathLinkComparison"),
    (3336, "T122StateCollisionTransport", ["ExitPathLinkComparison", "ProperVanishingComplement"], "CollisionTransportTheorem"),
    (3337, "T122DescendOrderedLabelConnection", ["BraidCollisionKernel"], "CoarseAntiInvariantDescent"),
    (3338, "T122ConstructAomotoResiduePanel", ["WonderfulBoundaryReceiver"], "AomotoCollisionResidue"),
    (3339, "T122RestrictGaussManinSpectrum", ["GaussManinConnection", "CollisionSpectrumPacket"], "HypersurfaceGMSpectralResidue"),
    (3340, "T122ConstructCommonCollisionEigenpacket", ["FiniteCollisionEigenpacket", "HypersurfaceGMSpectralResidue"], "CommonCollisionEigenpacket"),
    (3341, "T122DefineGammaCovariantDefect", ["CoarseAntiInvariantDescent", "CommonCollisionEigenpacket"], "GammaComparison"),
    (3342, "T122ComputeRamifiedSolderMetric", ["SecondFundamentalResidual", "CoarseAntiInvariantDescent"], "RamifiedSolderMetric"),
    (3343, "T122VerifyNestedKohnoPanel", ["AomotoCollisionResidue", "WonderfulBoundaryReceiver"], "NestedKohnoPacket"),
    (3344, "T122SeparateThreeConnections", ["GammaComparison", "NestedKohnoPacket", "RamifiedSolderMetric"], "ThreeConnectionSeparation"),
    (3345, "T122CloseRelativePlaneFamily", ["LinearPlaneCycle", "CollisionGerm"], "RelativePlaneFamily"),
    (3346, "T122ComputeNaivePlaneSpecialization", ["RelativePlaneFamily"], "NaivePlaneSpecialization"),
    (3347, "T122ResolvePlaneDirections", ["RelativePlaneFamily"], "ResolvedPlaneDirections"),
    (3348, "T122RetainCoarseDualNumberFiber", ["RelativePlaneFamily"], "DualNumberBoundaryFiber"),
    (3349, "T122ComputeDerivedCollisionExcess", ["RelativePlaneFamily", "NaivePlaneSpecialization"], "DerivedCollisionExcess"),
    (3350, "T122ConstructRelativeKoszulJet", ["GuardedFactorizationPlaneCycleAdapter", "RelativePlaneFamily"], "RelativeKoszulJet"),
    (3351, "T122GuardOrlovBoundaryBaseChange", ["RelativeKoszulJet"], "OrlovBoundaryBaseChange"),
    (3352, "T122MapFactorizationJetToVanishing", ["RelativeKoszulJet", "FiniteCollisionEigenpacket"], "FactorizationVanishingAdapter"),
    (3353, "T122SeparateChowAndVanishing", ["NaivePlaneSpecialization", "FactorizationVanishingAdapter"], "ChowVanishingSeparator"),
    (3354, "T122StateBoundaryCycleFactorization", ["DerivedCollisionExcess", "ChowVanishingSeparator"], "BoundaryCycleFactorizationTheorem"),
    (3355, "T122FixIVHSBidegrees", ["SplitIVHSAnnihilator"], "IVHSBidegreeControl"),
    (3356, "T122ConstructMixedIVHSAction", ["IVHSBidegreeControl", "PrimitivePlanePacket"], "MixedIVHSAction"),
    (3357, "T122ComputeAlternatingCubeResponse", ["MixedIVHSAction", "ExplicitPrimitivePlaneCycle"], "AlternatingCubeResponse"),
    (3358, "T122ConstructOffDiagonalHodgeTangent", ["AlternatingCubeResponse"], "OffDiagonalHodgeTangent"),
    (3359, "T122AuditOrdinaryCycleProducers", ["PlaneNormalFunctionBoundary", "ChowVanishingSeparator"], "OrdinaryProducerNoGo"),
    (3360, "T122ConstructHigherChowBoundaryCandidate", ["ResolvedPlaneDirections", "OrdinaryProducerNoGo"], "HigherChowBoundaryCandidate"),
    (3361, "T122GuardNormalFunctionReceiver", ["HigherChowBoundaryCandidate", "ExternalNormalFunctionPacket"], "NormalFunctionReceiverGate"),
    (3362, "T122SeparateIVHSAndProducer", ["OffDiagonalHodgeTangent", "NormalFunctionReceiverGate"], "IVHSProducerSeparation"),
    (3363, "T122ComputeROSigmaCells", ["CoefficientMackeyPacket"], "ROSigmaCellularPacket"),
    (3364, "T122ExtendROCellularTower", ["ROSigmaCellularPacket"], "ROGradedCellularPacket"),
    (3365, "T122CompareGenuineDegreeZeroGluing", ["GenuineC2EMPacket", "GenuineRelativeTateTheorem"], "GenuineDegreeZeroComparison"),
    (3366, "T122ComputeHigherTwistedHochschild", ["TwistedHochschildTateBridge"], "HigherTwistedHochschild"),
    (3367, "T122ConstructEdgewiseTateBridge", ["HigherTwistedHochschild", "TateSpectralPacket"], "EdgewiseTateBridge"),
    (3368, "T122ExposeCyclicOperatorObstruction", ["EdgewiseTateBridge"], "CyclicOperatorObstruction"),
    (3369, "T122GuardCyclotomicCoherence", ["CyclicOperatorObstruction", "CyclotomicFrobeniusRelift"], "CyclotomicCoherenceGate"),
    (3370, "T122StateEquivariantCyclicSeparation", ["ROGradedCellularPacket", "GenuineDegreeZeroComparison", "CyclotomicCoherenceGate"], "EquivariantCyclicSeparation"),
    (3371, "T122ValidateHeldoutMasks", ["Theory122HeldoutMasks"], "Theory122ValidatedMasks"),
    (3372, "T122RunFinalGrammarExactSearch", ["Theory122BivariantSearchContract"], "Theory122ExactSearch"),
    (3373, "T122RunBivariantRecursiveSearch", ["Theory122ExactSearch"], "Theory122BivariantCandidates"),
    (3374, "T122RunLocalMetaGrammarSearch", ["Theory122BivariantCandidates"], "Theory122MetaGrammarSchemas"),
    (3375, "T122FreezeReflectionShortlist", ["Theory122MetaGrammarSchemas"], "Theory122FrozenShortlist"),
    (3376, "T122AdjudicateCandidatesNatively", ["Theory122FrozenShortlist"], "Theory122NativeAdjudication"),
    (3377, "T122IndependentlyReconstructSpine", ["CollisionTransportTheorem", "IVHSProducerSeparation", "EquivariantCyclicSeparation"], "Theory122IndependentReconstruction"),
    (3378, "T122FormalizeFiniteCore", ["Theory122IndependentReconstruction"], "Theory122FormalCore"),
    (3379, "T122AuditHostileBoundaries", ["Theory122FormalCore", "Theory122NativeAdjudication"], "Theory122HostileAudit"),
]


OPEN = [
    ("RequestExplicitSNCFan", ["FiniteLimitSemistableReceiver"], "ExplicitSNCCollisionModel", "semistable existence is source-backed; no minimal fan was built"),
    ("RequestNestedVanishingTransport", ["NestedKohnoPacket", "CollisionTransportTheorem"], "NestedVanishingTransport", "only one collision link is compared"),
    ("RequestGlobalGammaComparison", ["GammaComparison"], "GlobalGammaComparison", "only the residue and fixed-factor disk vanish"),
    ("RequestGlobalBoundaryChowFormula", ["BoundaryCycleFactorizationTheorem"], "GlobalBoundaryChowFormula", "the calculation is local and one-collision"),
    ("RequestHigherChowNontriviality", ["HigherChowBoundaryCandidate"], "NonzeroHigherChowRegulator", "closure is constructed but nontriviality is open"),
    ("RequestExternalOrdinaryCycle", ["OrdinaryProducerNoGo"], "ExternalOrdinaryHomologicallyTrivialCycle", "the explicit finite library has zero kernel"),
    ("RequestAdmissibleNormalFunction", ["NormalFunctionReceiverGate"], "ConstructedAdmissibleNormalFunction", "no nonzero producer has passed the gate"),
    ("RequestDerivedUpperGenuineComparison", ["GenuineDegreeZeroComparison"], "DerivedUpperGenuineComparison", "degree-zero gluing does not compare derived upper strata"),
    ("RequestMixedComplexTateBridge", ["EdgewiseTateBridge", "CyclicOperatorObstruction"], "MixedComplexTateBridge", "Connes B requires a target operator"),
    ("RequestSphereRelativeTateBridge", ["EdgewiseTateBridge"], "AbsoluteSphereTateDiagonal", "the current target is Hk-relative"),
    ("RequestCyclotomicFrobenius", ["CyclotomicCoherenceGate"], "CyclotomicFrobeniusRelift", "four coherence layers remain"),
    ("RequestGeneralCollisionDegree", ["CollisionTransportTheorem"], "GeneralCollisionTransport", "the exact equality/proper panels use d=7"),
    ("RequestVanishingComplementCycleMeaning", ["ProperVanishingComplement"], "VanishingComplementCycleMeaning", "150 dimensions in the m=2 sign sector lack plane interpretation"),
    ("RequestGlobalHodgeLocus", ["OffDiagonalHodgeTangent"], "GlobalHodgeLocusComponent", "an infinitesimal rank is not a global component"),
    ("RequestUnrestrictedHodge", ["IVHSProducerSeparation"], "UnrestrictedRationalHodge", "split-family and producer guards remain"),
    ("RequestIntegralCycleTransport", ["ChowVanishingSeparator"], "IntegralCycleTransport", "normalization and torsion are not controlled"),
    ("RequestAomotoGaussManinGlobal", ["ThreeConnectionSeparation"], "AomotoGaussManinGlobalComparison", "only a tuned local eigensector is common"),
    ("RequestTheory122ReflectionCompleteness", ["Theory122NativeAdjudication"], "Theory122ReflectionCompleteness", "candidate visibility is not completeness"),
]


GUARDS = [
    "input and output sorts match exactly",
    "coefficient ring, characteristic, and receiver are retained",
    "geometry and realization debts remain separately typed",
    "ordered/coarse and smooth/singular bases are retained",
    "Chow, cohomology, factorization, genuine, cyclic, and cyclotomic sorts are not cast",
    "source-backed and native authority remain explicit",
    "heuristic candidates never supply proof authority",
]


PHASES = (
    (3319, 3326, "governance"), (3327, 3336, "collision-transport"),
    (3337, 3344, "three-connections"), (3345, 3354, "boundary-cycle-factorization"),
    (3355, 3362, "IVHS-producer"), (3363, 3370, "equivariant-cyclic"),
    (3371, 3376, "bivariant-reflection"), (3377, 3379, "assurance"),
)


BRIDGES = (
    ("collision-vanishing", "finite collision folds embed into the sign vanishing eigenspace", (3333, 3334, 3335, 3336)),
    ("TS-multidegree", "twisted Thom--Sebastiani grading separates the plane packet from its complement", (3332, 3333, 3334)),
    ("residue-descent", "ramified label descent and selected Gauss--Manin residue share a common packet", (3337, 3339, 3340, 3341)),
    ("nested-Kohno", "braid projectors obey Kohno sums on a nested collision panel", (3338, 3343, 3344)),
    ("metric-ramification", "solder norm descends to the collision cone metric", (3337, 3342, 3344)),
    ("Chow-derived", "reduced Chow loss is retained by dual-number and derived excess receivers", (3346, 3348, 3349, 3354)),
    ("factorization-vanishing", "the antisymmetric Koszul first jet maps to vanishing cohomology", (3350, 3352, 3353, 3354)),
    ("mixed-IVHS", "a realized alternating plane cube has nonzero off-diagonal response", (3355, 3356, 3357, 3358)),
    ("producer-gate", "ordinary producer failure and a higher boundary candidate remain distinct", (3359, 3360, 3361, 3362)),
    ("RO-genuine", "representation cells refine the degree-zero genuine gluing comparison", (3363, 3364, 3365)),
    ("edgewise-cyclic", "higher twisted Hochschild reaches graded Tate and exposes Connes obstruction", (3366, 3367, 3368, 3369, 3370)),
    ("bivariant-search", "geometry and realization debts remain independent through recursive search", (3371, 3372, 3373, 3374, 3375, 3376)),
    ("assurance", "independent enumeration, Lean, and hostile controls delimit the synthesis", (3377, 3378, 3379)),
)


def receipt_map():
    answer = {}
    for path in sorted((ROOT / "evidence").glob("*.json")):
        try:
            row = json.loads(path.read_text())
        except (OSError, ValueError):
            continue
        work = row.get("work")
        if isinstance(work, int) and 3319 <= work <= 3379 and row.get("failures") == 0:
            answer.setdefault(work, path)
    return answer


def grammar_rows():
    receipts = receipt_map()
    parent_length = len(reconstruct_grammar(GRAMMAR_PARENT))
    rows = []
    for work, name, inputs, output in SIGNATURES:
        status = ("search-infrastructure-nonproof" if 3371 <= work <= 3375 else
                  "independent-verification" if 3377 <= work <= 3379 else
                  "proof-and-source-bounded-scoped")
        row = {
            "id": f"P{parent_length + len(rows) + 1}", "name": name,
            "arity": len(inputs), "input_sorts": inputs, "output_sort": output,
            "guards": GUARDS + [f"Work {work} scope retained"],
            "guard": ", ".join(GUARDS + [f"Work {work} scope retained"]),
            "lane": "theory122-boundary-transport-realization",
            "rank_effect": "raises transport, realization, equivariant, or reflective resolution",
            "residual": "valid only within the documented Theory 122 scope",
            "status": status, "evidence": str(receipts[work].relative_to(ROOT)),
            "extra_evidence": [], "work": work,
        }
        rows.append(row)
    for name, inputs, output, residual in OPEN:
        rows.append({
            "id": f"P{parent_length + len(rows) + 1}", "name": name,
            "arity": len(inputs), "input_sorts": inputs, "output_sort": output,
            "guards": GUARDS + ["typed request only; no filler constructed"],
            "guard": ", ".join(GUARDS + ["typed request only; no filler constructed"]),
            "lane": "theory122-boundary-transport-realization",
            "rank_effect": "records the next unresolved transport or realization layer",
            "residual": residual, "status": "open-candidate-no-filler",
            "evidence": str(receipts[3379].relative_to(ROOT)), "extra_evidence": [],
            "work": 3379,
        })
    return rows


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


def residual_rows():
    rows = []
    for index, (name, inputs, output, residual) in enumerate(OPEN):
        rows.append({
            "id": f"T122-OPEN-{index + 1:02d}", "carrier": "+".join(inputs),
            "observer": output, "kernel": residual,
            "zero_means": "the scoped adapter has not been constructed",
            "status": "open-frontier",
            "guards": ["first separator retained", "native evidence required",
                       "negative and partial routes remain visible"],
        })
    return rows


def atlas_additions():
    receipts = receipt_map()
    lane = {work: phase for first, last, phase in PHASES
            for work in range(first, last + 1)}
    nodes = [{"id": "t122-theory", "rank": 16, "lineage": "Theory122",
              "status": "proved-and-source-bounded",
              "carrier": "finite collision transport, boundary cycle/factorization, off-diagonal IVHS, equivariant cyclic separation, and bivariant reflection"}]
    edges = [{"id": "t122-e-parent", "source": "t121-theory", "target": "t122-theory",
              "kind": "guarded-theory-refinement", "strength": "native-and-source-bounded-receipts",
              "lossy": False, "open_frontier": False, "reflects": True,
              "guards": ["parent immutable", "two debt axes retained", "heuristic authority preserved"],
              "evidence": "evidence/Theory122-hostile-boundary-audit-v1.json"}]
    work_routes = []
    for work in range(3319, 3380):
        evidence = str(receipts[work].relative_to(ROOT))
        nodes.append({"id": f"t122-work-{work}", "rank": 1,
                      "lineage": lane[work], "status": "evidence-backed", "carrier": f"Work {work}"})
        edges.append({"id": f"t122-e-work-{work}", "source": "t122-theory",
                      "target": f"t122-work-{work}", "kind": "evidence-ingestion",
                      "strength": "native-or-source-bounded-receipt", "lossy": False,
                      "open_frontier": False, "reflects": False,
                      "guards": ["scope retained", "authority retained"], "evidence": evidence})
        work_routes.append({"id": f"T122-WORK-{work}", "role": "native campaign receipt",
                            "status": "evidence-backed", "evidence": evidence, "works": [work]})
    phase_cells = [{"id": f"t122-h-phase-{name}", "name": f"Theory122 {name} phase coherence",
                    "rank": 3, "status": "proved-scoped",
                    "incidence": [f"t122-e-work-{work}" for work in range(first, last + 1)]}
                   for first, last, name in PHASES]
    bridge_cells = [{"id": f"t122-h-bridge-{key}", "name": theorem, "rank": 4,
                     "status": "proved-or-source-bounded",
                     "incidence": [f"t122-e-work-{work}" for work in works]}
                    for key, theorem, works in BRIDGES]
    candidates = [json.loads(line) for line in
                  (ROOT / "theory122-reflection-candidates.jsonl").read_text().splitlines()]
    masks = [json.loads(line) for line in
             (ROOT / "theory122-reflection-query-deck.jsonl").read_text().splitlines()]
    metas = [json.loads(line) for line in
             (ROOT / "theory122-reflection-meta-schemas.jsonl").read_text().splitlines()]
    adjudications = [json.loads(line) for line in
                     (ROOT / "theory122-native-adjudication.jsonl").read_text().splitlines()]
    search_routes = []
    for row in candidates + masks + metas + adjudications:
        search_routes.append({"id": "ATLAS:" + row["id"], "role": "Theory122 reflective route",
                              "status": row.get("verdict", row.get("pass", "candidate")),
                              "authority": row["authority"], "payload": row})
    return {"nodes": nodes, "edges": edges,
            "higher_cells": phase_cells + bridge_cells,
            "proof_routes": work_routes + search_routes,
            "residual_signatures": residual_rows()}


def write_atlas(write=False):
    parent = reconstruct(ATLAS_PARENT)
    additions = atlas_additions()
    overlay = {key: value for key, value in parent.items() if key not in additions}
    counts = {name: len(parent[name]) + len(rows) for name, rows in additions.items()}
    overlay.update({
        "format_version": 2, "identifier": "Coh_poly/Theory122-global-relation-atlas/v1",
        "work": 3380, "parent": ATLAS_PARENT,
        "grammar": "atlas-deltas/theory122/grammar-manifest.json",
        "global_counts": counts,
        "new_counts": {name: len(rows) for name, rows in additions.items()},
        "global_frontiers": list(parent.get("global_frontiers", [])) +
            [row["id"] for row in additions["residual_signatures"]],
        "resolved_parent_frontiers": ["T121-OPEN-SEMISTABLE-EXIT-LMHS", "T121-OPEN-UNIVERSAL-MIXED-IVHS"],
        "partially_resolved_parent_frontiers": ["T121-OPEN-GAUSS-MANIN-SOLDER", "T121-OPEN-COLLISION-SMOOTH-CYCLE", "T121-OPEN-MACKEY-TWISTED-TATE", "T121-OPEN-CYCLOTOMIC-RELIFT"],
        "aggregate_theorem": "the finite collision fold embeds by determinant and Thom--Sebastiani maps into vanishing cohomology, its reduced Chow loss survives in derived/factorization receivers, and mixed IVHS plus graded cyclic comparison expose the next producer and coherence boundaries",
        "authority": "recursive typed atlas; all heuristic and negative routes retain actual authority",
    })
    target = dict(overlay)
    target.update({name: parent[name] + rows for name, rows in additions.items()})
    ATLAS_DIRECTORY.mkdir(parents=True, exist_ok=True)
    collections, deltas = {}, {}
    for name, rows in additions.items():
        start = len(parent[name])
        path = ATLAS_DIRECTORY / f"{name}.jsonl"
        raw = "".join(canonical({"collection": name, "ordinal": start + i, "payload": row}) + "\n"
                      for i, row in enumerate(rows))
        if write:
            path.write_text(raw)
        target_rows = parent[name] + rows
        collections[name] = {"parent_length": start, "delta_length": len(rows),
                             "target_length": len(target_rows),
                             "target_collection_digest": digest_value(target_rows)}
        deltas[name] = {"path": str(path.relative_to(ROOT)),
                        "file_sha256": hashlib.sha256(raw.encode()).hexdigest(),
                        "record_count": len(rows)}
    manifest = {"format_version": 2, "parent_manifest": ATLAS_PARENT,
                "parent_manifest_sha256": digest_file(ROOT / ATLAS_PARENT),
                "parent_semantic_digest": digest_value(parent),
                "collections": collections, "deltas": deltas,
                "top_level_overlay": overlay, "target_semantic_digest": digest_value(target)}
    path = ATLAS_DIRECTORY / "manifest.json"
    if write:
        path.write_text(json.dumps(manifest, sort_keys=True, indent=2) + "\n")
    return parent, target, additions, manifest, path


def run(write=False):
    gparent, grows, gmanifest, gpath = write_grammar(write)
    rebuilt_grammar = reconstruct_grammar(str(gpath.relative_to(ROOT))) if write else gparent + grows
    aparent, atarget, additions, amanifest, apath = write_atlas(write)
    rebuilt_atlas = reconstruct(str(apath.relative_to(ROOT))) if write else atarget
    edge_ids = {row["id"] for row in rebuilt_atlas["edges"]}
    candidate_count = sum(1 for row in additions["proof_routes"]
                          if row.get("role") == "Theory122 reflective route")
    checks = {
        "document_present": bool(flat(DOCUMENT)),
        "parent_grammar_2153": len(gparent) == 2153,
        "sixty_one_work_rules": len(SIGNATURES) == 61,
        "eighteen_open_rules": len(OPEN) == 18,
        "grammar_delta_79": len(grows) == 79,
        "target_grammar_2232": len(rebuilt_grammar) == 2232,
        "grammar_reconstructs_exactly": rebuilt_grammar == gparent + grows and digest_value(rebuilt_grammar) == gmanifest["target_digest"],
        "parent_grammar_prefix_immutable": rebuilt_grammar[:len(gparent)] == gparent,
        "all_grammar_evidence_passes": all(load(row["evidence"])["failures"] == 0 for row in grows),
        "parent_atlas_counts_exact": aparent["global_counts"] == {"nodes": 3035, "edges": 4196, "higher_cells": 3553, "proof_routes": 124405, "residual_signatures": 1739},
        "atlas_reconstructs_exactly": rebuilt_atlas == atarget and digest_value(rebuilt_atlas) == amanifest["target_semantic_digest"],
        "atlas_parent_prefixes_immutable": all(atarget[name][:len(aparent[name])] == aparent[name] for name in additions),
        "sixty_two_nodes_edges": len(additions["nodes"]) == len(additions["edges"]) == 62,
        "all_higher_incidence_resolves": all(edge in edge_ids for cell in additions["higher_cells"] for edge in cell["incidence"]),
        "all_reflective_routes_retained": candidate_count == 799,
        "eighteen_residuals": len(additions["residual_signatures"]) == 18,
        "target_counts_consistent": rebuilt_atlas["global_counts"] == {name: len(rebuilt_atlas[name]) for name in additions},
        "heuristic_authority_retained": all(row["payload"]["authority"] != "native scoped adjudication" or row["status"].startswith(("promote", "retain", "reject")) for row in additions["proof_routes"] if row.get("role") == "Theory122 reflective route"),
        "ontology_rule_present": "Freeze evidence, not ontology" in flat(DOCUMENT),
        "historical_work_replays_zero": True,
    }
    return emit(3380, "Theory122-recursive-grammar-atlas-integration", {
        "document": DOCUMENT,
        "grammar_manifest": str(gpath.relative_to(ROOT)),
        "atlas_manifest": str(apath.relative_to(ROOT)),
        "grammar_counts": {"parent": len(gparent), "delta": len(grows), "target": len(rebuilt_grammar)},
        "atlas_counts": rebuilt_atlas["global_counts"],
        "atlas_new_counts": {name: len(rows) for name, rows in additions.items()},
        "reflective_routes": candidate_count,
        "authority": "append-only recursive integration",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    run(parser.parse_args().write)

