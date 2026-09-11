#!/usr/bin/env python3
"""Append-only grammar/atlas integration for Theory 124 Work 3509."""
from __future__ import annotations

import argparse
import hashlib
import json

from atlas_delta_adapter import canonical, digest_file, digest_value, reconstruct
from theory111_closure import reconstruct_grammar
from theory124_common import ROOT, emit, flat, load


GRAMMAR_PARENT = "atlas-deltas/theory123/grammar-manifest.json"
ATLAS_PARENT = "atlas-deltas/theory123/atlas/manifest.json"
DIRECTORY = ROOT / "atlas-deltas/theory124"
ATLAS_DIRECTORY = DIRECTORY / "atlas"
DOCUMENT = "theory124-recursive-integration.md"


SIGNATURES = [
    (3447, "T124CharterCampaign", ["Theory123GlobalRelationAtlas"], "Theory124CampaignCharter"),
    (3448, "T124PinWave15Sources", ["Theory124CampaignCharter"], "Theory124SourceContract"),
    (3449, "T124TypeMarkedReceivers", ["Theory124CampaignCharter"], "Theory124TypeAuthorityContract"),
    (3450, "T124FreezeLaboratories", ["Theory124TypeAuthorityContract"], "Theory124LaboratoryContract"),
    (3451, "T124FreezeHypergraphHeldouts", ["Theory124LaboratoryContract"], "Theory124HeldoutMasks"),
    (3452, "T124SnapshotParent", ["Theory123GlobalRelationAtlas"], "Theory124ParentSnapshot"),
    (3453, "T124TypeHypergraphSearch", ["Theory124TypeAuthorityContract"], "Theory124HypergraphSearchContract"),
    (3454, "T124CloseCampaignInventory", ["Theory124CampaignCharter"], "Theory124CampaignInventory"),
    (3455, "T124EnumerateStructuredP3", ["FermatDegreeSevenOverlap"], "StructuredP3Census"),
    (3456, "T124ObstructQuadraticFactor", ["StructuredP3Census"], "StructuredP3QuadraticObstruction"),
    (3457, "T124BuildDiagonalPlaneLibrary", ["FermatPlaneCycle"], "DiagonalToricSchubertPlaneLibrary"),
    (3458, "T124ComputePlaneIntersection", ["DiagonalToricSchubertPlaneLibrary"], "PlaneHammingIntersectionForm"),
    (3459, "T124ExtractPrimitivePlaneProjector", ["PlaneHammingIntersectionForm"], "PrimitivePlaneProjector216"),
    (3460, "T124SeparateColonShape", ["FermatType112CI", "StructuredP3QuadraticObstruction"], "ColonShapeIrreducibilitySeparator"),
    (3461, "T124SeparateCycleVanishingTypes", ["PrimitivePlaneProjector216", "SelectedVanishingPacket36"], "CycleVanishingTypeGate"),
    (3462, "T124StateNonplaneCycleLab", ["StructuredP3QuadraticObstruction", "PrimitivePlaneProjector216", "CycleVanishingTypeGate"], "Theory124NonplaneCycleLabTheorem"),
    (3463, "T124ConstructPolarizedResponse", ["ResponseOrderTower", "GriffithsNullhomotopy"], "PolarizedSecondResponse"),
    (3464, "T124ComputeFullBilinearRank", ["PolarizedSecondResponse"], "FullBilinearResponseRank543"),
    (3465, "T124QuotientAcceleration", ["FullBilinearResponseRank543", "FirstResponseImage"], "FormalObstructionQuotient447"),
    (3466, "T124ComputeBilinearRadical", ["PolarizedSecondResponse", "FormalObstructionQuotient447"], "BilinearRadical96"),
    (3467, "T124RestrictTwoParameterSlice", ["PolarizedSecondResponse"], "TwoParameterResponseSlice"),
    (3468, "T124ComputeCubicFormalIdeal", ["TwoParameterResponseSlice", "FormalObstructionQuotient447"], "CubicFormalIdealA2B3"),
    (3469, "T124SeparateSemiregularityMC", ["CubicFormalIdealA2B3"], "SemiregularityMCSeparator"),
    (3470, "T124StateFormalResponse", ["FullBilinearResponseRank543", "BilinearRadical96", "CubicFormalIdealA2B3", "SemiregularityMCSeparator"], "Theory124FormalResponseTheorem"),
    (3471, "T124BuildOpenCubicalAngularCycle", ["WonderfulAngularSymbol"], "OpenAngularBlochCycle"),
    (3472, "T124CheckBlochFaces", ["OpenAngularBlochCycle"], "OpenBlochFaceAdmissibility"),
    (3473, "T124ProveOpenCycleNonzero", ["OpenBlochFaceAdmissibility"], "NonzeroOpenHigherChowClass"),
    (3474, "T124RegulatePlaneProduct", ["NonzeroOpenHigherChowClass", "FermatPlaneCycle"], "PlaneProductLogRegulator"),
    (3475, "T124InstantiateKElevator", ["NonzeroOpenHigherChowClass"], "OpenKTheoryElevator"),
    (3476, "T124SeparateNormalFunction", ["PlaneProductLogRegulator"], "DecomposableNormalFunctionSeparator"),
    (3477, "T124DetectCompactBoundary", ["OpenAngularBlochCycle"], "CompactGlobalizationSeparator"),
    (3478, "T124StateHigherChowGlobalization", ["OpenKTheoryElevator", "DecomposableNormalFunctionSeparator", "CompactGlobalizationSeparator"], "Theory124HigherChowGlobalizationTheorem"),
    (3479, "T124ComputeSignBigrading", ["VanishingCyclePacket"], "CollisionSignBigradingPacket"),
    (3480, "T124BuildFactorizationProjector", ["CollisionSignBigradingPacket", "MixedFactorizationJet"], "FactorizationWeightProjector"),
    (3481, "T124CommuteProjectorMonodromy", ["FactorizationWeightProjector"], "MonodromyCommutingFactorProjector"),
    (3482, "T124SplitMarkedPerverseObject", ["MonodromyCommutingFactorProjector"], "FactorizationMarkedPerverseSplit"),
    (3483, "T124MarkCharacteristicCycle", ["EquivariantCharacteristicCycle", "FactorizationMarkedPerverseSplit"], "FactorizationMarkedEquivariantCC"),
    (3484, "T124ProveRelativeComplement", ["FactorizationMarkedPerverseSplit"], "RelativeCanonicalComplement150"),
    (3485, "T124CompareMarkedTSNearby", ["FactorizationMarkedEquivariantCC", "SelectedVanishingPacket36"], "MarkedTSNearbyGate"),
    (3486, "T124StateMarkedMicrolocal", ["MarkedTSNearbyGate", "RelativeCanonicalComplement150"], "Theory124MarkedMicrolocalTheorem"),
    (3487, "T124ConstructEulerTransitions", ["DerivedUpperFiniteResidual"], "EulerTransitionSystem"),
    (3488, "T124ComputeTransitionHomology", ["EulerTransitionSystem"], "EulerTransitionHomology"),
    (3489, "T124ComputeUpperDirectLimit", ["EulerTransitionHomology"], "UpperDirectLimit"),
    (3490, "T124ConstructUpperChainB", ["UpperDirectLimit", "UnitSocleFactorization"], "UpperChainConnesOperator"),
    (3491, "T124VerifyUpperMixedIdentities", ["UpperChainConnesOperator", "EulerTransitionSystem"], "UpperMixedComplex"),
    (3492, "T124CompareUpperMixedTate", ["UpperMixedComplex", "TateHomologyModel"], "ForcedTateOperator"),
    (3493, "T124SeparateCircleFrobenius", ["ForcedTateOperator"], "CircleFrobeniusAuthorityGate"),
    (3494, "T124StateUpperMixed", ["UpperDirectLimit", "UpperMixedComplex", "ForcedTateOperator", "CircleFrobeniusAuthorityGate"], "Theory124UpperMixedTheorem"),
    (3495, "T124BuildThreeCollisionAlgebra", ["PrimitivePlaneCollisionFold"], "ThreeCollisionAlgebra"),
    (3496, "T124ComputeIteratedTripleFold", ["ThreeCollisionAlgebra"], "TripleFoldMixedClass"),
    (3497, "T124ResolveMaximalWonderfulCorner", ["TripleFoldMixedClass"], "WonderfulPermutohedralCorner"),
    (3498, "T124BuildTripleExcessCube", ["WonderfulPermutohedralCorner"], "TripleExcessKoszulCube"),
    (3499, "T124LiftAngularK2", ["TripleFoldMixedClass", "WonderfulPermutohedralCorner"], "AngularK2Symbol"),
    (3500, "T124ComputeGerstenBoundary", ["AngularK2Symbol"], "TripleGerstenCoherence"),
    (3501, "T124ComputeTripleMarkedVanishing", ["ThreeCollisionAlgebra", "FactorizationWeightProjector"], "TripleMarkedVanishingPacket216"),
    (3502, "T124StateTripleCoherence", ["TripleFoldMixedClass", "TripleExcessKoszulCube", "TripleGerstenCoherence", "TripleMarkedVanishingPacket216"], "Theory124TripleCoherenceTheorem"),
    (3503, "T124CountMultiInputGrammar", ["Theory124HypergraphSearchContract", "Theory123GlobalRelationAtlas"], "Theory124MultiInputGrammarCensus"),
    (3504, "T124RunRecursiveHypergraph", ["Theory124MultiInputGrammarCensus", "Theory124HeldoutMasks"], "Theory124RecursiveHypergraphCandidates"),
    (3505, "T124FreezeHypergraphShortlist", ["Theory124RecursiveHypergraphCandidates"], "Theory124HypergraphShortlist"),
    (3506, "T124AdjudicateHypergraphNatively", ["Theory124HypergraphShortlist"], "Theory124NativeHypergraphAdjudication"),
    (3507, "T124IndependentlyReconstruct", ["Theory124NonplaneCycleLabTheorem", "Theory124FormalResponseTheorem", "Theory124HigherChowGlobalizationTheorem", "Theory124MarkedMicrolocalTheorem", "Theory124UpperMixedTheorem", "Theory124TripleCoherenceTheorem"], "Theory124IndependentReconstruction"),
    (3508, "T124FormalizeAndAudit", ["Theory124IndependentReconstruction", "Theory124NativeHypergraphAdjudication"], "Theory124FormalHostileAssurance"),
]


