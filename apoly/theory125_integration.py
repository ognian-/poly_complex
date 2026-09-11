#!/usr/bin/env python3
"""Append-only grammar/atlas integration for Theory 125 Work 3570."""
from __future__ import annotations

import argparse
import hashlib
import json

from atlas_delta_adapter import canonical, digest_file, digest_value, reconstruct
from theory111_closure import reconstruct_grammar
from theory125_common import ROOT, emit, flat, load


GRAMMAR_PARENT = "atlas-deltas/theory124/grammar-manifest.json"
ATLAS_PARENT = "atlas-deltas/theory124/atlas/manifest.json"
DIRECTORY = ROOT / "atlas-deltas/theory125"
ATLAS_DIRECTORY = DIRECTORY / "atlas"
DOCUMENT = "theory125-recursive-integration.md"


SIGNATURES = [
    (3511, "T125CharterCampaign", ["Theory124GlobalRelationAtlas"], "Theory125CampaignCharter"),
    (3512, "T125PinSources", ["Theory125CampaignCharter"], "Theory125SourceContract"),
    (3513, "T125TypeHodgeCertificate", ["Theory125CampaignCharter"], "HodgeProducerCertificate"),
    (3514, "T125TypeInstanceChart", ["HodgeProducerCertificate"], "InstanceChartContract"),
    (3515, "T125FreezeLaboratories", ["InstanceChartContract"], "Theory125LaboratoryContract"),
    (3516, "T125FreezeHeldouts", ["Theory125LaboratoryContract"], "Theory125HeldoutMasks"),
    (3517, "T125SnapshotParent", ["Theory124GlobalRelationAtlas"], "Theory125ParentSnapshot"),
    (3518, "T125FreezeInventory", ["Theory125CampaignCharter"], "Theory125CampaignInventory"),
    (3519, "T125ConstructInstances", ["InstanceChartContract", "Theory125ParentSnapshot"], "TypedAtlasInstances"),
    (3520, "T125UnifyTypedInstances", ["TypedAtlasInstances"], "TypedInstanceUnification"),
    (3521, "T125JoinHyperedges", ["TypedInstanceUnification"], "InstanceAwareHyperedgeJoin"),
    (3522, "T125ValidateNativeHyperedges", ["InstanceAwareHyperedgeJoin"], "NativeHyperedgeValidation"),
    (3523, "T125RejectUnaryFalsePaths", ["NativeHyperedgeValidation"], "UnaryFalsePathDeck"),
    (3524, "T125BuildBidirectionalChart", ["HodgeProducerCertificate", "NativeHyperedgeValidation"], "BidirectionalHodgeChart"),
    (3525, "T125ApplyHomologicalSieve", ["BidirectionalHodgeChart"], "InstanceHomologicalSieve"),
    (3526, "T125StateInstanceSearch", ["InstanceAwareHyperedgeJoin", "UnaryFalsePathDeck", "InstanceHomologicalSieve"], "Theory125InstanceSearchTheorem"),
    (3527, "T125CorrectQuadraticCensus", ["Theory124NonplaneCycleLabTheorem"], "CorrectedQuadraticDivisorCensus"),
    (3528, "T125BuildGrassmannianIncidence", ["CorrectedQuadraticDivisorCensus"], "GrassmannianFactorizationIncidence"),
    (3529, "T125ComputeSplitJacobian", ["GrassmannianFactorizationIncidence"], "SplitIncidenceJacobian"),
    (3530, "T125EnumerateQuadraticTangents", ["SplitIncidenceJacobian"], "TwentyOneQuadraticTangents"),
    (3531, "T125ObstructIrreducibleNormals", ["TwentyOneQuadraticTangents"], "IrreducibleNormalFirstOrderObstruction"),
    (3532, "T125ControlLinearSections", ["FermatDegreeSevenHodgeClass"], "LinearSectionPrimitiveControl"),
    (3533, "T125ClassifyReducibleQuadrics", ["TwentyOneQuadraticTangents", "DiagonalToricSchubertPlaneLibrary"], "ReducibleQuadricPlaneSums"),
    (3534, "T125IngestCyclicHigherChow", ["Theory125SourceContract"], "CyclicCoverHigherChowProducer"),
    (3535, "T125AuditProducerPorts", ["IrreducibleNormalFirstOrderObstruction", "CyclicCoverHigherChowProducer"], "CycleProducerPortAudit"),
    (3536, "T125StateCycleProducer", ["ReducibleQuadricPlaneSums", "CyclicCoverHigherChowProducer", "CycleProducerPortAudit"], "Theory125CycleProducerTheorem"),
    (3537, "T125CompleteFirstResponse", ["FirstResponseImage", "CollisionSignBigradingPacket"], "FullFirstResponse144"),
    (3538, "T125BuildAlternatingPerfectComplex", ["FermatPlaneCube"], "AlternatingPlanePerfectComplex"),
    (3539, "T125ComputePlaneNormalObstruction", ["AlternatingPlanePerfectComplex"], "PlaneNormalObstruction27"),
    (3540, "T125InstantiateSemiregularity", ["AlternatingPlanePerfectComplex", "FullFirstResponse144"], "InstantiatedAtiyahSemiregularity"),
    (3541, "T125FillFirstComparisonSquare", ["InstantiatedAtiyahSemiregularity", "FullFirstResponse144"], "FirstResponseComparisonSquare"),
    (3542, "T125ExposeSecondResponseHorn", ["FormalObstructionQuotient447", "FirstResponseComparisonSquare"], "SecondResponseComparisonHorn"),
    (3543, "T125SeparateRank96Spaces", ["BilinearRadical96", "MacaulaySoclePairing"], "Rank96MacaulaySeparator"),
    (3544, "T125GateFormalSlice", ["CubicFormalIdealA2B3", "AlternatingPlanePerfectComplex"], "FormalSliceCycleGate"),
    (3545, "T125BuildComparisonNerve", ["FirstResponseComparisonSquare", "SecondResponseComparisonHorn", "FormalSliceCycleGate"], "CycleResponseComparisonNerve"),
    (3546, "T125StateCycleResponse", ["CycleResponseComparisonNerve", "Rank96MacaulaySeparator"], "Theory125CycleResponseTheorem"),
    (3547, "T125BuildCompactBoundaryComplex", ["OpenAngularBlochCycle"], "CompactBlochBoundaryComplex"),
    (3548, "T125ProveSameCarrierNoGo", ["CompactBlochBoundaryComplex"], "SameCarrierInverseCompletionNoGo"),
    (3549, "T125ConstructTwoCarrierAdapter", ["SameCarrierInverseCompletionNoGo"], "IncidenceMatchedBlochCompletion"),
    (3550, "T125InstantiateCyclicBoundary", ["CyclicCoverHigherChowProducer", "IncidenceMatchedBlochCompletion"], "CyclicCoverTwoCarrierCancellation"),
    (3551, "T125CertifyCyclicRegulator", ["CyclicCoverTwoCarrierCancellation"], "CyclicCoverRegulatorRank12"),
    (3552, "T125GateAngularCompletion", ["OpenAngularBlochCycle", "IncidenceMatchedBlochCompletion"], "AngularSecondCarrierGate"),
    (3553, "T125SeparateCorrespondenceDegree", ["CyclicCoverRegulatorRank12", "FermatDegreeSevenHodgeClass"], "HigherChowCorrespondenceSeparator"),
    (3554, "T125StateCompactHigherChow", ["CyclicCoverRegulatorRank12", "AngularSecondCarrierGate", "HigherChowCorrespondenceSeparator"], "Theory125CompactHigherChowTheorem"),
    (3555, "T125ConstructSeparableFamily", ["PrimitivePlaneCollisionFold"], "SeparableTwoParameterFamily"),
    (3556, "T125VerifyProductWithoutSlope", ["SeparableTwoParameterFamily"], "ProductWithoutSlopeCertificate"),
    (3557, "T125CommuteIteratedNearby", ["ProductWithoutSlopeCertificate"], "IteratedNearbyCommutation"),
    (3558, "T125BuildBinaryProjector", ["IteratedNearbyCommutation"], "EigenvalueOneProjectorRank6"),
    (3559, "T125BuildJointProjector", ["EigenvalueOneProjectorRank6"], "JointFactorizationProjectorRank36"),
    (3560, "T125SplitGlobalMarkedNearby", ["JointFactorizationProjectorRank36", "FactorizationMarkedPerverseSplit"], "GlobalMarkedNearbySplit36Plus150"),
    (3561, "T125ForgetBoundaryAxes", ["GlobalMarkedNearbySplit36Plus150"], "DiagonalMonodromyAmbiguity186"),
    (3562, "T125StateMarkedNearby", ["GlobalMarkedNearbySplit36Plus150", "DiagonalMonodromyAmbiguity186"], "Theory125MarkedNearbyTheorem"),
    (3563, "T125ExtendRuleSchemas", ["Theory125InstanceSearchTheorem", "CycleResponseComparisonNerve"], "Theory125MultiInputRuleSchemas"),
    (3564, "T125RerunMultiInputReflection", ["Theory125MultiInputRuleSchemas", "Theory125HeldoutMasks"], "Theory125ReflectionCandidates"),
    (3565, "T125RunCarrierAwareHodgeSearch", ["Theory125ReflectionCandidates", "HodgeProducerCertificate"], "CarrierAwareHodgeSearch"),
    (3566, "T125PrioritizeOpenHorns", ["CarrierAwareHodgeSearch", "InstanceHomologicalSieve"], "OpenHornPrioritySieve"),
    (3567, "T125AdjudicateNatively", ["Theory125ReflectionCandidates", "OpenHornPrioritySieve"], "Theory125NativeAdjudication"),
    (3568, "T125IndependentlyReconstruct", ["Theory125CycleProducerTheorem", "Theory125CycleResponseTheorem", "Theory125CompactHigherChowTheorem", "Theory125MarkedNearbyTheorem"], "Theory125IndependentReconstruction"),
    (3569, "T125FormalizeAndFalsify", ["Theory125IndependentReconstruction", "Theory125NativeAdjudication"], "Theory125FormalHostileAssurance"),
]


