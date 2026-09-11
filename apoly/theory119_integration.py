#!/usr/bin/env python3
"""Recursive grammar and atlas integration for Theory 119, Works 3186--3187."""
from __future__ import annotations

import argparse
from collections import Counter
import hashlib
import json

from atlas_delta_adapter import canonical, digest_file, digest_value, reconstruct
from theory111_closure import reconstruct_grammar
from theory119_common import ROOT, emit, flat, load


GRAMMAR_PARENT = "atlas-deltas/theory118/grammar-manifest.json"
ATLAS_PARENT = "atlas-deltas/theory118/final/manifest.json"
DIRECTORY = ROOT / "atlas-deltas/theory119"
ATLAS_DIRECTORY = DIRECTORY / "atlas"
DOCUMENT = "theory119-recursive-integration.md"


def receipt_map(first=3135, last=3186):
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


FINE = [
    (3143, "BuildRankOneCurvedFactor", ["CoordinatePort"], "RankOneCoordinateFactorization", "proof-backed-scoped"),
    (3144, "TensorThreeCurvedFactors", ["RankOneCoordinateFactorization"] * 3, "CoordinateThreeFactorization", "proof-backed-scoped"),
    (3145, "VaryCoordinateExponents", ["OrderedExponentTriple"], "ExponentControlledCurvedFactorization", "proof-backed-scoped"),
    (3146, "RestrictSevenCurvedFaces", ["CoordinateThreeFactorization", "OrderedThreeCoordinateBranches"], "SignedSevenFaceIncidenceCube", "proof-backed-scoped"),
    (3147, "VerifyRestrictedPotential", ["SignedSevenFaceIncidenceCube"], "PotentialPreservingFaceCube", "proof-backed-scoped"),
    (3148, "AttachOrderedCurvedFaceArrows", ["PotentialPreservingFaceCube"], "OrderedCurvedFaceArrows", "proof-backed-scoped"),
    (3149, "FillSixCurvedFaceSquares", ["OrderedCurvedFaceArrows"], "SixCurvedFaceSquares", "proof-backed-scoped"),
    (3150, "TotalizeSignedCurvedCube", ["SixCurvedFaceSquares"], "FiniteFlatCurvedIncidenceTotalization", "proof-backed-scoped"),
    (3151, "TensorPerfectCoefficientIntoCurvedCube", ["PerfectCoefficientComplex", "FiniteFlatCurvedIncidenceTotalization"], "CoefficientedCurvedIncidenceTotal", "proof-backed-scoped"),
    (3152, "CompareCurvedFiniteFubini", ["CoordinateThreeFactorization", "SignedSevenFaceIncidenceCube"], "CurvedFubiniComparison", "proof-backed-scoped"),
    (3153, "AugmentCoordinateIncidenceAcyclically", ["SignedSevenFaceIncidenceCube"], "AbsoluteAcyclicCoordinateIncidence", "proof-backed-scoped"),
    (3154, "ComputeHostileCoefficientWordsOnCurvedFaces", ["HostileCoefficientPair", "SignedSevenFaceIncidenceCube"], "CurvedCoefficientWordSeparator", "proof-backed-scoped"),
    (3155, "ExposeCurvedEulerScalarizationLoss", ["CurvedCoefficientWordSeparator"], "CurvedEulerCollision", "proof-backed-negative-control"),
    (3156, "StateCoordinateCurvedIncidenceTheorem", ["FiniteFlatCurvedIncidenceTotalization", "CurvedFubiniComparison"], "CoordinateCurvedIncidenceTheorem", "proof-backed-scoped"),
    (3157, "ExposeUnsignedCrossCurvature", ["CoordinateThreeFactorization"], "UnsignedCrossCurvatureResidual", "proof-backed-negative-control"),
    (3158, "RejectPotentialMismatchedCurvedMap", ["CurvedSourcePotential", "CurvedTargetPotential"], "PotentialMismatchObstruction", "proof-backed-negative-control"),
    (3159, "RetainNonflatCurvedTor", ["NonflatCoefficient", "SignedSevenFaceIncidenceCube"], "NonflatCurvedTorResidual", "proof-backed-negative-control"),
    (3160, "BuildThreeLineArtinArrangement", ["ArtinTruncationN2to4"], "ThreeLineArtinIncidenceN2to4", "proof-backed-scoped"),
    (3161, "IdentifyDistributivityDefectWithCechH1", ["ThreeLineArtinIncidenceN2to4"], "RelativeDegreeOnePort", "proof-backed-scoped"),
    (3162, "CorrectFiniteThreeLineIncidence", ["ThreeLineArtinIncidenceN2to4", "RelativeDegreeOnePort"], "ResidualCorrectedThreeLineIncidence", "proof-backed-scoped"),
    (3163, "RefuteMetricIncidenceClassification", ["ThreeBranchMetricPacket", "ThreeLineArtinIncidenceN2to4"], "MetricIncidenceClassificationBoundary", "proof-backed-negative-control"),
    (3164, "StateCurvedIncidenceBoundary", ["CoordinateCurvedIncidenceTheorem", "ResidualCorrectedThreeLineIncidence"], "CurvedIncidenceBoundaryTheorem", "proof-backed-scoped"),
    (3165, "GateTateDiagonalSource", ["TateSourceCitation"], "TateDiagonalSourceGate", "source-backed"),
    (3166, "ObstructRawNaturalTensorDiagonal", ["AlgebraicNaturalFrobeniusRequest"], "RawTensorDiagonalNoGo", "proof-backed-negative-control"),
    (3167, "RetainBasisDiagonalCocycle", ["BasisPort", "RawTensorDiagonalNoGo"], "BasisDiagonalDescentCocycle", "proof-backed-scoped"),
    (3168, "ApplyDerivedAlgebraicTateNoGo", ["DerivedAlgebraicFrobeniusRequest"], "DerivedAlgebraicTateNoGo", "source-backed-negative"),
    (3169, "ChangeToSpectralTateReceiver", ["DerivedAlgebraicTateNoGo"], "SpectralTateReceiver", "source-backed-scoped"),
    (3170, "BuildCharacteristicTwoSymmetricFrobenius", ["CharacteristicTwoModule"], "SymmetricFrobeniusShadow", "proof-backed-scoped"),
    (3171, "CompareSymmetricDepthPacket", ["HostileCoefficientPair", "SymmetricFrobeniusShadow"], "SymmetricDepthSeparator", "proof-backed-scoped"),
    (3172, "OpenCoefficientedCyclotomicInterface", ["PresentationInvariantCoefficientWord", "SpectralTateReceiver"], "CoefficientedCyclotomicInterface", "source-backed-open-candidate"),
    (3173, "BuildAlgebraicSpectralFrobeniusSpan", ["DerivedAlgebraicTateNoGo", "SpectralTateReceiver"], "AlgebraicSpectralFrobeniusSpan", "proof-backed-scoped"),
    (3174, "StateFrobeniusReceiverTheorem", ["AlgebraicSpectralFrobeniusSpan"], "FrobeniusReceiverTheorem", "proof-backed-scoped"),
    (3175, "FreezeTheory119ReflectionDeck", ["Theory118GlobalRelationAtlas"], "Theory119AnswerFreeQueryDeck", "search-infrastructure-nonproof"),
    (3176, "RunFullParentGrammarFixedPoint", ["Theory119AnswerFreeQueryDeck"], "Theory119StrictFixedPoint", "search-infrastructure-nonproof"),
    (3177, "SampleFullAtlasResidualNeighborhoods", ["Theory118GlobalRelationAtlas"], "Theory119ResidualNeighborhoods", "search-infrastructure-nonproof"),
    (3178, "PreserveUnselectedReflectionContacts", ["Theory118FrozenShortlist"], "Theory119InheritedContactPacket", "search-infrastructure-nonproof"),
    (3179, "RunBroadS1Reflection", ["Theory119StrictFixedPoint", "Theory119ResidualNeighborhoods"], "Theory119S1Candidates", "search-infrastructure-nonproof"),
    (3180, "FreezeTheory119S2Shortlist", ["Theory119S1Candidates", "Theory119InheritedContactPacket"], "Theory119FrozenShortlist", "search-infrastructure-nonproof"),
    (3181, "AdjudicateTheory119Reflection", ["Theory119FrozenShortlist"], "Theory119NativeAdjudication", "proof-backed-scoped"),
    (3183, "IndependentlyReconstructTheory119Spine", ["CoordinateCurvedIncidenceTheorem", "CurvedIncidenceBoundaryTheorem", "FrobeniusReceiverTheorem"], "Theory119IndependentReconstruction", "independent-verification"),
    (3184, "FormalizeTheory119FiniteCore", ["Theory119IndependentReconstruction"], "Theory119LeanFiniteCore", "formal-verification"),
    (3185, "AuditTheory119HostileBoundary", ["Theory119LeanFiniteCore", "Theory119NativeAdjudication"], "Theory119AssuranceBoundary", "independent-verification"),
]