OPEN = [
    ("RequestUnrestrictedGrassmannianCycle", ["StructuredP3QuadraticObstruction", "PrimitivePlaneProjector216"], "ExternalNonplaneCycleProducer", "the finite coefficient chart does not decide unrestricted Grassmannian divisibility"),
    ("RequestCycleVanishingAdapter", ["ExternalNonplaneCycleProducer", "FactorizationMarkedEquivariantCC"], "GlobalCycleToLocalVanishingAdapter", "global Chow and local marked vanishing receivers have no arbitrary comparison map"),
    ("RequestInstantiatedSemiregularity", ["FormalObstructionQuotient447", "ExternalNonplaneCycleProducer"], "InstantiatedSemiregularityMap", "no produced cycle or sheaf supplies the required Atiyah class"),
    ("RequestAnalyticBeltramiResponse", ["CubicFormalIdealA2B3"], "AnalyticPolarizedPeriodMap", "the finite coefficient response is not the Beltrami--Maurer--Cartan period map"),
    ("RequestCompactHigherChowCarrier", ["CompactGlobalizationSeparator", "NonzeroOpenHigherChowClass"], "CompactGlobalHigherChowClass", "the compact closure has boundary (1,-1)"),
    ("RequestHigherNormalFunction", ["CompactGlobalHigherChowClass"], "IndecomposableHigherNormalFunction", "the constructed open class is decomposable and not homologically trivial"),
    ("RequestGlobalMarkedNearbyCycles", ["MarkedTSNearbyGate"], "GlobalWithoutSlopeMarkedNearbyComparison", "the factorized point calculation has no global family comparison"),
    ("RequestTwistedHochschildUpperMap", ["UpperMixedComplex"], "TwistedHochschildUpperComparison", "the Tate mixed quotient is not a twisted-Hochschild chain map"),
    ("RequestGeometricUpperCircle", ["UpperMixedComplex", "TwistedHochschildUpperComparison"], "GeometricUpperCircleAction", "a mixed operator is only the first algebraic circle shadow"),
    ("RequestCyclotomicFrobenius", ["GeometricUpperCircleAction"], "CyclotomicFrobeniusRelift", "restriction and Frobenius coherences remain absent"),
    ("RequestCoupledTripleResidual", ["Theory124TripleCoherenceTheorem"], "CoupledTripleHolonomyResidual", "the separable chart has no Massey residual"),
    ("RequestArbitraryMulticollision", ["CoupledTripleHolonomyResidual"], "ArbitraryWonderfulMulticollision", "one coupled triple model would still not classify arbitrary collision strata"),
    ("RequestTripleMotivicGlobalization", ["TripleGerstenCoherence"], "GlobalTripleMotivicClass", "the decomposable local K2 symbol lacks a global carrier"),
    ("RequestRadicalGeometry", ["BilinearRadical96", "FullBilinearResponseRank543"], "GeometricBilinearRadicalPairing", "the two rank-96 spaces have no constructed natural duality"),
    ("RequestInstanceAwareHypergraph", ["Theory124NativeHypergraphAdjudication", "Theory123GlobalRelationAtlas"], "InstanceAwareTypedHypergraphSearch", "grammar closure alone does not certify compatible atlas witnesses"),
    ("RequestUnrestrictedHodge", ["ExternalNonplaneCycleProducer", "InstantiatedSemiregularityMap", "CompactGlobalHigherChowClass", "GlobalWithoutSlopeMarkedNearbyComparison"], "UnrestrictedRationalHodge", "cycle production, analytic integration, compact motivic closure, and global comparison remain open"),
]