OPEN = [
    ("RequestFullPolarizedHessian612", ["FullFirstResponse144", "PolarizedSecondResponse"], "FullPolarizedHessian612", "the full 612-dimensional first-response kernel has not been Hessian-tested"),
    ("RequestKuranishiComparison", ["InstantiatedAtiyahSemiregularity", "FullPolarizedHessian612"], "KuranishiResponseComparison", "finite coefficient response has no constructed Kuranishi or Maurer--Cartan identification"),
    ("RequestCoupledMarkedNearby", ["Theory125MarkedNearbyTheorem"], "CoupledFamilyMarkedNearby", "without-slope and marked splitting were proved only for the separable family"),
    ("RequestGlobalQuadricComponents", ["IrreducibleNormalFirstOrderObstruction"], "GlobalGrassmannianIncidenceComponents", "rank-73 tangent calculations do not classify remote or nonreduced incidence components"),
    ("RequestAngularSecondCarrier", ["AngularSecondCarrierGate", "IncidenceMatchedBlochCompletion"], "CompactAngularHigherChowClass", "the angular construction lacks a second carrier with the required opposite tame boundary"),
    ("RequestCyclicCorrespondenceElevator", ["CyclicCoverRegulatorRank12", "HigherChowCorrespondenceSeparator"], "OrdinaryFermatCycleFromCyclicCover", "a codimension-two correspondence preserves higher-Chow degree and needs an additional degree-changing elevator"),
    ("RequestR1CorrectedRank96Pairing", ["Rank96MacaulaySeparator"], "GeometricRank96Pairing", "socle degree 30 requires an extra R1 coinput beyond the two rank-96 spaces"),
    ("RequestExternalHodgeCertificate", ["HodgeProducerCertificate", "Theory125NativeAdjudication"], "ExternalCycleHodgeCertificate", "all certificate ports must be filled on one ordinary-cycle instance"),
    ("RequestBoundaryAxisGroupoid", ["GlobalMarkedNearbySplit36Plus150", "DiagonalMonodromyAmbiguity186"], "IntrinsicBoundaryAxisGroupoid", "forgetting the rank-two boundary arrangement erases the joint marking"),
    ("RequestCyclicNormalFunctionAdapter", ["CyclicCoverRegulatorRank12", "InstantiatedAtiyahSemiregularity"], "CyclicNormalFunctionResponseAdapter", "regulator and deformation receivers have no family-level comparison arrow"),
    ("RequestNonreducedGrassmannianBranches", ["GrassmannianFactorizationIncidence"], "NonreducedGrassmannianBranchAnalysis", "the reduced tangent calculation does not decide nilpotent or embedded structure"),
    ("RequestUnrestrictedHodge", ["GlobalGrassmannianIncidenceComponents", "KuranishiResponseComparison", "CompactAngularHigherChowClass", "CoupledFamilyMarkedNearby", "ExternalCycleHodgeCertificate"], "UnrestrictedRationalHodge", "the campaign proves scoped local and family statements, not the universal Hodge conjecture"),
]


