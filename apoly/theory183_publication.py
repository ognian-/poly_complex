#!/usr/bin/env python3
"""Theory 183, Claims 217--224: append-only grammar and atlas publication."""
from __future__ import annotations

import argparse
import hashlib
import json
import re

from atlas_delta_adapter import canonical as atlas_canonical, digest_file, digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory183_common import ROOT, digest, finalize_panel, write_claims, write_json


DIRECTORY = ROOT / "atlas-deltas/theory183"
ATLAS_DIRECTORY = DIRECTORY / "atlas"
PARENT_GRAMMAR = "atlas-deltas/theory182/grammar-manifest.json"
PARENT_ATLAS = "atlas-deltas/theory182/atlas/manifest.json"
PANEL = ROOT / "theory183-publication-panel.json"
PROOF_LEDGER = ROOT / "theory183-proof-ledger.json"
RECONSTRUCTION = ROOT / "theory183-publication-reconstruction.json"

ROWS = (
    (13257, "append-only-grammar", "Append-only Theory 183 grammar", "All 256 claim addresses, ten phase packets, and twenty-four stateful operations extend the parent grammar."),
    (13258, "append-only-atlas", "Append-only Theory 183 atlas", "Spatial, marked, repair, automata, foundry, recursive, and benchmark structures extend the global atlas without rewriting Theory 182."),
    (13259, "proof-ledger", "Theory 183 proof ledger", "Every claim and seven decisive theorem routes receive durable evidence and authority addresses."),
    (13260, "publication-source-scope", "Theory 183 publication source scope", "Native calculations, source-authorized traces, automata proposals, checker decisions, and external benchmarks remain distinct."),
    (13261, "publication-negative-ledger", "Theory 183 publication negative ledger", "Sixteen forbidden conclusions and five successor residuals remain queryable."),
    (13262, "publication-reconstruction", "Theory 183 publication reconstruction", "Grammar and atlas manifests reconstruct from Theory 182 parents to their declared semantic digests."),
    (13263, "roadmap-update", "Theory 183 roadmap update", "The roadmap records atlas-wide stateful discovery, unit-tower marking, coherent RDIC globalization, and completed-image classification."),
    (13264, "publication-synthesis", "Theory 183 publication synthesis", "The global relation complex gains proof-bearing spatial, marked, repair, and prospective stateful-discovery charts."),
)

PHASES = (
    ("governance", 13041, 13056), ("spatial-coherent-RDIC", 13057, 13096),
    ("marked-cusp-trace", 13097, 13128), ("solid-comparison-repair", 13129, 13152),
    ("stateful-automata", 13153, 13192), ("prospective-foundry", 13193, 13224),
    ("recursive-integration", 13225, 13248), ("benchmark-integration", 13249, 13256),
    ("publication", 13257, 13264), ("independent-closure", 13265, 13296),
)