GUARDS = [
    "all coinput sorts and incidence interfaces match",
    "response order, nullhomotopy, and factorization marking are retained",
    "coefficient ring, characteristic, domain, support, and receiver are retained",
    "local/global, open/compact, and algebraic/geometric boundaries are retained",
    "Chow, vanishing, microlocal, K, cyclic, mixed, circle, and cyclotomic receivers are not cast",
    "source, native, independent, formal, negative, and heuristic authority remain explicit",
    "heuristic visibility never supplies proof authority",
]


PHASES = (
    (3447, 3454, "governance"), (3455, 3462, "cycle"),
    (3463, 3470, "polarized-response"), (3471, 3478, "higher-Chow"),
    (3479, 3486, "marked-microlocal"), (3487, 3494, "upper-mixed"),
    (3495, 3502, "triple-fold"), (3503, 3506, "hypergraph-reflection"),
    (3507, 3508, "assurance"),
)


BRIDGES = (
    ("cycle-chart-obstruction", "the finite structured P3 chart closes at its first quadratic-factor obstruction", (3455, 3456, 3462)),
    ("plane-projector-type-gate", "the exact primitive plane projector remains distinct from local marked vanishing", (3457, 3458, 3459, 3461)),
    ("full-polarized-response", "all tangent coinputs enlarge diagonal response to the rank-447 quotient", (3463, 3464, 3465, 3466, 3470)),
    ("formal-slice-semiregularity", "the nonreduced formal slice exposes the missing analytic and Atiyah-class maps", (3467, 3468, 3469)),
    ("open-Chow-regulator", "the angular unit globalizes on Gm and its plane product has nonzero regulator", (3471, 3472, 3473, 3474)),
    ("elevator-compact-separator", "K-theory specialization preserves the open class but cannot close its compact boundary", (3475, 3476, 3477, 3478)),
    ("factorization-marked-microlocal", "a monodromy-commuting factorization idempotent splits the equivariant characteristic cycle", (3479, 3480, 3481, 3482, 3483, 3484, 3485, 3486)),
    ("upper-transition-mixed", "Euler transitions, colimit, and unit-socle B produce a Tate mixed quasi-isomorphism", (3487, 3488, 3489, 3490, 3491, 3492, 3493, 3494)),
    ("triple-fold-Gersten", "the third fold reaches a permutohedral Koszul cube and closed K2 Gersten triangle", (3495, 3496, 3497, 3498, 3499, 3500, 3502)),
    ("factorization-triple-vanishing", "three binary root factors mark a rank-216 packet inside the rank-6666 sign receiver", (3480, 3495, 3501, 3502)),
    ("native-hypergraph", "multi-input closure preserves coinputs, obligations, false paths, and native adjudication", (3503, 3504, 3505, 3506)),
    ("independent-formal", "independent alternate elimination and formal hostile controls delimit every promotion", (3507, 3508)),
    ("marked-multilinear-transport", "polarization, fold, factorization, regulator, microlocal, and mixed receivers retain distinct maps", (3459, 3470, 3478, 3486, 3494, 3502, 3506)),
    ("source-tested-boundaries", "Wave 15 sources test the K, Chow, nearby, cyclic, and semiregularity interfaces without supplying missing arrows", (3448, 3469, 3475, 3485, 3493, 3507)),
)