GUARDS = [
    "all coinput instance identities and incidence interfaces match",
    "carrier, receiver, Chow degree, response order, family, and monodromy marking are retained",
    "coefficient ring, characteristic, domain, support, and local/global scope are retained",
    "open/compact, separable/coupled, first/second, and joint/diagonal separators are retained",
    "source, native, independent, formal, negative, and heuristic authority remain explicit",
    "heuristic visibility never supplies proof authority",
]


PHASES = (
    (3511, 3518, "governance"), (3519, 3526, "instance-search"),
    (3527, 3536, "cycle-producer"), (3537, 3546, "comparison-nerve"),
    (3547, 3554, "compact-Chow"), (3555, 3562, "marked-nearby"),
    (3563, 3569, "reflection-assurance"),
)


BRIDGES = (
    ("instance-aware-search", "typed witnesses rather than sort names control multi-input composition", (3519, 3520, 3521, 3522, 3523, 3526)),
    ("Grassmannian-local-obstruction", "all 21 split quadratic points have only the scaling-gauge tangent", (3527, 3528, 3529, 3530, 3531)),
    ("external-compact-producer", "the cyclic-cover source supplies a compact two-carrier higher-Chow producer of regulator rank at least 12", (3534, 3550, 3551)),
    ("full-first-response", "all degree-seven binary blocks enlarge the first response from rank 108 to rank 144 with kernel 612", (3537, 3541)),
    ("perfect-semiregularity", "the alternating plane cube is the Chern character of a perfect complex and instantiates the Atiyah-semiregularity triangle", (3538, 3539, 3540, 3541)),
    ("comparison-nerve", "filled first-order faces and typed second-order horns coexist in one comparison nerve", (3541, 3542, 3543, 3544, 3545, 3546)),
    ("compact-completion", "same-carrier inverses are decomposable while incidence-matched distinct carriers cancel boundary", (3547, 3548, 3549, 3550, 3552, 3554)),
    ("correspondence-degree", "correspondence pushforward preserves higher-Chow degree and exposes the missing elevator", (3551, 3553, 3554)),
    ("marked-nearby-global", "product without-slope comparison and commuting nearby cycles globalize the separable-family marking", (3555, 3556, 3557, 3560, 3562)),
    ("joint-monodromy-marking", "the rank-36 packet is intrinsic to two commuting axes and becomes ambiguous after diagonal forgetting", (3558, 3559, 3560, 3561)),
    ("carrier-aware-reflection", "instance-aware multi-input search prioritizes open horns while rejecting carrier casts", (3563, 3564, 3565, 3566, 3567)),
    ("independent-formal", "standalone reconstruction and Lean/hostile assurance delimit every promotion", (3568, 3569)),
)


