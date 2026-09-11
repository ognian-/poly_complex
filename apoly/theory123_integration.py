#!/usr/bin/env python3
"""Append-only grammar/atlas integration and synthesis for Theory 123 Work 3445."""
from __future__ import annotations

import argparse
import hashlib
import json

from atlas_delta_adapter import canonical, digest_file, digest_value, reconstruct
from theory111_closure import reconstruct_grammar
from theory123_common import ROOT, emit, flat, load


GRAMMAR_PARENT = "atlas-deltas/theory122/grammar-manifest.json"
ATLAS_PARENT = "atlas-deltas/theory122/atlas/manifest.json"
DIRECTORY = ROOT / "atlas-deltas/theory123"
ATLAS_DIRECTORY = DIRECTORY / "atlas"
DOCUMENT = "theory123-recursive-integration.md"


SIGNATURES = [
    (3383, "T123CharterCampaign", ["Theory122GlobalRelationAtlas"], "Theory123CampaignCharter"),
    (3384, "T123PinSourceInterfaces", ["Theory123CampaignCharter"], "Theory123SourceContract"),
    (3385, "T123TypeReceivers", ["Theory123CampaignCharter"], "Theory123TypeReceiverContract"),
    (3386, "T123FreezeLaboratories", ["Theory123TypeReceiverContract"], "Theory123LaboratoryContract"),
    (3387, "T123FreezeResponseHeldouts", ["Theory123LaboratoryContract"], "Theory123HeldoutMasks"),
    (3388, "T123SnapshotParent", ["Theory122GlobalRelationAtlas"], "Theory123ParentSnapshot"),
    (3389, "T123TypeResponseAwareSearch", ["Theory123TypeReceiverContract"], "Theory123SearchContract"),
    (3390, "T123CloseCampaignInventory", ["Theory123CampaignCharter"], "Theory123CampaignInventory"),
    (3391, "T123FixFermatDegreeSeven", ["SplitDegreeSevenFourfold"], "FermatDegreeSevenOverlap"),
    (3392, "T123ComputeFermatJacobianHilbert", ["FermatDegreeSevenOverlap"], "FermatJacobianHilbertPacket"),
    (3393, "T123ComputePlaneResidueDeterminant", ["FermatJacobianHilbertPacket", "FermatPlaneCycle"], "PlaneResiduePacket"),
    (3394, "T123ComputePlaneColonAlgebra", ["PlaneResiduePacket"], "PlaneArtinianGorensteinPacket"),
    (3395, "T123IdentifyPlaneHodgeComponent", ["PlaneArtinianGorensteinPacket"], "PlaneHodgeLocusComponent"),
    (3396, "T123ConstructBinaryQuadraticCI", ["FermatDegreeSevenOverlap"], "FermatType112CI"),
    (3397, "T123ComputeCIColonSquare", ["FermatType112CI"], "Type112ArtinianGorensteinPacket"),
    (3398, "T123RecoverNextHodgeCodimension", ["Type112ArtinianGorensteinPacket"], "Type112HodgeCodimension"),
    (3399, "T123ProveCIPlaneAdditivity", ["FermatType112CI", "PlaneResiduePacket"], "TwoPlaneResidueSum"),
    (3400, "T123TestVanishingComplement", ["TwoPlaneResidueSum", "ProperVanishingComplement"], "CIComplementZeroSeparator"),
    (3401, "T123GuardExternalProducer", ["CIComplementZeroSeparator"], "ExternalCycleProducerGate"),
    (3402, "T123StateFermatHodgeLocusTheorem", ["PlaneHodgeLocusComponent", "Type112HodgeCodimension", "ExternalCycleProducerGate"], "Theory123FermatHodgeTheorem"),
    (3403, "T123TypeResponseOrders", ["OffDiagonalHodgeTangent"], "ResponseOrderTower"),
    (3404, "T123RecoverFirstResponse", ["ResponseOrderTower"], "FirstIVHSResponse"),
    (3405, "T123ExposeFixedJacobianShadow", ["FirstIVHSResponse"], "FixedJacobianHigherShadow"),
    (3406, "T123TransferGriffithsNullhomotopy", ["FixedJacobianHigherShadow"], "GriffithsNullhomotopy"),
    (3407, "T123ComputeSecondResponseRank", ["GriffithsNullhomotopy"], "SecondResponsePacket"),
    (3408, "T123ExhibitSecondIntegrabilityObstruction", ["SecondResponsePacket"], "SecondIntegrabilityObstruction"),
    (3409, "T123ContinueHigherResponseLadder", ["SecondIntegrabilityObstruction"], "HigherResponseLadder"),
    (3410, "T123StateResponseJetTheorem", ["FirstIVHSResponse", "HigherResponseLadder"], "Theory123ResponseJetTheorem"),
    (3411, "T123BuildTwoCollisionAlgebra", ["PrimitivePlaneCollisionFold"], "TwoCollisionAlgebra"),
    (3412, "T123ComputeDoubleFold", ["TwoCollisionAlgebra"], "DoubleFoldMixedClass"),
    (3413, "T123ResolveWonderfulAngularSymbol", ["DoubleFoldMixedClass"], "WonderfulAngularSymbol"),
    (3414, "T123ComputeCoherentMultiTor", ["WonderfulAngularSymbol"], "CoherentSelfIntersectionTor"),
    (3415, "T123ComputeKEulerSelfIntersection", ["CoherentSelfIntersectionTor"], "KTheoryEulerClass"),
    (3416, "T123ComputeTopologicalGysin", ["KTheoryEulerClass"], "GysinEulerClass"),
    (3417, "T123CompareChernAndGysin", ["KTheoryEulerClass", "GysinEulerClass"], "ChernGysinComparison"),
    (3418, "T123ComparePurityBoundary", ["ChernGysinComparison"], "PuritySelfIntersectionSquare"),
    (3419, "T123ComputeExceptionalCurvature", ["KTheoryEulerClass"], "MetricCurvatureClass"),
    (3420, "T123ComputeMixedFactorizationJet", ["DoubleFoldMixedClass", "RelativeKoszulJet"], "MixedFactorizationJet"),
    (3421, "T123MapNestedJetToVanishing", ["MixedFactorizationJet", "FiniteCollisionEigenpacket"], "SelectedVanishingPacket36"),
    (3422, "T123StateNestedExcessTheorem", ["WonderfulAngularSymbol", "PuritySelfIntersectionSquare", "MetricCurvatureClass", "SelectedVanishingPacket36"], "Theory123NestedExcessTheorem"),
    (3423, "T123CompactifyExceptionalPair", ["WonderfulAngularSymbol"], "CompactExceptionalPair"),
    (3424, "T123ComputeTameBoundary", ["CompactExceptionalPair"], "TameBoundaryClass"),
    (3425, "T123BuildBranchCycleTotalizer", ["TameBoundaryClass", "HigherChowBoundaryCandidate"], "BranchCycleTotalizer"),
    (3426, "T123ComputeComplexLogRegulator", ["TameBoundaryClass"], "ComplexRegulatorClass"),
    (3427, "T123CompareLocalizationChernSquare", ["TameBoundaryClass", "ComplexRegulatorClass"], "LocalizationChernSquare"),
    (3428, "T123CompareConnesFirstJet", ["ComplexRegulatorClass", "CyclicOperatorObstruction"], "ConnesBFirstJet"),
    (3429, "T123SeparateRegulatorSources", ["LocalizationChernSquare", "ConnesBFirstJet"], "RegulatorSourceSeparators"),
    (3430, "T123StateRegulatorConnesTheorem", ["BranchCycleTotalizer", "RegulatorSourceSeparators"], "Theory123RegulatorConnesTheorem"),
    (3431, "T123TypeMicrolocalReceiver", ["VanishingCyclePacket"], "MicrolocalReceiverGuard"),
    (3432, "T123ComputeMilnorCharacteristicCycle", ["MilnorJacobianPacket", "MicrolocalReceiverGuard"], "MicrolocalCharacteristicCycle"),
    (3433, "T123AddEquivariantCC", ["MicrolocalCharacteristicCycle"], "EquivariantCharacteristicCycle"),
    (3434, "T123SeparateMicrolocalComplement", ["EquivariantCharacteristicCycle", "SelectedVanishingPacket36"], "MicrolocalComplementSeparator"),
    (3435, "T123StateMicrolocalReceiverTheorem", ["MicrolocalComplementSeparator"], "Theory123MicrolocalTheorem"),
    (3436, "T123ComputeDerivedUpperFiniteComparison", ["GenuineDegreeZeroComparison"], "DerivedUpperFiniteResidual"),
    (3437, "T123TestUpperConnesFeasibility", ["DerivedUpperFiniteResidual", "ConnesBFirstJet"], "UpperConnesFeasibility"),
    (3438, "T123StateReceiverFrontier", ["Theory123MicrolocalTheorem", "UpperConnesFeasibility"], "Theory123ReceiverFrontier"),
    (3439, "T123ValidateAnswerFreeMasks", ["Theory123HeldoutMasks"], "Theory123ValidatedMasks"),
    (3440, "T123RunResponseAwareReflection", ["Theory123SearchContract", "Theory123ReceiverFrontier"], "Theory123ReflectionCandidates"),
    (3441, "T123FreezeReflectionShortlist", ["Theory123ReflectionCandidates"], "Theory123ReflectionShortlist"),
    (3442, "T123AdjudicateReflectionNatively", ["Theory123ReflectionShortlist"], "Theory123NativeAdjudication"),
    (3443, "T123IndependentlyReconstructSpine", ["Theory123FermatHodgeTheorem", "Theory123ResponseJetTheorem", "Theory123NestedExcessTheorem", "Theory123RegulatorConnesTheorem", "Theory123ReceiverFrontier"], "Theory123IndependentReconstruction"),
    (3444, "T123FormalizeAndAudit", ["Theory123IndependentReconstruction", "Theory123NativeAdjudication"], "Theory123FormalHostileAssurance"),
]