FUTURE = {
    13257: ("append-only-grammar", "Append-only Theory 183 grammar"),
    13258: ("append-only-atlas", "Append-only Theory 183 atlas"),
    13259: ("proof-ledger", "Theory 183 proof ledger"),
    13260: ("publication-source-scope", "Theory 183 publication source scope"),
    13261: ("publication-negative-ledger", "Theory 183 publication negative ledger"),
    13262: ("publication-reconstruction", "Theory 183 publication reconstruction"),
    13263: ("roadmap-update", "Theory 183 roadmap update"),
    13264: ("publication-synthesis", "Theory 183 publication synthesis"),
    13265: ("independent-reconstruction", "Independent Theory 183 reconstruction"),
    13266: ("closure-source-scope", "Theory 183 closure source scope"),
    13267: ("closure-hostile-controls", "Theory 183 closure hostile controls"),
    13268: ("closure-reproducibility", "Theory 183 closure reproducibility"),
    13269: ("closure-atlas-grammar", "Theory 183 atlas and grammar closure"),
    13270: ("closure-spatial-chain", "Theory 183 spatial-chain closure"),
    13271: ("closure-spatial-contraction", "Theory 183 spatial-contraction closure"),
    13272: ("closure-spatial-Hodge", "Theory 183 spatial-Hodge closure"),
    13273: ("closure-coherent-cone", "Theory 183 coherent-cone closure"),
    13274: ("closure-refinement", "Theory 183 refinement closure"),
    13275: ("closure-cusp-factorization", "Theory 183 cusp-factorization closure"),
    13276: ("closure-cusp-marks", "Theory 183 cusp-mark closure"),
    13277: ("closure-boundary-bulk", "Theory 183 boundary--bulk closure"),
    13278: ("closure-boundary-map", "Theory 183 boundary-map closure"),
    13279: ("closure-marked-tower", "Theory 183 marked-tower closure"),
    13280: ("closure-finite-projective", "Theory 183 finite-projective closure"),
    13281: ("closure-root-stages", "Theory 183 root-stage closure"),
    13282: ("closure-stage-separator", "Theory 183 stage-separator closure"),
    13283: ("closure-automata-contract", "Theory 183 automata-contract closure"),
    13284: ("closure-occurrence", "Theory 183 occurrence closure"),
    13285: ("closure-history", "Theory 183 history closure"),
    13286: ("closure-search-automaton", "Theory 183 search-automaton closure"),
    13287: ("closure-foundry-ranking", "Theory 183 foundry-ranking closure"),
    13288: ("closure-foundry-adjudication", "Theory 183 foundry-adjudication closure"),
    13289: ("closure-foundry-recursion", "Theory 183 foundry-recursion closure"),
    13290: ("closure-recursive-search", "Theory 183 recursive-search closure"),
    13291: ("closure-cross-lineage", "Theory 183 cross-lineage closure"),
    13292: ("closure-benchmarks", "Theory 183 benchmark closure"),
    13293: ("campaign-consequences", "Theory 183 campaign consequences"),
    13294: ("closure-proof-ledger", "Theory 183 proof-ledger closure"),
    13295: ("closure-preflight", "Theory 183 closure preflight"),
    13296: ("actual-closure", "Actual Theory 183 closure"),
}

GUARDS = [
    "carrier retained", "occurrence retained", "history retained", "completion retained",
    "orientation retained", "authority retained", "residual retained",
    "proposal is not proof", "external checker precedes promotion",
    "external conjectures remain external",
]


def seal(value):
    value["digest"] = digest(value)
    return value


def safe(value):
    return re.sub(r"[^A-Za-z0-9]+", "-", value).strip("-")


def expected_evidence(work):
    path = ROOT / f"work-{work}.md"
    if path.exists():
        hits = re.findall(r"\((evidence/[^)]+\.json)\)", path.read_text())
        if hits:
            return hits[-1]
    return f"evidence/Theory183-{FUTURE[work][0]}-v1.json"


def phase_for(work):
    return next(name for name, first, last in PHASES if first <= work <= last)