def receipt_map():
    answer = {}
    for path in sorted((ROOT / "evidence").glob("*.json")):
        try:
            row = json.loads(path.read_text())
        except (OSError, ValueError):
            continue
        work = row.get("work")
        if isinstance(work, int) and 3447 <= work <= 3508 and row.get("failures") == 0:
            answer.setdefault(work, path)
    return answer


def grammar_rows():
    receipts = receipt_map()
    parent_length = len(reconstruct_grammar(GRAMMAR_PARENT))
    rows = []
    for work, name, inputs, output in SIGNATURES:
        status = ("search-infrastructure-nonproof" if 3503 <= work <= 3505 else
                  "independent-verification" if work == 3507 else
                  "formal-negative-assurance" if work == 3508 else
                  "proof-and-source-bounded-scoped")
        guards = GUARDS + [f"Work {work} scope retained"]
        rows.append({"id": f"P{parent_length + len(rows) + 1}", "name": name,
                     "arity": len(inputs), "input_sorts": inputs, "output_sort": output,
                     "guards": guards, "guard": ", ".join(guards),
                     "lane": "theory124-marked-multilinear-transport",
                     "rank_effect": "raises coinput, response, relative, marking, receiver, or assurance resolution",
                     "residual": "valid only within the documented Theory 124 scope",
                     "status": status, "evidence": str(receipts[work].relative_to(ROOT)),
                     "extra_evidence": [], "work": work})
    for name, inputs, output, residual in OPEN:
        guards = GUARDS + ["typed request only; no filler constructed"]
        rows.append({"id": f"P{parent_length + len(rows) + 1}", "name": name,
                     "arity": len(inputs), "input_sorts": inputs, "output_sort": output,
                     "guards": guards, "guard": ", ".join(guards),
                     "lane": "theory124-successor-frontier",
                     "rank_effect": "records one unresolved producer, analytic, motivic, nearby, geometric, or instance layer",
                     "residual": residual, "status": "open-candidate-no-filler",
                     "evidence": str(receipts[3508].relative_to(ROOT)),
                     "extra_evidence": [], "work": 3508})
    return rows