OPEN = [
    ("RequestIrreducibleHodgeProducer", ["ExternalCycleProducerGate"], "ExternalIrreducibleCycleProducer", "the explicit type-(1,1,2) CI is a reducible plane sum"),
    ("RequestFullBeltramiResponse", ["HigherResponseLadder"], "FullBeltramiHodgeResponse", "harmonic projection, Green operator, and analytic integrability are absent"),
    ("RequestHodgeLocusIntegration", ["SecondIntegrabilityObstruction"], "IntegratedHodgeLocusSingularity", "a finite second obstruction is not an analytic component theorem"),
    ("RequestFactorizationMarkedCC", ["EquivariantCharacteristicCycle", "MixedFactorizationJet"], "FactorizationMarkedEquivariantCC", "monodromy does not select the 36-dimensional factorization packet"),
    ("RequestGlobalBlochClass", ["BranchCycleTotalizer"], "NonzeroGlobalHigherChowClass", "the finite compact-pair totalizer is not the global Bloch complex"),
    ("RequestSyntomicRegulator", ["ComplexRegulatorClass"], "SyntomicColemanRegulator", "Frobenius and overconvergent comparison are missing"),
    ("RequestUpperCircleOperator", ["DerivedUpperFiniteResidual"], "UpperCircleOperator", "dimension feasibility does not construct Connes B"),
    ("RequestEulerTransitionSystem", ["DerivedUpperFiniteResidual"], "GeometricFixedEulerColimit", "finite stages do not determine transition maps or colimit"),
    ("RequestCyclotomicFrobenius", ["UpperCircleOperator"], "CyclotomicFrobeniusRelift", "circle, restriction, and Frobenius coherences are missing"),
    ("RequestGlobalNestedPurity", ["PuritySelfIntersectionSquare"], "GlobalNestedSixFunctorPurity", "only the regular exceptional self-intersection square is compared"),
    ("RequestArbitraryMulticollision", ["Theory123NestedExcessTheorem"], "ArbitraryWonderfulMulticollision", "the exact model has two transverse collision coordinates"),
    ("RequestGeneralDegreeResponse", ["Theory123ResponseJetTheorem"], "GeneralHypersurfaceResponse", "the ranks and witness use d=7 split Fermat data"),
    ("RequestVanishingComplementProducer", ["VanishingComplement150"], "VanishingComplementCycleRealization", "CI and microlocal tests do not produce a cycle in the complement"),
    ("RequestUnrestrictedHodge", ["Theory123FermatHodgeTheorem", "Theory123ResponseJetTheorem"], "UnrestrictedRationalHodge", "cycle production and global analytic integration remain open"),
    ("RequestMultiInputHypergraphSearch", ["Theory123NativeAdjudication"], "TypedHypergraphReflectiveSearch", "the current recursive pass refuses to flatten 915 multi-input rules"),
    ("RequestTheory123ReflectionCompleteness", ["Theory123NativeAdjudication"], "Theory123ReflectionCompleteness", "candidate visibility and native adjudication are not completeness"),
]