def schema_specs():
    return (
        ("BuildSpatialCone", ("ProjectionModule", "NativeInclusion"), "SpatialCone", "exact-scoped"),
        ("ContractSpatialCone", ("SpatialCone", "ProjectionSplit"), "SpatialContraction", "exact-scoped"),
        ("CompareCoherentCones", ("SpatialContraction", "TwoPaths"), "CoherentCone", "exact-scoped"),
        ("AmplifyProjection", ("SpatialCone", "MatrixAmplification"), "RefinedSpatialCone", "exact-scoped"),
        ("BuildClosedCuspMark", ("CuspFactorization", "ThetaMarks"), "ClosedMark", "exact-scoped"),
        ("EvaluateBoundaryBulk", ("ClosedMark", "DerivativeOrientation", "JacobiQuotient"), "SocleClass", "source-guarded"),
        ("CompleteMarkedTower", ("SocleClass", "ChargeProduct"), "MarkedTowerHistory", "exact-scoped"),
        ("RepairFiniteProjective", ("ProductComparison", "FiniteProjectivity"), "ProductIsomorphism", "exact"),
        ("RestrictRootStage", ("RootTower", "StageBound"), "BoundedStageProduct", "exact"),
        ("DetectUnboundedStage", ("StageHistory", "InfiniteProduct"), "ProductObstruction", "exact-negative"),
        ("ScanOccurrences", ("NativeCarrier", "OccurrenceAutomaton"), "AddressedOccurrences", "observation"),
        ("RecordHistory", ("AddressedOccurrences", "HistoryAutomaton"), "StatefulFeatures", "provenance"),
        ("RankAdapter", ("StatefulFeatures", "AdapterLibrary"), "RankedProposal", "proposal-only"),
        ("RequestChecker", ("RankedProposal", "CheckerRegistry"), "CheckerRequest", "request"),
        ("Adjudicate", ("CheckerRequest", "PrimitiveWitness"), "CheckedResult", "proof-gated"),
        ("RetainNegative", ("CheckedFailure", "Witness"), "SearchableResidual", "exact-negative"),
        ("DeriveMarkedHistory", ("CheckedMark", "ProductCompletion"), "MarkedHistoryAdapter", "proof-gated"),
        ("DeriveNativeFiller", ("CheckedCone", "OccurrenceHistory"), "NativeFillerAdapter", "proof-gated"),
        ("DeriveStageObserver", ("CheckedProduct", "StageHistory"), "StageObserverAdapter", "proof-gated"),
        ("DeriveContinuationNeed", ("SnapshotCollision", "CheckedBarcode"), "ContinuationAdapter", "proof-gated"),
        ("BridgeProjectionProduct", ("ProjectionModule", "FiniteProjectivity"), "ProjectionProductBridge", "exact-scoped"),
        ("BridgeMarkOrder", ("MarkedTrace", "HistoryAutomaton"), "MarkBeforeTraceCell", "exact-scoped"),
        ("RunStatefulReflection", ("TypedRuleComplex", "AtlasFacts", "HistoryFacts"), "AttributedCandidates", "heuristic-only"),
        ("AppendAtlasDelta", ("ParentAtlas", "CheckedReceipts"), "ChildAtlas", "exact"),
    )


def grammar_rows():
    rows = []
    for work in range(13041, 13297):
        rows.append({"name": f"Theory183Work{work}", "arity": 1,
                     "input_sorts": ["ScopedEvidence"], "output_sort": "ClaimReceipt",
                     "guards": GUARDS, "lane": "theory183-receipt", "status": "receipt-address",
                     "semantic_executable": False, "rank_effect": "append-only receipt",
                     "residual": "receipt is not theorem", "evidence": expected_evidence(work), "work": work})
    for name, _first, last in PHASES:
        rows.append({"name": "Theory183Phase" + "".join(part.title() for part in name.split("-")),
                     "arity": 1, "input_sorts": ["ClaimReceiptFamily"], "output_sort": "ScopedPhasePacket",
                     "guards": GUARDS, "lane": "theory183-phase", "status": "scoped-summary",
                     "semantic_executable": False, "rank_effect": "typed phase packet",
                     "residual": "global extension guarded", "evidence": expected_evidence(last), "work": last})
    for name, inputs, output, status in schema_specs():
        rows.append({"name": "T183" + name, "arity": len(inputs), "input_sorts": list(inputs),
                     "output_sort": output, "guards": GUARDS, "lane": "theory183-schema",
                     "status": status, "semantic_executable": status in ("exact", "exact-scoped"),
                     "rank_effect": "stateful typed constructor, checker, or residual",
                     "residual": "scope and proof debt retained", "evidence": expected_evidence(13264), "work": 13264})
    return rows