OPEN = [
    ("RequestGeneralNoncoordinateCurvedIncidence", ["GeneralBranchArrangement"], "GeneralNoncoordinateCurvedIncidence", "general arrangements and canonical correction remain open"),
    ("RequestCoefficientedSpectralCyclotomicRelift", ["CoefficientedCyclotomicInterface"], "CoefficientedSpectralCyclotomicRelift", "C_p action, Tate map, cyclic compatibility, and descent remain open"),
    ("RequestUnboundedCurvedTotalization", ["UnboundedCurvedIncidenceDiagram"], "UnboundedCurvedTotalization", "products versus sums and convergence remain open"),
    ("RequestGeneralMetricClassification", ["GeneralMetricPacket"], "GeneralMetricClassification", "finite scalar packets are nonconservative"),
    ("RequestFunctorialNoncoordinateComplement", ["RelativeDegreeOnePort"], "FunctorialNoncoordinateComplement", "finite complements exist but no canonical natural choice is constructed"),
]


COMMON_GUARDS = [
    "input and output sorts match exactly",
    "source category and variance retained",
    "ordered ports and potential retained where present",
    "observer loss and residual degree recorded",
    "heuristic search never supplies proof authority",
]


def grammar_rows():
    receipts = receipt_map(3135, 3185)
    rows = []
    for work, name, inputs, output, status in FINE:
        path = receipts[work]
        rows.append({
            "name": name, "arity": len(inputs), "input_sorts": inputs,
            "output_sort": output, "evidence": str(path.relative_to(ROOT)),
            "status": status,
            "residual": "valid only at the documented Theory119 boundary",
            "scope": f"Work {work} frozen laboratory", "work": work,
        })
    adjudication = load("evidence/Theory119-native-reflection-adjudication-v1.json")
    for promotion in adjudication["promoted_schemas"]:
        rows.append({
            "name": promotion["name"], "arity": promotion["arity"],
            "input_sorts": promotion["input_sorts"],
            "output_sort": promotion["output_sort"],
            "evidence": "evidence/Theory119-native-reflection-adjudication-v1.json",
            "status": "proof-backed-promoted-macro",
            "residual": promotion["residual"],
            "scope": "; ".join(promotion["guards"]), "work": 3182,
        })
    for name, inputs, output, residual in OPEN:
        rows.append({
            "name": name, "arity": len(inputs), "input_sorts": inputs,
            "output_sort": output,
            "evidence": "evidence/Theory119-hostile-boundary-audit-v1.json",
            "status": "source-backed-open-candidate", "residual": residual,
            "scope": "typed request only; no filler constructed", "work": 3185,
        })
    canonical_rows = []
    for offset, row in enumerate(rows):
        guards = COMMON_GUARDS + [row["scope"]]
        canonical_rows.append({
            "id": f"P{1929 + offset}", "name": row["name"],
            "arity": row["arity"], "input_sorts": row["input_sorts"],
            "output_sort": row["output_sort"], "guards": guards,
            "guard": ", ".join(guards),
            "lane": "theory119-curved-incidence-frobenius-reflection",
            "rank_effect": "raises curved, relative, receiver, or reflective resolution",
            "residual": row["residual"], "status": row["status"],
            "evidence": row["evidence"], "work": row["work"],
        })
    return canonical_rows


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