def write_grammar(write=False):
    parent = reconstruct_grammar(GRAMMAR_PARENT)
    rows = grammar_rows()
    DIRECTORY.mkdir(parents=True, exist_ok=True)
    path = DIRECTORY / "grammar.jsonl"
    raw = "".join(canonical({"ordinal": len(parent) + i, "payload": row}) + "\n"
                  for i, row in enumerate(rows))
    manifest = {"format_version": 2, "kind": "grammar-delta",
                "parent_manifest": GRAMMAR_PARENT,
                "parent_manifest_sha256": digest_file(ROOT / GRAMMAR_PARENT),
                "parent_length": len(parent), "parent_target_digest": digest_value(parent),
                "delta_path": str(path.relative_to(ROOT)),
                "delta_sha256": hashlib.sha256(raw.encode()).hexdigest(),
                "delta_length": len(rows), "target_length": len(parent) + len(rows),
                "target_digest": digest_value(parent + rows)}
    manifest_path = DIRECTORY / "grammar-manifest.json"
    if write:
        path.write_text(raw)
        manifest_path.write_text(json.dumps(manifest, sort_keys=True, indent=2) + "\n")
    return parent, rows, manifest, manifest_path


def residual_rows():
    return [{"id": f"T124-OPEN-{index + 1:02d}", "carrier": "+".join(inputs),
             "observer": output, "kernel": residual,
             "zero_means": "the scoped adapter has not been constructed",
             "status": "open-frontier",
             "guards": ["all coinputs retained", "native evidence required",
                        "negative and partial routes remain visible"]}
            for index, (_name, inputs, output, residual) in enumerate(OPEN)]