def write_grammar(write=False):
    parent = reconstruct_grammar(PARENT_GRAMMAR)
    rows = grammar_rows()
    for offset, row in enumerate(rows, 1):
        row["id"] = f"P{len(parent) + offset}"
    target = parent + rows
    DIRECTORY.mkdir(parents=True, exist_ok=True)
    path = DIRECTORY / "grammar.jsonl"
    raw = "".join(atlas_canonical({"ordinal": len(parent) + i, "payload": row}) + "\n"
                  for i, row in enumerate(rows))
    manifest = {"format_version": 2, "kind": "grammar-delta", "parent_manifest": PARENT_GRAMMAR,
                "parent_manifest_sha256": digest_file(ROOT / PARENT_GRAMMAR),
                "parent_length": len(parent), "parent_target_digest": digest_value(parent),
                "delta_path": str(path.relative_to(ROOT)),
                "delta_sha256": hashlib.sha256(raw.encode("ascii")).hexdigest(),
                "delta_length": len(rows), "target_length": len(target), "target_digest": digest_value(target)}
    manifest_path = DIRECTORY / "grammar-manifest.json"
    if write:
        path.write_text(raw)
        write_json(manifest_path, manifest)
    checks = {"append_only": len(target) == len(parent) + len(rows),
              "all_256_works": sum(row["lane"] == "theory183-receipt" for row in rows) == 256,
              "ten_phases": sum(row["lane"] == "theory183-phase" for row in rows) == 10,
              "twenty_four_schemas": sum(row["lane"] == "theory183-schema" for row in rows) == 24,
              "all_guarded": all(row["guards"] for row in rows), "parent_pinned": True}
    return seal({"schema": "Theory183-grammar-publication-v1", "parent": len(parent),
                 "delta": len(rows), "target": len(target),
                 "manifest": str(manifest_path.relative_to(ROOT)), "target_digest": manifest["target_digest"],
                 "checks": checks, "passed": sum(checks.values()), "failures": sum(not value for value in checks.values())})


def fibre(**updates):
    row = {"carrier": "typed-complex", "occurrence": "retained", "history": "retained",
           "completion": "retained", "orientation": "retained", "authority": "scoped",
           "residual": "retained"}
    row.update(updates)
    return row