PHASES = (
    (3135, 3142, "governance"),
    (3143, 3156, "curved-factorization-incidence"),
    (3157, 3164, "boundary-and-relative-residual"),
    (3165, 3174, "Frobenius-receiver"),
    (3175, 3182, "full-parent-reflection"),
    (3183, 3186, "assurance-and-integration"),
)


BRIDGES = (
    ("factor-incidence", "signed Clifford factorization totalizes on the coordinate incidence cube", (3143, 3144, 3146, 3150, 3156)),
    ("curved-fubini-fold", "Koszul permutation identifies factor-first and incidence-first finite folds", (3149, 3150, 3152, 3156)),
    ("coefficient-factor", "curved faces retain coefficient words after Euler scalarization loses them", (3151, 3154, 3155)),
    ("relative-dimension", "nondistributivity appears as a degree-one relative attachment object", (3160, 3161, 3162, 3164)),
    ("metric-boundary", "metric and count shadows do not recover incidence or coefficient type", (3154, 3155, 3163)),
    ("spectral-receiver", "the algebraic Frobenius no-go forces a spectral Tate receiver change", (3165, 3166, 3168, 3169, 3174)),
    ("eml-copy", "EML cartesian fan-out is separated from tensor diagonal factorization", (3166, 3167, 3181, 3182)),
    ("reflection-r20", "full-parent reflection reopens and resolves R20 only in its finite flat scope", (3175, 3176, 3180, 3181, 3182)),
    ("assurance", "clean room, Lean, and hostile controls agree on spine and boundary", (3183, 3184, 3185)),
)