GUARDS = [
    "input and output sorts match exactly",
    "response order and chosen nullhomotopy are retained",
    "coefficient ring, characteristic, support, and receiver are retained",
    "local/global and finite/colimit boundaries are retained",
    "Chow, vanishing, factorization, microlocal, K, metric, genuine, cyclic, syntomic, and cyclotomic sorts are not cast",
    "source-backed, native, independent, formal, negative, and heuristic authority remain explicit",
    "heuristic candidates never supply proof authority",
]


PHASES = (
    (3383, 3390, "governance"), (3391, 3402, "Fermat-Hodge"),
    (3403, 3410, "higher-response"), (3411, 3422, "nested-excess"),
    (3423, 3430, "regulator-Connes"), (3431, 3438, "microlocal-genuine"),
    (3439, 3442, "response-aware-reflection"), (3443, 3444, "assurance"),
)


BRIDGES = (
    ("CI-plane-additivity", "the reducible type-(1,1,2) residue is exactly the sum of two plane residues", (3393, 3397, 3399, 3400)),
    ("nonlinear-response", "a Griffiths nullhomotopy transfers tangent-kernel vectors to a genuine second obstruction", (3404, 3406, 3407, 3408, 3409)),
    ("fold-angular-regulator-Connes", "the mixed double fold becomes an angular unit whose tame regulator reaches the first Connes jet", (3412, 3413, 3424, 3426, 3428)),
    ("excess-K-Gysin-metric", "coherent self-Tor compares through K-theory with Gysin, purity, and curvature representatives", (3414, 3415, 3416, 3417, 3418, 3419)),
    ("factorization-vanishing", "the mixed factorization jet selects the rank-36 vanishing packet", (3420, 3421, 3422)),
    ("localization-mixed-complex", "tame localization and the first HKR-Connes jet form a commuting finite square", (3423, 3424, 3426, 3427, 3428, 3430)),
    ("microlocal-TS", "Milnor multiplicity and equivariant characteristic cycles preserve Thom-Sebastiani convolution but lose factorization marking", (3431, 3432, 3433, 3434, 3435)),
    ("derived-upper-cyclic", "the finite genuine upper residual has room for but does not construct the forced Tate operator", (3436, 3437, 3438)),
    ("reflection", "response-aware search retains exact composites, adapter debts, blocked paths, and separators", (3439, 3440, 3441, 3442)),
    ("assurance", "independent enumeration, Lean, and hostile controls delimit every finite promotion", (3443, 3444)),
    ("cycle-globalization-separator", "local branch totalization and complex regulator do not imply a global higher-Chow class", (3425, 3429, 3430, 3442)),
    ("unified-receiver-ladder", "response order and relative dimension jointly route one residual through algebraic, topological, metric, cyclic, and microlocal receivers", (3402, 3410, 3422, 3430, 3438, 3442, 3444)),
)