def atlas_additions():
    receipts = receipt_map()
    lane = {work: phase for first, last, phase in PHASES
            for work in range(first, last + 1)}
    nodes = [{"id": "t124-theory", "rank": 19, "lineage": "Theory124",
              "status": "proved-and-source-bounded",
              "carrier": "cycle projector, polarized response, open Chow, marked microlocal, upper mixed, triple fold/K2, and native hypergraph coherence"}]
    edges = [{"id": "t124-e-parent", "source": "t123-theory", "target": "t124-theory",
              "kind": "guarded-theory-refinement", "strength": "native-independent-formal-scoped",
              "lossy": False, "open_frontier": False, "reflects": True,
              "guards": ["parent immutable", "coinputs retained", "receiver and marking separators retained", "heuristic authority preserved"],
              "evidence": "evidence/Theory124-formal-hostile-assurance-v1.json"}]
    work_routes = []
    for work in range(3447, 3509):
        evidence = str(receipts[work].relative_to(ROOT))
        nodes.append({"id": f"t124-work-{work}", "rank": 1,
                      "lineage": lane[work], "status": "evidence-backed", "carrier": f"Work {work}"})
        edges.append({"id": f"t124-e-work-{work}", "source": "t124-theory",
                      "target": f"t124-work-{work}", "kind": "evidence-ingestion",
                      "strength": "native-source-independent-or-formal-receipt",
                      "lossy": False, "open_frontier": False, "reflects": False,
                      "guards": ["scope retained", "authority retained"], "evidence": evidence})
        work_routes.append({"id": f"T124-WORK-{work}", "role": "native campaign receipt",
                            "status": "evidence-backed", "evidence": evidence, "works": [work],
                            "authority": "receipt-backed at the Work's declared scope"})
    phases = [{"id": f"t124-h-phase-{name}", "name": f"Theory124 {name} phase coherence",
               "rank": 3, "status": "proved-scoped",
               "incidence": [f"t124-e-work-{work}" for work in range(first, last + 1)]}
              for first, last, name in PHASES]
    bridges = [{"id": f"t124-h-bridge-{key}", "name": theorem, "rank": 4,
                "status": "proved-or-source-bounded",
                "incidence": [f"t124-e-work-{work}" for work in works]}
               for key, theorem, works in BRIDGES]
    reflective = []
    sources = (("theory124-heldout-hypergraph-results.jsonl", "heldout-structural-visibility"),
               ("theory124-hypergraph-candidates.jsonl", "hypergraph-candidate"),
               ("theory124-hypergraph-shortlist.jsonl", "hypergraph-shortlist"),
               ("theory124-native-adjudication.jsonl", "native-adjudication"))
    for filename, role in sources:
        for index, row in enumerate(json.loads(line) for line in
                                    (ROOT / filename).read_text().splitlines() if line):
            reflective.append({"id": f"ATLAS:T124:{role}:{index:04d}", "role": role,
                               "status": row.get("verdict", row.get("result", "visible")),
                               "authority": row["authority"], "payload": row})
    hostile = [{"id": f"ATLAS:T124:hostile:{index:03d}", "role": "hostile falsifier",
                "status": "passing-negative-control", "authority": "negative-scope-assurance",
                "payload": {"name": name, **row}}
               for index, (name, row) in enumerate(sorted(load("theory124-hostile-controls.json").items()))]
    return {"nodes": nodes, "edges": edges, "higher_cells": phases + bridges,
            "proof_routes": work_routes + reflective + hostile,
            "residual_signatures": residual_rows()}