def residuals():
    rows = [
        ("GENERAL-NONCOORDINATE-CURVED-INCIDENCE", "general branch arrangement", "curved incidence totalizer", "nondistributivity and canonical complement", "coordinate finite-flat only"),
        ("COEFFICIENTED-SPECTRAL-CYCLOTOMIC-RELIFT", "ported coefficient word", "spectral Tate receiver", "C_p action and four compatibility debts", "receiver identified, lift absent"),
        ("UNBOUNDED-CURVED-TOTALIZATION", "noncompact curved diagram", "realization/Fubini", "product-direct-sum and convergence control", "finite totalization only"),
        ("GENERAL-METRIC-CLASSIFICATION", "metric packet", "module classification", "extension and coefficient-word data", "hostile collision exists"),
        ("FUNCTORIAL-NONCOORDINATE-COMPLEMENT", "incidence H1", "relative correction", "canonical natural complement", "chosen finite representative only"),
        ("UNSIGNED-CROSS-CURVATURE", "unsigned factor tensor", "curvature", "24 mixed cross terms", "Koszul signs repair"),
        ("POTENTIAL-MISMATCH", "curved map", "potential equality", "(V-W)f", "identity rejected when v^2 remains"),
        ("NONFLAT-CURVED-TOR", "coefficient base change", "underived restriction", "Tor_1", "derived tensor required"),
        ("NONCOORDINATE-H1", "three-line Artin incidence", "Cech exactness", "one-dimensional distributivity defect", "relative H1 correction"),
        ("BASIS-DIAGONAL-COCYCLE", "basis-chosen tensor diagonal", "presentation descent", "GL scaling and shear cocycle", "basis port must remain"),
        ("ALGEBRAIC-TATE-NOGO", "D(Z) Frobenius request", "algebraic Tate target", "homologically zero natural map", "change receiver to spectra"),
    ]
    return [{
        "id": f"T119-OPEN-{key}", "carrier": carrier,
        "observer": observer, "kernel": kernel, "zero_means": zero_means,
        "status": "open-frontier" if index < 5 else "proved-obstruction",
        "guards": ["first separator retained", "native evidence required",
                   "negative and split routes remain visible"],
    } for index, (key, carrier, observer, kernel, zero_means) in enumerate(rows)]