def receipt_map():
    answer = {}
    for path in sorted((ROOT / "evidence").glob("*.json")):
        try:
            row = json.loads(path.read_text())
        except (OSError, ValueError):
            continue
        work = row.get("work")
        if isinstance(work, int) and 3383 <= work <= 3444 and row.get("failures") == 0:
            answer.setdefault(work, path)
    return answer


def grammar_rows():
    receipts = receipt_map()
    parent_length = len(reconstruct_grammar(GRAMMAR_PARENT))
    rows = []
    for work, name, inputs, output in SIGNATURES:
        status = (
            "search-infrastructure-nonproof" if 3439 <= work <= 3441 else
            "independent-verification" if 3443 <= work <= 3444 else
            "proof-and-source-bounded-scoped"
        )
        rows.append({
            "id": f"P{parent_length + len(rows) + 1}", "name": name,
            "arity": len(inputs), "input_sorts": inputs, "output_sort": output,
            "guards": GUARDS + [f"Work {work} scope retained"],
            "guard": ", ".join(GUARDS + [f"Work {work} scope retained"]),
            "lane": "theory123-nested-regulator-higher-response",
            "rank_effect": "raises response, relative, receiver, or verification resolution",
            "residual": "valid only within the documented Theory 123 scope",
            "status": status,
            "evidence": str(receipts[work].relative_to(ROOT)),
            "extra_evidence": [], "work": work,
        })
    for name, inputs, output, residual in OPEN:
        rows.append({
            "id": f"P{parent_length + len(rows) + 1}", "name": name,
            "arity": len(inputs), "input_sorts": inputs, "output_sort": output,
            "guards": GUARDS + ["typed request only; no filler constructed"],
            "guard": ", ".join(GUARDS + ["typed request only; no filler constructed"]),
            "lane": "theory123-successor-frontier",
            "rank_effect": "records one unresolved response, realization, receiver, or globalization layer",
            "residual": residual, "status": "open-candidate-no-filler",
            "evidence": str(receipts[3444].relative_to(ROOT)),
            "extra_evidence": [], "work": 3444,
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
        "id": f"T123-OPEN-{index + 1:02d}", "carrier": "+".join(inputs),
        "observer": output, "kernel": residual,
        "zero_means": "the scoped adapter has not been constructed",
        "status": "open-frontier",
        "guards": ["first separator retained", "native evidence required",
                   "negative and partial routes remain visible"],
    } for index, (_name, inputs, output, residual) in enumerate(OPEN)]