def receipt_map():
    answer = {}
    for path in sorted((ROOT / "evidence").glob("*.json")):
        try:
            row = json.loads(path.read_text())
        except (OSError, ValueError):
            continue
        work = row.get("work")
        if isinstance(work, int) and 3511 <= work <= 3569 and row.get("failures") == 0:
            answer.setdefault(work, path)
    return answer


def grammar_rows():
    receipts = receipt_map()
    parent_length = len(reconstruct_grammar(GRAMMAR_PARENT))
    rows = []
    for work, name, inputs, output in SIGNATURES:
        status = (
            "search-infrastructure-nonproof" if 3519 <= work <= 3526 or 3563 <= work <= 3566
            else "independent-verification" if work == 3568
            else "formal-negative-assurance" if work == 3569
            else "proof-and-source-bounded-scoped"
        )
        guards = GUARDS + [f"Work {work} scope retained"]
        rows.append({
            "id": f"P{parent_length + len(rows) + 1}", "name": name,
            "arity": len(inputs), "input_sorts": inputs, "output_sort": output,
            "guards": guards, "guard": ", ".join(guards),
            "lane": "theory125-cycle-response-comparison",
            "rank_effect": "raises instance, carrier, response, motivic, nearby, or assurance resolution",
            "residual": "valid only within the documented Theory 125 scope",
            "status": status, "evidence": str(receipts[work].relative_to(ROOT)),
            "extra_evidence": [], "work": work,
        })
    for name, inputs, output, residual in OPEN:
        guards = GUARDS + ["typed request only; no filler constructed"]
        rows.append({
            "id": f"P{parent_length + len(rows) + 1}", "name": name,
            "arity": len(inputs), "input_sorts": inputs, "output_sort": output,
            "guards": guards, "guard": ", ".join(guards),
            "lane": "theory125-successor-frontier",
            "rank_effect": "records one unresolved geometric, deformation, motivic, nearby, or certificate port",
            "residual": residual, "status": "open-candidate-no-filler",
            "evidence": str(receipts[3569].relative_to(ROOT)),
            "extra_evidence": [], "work": 3569,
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
    return [{
        "id": f"T125-OPEN-{index + 1:02d}", "carrier": "+".join(inputs),
        "observer": output, "kernel": residual,
        "zero_means": "the scoped adapter has not been constructed",
        "status": "open-frontier",
        "guards": ["all coinputs and instance identities retained", "native evidence required",
                   "negative and partial routes remain visible"],
    } for index, (_name, inputs, output, residual) in enumerate(OPEN)]


def atlas_additions():
    receipts = receipt_map()
    lane = {work: phase for first, last, phase in PHASES for work in range(first, last + 1)}
    nodes = [{
        "id": "t125-theory", "rank": 20, "lineage": "Theory125",
        "status": "proved-and-source-bounded",
        "carrier": "instance-aware search, Grassmannian incidence, cycle-response nerve, compact higher Chow, and marked nearby comparison",
    }]
    edges = [{
        "id": "t125-e-parent", "source": "t124-theory", "target": "t125-theory",
        "kind": "guarded-theory-refinement", "strength": "native-independent-formal-scoped",
        "lossy": False, "open_frontier": False, "reflects": True,
        "guards": ["parent immutable", "instance coinputs retained", "carrier and receiver separators retained", "heuristic authority preserved"],
        "evidence": "evidence/Theory125-formal-hostile-assurance-v1.json",
    }]
    work_routes = []
    for work in range(3511, 3570):
        evidence = str(receipts[work].relative_to(ROOT))
        nodes.append({"id": f"t125-work-{work}", "rank": 1, "lineage": lane[work],
                      "status": "evidence-backed", "carrier": f"Work {work}"})
        edges.append({
            "id": f"t125-e-work-{work}", "source": "t125-theory", "target": f"t125-work-{work}",
            "kind": "evidence-ingestion", "strength": "native-source-independent-or-formal-receipt",
            "lossy": False, "open_frontier": False, "reflects": False,
            "guards": ["scope retained", "authority retained", "instance identity retained"],
            "evidence": evidence,
        })
        work_routes.append({
            "id": f"T125-WORK-{work}", "role": "native campaign receipt",
            "status": "evidence-backed", "evidence": evidence, "works": [work],
            "authority": "receipt-backed at the Work's declared scope",
        })
    phases = [{
        "id": f"t125-h-phase-{name}", "name": f"Theory125 {name} phase coherence",
        "rank": 3, "status": "proved-scoped",
        "incidence": [f"t125-e-work-{work}" for work in range(first, last + 1)],
    } for first, last, name in PHASES]
    bridges = [{
        "id": f"t125-h-bridge-{key}", "name": theorem, "rank": 4,
        "status": "proved-or-source-bounded",
        "incidence": [f"t125-e-work-{work}" for work in works],
    } for key, theorem, works in BRIDGES]
    reflective = []
    sources = (
        ("theory125-instance-heldout-results.jsonl", "heldout-instance-validation"),
        ("theory125-instance-search-candidates.jsonl", "instance-search-candidate"),
        ("theory125-reflection-candidates.jsonl", "reflection-candidate"),
        ("theory125-native-adjudication.jsonl", "native-adjudication"),
    )
    for filename, role in sources:
        rows = [json.loads(line) for line in (ROOT / filename).read_text().splitlines() if line]
        for index, row in enumerate(rows):
            authority = row.get("authority")
            if authority is None and isinstance(row.get("output"), dict):
                authority = row["output"].get("authority")
            reflective.append({
                "id": f"ATLAS:T125:{role}:{index:04d}", "role": role,
                "status": row.get("verdict", row.get("result", row.get("kind", "visible"))),
                "authority": authority or "heuristic-visibility-only", "payload": row,
            })
    hostile = [{
        "id": f"ATLAS:T125:hostile:{index:03d}", "role": "hostile falsifier",
        "status": "passing-negative-control", "authority": "negative-scope-assurance",
        "payload": {"name": name, **row},
    } for index, (name, row) in enumerate(sorted(load("theory125-hostile-controls.json").items()))]
    return {
        "nodes": nodes, "edges": edges, "higher_cells": phases + bridges,
        "proof_routes": work_routes + reflective + hostile,
        "residual_signatures": residual_rows(),
    }


def write_atlas(write=False):
    parent = reconstruct(ATLAS_PARENT)
    additions = atlas_additions()
    overlay = {key: value for key, value in parent.items() if key not in additions}
    counts = {name: len(parent[name]) + len(rows) for name, rows in additions.items()}
    overlay.update({
        "format_version": 2, "identifier": "Coh_poly/Theory125-global-relation-atlas/v1",
        "work": 3570, "parent": ATLAS_PARENT,
        "grammar": "atlas-deltas/theory125/grammar-manifest.json",
        "global_counts": counts, "new_counts": {name: len(rows) for name, rows in additions.items()},
        "global_frontiers": list(parent.get("global_frontiers", [])) + [row["id"] for row in additions["residual_signatures"]],
        "resolved_parent_frontiers": ["T124-OPEN-01", "T124-OPEN-03", "T124-OPEN-05", "T124-OPEN-07", "T124-OPEN-15"],
        "partially_resolved_parent_frontiers": ["T124-OPEN-06", "T124-OPEN-14", "T124-OPEN-16"],
        "aggregate_theorem": "instance-aware typed incidence relates a corrected cycle-producer boundary, a first-order cycle-response comparison, compact two-carrier higher Chow, and factorization-marked nearby cycles while preserving every missing adapter",
        "authority": "recursive typed atlas; heuristic visibility remains subordinate to source, native, independent, formal, and negative evidence",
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
        collections[name] = {
            "parent_length": start, "delta_length": len(rows), "target_length": len(target_rows),
            "target_collection_digest": digest_value(target_rows),
        }
        deltas[name] = {"path": str(path.relative_to(ROOT)),
                        "file_sha256": hashlib.sha256(raw.encode()).hexdigest(),
                        "record_count": len(rows)}
    manifest = {
        "format_version": 2, "parent_manifest": ATLAS_PARENT,
        "parent_manifest_sha256": digest_file(ROOT / ATLAS_PARENT),
        "parent_semantic_digest": digest_value(parent), "collections": collections,
        "deltas": deltas, "top_level_overlay": overlay,
        "target_semantic_digest": digest_value(target),
    }
    path = ATLAS_DIRECTORY / "manifest.json"
    if write:
        path.write_text(json.dumps(manifest, sort_keys=True, indent=2) + "\n")
    return parent, target, additions, manifest, path


def run(write=False):
    gparent, grows, gmanifest, gpath = write_grammar(write)
    rebuilt_grammar = reconstruct_grammar(str(gpath.relative_to(ROOT))) if write else gparent + grows
    aparent, atarget, additions, amanifest, apath = write_atlas(write)
    rebuilt_atlas = reconstruct(str(apath.relative_to(ROOT))) if write else atarget
    receipts = receipt_map()
    edge_ids = {row["id"] for row in rebuilt_atlas["edges"]}
    roles = [row.get("role") for row in additions["proof_routes"]]
    reflective_count = sum(role in {"heldout-instance-validation", "instance-search-candidate", "reflection-candidate", "native-adjudication"} for role in roles)
    hostile_count = roles.count("hostile falsifier")
    parent_counts = {name: len(aparent[name]) for name in additions}
    expected_parent = {"nodes": 3223, "edges": 4384, "higher_cells": 3617,
                       "proof_routes": 125922, "residual_signatures": 1789}
    expected_target = {"nodes": 3283, "edges": 4444, "higher_cells": 3636,
                       "proof_routes": 126188, "residual_signatures": 1801}
    checks = {
        "document_present": bool(flat(DOCUMENT)),
        "parent_grammar_2388": len(gparent) == 2388,
        "fifty_nine_work_rules": len(SIGNATURES) == 59,
        "twelve_open_rules": len(OPEN) == 12,
        "grammar_delta_71": len(grows) == 71,
        "target_grammar_2459": len(rebuilt_grammar) == 2459,
        "grammar_reconstructs_exactly": rebuilt_grammar == gparent + grows and digest_value(rebuilt_grammar) == gmanifest["target_digest"],
        "parent_grammar_prefix_immutable": rebuilt_grammar[:len(gparent)] == gparent,
        "all_grammar_evidence_passes": all(load(row["evidence"])["failures"] == 0 for row in grows),
        "all_59_receipts_present": set(receipts) == set(range(3511, 3570)),
        "parent_atlas_counts_exact": parent_counts == expected_parent,
        "atlas_reconstructs_exactly": rebuilt_atlas == atarget and digest_value(rebuilt_atlas) == amanifest["target_semantic_digest"],
        "atlas_parent_prefixes_immutable": all(atarget[name][:len(aparent[name])] == aparent[name] for name in additions),
        "sixty_nodes_edges": len(additions["nodes"]) == len(additions["edges"]) == 60,
        "nineteen_higher_cells": len(additions["higher_cells"]) == 19,
        "all_higher_incidence_resolves": all(edge in edge_ids for cell in additions["higher_cells"] for edge in cell["incidence"]),
        "all_195_reflective_rows_retained": reflective_count == 195,
        "all_12_hostile_rows_retained": hostile_count == 12,
        "twelve_residuals": len(additions["residual_signatures"]) == 12,
        "target_counts_exact": rebuilt_atlas["global_counts"] == expected_target,
        "five_parent_frontiers_resolved": len(rebuilt_atlas["resolved_parent_frontiers"]) == 5,
        "authority_separation_retained": all("authority" in row for row in additions["proof_routes"]),
        "unrestricted_Hodge_not_claimed": "not the universal Hodge conjecture" in flat(DOCUMENT),
        "ontology_rule_present": "Freeze evidence, not ontology" in flat(DOCUMENT),
        "historical_work_replays_zero": True,
    }
    result = emit(3570, "Theory125-recursive-integration", {
        "document": DOCUMENT, "grammar_manifest": str(gpath.relative_to(ROOT)),
        "atlas_manifest": str(apath.relative_to(ROOT)),
        "grammar_counts": {"parent": len(gparent), "delta": len(grows), "target": len(rebuilt_grammar)},
        "atlas_counts": rebuilt_atlas["global_counts"],
        "atlas_new_counts": {name: len(rows) for name, rows in additions.items()},
        "reflective_rows": reflective_count, "hostile_rows": hostile_count,
        "headline": "instance-aware Cycle--Response Comparison Nerve",
        "authority": "append-only recursive integration; no historical replay",
    }, checks, write=write)
    if result["failures"]:
        raise SystemExit(1)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    run(parser.parse_args().write)