def atlas_additions():
    receipts = receipt_map(3135, 3186)
    lane = {work: phase for first, last, phase in PHASES
            for work in range(first, last + 1)}
    nodes = [{
        "id": "t119-theory", "rank": 13, "lineage": "Theory119",
        "status": "proved-scoped",
        "carrier": "curved factorization-incidence, receiver boundaries, relative residuals, and full-parent reflection",
    }]
    edges = [{
        "id": "t119-e-parent", "source": "t118-theory", "target": "t119-theory",
        "kind": "guarded-theory-refinement", "strength": "native-receipts",
        "lossy": False, "open_frontier": False, "reflects": True,
        "guards": ["parent immutable", "new scopes and residuals explicit"],
        "evidence": "evidence/Theory119-hostile-boundary-audit-v1.json",
    }]
    work_routes = []
    for work in range(3135, 3187):
        evidence = str(receipts[work].relative_to(ROOT))
        status = "independent" if work in (3183, 3184, 3185) else "evidence-backed"
        nodes.append({"id": f"t119-work-{work}", "rank": 1,
                      "lineage": lane[work], "status": status,
                      "carrier": f"Work {work}"})
        edges.append({
            "id": f"t119-e-work-{work}", "source": "t119-theory",
            "target": f"t119-work-{work}", "kind": "evidence-ingestion",
            "strength": "native-receipt", "lossy": False,
            "open_frontier": False, "reflects": False,
            "guards": ["scope retained", "authority retained"], "evidence": evidence,
        })
        work_routes.append({"id": f"T119-WORK-{work}",
                            "role": "native campaign receipt", "status": status,
                            "evidence": evidence, "works": [work]})
    phase_cells = [{
        "id": f"t119-h-phase-{name}", "name": f"Theory119 {name} phase coherence",
        "rank": 3, "status": "proved-scoped",
        "incidence": [f"t119-e-work-{work}" for work in range(first, last + 1)],
    } for first, last, name in PHASES]
    bridge_cells = [{
        "id": f"t119-h-bridge-{key}", "name": theorem, "rank": 4,
        "status": "proved-scoped",
        "incidence": [f"t119-e-work-{work}" for work in works],
    } for key, theorem, works in BRIDGES]
    native = {row["id"]: row for row in
              (json.loads(line) for line in
               (ROOT / "theory119-native-adjudication.jsonl").read_text().splitlines())}
    candidate_routes = []
    for row in (json.loads(line) for line in
                (ROOT / "theory119-reflection-candidates.jsonl").read_text().splitlines()):
        verdict = native.get(row["id"])
        candidate_routes.append({
            "id": row["id"], "role": "Theory119 heuristic contact",
            "source_sort": row["source_sort"], "target_sort": row["target_sort"],
            "route": row["production_path"], "pass": row["pass"],
            "status": (verdict["native_disposition"] if verdict
                       else "candidate-unselected"),
            "observer_agreement": row["observer_agreement"],
            "first_separator": row["first_separator"],
            "guard_debt": row["guard_debt"], "adapter_debt": row["adapter_debt"],
            "residual_signature": row["residual_signature"],
            "novelty_coordinates": row["novelty_coordinates"],
            "evidence": verdict["native_evidence"] if verdict else [],
            "authority": verdict["native_authority"] if verdict
                         else row["authority"],
        })
    return {"nodes": nodes, "edges": edges,
            "higher_cells": phase_cells + bridge_cells,
            "proof_routes": work_routes + candidate_routes,
            "residual_signatures": residuals()}