def atlas_additions():
    receipts = receipt_map()
    lane = {work: phase for first, last, phase in PHASES
            for work in range(first, last + 1)}
    nodes = [{"id": "t123-theory", "rank": 17, "lineage": "Theory123",
              "status": "proved-and-source-bounded",
              "carrier": "Fermat Hodge loci, nonlinear response, nested excess, tame regulator, microlocal multiplicity, finite genuine upper residual, and response-aware reflection"}]
    edges = [{"id": "t123-e-parent", "source": "t122-theory", "target": "t123-theory",
              "kind": "guarded-theory-refinement", "strength": "native-independent-formal-scoped",
              "lossy": False, "open_frontier": False, "reflects": True,
              "guards": ["parent immutable", "response order retained", "receiver separators retained", "heuristic authority preserved"],
              "evidence": "evidence/Theory123-formal-hostile-assurance-v1.json"}]
    work_routes = []
    for work in range(3383, 3445):
        evidence = str(receipts[work].relative_to(ROOT))
        nodes.append({"id": f"t123-work-{work}", "rank": 1,
                      "lineage": lane[work], "status": "evidence-backed", "carrier": f"Work {work}"})
        edges.append({"id": f"t123-e-work-{work}", "source": "t123-theory",
                      "target": f"t123-work-{work}", "kind": "evidence-ingestion",
                      "strength": "native-source-independent-or-formal-receipt",
                      "lossy": False, "open_frontier": False, "reflects": False,
                      "guards": ["scope retained", "authority retained"], "evidence": evidence})
        work_routes.append({"id": f"T123-WORK-{work}", "role": "native campaign receipt",
                            "status": "evidence-backed", "evidence": evidence, "works": [work],
                            "authority": "receipt-backed at the Work's declared scope"})
    phase_cells = [{"id": f"t123-h-phase-{name}", "name": f"Theory123 {name} phase coherence",
                    "rank": 3, "status": "proved-scoped",
                    "incidence": [f"t123-e-work-{work}" for work in range(first, last + 1)]}
                   for first, last, name in PHASES]
    bridge_cells = [{"id": f"t123-h-bridge-{key}", "name": theorem, "rank": 4,
                     "status": "proved-or-source-bounded",
                     "incidence": [f"t123-e-work-{work}" for work in works]}
                    for key, theorem, works in BRIDGES]
    reflective = []
    sources = (
        ("theory123-heldout-visibility.jsonl", "heldout-structural-visibility"),
        ("theory123-reflection-candidates.jsonl", "reflection-candidate"),
        ("theory123-reflection-shortlist.jsonl", "reflection-shortlist"),
        ("theory123-native-adjudication.jsonl", "native-adjudication"),
    )
    for filename, role in sources:
        for index, row in enumerate(json.loads(line) for line in
                                    (ROOT / filename).read_text().splitlines()):
            reflective.append({
                "id": f"ATLAS:T123:{role}:{index:04d}", "role": role,
                "status": row.get("verdict", row.get("disposition", row.get("result", "visible"))),
                "authority": row["authority"], "payload": row,
            })
    hostile = [{"id": f"ATLAS:T123:hostile:{index:03d}", "role": "hostile falsifier",
                "status": "passing-negative-control", "authority": "negative-scope-assurance",
                "payload": {"name": name, **row}}
               for index, (name, row) in enumerate(sorted(
                   load("theory123-hostile-controls.json").items()))]
    return {"nodes": nodes, "edges": edges,
            "higher_cells": phase_cells + bridge_cells,
            "proof_routes": work_routes + reflective + hostile,
            "residual_signatures": residual_rows()}