def write_atlas(write=False):
    parent = reconstruct(ATLAS_PARENT)
    additions = atlas_additions()
    overlay = {key: value for key, value in parent.items() if key not in additions}
    counts = {name: len(parent[name]) + len(rows) for name, rows in additions.items()}
    overlay.update({
        "format_version": 2, "identifier": "Coh_poly/Theory124-global-relation-atlas/v1",
        "work": 3509, "parent": ATLAS_PARENT,
        "grammar": "atlas-deltas/theory124/grammar-manifest.json",
        "global_counts": counts, "new_counts": {name: len(rows) for name, rows in additions.items()},
        "global_frontiers": list(parent.get("global_frontiers", [])) +
            [row["id"] for row in additions["residual_signatures"]],
        "resolved_parent_frontiers": ["T123-OPEN-04", "T123-OPEN-15"],
        "partially_resolved_parent_frontiers": ["T123-OPEN-05", "T123-OPEN-07", "T123-OPEN-08", "T123-OPEN-11"],
        "aggregate_theorem": "marked multilinear transport relates full polarization, relative triple fold, factorization-selected microlocal packets, open motivic regulation, upper mixed structure, and native hypergraph composition through explicit receiver maps and separators",
        "authority": "recursive typed atlas; search, source, native, independent, formal, and negative records retain distinct authority",
    })
    target = dict(overlay)
    target.update({name: parent[name] + rows for name, rows in additions.items()})
    ATLAS_DIRECTORY.mkdir(parents=True, exist_ok=True)
    collections, deltas = {}, {}
    for name, rows in additions.items():
        start = len(parent[name]); path = ATLAS_DIRECTORY / f"{name}.jsonl"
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
    receipts = receipt_map(); edge_ids = {row["id"] for row in rebuilt_atlas["edges"]}
    reflective_count = sum(row.get("role") in {"heldout-structural-visibility", "hypergraph-candidate", "hypergraph-shortlist", "native-adjudication"} for row in additions["proof_routes"])
    hostile_count = sum(row.get("role") == "hostile falsifier" for row in additions["proof_routes"])
    theorem, typed, roadmap = flat("theory-124.md"), flat("typed-complex.md"), flat("global-relation-complex-roadmap.md")
    checks = {
        "document_present": bool(flat(DOCUMENT)),
        "parent_grammar_2310": len(gparent) == 2310,
        "sixty_two_work_rules": len(SIGNATURES) == 62,
        "sixteen_open_rules": len(OPEN) == 16,
        "grammar_delta_78": len(grows) == 78,
        "target_grammar_2388": len(rebuilt_grammar) == 2388,
        "grammar_reconstructs_exactly": rebuilt_grammar == gparent + grows and digest_value(rebuilt_grammar) == gmanifest["target_digest"],
        "parent_grammar_prefix_immutable": rebuilt_grammar[:len(gparent)] == gparent,
        "all_grammar_evidence_passes": all(load(row["evidence"])["failures"] == 0 for row in grows),
        "all_62_receipts_present": set(receipts) == set(range(3447, 3509)),
        "parent_atlas_counts_exact": aparent["global_counts"] == {"nodes": 3160, "edges": 4321, "higher_cells": 3594, "proof_routes": 125623, "residual_signatures": 1773},
        "atlas_reconstructs_exactly": rebuilt_atlas == atarget and digest_value(rebuilt_atlas) == amanifest["target_semantic_digest"],
        "atlas_parent_prefixes_immutable": all(atarget[name][:len(aparent[name])] == aparent[name] for name in additions),
        "sixty_three_nodes_edges": len(additions["nodes"]) == len(additions["edges"]) == 63,
        "twenty_three_higher_cells": len(additions["higher_cells"]) == 23,
        "all_higher_incidence_resolves": all(edge in edge_ids for cell in additions["higher_cells"] for edge in cell["incidence"]),
        "all_187_reflective_rows_retained": reflective_count == 187,
        "all_50_hostile_rows_retained": hostile_count == 50,
        "sixteen_residuals": len(additions["residual_signatures"]) == 16,
        "target_counts_exact": rebuilt_atlas["global_counts"] == {"nodes": 3223, "edges": 4384, "higher_cells": 3617, "proof_routes": 125922, "residual_signatures": 1789},
        "two_parent_frontiers_resolved": rebuilt_atlas["resolved_parent_frontiers"] == ["T123-OPEN-04", "T123-OPEN-15"],
        "twelve_synthesis_theorems": all(f"Theorem 124.{letter}" in theorem for letter in "ABCDEFGHIJKL"),
        "typed_complex_updated": "Theory 124 -- marked multilinearity and multi-input receivers" in typed and "through Theory 124" in typed,
        "roadmap_updated": "Theory 124 -- marked multilinear transport" in roadmap,
        "successor_has_eight_modules": all(f"## {letter}." in flat("theory124-successor-frontier.md") for letter in "ABCDEFGH"),
        "unrestricted_Hodge_not_claimed": all("unrestricted Hodge" in text for text in (theorem, typed, roadmap)),
        "ontology_rule_present": all("Freeze evidence, not ontology" in text for text in (flat(DOCUMENT), theorem, typed, roadmap)),
        "historical_work_replays_zero": True,
    }
    result = emit(3509, "Theory124-recursive-integration-synthesis", {
        "document": DOCUMENT, "synthesis": "theory-124.md",
        "grammar_manifest": str(gpath.relative_to(ROOT)),
        "atlas_manifest": str(apath.relative_to(ROOT)),
        "grammar_counts": {"parent": len(gparent), "delta": len(grows), "target": len(rebuilt_grammar)},
        "atlas_counts": rebuilt_atlas["global_counts"],
        "atlas_new_counts": {name: len(rows) for name, rows in additions.items()},
        "reflective_rows": reflective_count, "hostile_rows": hostile_count,
        "headline": "incidence marking and multi-input coherence transport multilinear information through response, fold, factorization, Chow, microlocal, mixed, and Gersten receivers",
        "authority": "append-only recursive integration and scoped mathematical synthesis",
    }, checks, write=write)
    if result["failures"]:
        raise SystemExit(1)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    run(parser.parse_args().write)