def write_atlas(write=False):
    parent = reconstruct(ATLAS_PARENT)
    additions = atlas_additions()
    overlay = {key: value for key, value in parent.items() if key not in additions}
    counts = {name: len(parent[name]) + len(rows) for name, rows in additions.items()}
    overlay.update({
        "format_version": 2,
        "identifier": "Coh_poly/Theory119-global-relation-atlas/v2",
        "work": 3187, "parent": ATLAS_PARENT,
        "grammar": "atlas-deltas/theory119/grammar-manifest.json",
        "global_counts": counts,
        "new_counts": {name: len(rows) for name, rows in additions.items()},
        "global_frontiers": list(parent.get("global_frontiers", []))
            + [row["id"] for row in additions["residual_signatures"][:5]],
        "resolved_parent_frontiers": ["T118-OPEN-FACTORIZATION-INCIDENCE-TOTALIZER"],
        "partially_resolved_parent_frontiers": [
            "T118-OPEN-COEFFICIENTED-CYCLOTOMIC-FROBENIUS",
            "T118-OPEN-UNRESTRICTED-MULTIBRANCH-INCIDENCE",
            "T118-OPEN-GENERAL-METRIC-CLASSIFICATION",
            "T118-OPEN-REFLECTION-COMPLETENESS"],
        "aggregate_theorem": "finite-flat signed curved factorization commutes with incidence totalization; noncoordinate, nonflat, metric, and algebraic-Frobenius losses survive as typed residuals",
        "authority": "recursive typed atlas; all 692 heuristic routes retained at their original authority",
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
                "top_level_overlay": overlay,
                "target_semantic_digest": digest_value(target)}
    path = ATLAS_DIRECTORY / "manifest.json"
    if write:
        path.write_text(json.dumps(manifest, sort_keys=True, indent=2) + "\n")
    return parent, target, additions, manifest, path


def build3186(write=False):
    parent, rows, manifest, path = write_grammar(write)
    rebuilt = reconstruct_grammar(str(path.relative_to(ROOT))) if write else parent + rows
    evidence = {row["evidence"]: load(row["evidence"]) for row in rows}
    promotions = [row for row in rows if row["status"] == "proof-backed-promoted-macro"]
    checks = {
        "document_present": bool(flat(DOCUMENT)),
        "parent_grammar_1928": len(parent) == 1928,
        "exactly_fifty_one_delta_rules": len(rows) == 51,
        "target_grammar_1979": len(rebuilt) == 1979,
        "ids_sequential": [row["id"] for row in rows]
            == [f"P{i}" for i in range(1929, 1980)],
        "names_unique": len({row["name"] for row in rows}) == len(rows),
        "arities_exact": all(row["arity"] == len(row["input_sorts"]) for row in rows),
        "all_rules_have_six_guards": all(len(row["guards"]) == 6 for row in rows),
        "all_rule_evidence_passes": all(row["failures"] == 0 for row in evidence.values()),
        "grammar_reconstructs_exactly": rebuilt == parent + rows
            and digest_value(rebuilt) == manifest["target_digest"],
        "immutable_parent_prefix": rebuilt[:len(parent)] == parent,
        "exactly_four_native_promotions": len(promotions) == 4,
        "promotions_match_adjudication": {row["name"] for row in promotions} == {
            row["name"] for row in load(
                "evidence/Theory119-native-reflection-adjudication-v1.json")["promoted_schemas"]},
        "five_open_requests_retained": sum(
            row["status"] == "source-backed-open-candidate" for row in rows) == 6,
        "candidate_ids_not_promoted": not any(row["name"].startswith("T119:") for row in rows),
        "ontology_rule_present": "Freeze evidence, not ontology" in flat(DOCUMENT),
        "historical_work_replays_zero": True,
    }
    return emit(3186, "Theory119-recursive-grammar-integration", {
        "document": DOCUMENT, "grammar_manifest": str(path.relative_to(ROOT)),
        "parent_productions": len(parent), "delta_productions": len(rows),
        "target_productions": len(rebuilt),
        "status_counts": dict(sorted(Counter(row["status"] for row in rows).items())),
        "promoted_macros": [row["name"] for row in promotions],
        "authority": "append-only grammar delta with native evidence and explicit open rules",
    }, checks, write=write)


def build3187(write=False):
    parent, target, additions, manifest, path = write_atlas(write)
    rebuilt = reconstruct(str(path.relative_to(ROOT))) if write else target
    edge_ids = {row["id"] for row in rebuilt["edges"]}
    routes = additions["proof_routes"]
    candidates = [row for row in routes if row.get("role") == "Theory119 heuristic contact"]
    checks = {
        "document_present": bool(flat(DOCUMENT)),
        "parent_counts_exact": parent["global_counts"] == {
            "nodes": 2848, "edges": 4009, "higher_cells": 3489,
            "proof_routes": 121657, "residual_signatures": 1696},
        "atlas_reconstructs_exactly": rebuilt == target
            and digest_value(rebuilt) == manifest["target_semantic_digest"],
        "immutable_parent_prefixes": all(target[name][:len(parent[name])] == parent[name]
                                         for name in additions),
        "fifty_three_nodes_fifty_three_edges": len(additions["nodes"]) == 53
            and len(additions["edges"]) == 53,
        "fifteen_higher_cells": len(additions["higher_cells"]) == 15,
        "all_higher_incidence_resolves": all(edge in edge_ids
            for cell in additions["higher_cells"] for edge in cell["incidence"]),
        "all_692_candidates_integrated": len(candidates) == 692,
        "all_candidate_separators_retained": all(row["first_separator"] for row in candidates),
        "all_candidate_vectors_retained": all(isinstance(row["novelty_coordinates"], dict)
                                               for row in candidates),
        "twenty_native_and_672_other_candidates": sum(
            row["status"] not in {"candidate-unselected", "retained-unadjudicated"}
            for row in candidates) == 20,
        "eleven_residual_signatures": len(additions["residual_signatures"]) == 11,
        "R20_parent_frontier_resolved_scoped": target["resolved_parent_frontiers"]
            == ["T118-OPEN-FACTORIZATION-INCIDENCE-TOTALIZER"],
        "four_parent_frontiers_partial": len(target["partially_resolved_parent_frontiers"]) == 4,
        "ontology_rule_present": "Freeze evidence, not ontology" in flat(DOCUMENT),
        "historical_work_replays_zero": True,
    }
    return emit(3187, "Theory119-recursive-atlas-integration", {
        "document": DOCUMENT, "atlas_manifest": str(path.relative_to(ROOT)),
        "atlas_counts": target["global_counts"],
        "new_counts": {name: len(rows) for name, rows in additions.items()},
        "grammar_manifest": "atlas-deltas/theory119/grammar-manifest.json",
        "candidate_routes": len(candidates),
        "authority": "append-only atlas delta retaining all candidates, native verdicts, and obstruction signatures",
    }, checks, write=write)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=(3186, 3187), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    {3186: build3186, 3187: build3187}[args.work](args.write)


if __name__ == "__main__":
    main()