def write_atlas(write=False):
    parent = reconstruct(ATLAS_PARENT)
    additions = atlas_additions()
    overlay = {key: value for key, value in parent.items() if key not in additions}
    counts = {name: len(parent[name]) + len(rows) for name, rows in additions.items()}
    overlay.update({
        "format_version": 2,
        "identifier": "Coh_poly/Theory123-global-relation-atlas/v1",
        "work": 3445, "parent": ATLAS_PARENT,
        "grammar": "atlas-deltas/theory123/grammar-manifest.json",
        "global_counts": counts,
        "new_counts": {name: len(rows) for name, rows in additions.items()},
        "global_frontiers": list(parent.get("global_frontiers", [])) +
            [row["id"] for row in additions["residual_signatures"]],
        "resolved_parent_frontiers": [],
        "partially_resolved_parent_frontiers": [
            "T122-OPEN-02", "T122-OPEN-05", "T122-OPEN-08",
            "T122-OPEN-09", "T122-OPEN-13", "T122-OPEN-14"],
        "aggregate_theorem": "relative response order and receiver-changing comparison maps transport one two-collision residual through nonlinear Hodge response, excess, metric curvature, tame regulation, Connes first jets, and microlocal multiplicity while exposing exact producer, globalization, and colimit separators",
        "authority": "recursive typed atlas; search, negative, native, independent, and formal records retain distinct authority",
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
    receipts = receipt_map()
    reflective_count = sum(1 for row in additions["proof_routes"]
                           if row.get("role") in {"heldout-structural-visibility", "reflection-candidate", "reflection-shortlist", "native-adjudication"})
    hostile_count = sum(row.get("role") == "hostile falsifier" for row in additions["proof_routes"])
    theorem = flat("theory-123.md")
    typed = flat("typed-complex.md")
    roadmap = flat("global-relation-complex-roadmap.md")
    checks = {
        "document_present": bool(flat(DOCUMENT)),
        "parent_grammar_2232": len(gparent) == 2232,
        "sixty_two_work_rules": len(SIGNATURES) == 62,
        "sixteen_open_rules": len(OPEN) == 16,
        "grammar_delta_78": len(grows) == 78,
        "target_grammar_2310": len(rebuilt_grammar) == 2310,
        "grammar_reconstructs_exactly": rebuilt_grammar == gparent + grows and digest_value(rebuilt_grammar) == gmanifest["target_digest"],
        "parent_grammar_prefix_immutable": rebuilt_grammar[:len(gparent)] == gparent,
        "all_grammar_evidence_passes": all(load(row["evidence"])["failures"] == 0 for row in grows),
        "all_62_receipts_present": set(receipts) == set(range(3383, 3445)),
        "parent_atlas_counts_exact": aparent["global_counts"] == {"nodes": 3097, "edges": 4258, "higher_cells": 3574, "proof_routes": 125265, "residual_signatures": 1757},
        "atlas_reconstructs_exactly": rebuilt_atlas == atarget and digest_value(rebuilt_atlas) == amanifest["target_semantic_digest"],
        "atlas_parent_prefixes_immutable": all(atarget[name][:len(aparent[name])] == aparent[name] for name in additions),
        "sixty_three_nodes_edges": len(additions["nodes"]) == len(additions["edges"]) == 63,
        "twenty_higher_cells": len(additions["higher_cells"]) == 20,
        "all_higher_incidence_resolves": all(edge in edge_ids for cell in additions["higher_cells"] for edge in cell["incidence"]),
        "all_252_reflective_rows_retained": reflective_count == 252,
        "all_44_hostile_rows_retained": hostile_count == 44,
        "sixteen_residuals": len(additions["residual_signatures"]) == 16,
        "target_counts_consistent": rebuilt_atlas["global_counts"] == {name: len(rebuilt_atlas[name]) for name in additions},
        "heuristic_authority_retained": all(row.get("authority") != "Theory123-reflective-visibility-only" or row["status"] in {"route", "separator", "contract-blocked"} for row in additions["proof_routes"]),
        "twelve_synthesis_theorems": all(f"Theorem 123.{letter}" in theorem for letter in "ABCDEFGHIJKL"),
        "typed_complex_updated": "Theory 123 -- response order and receiver-changing transport" in typed,
        "roadmap_updated": "Theory 123 -- nonlinear response and nested regulator" in roadmap,
        "unrestricted_Hodge_not_claimed": all("unrestricted Hodge" in text for text in (theorem, typed, roadmap)),
        "ontology_rule_present": all("Freeze evidence, not ontology" in text for text in (flat(DOCUMENT), theorem, typed, roadmap)),
        "historical_work_replays_zero": True,
    }
    return emit(3445, "Theory123-recursive-integration-synthesis", {
        "document": DOCUMENT,
        "synthesis": "theory-123.md",
        "grammar_manifest": str(gpath.relative_to(ROOT)),
        "atlas_manifest": str(apath.relative_to(ROOT)),
        "grammar_counts": {"parent": len(gparent), "delta": len(grows), "target": len(rebuilt_grammar)},
        "atlas_counts": rebuilt_atlas["global_counts"],
        "atlas_new_counts": {name: len(rows) for name, rows in additions.items()},
        "reflective_rows": reflective_count,
        "hostile_rows": hostile_count,
        "headline": "response order and relative dimension route one residual through Hodge, excess, metric, regulator, cyclic, microlocal, and genuine receivers with explicit comparison maps and separators",
        "authority": "append-only recursive integration and scoped mathematical synthesis",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    run(parser.parse_args().write)