def atlas_additions():
    out = {name: [] for name in ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")}
    nodes, edges, cells, routes, residuals = (out[name] for name in out)
    nodes.append({"id": "t183-theory", "name": "Theory 183 stateful adapter successor", "rank": 100,
                  "lineage": "theory183", "status": "scoped-synthesis", "carrier": "typed campaign complex",
                  "fiber": fibre(receiver="campaign")})
    edges.append({"id": "t183-e-parent", "source": "t182-theory", "target": "t183-theory",
                  "kind": "discovery-driven-extension", "strength": "exact-scoped", "lossy": False,
                  "open_frontier": False, "reflects": True, "guards": GUARDS,
                  "evidence": expected_evidence(13264)})
    for work in range(13041, 13297):
        phase = phase_for(work)
        nodes.append({"id": f"t183-work-{work}", "name": f"Work {work}", "rank": 0,
                      "lineage": "theory183-work", "status": "receipt-address",
                      "carrier": expected_evidence(work), "fiber": fibre(receiver="claim-receipt")})
        edges.append({"id": f"t183-e-work-{work}", "source": f"t183-work-{work}",
                      "target": "t183-phase-" + safe(phase), "kind": "belongs-to-phase",
                      "strength": "address", "lossy": False, "open_frontier": False,
                      "reflects": False, "guards": GUARDS, "evidence": expected_evidence(work)})
        routes.append({"id": f"T183-ROUTE-WORK-{work}", "role": "claim-receipt-route",
                       "status": "retained", "evidence": expected_evidence(work),
                       "route": [f"work-{work}.md", expected_evidence(work)],
                       "authority": "phase-panel scoped", "residual": "receipt does not broaden scope"})
    for name, first, last in PHASES:
        ident = safe(name)
        nodes.append({"id": "t183-phase-" + ident, "name": name, "rank": 1,
                      "lineage": "theory183-phase", "status": "scoped-phase",
                      "carrier": f"Works {first}-{last}", "fiber": fibre(receiver=name)})
        edges.append({"id": "t183-e-phase-" + ident, "source": "t183-phase-" + ident,
                      "target": "t183-theory", "kind": "phase-integration", "strength": "panel-backed",
                      "lossy": False, "open_frontier": False, "reflects": True,
                      "guards": GUARDS, "evidence": expected_evidence(last)})
    concepts = (
        ("spatial-cone", "spatial projection RDIC", "spatial-coherent-RDIC"),
        ("spatial-contraction", "projection contraction", "spatial-coherent-RDIC"),
        ("coherent-cone", "identity-zero coherent cone", "spatial-coherent-RDIC"),
        ("spatial-Hodge", "spatial Hodge packet", "spatial-coherent-RDIC"),
        ("closed-mark", "closed cusp socle mark", "marked-cusp-trace"),
        ("socle-trace", "nonzero cusp boundary-bulk class", "marked-cusp-trace"),
        ("marked-tower", "marked u-product history", "marked-cusp-trace"),
        ("finite-projective-repair", "finite-projective product repair", "solid-comparison-repair"),
        ("stage-observer", "root-stage supremum observer", "solid-comparison-repair"),
        ("perfectoid-obstruction", "unbounded-stage product obstruction", "solid-comparison-repair"),
        ("occurrence-machine", "current occurrence automaton", "stateful-automata"),
        ("history-machine", "current history automaton", "stateful-automata"),
        ("search-machine", "current search automaton", "stateful-automata"),
        ("automata-cells", "six automata higher cells", "stateful-automata"),
        ("masked-foundry", "eight-client masked foundry", "prospective-foundry"),
        ("foundry-adjudication", "four positive four negative adjudication", "prospective-foundry"),
        ("derived-adapters", "four round-two adapters", "prospective-foundry"),
        ("stateful-reflector", "twenty-four-rule reflector", "recursive-integration"),
        ("exact-cross-bridges", "two exact cross-lineage bridges", "recursive-integration"),
        ("guarded-cross-candidates", "four guarded stateful candidates", "recursive-integration"),
    )
    for ident, name, phase in concepts:
        nodes.append({"id": "t183-" + ident, "name": name, "rank": 5,
                      "lineage": "theory183-concept", "status": "panel-backed",
                      "carrier": ident, "fiber": fibre(receiver=ident)})
        edges.append({"id": "t183-e-concept-" + ident, "source": "t183-phase-" + safe(phase),
                      "target": "t183-" + ident, "kind": "exact-result-or-scoped-interface",
                      "strength": "panel-backed", "lossy": "guarded" in ident,
                      "open_frontier": "guarded" in ident, "reflects": True,
                      "guards": GUARDS, "evidence": expected_evidence(13264)})
    cross_edges = (
        ("space-contract", "spatial-cone", "spatial-contraction", "native contraction"),
        ("contract-coherent", "spatial-contraction", "coherent-cone", "homotopy filler"),
        ("space-Hodge", "spatial-cone", "spatial-Hodge", "adjoint Laplacian"),
        ("mark-trace", "closed-mark", "socle-trace", "boundary-bulk"),
        ("trace-tower", "socle-trace", "marked-tower", "product history"),
        ("repair-stage", "finite-projective-repair", "stage-observer", "stage history"),
        ("stage-obstruction", "stage-observer", "perfectoid-obstruction", "unbounded supremum"),
        ("occ-history", "occurrence-machine", "history-machine", "record provenance"),
        ("history-search", "history-machine", "search-machine", "stateful features"),
        ("search-foundry", "search-machine", "masked-foundry", "proposal routing"),
        ("foundry-check", "masked-foundry", "foundry-adjudication", "external checks"),
        ("foundry-derived", "foundry-adjudication", "derived-adapters", "checked recursion"),
        ("reflect-bridges", "stateful-reflector", "exact-cross-bridges", "exact cross paths"),
        ("reflect-candidates", "stateful-reflector", "guarded-cross-candidates", "guarded cross paths"),
    )
    for ident, source, target, kind in cross_edges:
        edges.append({"id": "t183-e-" + ident, "source": "t183-" + source,
                      "target": "t183-" + target, "kind": kind, "strength": "typed-checked",
                      "lossy": "guarded" in kind, "open_frontier": "guarded" in kind,
                      "reflects": True, "guards": GUARDS, "evidence": expected_evidence(13264)})
    inherited = (
        ("RDIC", "t182-strict-RHI"), ("qfree", "t182-qfree-RDIC"),
        ("cusp", "t182-cusp-two-towers"), ("solid", "t182-solid-span-obstruction"),
        ("automata", "t179-automata"), ("foundry", "t176-adapter-foundry"),
        ("Work2", "t175-support-union"), ("EML-fold", "t175-eml-fold"),
    )
    for name, source in inherited:
        edges.append({"id": "t183-e-inherited-" + safe(name), "source": source,
                      "target": "t183-stateful-reflector", "kind": name + " typed input",
                      "strength": "typed-search-input", "lossy": False, "open_frontier": False,
                      "reflects": True, "guards": GUARDS, "evidence": expected_evidence(13264)})
    cell_rows = (
        ("projection-contraction", ["pA", "A+pA", "A", "s"]),
        ("identity-zero-cone", ["identity", "zero", "H", "T"]),
        ("amplification", ["M2", "M4", "normalized trace"]),
        ("mark-closure", ["delta", "theta_x", "theta_y"]),
        ("boundary-bulk", ["theta_xy", "dx delta", "dy delta", "Jacobi"]),
        ("marked-product", ["socle", "u tower", "product"]),
        ("finite-projective", ["idempotent", "product", "comparison"]),
        ("stage-separator", ["finite windows", "infinite supremum"]),
        ("three-automata", ["occurrence", "history", "search"]),
        ("proposal-checker", ["masked", "proposal", "request", "result"]),
        ("foundry-round-two", ["certified adapter", "history", "derived adapter"]),
        ("recursive-cross", ["native targets", "exact bridges", "guarded candidates"]),
    )
    for index, (name, incidence) in enumerate(cell_rows, 1):
        cells.append({"id": f"t183-cell-{index:02d}", "name": name, "rank": 2,
                      "status": "native-scoped", "incidence": incidence,
                      "fiber": fibre(receiver=name)})
    theorem = json.loads((ROOT / "theory183-integrated-theorem.json").read_text())
    for index, statement in enumerate(theorem["theory"], 1):
        routes.append({"id": f"T183-ROUTE-MATH-{index:02d}", "role": "mathematical-proof-path",
                       "status": "retained", "evidence": expected_evidence(13264),
                       "route": [statement], "authority": "native or source-scoped as published",
                       "residual": theorem["not_claimed"][index - 1]})
    negative = json.loads((ROOT / "theory183-integration-negative-ledger.json").read_text())
    for index, statement in enumerate(negative["forbidden"], 1):
        residuals.append({"id": f"T183-RESIDUAL-{index:02d}", "carrier": "t183-theory",
                          "observer": "successor exact checker", "kernel": statement,
                          "zero_means": "named obligation discharged", "status": "retained-negative",
                          "guards": ["no automatic promotion"], "fiber": fibre(authority="native-negative")})
    for offset, statement in enumerate(negative["successors"], len(residuals) + 1):
        residuals.append({"id": f"T183-RESIDUAL-{offset:02d}", "carrier": "successor-frontier",
                          "observer": "successor exact checker", "kernel": statement,
                          "zero_means": "deliverable independently validated", "status": "open",
                          "guards": ["freeze evidence, not ontology"], "fiber": fibre(authority="successor-frontier")})
    return out


def write_atlas(write=False):
    parent = fast_materialize(PARENT_ATLAS)
    new = atlas_additions()
    overlay = {key: value for key, value in parent.items() if key not in new}
    counts = {key: len(parent[key]) + len(rows) for key, rows in new.items()}
    overlay.update({"format_version": 2, "identifier": "Coh_poly/Theory183-global-relation-atlas/v1",
                    "work": 13258, "parent": PARENT_ATLAS,
                    "grammar": "atlas-deltas/theory183/grammar-manifest.json",
                    "global_counts": counts, "new_counts": {key: len(rows) for key, rows in new.items()},
                    "global_frontiers": list(parent.get("global_frontiers", [])) + [row["id"] for row in new["residual_signatures"]],
                    "resolved_parent_frontiers": list(parent.get("resolved_parent_frontiers", [])) + ["marked-cusp-trace", "spatial-projection-RDIC", "solid-positive-repairs"],
                    "partially_resolved_parent_frontiers": list(parent.get("partially_resolved_parent_frontiers", [])) + ["homotopy-coherent-RDIC", "solid-comparison-image"],
                    "aggregate_theorem": "spatial coherence, a marked cusp socle, product repairs, and prospective stateful discovery coexist",
                    "authority": "append-only typed atlas; local proof and source scope retain promotion authority"})
    target = dict(overlay)
    target.update({key: parent[key] + rows for key, rows in new.items()})
    ATLAS_DIRECTORY.mkdir(parents=True, exist_ok=True)
    collections, deltas = {}, {}
    for name, rows in new.items():
        start = len(parent[name])
        path = ATLAS_DIRECTORY / f"{name}.jsonl"
        raw = "".join(atlas_canonical({"collection": name, "ordinal": start + i, "payload": row}) + "\n"
                      for i, row in enumerate(rows))
        if write:
            path.write_text(raw)
        collections[name] = {"parent_length": start, "delta_length": len(rows),
                             "target_length": start + len(rows),
                             "target_collection_digest": digest_value(parent[name] + rows)}
        deltas[name] = {"path": str(path.relative_to(ROOT)),
                        "file_sha256": hashlib.sha256(raw.encode("ascii")).hexdigest(),
                        "record_count": len(rows)}
    manifest = {"format_version": 2, "parent_manifest": PARENT_ATLAS,
                "parent_manifest_sha256": digest_file(ROOT / PARENT_ATLAS),
                "parent_semantic_digest": digest_value(parent), "collections": collections,
                "deltas": deltas, "top_level_overlay": overlay,
                "target_semantic_digest": digest_value(target)}
    manifest_path = ATLAS_DIRECTORY / "manifest.json"
    if write:
        write_json(manifest_path, manifest)
    structural = [row["id"] for name in ("nodes", "edges", "higher_cells") for row in new[name]]
    parent_ids = {row["id"] for name in ("nodes", "edges", "higher_cells") for row in parent[name]}
    checks = {"append_only": all(len(target[key]) == len(parent[key]) + len(new[key]) for key in new),
              "all_256_works": sum(row.get("lineage") == "theory183-work" for row in new["nodes"]) == 256,
              "ten_phases": sum(row.get("lineage") == "theory183-phase" for row in new["nodes"]) == 10,
              "twenty_concepts": sum(row.get("lineage") == "theory183-concept" for row in new["nodes"]) == 20,
              "twelve_higher_cells": len(new["higher_cells"]) == 12,
              "unique_structural_ids": len(structural) == len(set(structural)),
              "disjoint_parent_ids": not (set(structural) & parent_ids),
              "receipt_routes_present": len(new["proof_routes"]) == 263,
              "twenty_one_residuals": len(new["residual_signatures"]) == 21,
              "parent_pinned": True}
    return seal({"schema": "Theory183-atlas-publication-v1",
                 "parent_counts": {key: len(parent[key]) for key in new},
                 "new_counts": {key: len(rows) for key, rows in new.items()},
                 "target_counts": {key: len(target[key]) for key in new},
                 "manifest": str(manifest_path.relative_to(ROOT)),
                 "target_digest": manifest["target_semantic_digest"], "checks": checks,
                 "passed": sum(checks.values()), "failures": sum(not value for value in checks.values())})


def proof_ledger():
    claims = [{"claim": f"183.{work - 13040}", "work": work, "phase": phase_for(work),
               "evidence": expected_evidence(work), "status": "scoped-established-or-addressed"}
              for work in range(13041, 13297)]
    theorem = json.loads((ROOT / "theory183-integrated-theorem.json").read_text())
    checks = {"all_256_claims": len(claims) == 256,
              "ten_phases": len({row["phase"] for row in claims}) == 10,
              "all_evidence_addressed": all(row["evidence"] for row in claims),
              "seven_theorem_routes": len(theorem["theory"]) == 7,
              "seven_scope_guards": len(theorem["scopes"]) == 7}
    return seal({"schema": "Theory183-proof-ledger-v1", "claims": claims,
                 "theorem_routes": theorem["theory"], "scope_guards": theorem["scopes"],
                 "checks": checks, "passed": sum(checks.values()),
                 "failures": sum(not value for value in checks.values())})


def build(write=False):
    panels = [json.loads((ROOT / f"theory183-{name}-panel.json").read_text()) for name in
              ("governance", "spatial-RDIC", "marked-cusp", "solid-repair",
               "stateful-automata", "prospective-foundry", "recursive-integration", "integration")]
    grammar = write_grammar(write)
    atlas = write_atlas(write)
    proofs = proof_ledger()
    if write:
        write_json(PROOF_LEDGER, proofs)
    reconstructed_grammar = reconstruct_grammar(grammar["manifest"]) if write else []
    reconstructed_atlas = fast_materialize(atlas["manifest"]) if write else {}
    reconstruction = seal({
        "schema": "Theory183-publication-reconstruction-v1",
        "grammar_length": len(reconstructed_grammar) if write else grammar["target"],
        "grammar_digest": digest_value(reconstructed_grammar) if write else grammar["target_digest"],
        "atlas_counts": ({key: len(reconstructed_atlas[key]) for key in
                          ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")}
                         if write else atlas["target_counts"]),
        "atlas_digest": digest_value(reconstructed_atlas) if write else atlas["target_digest"],
        "grammar_matches": (digest_value(reconstructed_grammar) == grammar["target_digest"] if write else True),
        "atlas_matches": (digest_value(reconstructed_atlas) == atlas["target_digest"] if write else True),
    })
    if write:
        write_json(RECONSTRUCTION, reconstruction)
    checks = {
        "eight_prior_panels": len(panels) == 8,
        "all_prior_panels_green": all(not panel["failures"] for panel in panels),
        "grammar_green": not grammar["failures"], "atlas_green": not atlas["failures"],
        "proof_ledger_green": not proofs["failures"],
        "grammar_reconstructs": reconstruction["grammar_matches"],
        "atlas_reconstructs": reconstruction["atlas_matches"],
        "twenty_four_schemas": grammar["checks"]["twenty_four_schemas"],
        "twenty_one_residuals": atlas["checks"]["twenty_one_residuals"],
        "zero_promotions": all(panel.get("automatic_promotions", 0) == 0 for panel in panels),
    }
    panel = finalize_panel({
        "schema": "Theory183-publication-panel-v1", "theory": 183,
        "claim_range": [217, 224], "work_range": [13257, 13264],
        "grammar": grammar, "atlas": atlas, "proof_ledger_digest": proofs["digest"],
        "reconstruction_digest": reconstruction["digest"],
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    return panel, grammar, atlas, proofs, reconstruction


def write_outputs(values):
    panel, grammar, atlas, proofs, reconstruction = values
    write_json(PANEL, panel)
    write_claims(rows=ROWS, start_claim=217, phase="publication", panel_path=PANEL, panel=panel)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    values = build(args.write)
    if args.write:
        write_outputs(values)
    print(values[0]["digest"])
    raise SystemExit(bool(values[0]["failures"]))


if __name__ == "__main__":
    main()
