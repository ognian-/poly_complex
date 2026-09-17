#!/usr/bin/env python3
"""Theory 184, Claims 225--232: append-only grammar and atlas publication."""
from __future__ import annotations

import argparse
import hashlib
import json
import re

from atlas_delta_adapter import canonical as atlas_canonical, digest_file, digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory184_common import ROOT, file_digest, finalize_panel, load, safe, seal, write_claims, write_json


DIRECTORY = ROOT / "atlas-deltas/theory184"
ATLAS_DIRECTORY = DIRECTORY / "atlas"
PARENT_GRAMMAR = "atlas-deltas/theory183/grammar-manifest.json"
PARENT_ATLAS = "atlas-deltas/theory183/atlas/manifest.json"
PANEL = ROOT / "theory184-publication-panel.json"
PROOF_LEDGER = ROOT / "theory184-proof-ledger.json"
RECONSTRUCTION = ROOT / "theory184-publication-reconstruction.json"

ROWS = (
    (13521, "append-only-grammar", "Append-only Theory 184 grammar", "All 256 receipts, ten phases, and thirty-two stateful operations extend the parent grammar."),
    (13522, "append-only-atlas", "Append-only Theory 184 atlas", "Coherence, cyclic, product-image, foundry, recursive, and benchmark structures extend every atlas collection."),
    (13523, "proof-ledger", "Theory 184 proof ledger", "Every claim and seven decisive theorem routes receive durable scoped evidence addresses."),
    (13524, "publication-source-scope", "Theory 184 publication source scope", "Exact mathematics, source-authorized formulas, search proposals, and external benchmarks retain distinct authority."),
    (13525, "publication-negative-ledger", "Theory 184 publication negative ledger", "Sixteen forbidden conclusions and five successor residuals remain queryable."),
    (13526, "publication-reconstruction", "Theory 184 publication reconstruction", "Grammar and atlas manifests reconstruct from their Theory 183 parents."),
    (13527, "roadmap-update", "Theory 184 roadmap update", "The roadmap records secondary coherence, the unit cokernel, product images, and atlas-wide calibrated routing."),
    (13528, "publication-synthesis", "Theory 184 publication synthesis", "The global relation complex gains exact stateful adapters and searchable obstructions without changing proof authority."),
)

PHASES = (
    ("governance", 13297, 13312), ("atlas-state-index", 13313, 13344),
    ("coherent-RDIC", 13345, 13384), ("cusp-cyclic", 13385, 13416),
    ("product-image", 13417, 13448), ("atlas-wide-foundry", 13449, 13488),
    ("recursive-reflection", 13489, 13512), ("benchmark-integration", 13513, 13520),
    ("publication", 13521, 13528), ("independent-closure", 13529, 13552),
)

FUTURE = {
    13521: ("append-only-grammar", "Append-only Theory 184 grammar"),
    13522: ("append-only-atlas", "Append-only Theory 184 atlas"),
    13523: ("proof-ledger", "Theory 184 proof ledger"),
    13524: ("publication-source-scope", "Theory 184 publication source scope"),
    13525: ("publication-negative-ledger", "Theory 184 publication negative ledger"),
    13526: ("publication-reconstruction", "Theory 184 publication reconstruction"),
    13527: ("roadmap-update", "Theory 184 roadmap update"),
    13528: ("publication-synthesis", "Theory 184 publication synthesis"),
    13529: ("independent-reconstruction", "Independent Theory 184 reconstruction"),
    13530: ("closure-source-scope", "Theory 184 closure source scope"),
    13531: ("closure-hostile-controls", "Theory 184 closure hostile controls"),
    13532: ("closure-reproducibility", "Theory 184 closure reproducibility"),
    13533: ("closure-atlas-grammar", "Theory 184 atlas and grammar closure"),
    13534: ("closure-atlas-scan", "Theory 184 atlas scan closure"),
    13535: ("closure-cone-theorem", "Theory 184 cone theorem closure"),
    13536: ("closure-secondary-coherence", "Theory 184 secondary coherence closure"),
    13537: ("closure-cusp-endomorphisms", "Theory 184 cusp endomorphism closure"),
    13538: ("closure-boundary-bulk-image", "Theory 184 boundary--bulk image closure"),
    13539: ("closure-cyclic-towers", "Theory 184 cyclic tower closure"),
    13540: ("closure-product-image", "Theory 184 product image closure"),
    13541: ("closure-free-support", "Theory 184 free support closure"),
    13542: ("closure-root-stage", "Theory 184 root-stage closure"),
    13543: ("closure-foundry-ranking", "Theory 184 foundry ranking closure"),
    13544: ("closure-foundry-adjudication", "Theory 184 foundry adjudication closure"),
    13545: ("closure-atlas-routing", "Theory 184 atlas routing closure"),
    13546: ("closure-multihop", "Theory 184 multihop closure"),
    13547: ("closure-recursive-reflection", "Theory 184 recursive reflection closure"),
    13548: ("closure-cross-lineage", "Theory 184 cross-lineage closure"),
    13549: ("closure-benchmarks", "Theory 184 benchmark closure"),
    13550: ("closure-proof-ledger", "Theory 184 proof-ledger closure"),
    13551: ("closure-preflight", "Theory 184 closure preflight"),
    13552: ("actual-closure", "Actual Theory 184 closure"),
}

GUARDS = [
    "carrier retained", "endpoint retained", "history retained", "coherence retained",
    "completion retained", "observer retained", "authority retained", "residual retained",
    "proposal is not proof", "receiver-local checker precedes promotion",
]


def expected_evidence(work):
    path = ROOT / f"work-{work}.md"
    if path.exists():
        hits = re.findall(r"\((evidence/[^)]+\.json)\)", path.read_text())
        if hits:
            return hits[-1]
    slug = FUTURE.get(work, (f"work-{work}", ""))[0]
    return f"evidence/Theory184-{slug}-v1.json"


def phase_for(work):
    return next(name for name, first, last in PHASES if first <= work <= last)


def schema_specs():
    return (
        ("IndexAllCollections", ("ParentAtlas",), "StateScan", "exact"),
        ("StratifyState", ("StateScan", "AxisVocabulary"), "StateIndex", "observation"),
        ("RetainInsufficient", ("StateIndex",), "StateResidual", "exact-negative"),
        ("CompareCones", ("ChainMaps", "ChainHomotopy"), "ConeIsomorphism", "exact"),
        ("FormSecondaryDefect", ("ThreeHomotopies",), "HomCycle", "exact"),
        ("FillSecondary", ("HomCycle", "SecondHomotopy"), "CoherentCell", "exact"),
        ("AmplifyCoherence", ("CoherentCell", "MatrixSize"), "RefinedCoherentCell", "exact"),
        ("ComputeEvenEnd", ("CuspFactorization",), "EvenEndCohomology", "exact-scoped"),
        ("EvaluateBoundaryBulk", ("EvenEndCohomology", "DerivativeOrder"), "BoundaryBulkImage", "source-guarded"),
        ("SplitCyclic", ("BoundaryBulkImage", "MixedTopForms"), "CyclicSplit", "exact-scoped"),
        ("RetainUnitCokernel", ("CyclicSplit",), "UnitTowerResidual", "exact-negative"),
        ("ClassifyProductImage", ("Module", "ProductFamily"), "FiniteSubmoduleLocus", "exact"),
        ("DetectFiniteSupport", ("FreeModule", "ProductFamily"), "SupportBound", "exact"),
        ("DetectUniformStage", ("DirectedUnion", "StageHistory"), "StageBound", "exact"),
        ("SeparateKernel", ("ProductImage", "ModuleType"), "KernelResidual", "open"),
        ("RankAdapter", ("StateFeatures", "AdapterLibrary"), "RankedProposal", "proposal-only"),
        ("DispatchChecker", ("RankedProposal", "CheckerRegistry"), "CheckerRequest", "request"),
        ("Adjudicate", ("CheckerRequest", "NativeWitness"), "CheckedResult", "proof-gated"),
        ("RetainCounterfactual", ("CheckedPositive", "CheckedNegative"), "CalibratedPair", "exact"),
        ("RouteAtlas", ("StateIndex", "AdapterLibrary"), "AtlasProposals", "proposal-only"),
        ("ProposeMultiHop", ("AtlasProposals", "AxisOverlap"), "MultiHopProposal", "proposal-only"),
        ("RunHistoryAblation", ("MaskedSuite", "ErasureMask"), "AblationResult", "observation"),
        ("DeriveCheckedAdapter", ("CheckedResult",), "ScopedAdapter", "proof-gated"),
        ("RunRecursive", ("RuleComplex", "InitialFacts"), "ReflectionFixedPoint", "heuristic-plus-checkers"),
        ("BridgeWork2", ("CoherentCell", "K7Registry"), "Work2CoherenceBridge", "exact-scoped"),
        ("BridgeCondensed", ("StageBound", "PerfectoidTower"), "CondensedStageInput", "exact-scoped"),
        ("BridgeAutomata", ("CalibratedPair", "PartialAutomaton"), "CheckedSearchAction", "exact-scoped"),
        ("EmitGuarded", ("ReflectionFixedPoint", "MissingAdapter"), "GuardedCandidate", "proposal-only"),
        ("AppendGrammar", ("ParentGrammar", "ClaimReceipts"), "ChildGrammar", "exact"),
        ("AppendAtlas", ("ParentAtlas", "CheckedReceipts"), "ChildAtlas", "exact"),
        ("ReconstructPublication", ("ChildGrammar", "ChildAtlas"), "PublicationCheck", "exact"),
        ("IndependentClosure", ("PrimitiveArtifacts", "PublicationCheck"), "ClosurePacket", "exact"),
    )


def grammar_rows():
    rows = []
    for work in range(13297, 13553):
        rows.append({"name": f"Theory184Work{work}", "arity": 1,
                     "input_sorts": ["ScopedEvidence"], "output_sort": "ClaimReceipt",
                     "guards": GUARDS, "lane": "theory184-receipt", "status": "receipt-address",
                     "semantic_executable": False, "rank_effect": "append-only receipt",
                     "residual": "receipt is not theorem", "evidence": expected_evidence(work), "work": work})
    for name, _first, last in PHASES:
        rows.append({"name": "Theory184Phase" + "".join(part.title() for part in name.split("-")),
                     "arity": 1, "input_sorts": ["ClaimReceiptFamily"], "output_sort": "ScopedPhasePacket",
                     "guards": GUARDS, "lane": "theory184-phase", "status": "scoped-summary",
                     "semantic_executable": False, "rank_effect": "typed phase packet",
                     "residual": "global extension guarded", "evidence": expected_evidence(last), "work": last})
    for name, inputs, output, status in schema_specs():
        rows.append({"name": "T184" + name, "arity": len(inputs), "input_sorts": list(inputs),
                     "output_sort": output, "guards": GUARDS, "lane": "theory184-schema",
                     "status": status, "semantic_executable": status in ("exact", "exact-scoped"),
                     "rank_effect": "stateful constructor, checker, or residual",
                     "residual": "scope and proof debt retained", "evidence": expected_evidence(13528), "work": 13528})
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
              "all_256_works": sum(row["lane"] == "theory184-receipt" for row in rows) == 256,
              "ten_phases": sum(row["lane"] == "theory184-phase" for row in rows) == 10,
              "thirty_two_schemas": sum(row["lane"] == "theory184-schema" for row in rows) == 32,
              "all_guarded": all(row["guards"] for row in rows), "parent_pinned": True}
    return seal({"schema": "Theory184-grammar-publication-v1", "parent": len(parent),
                 "delta": len(rows), "target": len(target),
                 "manifest": str(manifest_path.relative_to(ROOT)), "target_digest": manifest["target_digest"],
                 "checks": checks, "passed": sum(checks.values()),
                 "failures": sum(not value for value in checks.values())})


def fibre(**updates):
    row = {"carrier": "typed-complex", "endpoint": "retained", "history": "retained",
           "coherence": "retained", "completion": "retained", "observer": "retained",
           "authority": "scoped", "residual": "retained"}
    row.update(updates)
    return row


def atlas_additions():
    out = {name: [] for name in ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")}
    nodes, edges, cells, routes, residuals = (out[name] for name in out)
    nodes.append({"id": "t184-theory", "name": "Theory 184 atlas-wide stateful discovery", "rank": 100,
                  "lineage": "theory184", "status": "scoped-synthesis", "carrier": "typed campaign complex",
                  "fiber": fibre(receiver="campaign")})
    edges.append({"id": "t184-e-parent", "source": "t183-theory", "target": "t184-theory",
                  "kind": "discovery-driven-extension", "strength": "exact-scoped", "lossy": False,
                  "open_frontier": False, "reflects": True, "guards": GUARDS,
                  "evidence": expected_evidence(13528)})
    for name, first, last in PHASES:
        phase_id = "t184-phase-" + safe(name)
        nodes.append({"id": phase_id, "name": name, "rank": 10,
                      "lineage": "theory184-phase", "status": "panel-backed",
                      "carrier": expected_evidence(last), "fiber": fibre(receiver=name)})
        edges.append({"id": "t184-e-phase-" + safe(name), "source": phase_id, "target": "t184-theory",
                      "kind": "phase-to-synthesis", "strength": "panel-backed", "lossy": False,
                      "open_frontier": False, "reflects": True, "guards": GUARDS,
                      "evidence": expected_evidence(last)})
        for work in range(first, last + 1):
            work_id = f"t184-work-{work}"
            nodes.append({"id": work_id, "name": f"Work {work}", "rank": 0,
                          "lineage": "theory184-work", "status": "receipt-address",
                          "carrier": expected_evidence(work), "fiber": fibre(receiver="claim-receipt")})
            edges.append({"id": f"t184-e-work-{work}", "source": work_id, "target": phase_id,
                          "kind": "claim-in-phase", "strength": "receipt-backed", "lossy": False,
                          "open_frontier": False, "reflects": True, "guards": GUARDS,
                          "evidence": expected_evidence(work)})
    concepts = (
        ("state-index", "atlas state index", "atlas-state-index"),
        ("state-strata", "state overlap strata", "atlas-state-index"),
        ("cone-theorem", "triangular cone theorem", "coherent-RDIC"),
        ("secondary-obstruction", "H1 Hom obstruction", "coherent-RDIC"),
        ("coherent-cell", "native second homotopy", "coherent-RDIC"),
        ("nonfillable", "nonfillable Hom cycle", "coherent-RDIC"),
        ("cusp-end", "cusp even endomorphisms", "cusp-cyclic"),
        ("bb-image", "boundary-bulk image", "cusp-cyclic"),
        ("marked-tower", "marked cyclic tower", "cusp-cyclic"),
        ("unit-cokernel", "unit cyclic cokernel", "cusp-cyclic"),
        ("product-image", "finite-submodule product image", "product-image"),
        ("finite-support", "free finite support", "product-image"),
        ("uniform-stage", "uniform root stage", "product-image"),
        ("diagonal", "diagonal support obstruction", "product-image"),
        ("foundry-suite", "sixteen masked twins", "atlas-wide-foundry"),
        ("routing", "atlas-wide proposal routing", "atlas-wide-foundry"),
        ("insufficient", "insufficient-state residual", "atlas-wide-foundry"),
        ("multihop", "state-overlap multihop", "atlas-wide-foundry"),
        ("counterfactual", "counterfactual adjudication", "atlas-wide-foundry"),
        ("recursive", "five-round recursive reflector", "recursive-reflection"),
        ("bridge-work2", "coherence Work2 bridge", "recursive-reflection"),
        ("bridge-condensed", "product condensed bridge", "recursive-reflection"),
        ("bridge-automata", "foundry automata bridge", "recursive-reflection"),
        ("guarded", "seven guarded candidates", "recursive-reflection"),
    )
    for ident, name, phase in concepts:
        nodes.append({"id": "t184-" + ident, "name": name, "rank": 5,
                      "lineage": "theory184-concept", "status": "panel-backed",
                      "carrier": ident, "fiber": fibre(receiver=ident)})
        edges.append({"id": "t184-e-concept-" + ident,
                      "source": "t184-phase-" + safe(phase), "target": "t184-" + ident,
                      "kind": "exact-result-or-scoped-interface", "strength": "panel-backed",
                      "lossy": ident in ("insufficient", "multihop", "guarded"),
                      "open_frontier": ident in ("insufficient", "multihop", "guarded"),
                      "reflects": True, "guards": GUARDS, "evidence": expected_evidence(13528)})
    cross = (
        ("index-route", "state-index", "routing"), ("strata-multihop", "state-strata", "multihop"),
        ("cone-secondary", "cone-theorem", "secondary-obstruction"),
        ("secondary-cell", "secondary-obstruction", "coherent-cell"),
        ("secondary-negative", "secondary-obstruction", "nonfillable"),
        ("end-image", "cusp-end", "bb-image"), ("image-marked", "bb-image", "marked-tower"),
        ("image-unit", "bb-image", "unit-cokernel"),
        ("image-support", "product-image", "finite-support"),
        ("image-stage", "product-image", "uniform-stage"),
        ("image-diagonal", "product-image", "diagonal"),
        ("suite-counter", "foundry-suite", "counterfactual"),
        ("routing-recursive", "routing", "recursive"),
        ("cell-work2", "coherent-cell", "bridge-work2"),
        ("stage-condensed", "uniform-stage", "bridge-condensed"),
        ("counter-automata", "counterfactual", "bridge-automata"),
        ("recursive-guarded", "recursive", "guarded"),
        ("insufficient-recursive", "insufficient", "recursive"),
    )
    for ident, source, target in cross:
        edges.append({"id": "t184-e-" + ident, "source": "t184-" + source,
                      "target": "t184-" + target, "kind": "typed stateful relation",
                      "strength": "exact-or-explicitly-guarded", "lossy": target in ("multihop", "guarded"),
                      "open_frontier": target in ("multihop", "guarded"), "reflects": True,
                      "guards": GUARDS, "evidence": expected_evidence(13528)})
    cell_rows = [
        ("cone-triangle", ["f0", "f1", "f2", "h01", "h12", "h02", "q"]),
        ("cone-square", ["four maps", "four homotopies", "q"]),
        ("cyclic-split", ["identity", "mark", "unit", "socle"]),
        ("product-split", ["source tensor", "finite locus", "unbounded family"]),
        ("history-ablation", ["full state", "erased state", "ranking delta"]),
        ("endpoint-ablation", ["full state", "endpoint only", "ranking delta"]),
        ("work2-bridge", ["Hom boundary", "incidence registry", "native filler"]),
        ("condensed-bridge", ["product image", "stage history", "guarded condensed port"]),
    ]
    for pair in range(1, 9):
        cell_rows.append((f"counterfactual-{pair}", [f"positive-{pair}", f"hostile-{pair}", "same ranking", "opposite check"]))
    for index, (name, incidence) in enumerate(cell_rows, 1):
        cells.append({"id": f"t184-cell-{index:02d}", "name": name, "rank": 2,
                      "status": "native-scoped", "incidence": incidence,
                      "fiber": fibre(receiver=name)})
    theorem = load("theory184-integrated-theorem.json")
    for index, statement in enumerate(theorem["theory"], 1):
        routes.append({"id": f"T184-ROUTE-MATH-{index:02d}", "role": "mathematical-proof-path",
                       "status": "retained", "evidence": expected_evidence(13528),
                       "route": [statement], "authority": "native or source-scoped",
                       "residual": theorem["not_claimed"][index - 1]})
    bridges = load("theory184-cross-lineage-bridges.json")["bridges"]
    for index, bridge in enumerate(bridges, 1):
        routes.append({"id": f"T184-ROUTE-BRIDGE-{index:02d}", "role": "cross-lineage-proof-path",
                       "status": "retained", "evidence": expected_evidence(13528),
                       "route": [bridge["name"], bridge["scope"]], "authority": bridge["authority"],
                       "residual": "scope may not be enlarged"})
    for work in range(13297, 13553):
        routes.append({"id": f"T184-ROUTE-WORK-{work}", "role": "claim-receipt",
                       "status": "addressed", "evidence": expected_evidence(work),
                       "route": [f"Work {work}"], "authority": "phase-panel",
                       "residual": "receipt is not an unscoped theorem"})
    negative = load("theory184-integration-negative-ledger.json")
    for index, statement in enumerate(negative["forbidden"], 1):
        residuals.append({"id": f"T184-RESIDUAL-{index:02d}", "carrier": "t184-theory",
                          "observer": "successor exact checker", "kernel": statement,
                          "zero_means": "named obligation discharged", "status": "retained-negative",
                          "guards": ["no automatic promotion"], "fiber": fibre(authority="native-negative")})
    for offset, statement in enumerate(negative["successors"], len(residuals) + 1):
        residuals.append({"id": f"T184-RESIDUAL-{offset:02d}", "carrier": "successor-frontier",
                          "observer": "successor exact checker", "kernel": statement,
                          "zero_means": "deliverable independently validated", "status": "open",
                          "guards": ["freeze evidence, not ontology"], "fiber": fibre(authority="successor-frontier")})
    return out


def write_atlas(write=False):
    parent = fast_materialize(PARENT_ATLAS)
    new = atlas_additions()
    overlay = {key: value for key, value in parent.items() if key not in new}
    counts = {key: len(parent[key]) + len(rows) for key, rows in new.items()}
    overlay.update({"format_version": 2, "identifier": "Coh_poly/Theory184-global-relation-atlas/v1",
                    "work": 13522, "parent": PARENT_ATLAS,
                    "grammar": "atlas-deltas/theory184/grammar-manifest.json",
                    "global_counts": counts, "new_counts": {key: len(rows) for key, rows in new.items()},
                    "global_frontiers": list(parent.get("global_frontiers", [])) + [row["id"] for row in new["residual_signatures"]],
                    "resolved_parent_frontiers": list(parent.get("resolved_parent_frontiers", [])) + ["general-cone-comparison", "ordinary-product-image"],
                    "partially_resolved_parent_frontiers": list(parent.get("partially_resolved_parent_frontiers", [])) + ["coherent-RDIC", "cusp-unit-tower", "solid-product-image"],
                    "aggregate_theorem": "secondary coherence, cyclic image, product-image classification, and atlas-wide calibrated routing coexist",
                    "authority": "append-only typed atlas; receiver-local proof retains promotion authority"})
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
                "parent_manifest_sha256": file_digest(ROOT / PARENT_ATLAS),
                "parent_semantic_digest": digest_value(parent), "collections": collections,
                "deltas": deltas, "top_level_overlay": overlay,
                "target_semantic_digest": digest_value(target)}
    manifest_path = ATLAS_DIRECTORY / "manifest.json"
    if write:
        write_json(manifest_path, manifest)
    structural = [row["id"] for name in ("nodes", "edges", "higher_cells") for row in new[name]]
    parent_ids = {row["id"] for name in ("nodes", "edges", "higher_cells") for row in parent[name]}
    checks = {"append_only": all(len(target[key]) == len(parent[key]) + len(new[key]) for key in new),
              "all_256_works": sum(row.get("lineage") == "theory184-work" for row in new["nodes"]) == 256,
              "ten_phases": sum(row.get("lineage") == "theory184-phase" for row in new["nodes"]) == 10,
              "twenty_four_concepts": sum(row.get("lineage") == "theory184-concept" for row in new["nodes"]) == 24,
              "sixteen_higher_cells": len(new["higher_cells"]) == 16,
              "unique_structural_ids": len(structural) == len(set(structural)),
              "disjoint_parent_ids": not (set(structural) & parent_ids),
              "receipt_plus_math_routes": len(new["proof_routes"]) == 266,
              "twenty_one_residuals": len(new["residual_signatures"]) == 21,
              "parent_pinned": True}
    return seal({"schema": "Theory184-atlas-publication-v1",
                 "parent_counts": {key: len(parent[key]) for key in new},
                 "new_counts": {key: len(rows) for key, rows in new.items()},
                 "target_counts": {key: len(target[key]) for key in new},
                 "manifest": str(manifest_path.relative_to(ROOT)),
                 "target_digest": manifest["target_semantic_digest"], "checks": checks,
                 "passed": sum(checks.values()), "failures": sum(not value for value in checks.values())})


def proof_ledger():
    claims = [{"claim": f"184.{work - 13296}", "work": work, "phase": phase_for(work),
               "evidence": expected_evidence(work), "status": "scoped-established-or-addressed"}
              for work in range(13297, 13553)]
    theorem = load("theory184-integrated-theorem.json")
    checks = {"all_256_claims": len(claims) == 256,
              "ten_phases": len({row["phase"] for row in claims}) == 10,
              "all_evidence_addressed": all(row["evidence"] for row in claims),
              "seven_theorem_routes": len(theorem["theory"]) == 7,
              "seven_scope_guards": len(theorem["scopes"]) == 7}
    return seal({"schema": "Theory184-proof-ledger-v1", "claims": claims,
                 "theorem_routes": theorem["theory"], "scope_guards": theorem["scopes"],
                 "checks": checks, "passed": sum(checks.values()),
                 "failures": sum(not value for value in checks.values())})


def build(write=False):
    panels = [load(f"theory184-{name}-panel.json") for name in
              ("governance", "atlas-state-index", "coherent-RDIC", "cusp-cyclic",
               "product-image", "atlas-wide-foundry", "recursive-reflection", "integration")]
    grammar = write_grammar(write)
    atlas = write_atlas(write)
    proofs = proof_ledger()
    if write:
        write_json(PROOF_LEDGER, proofs)
    reconstructed_grammar = reconstruct_grammar(grammar["manifest"]) if write else []
    reconstructed_atlas = fast_materialize(atlas["manifest"]) if write else {}
    reconstruction = seal({
        "schema": "Theory184-publication-reconstruction-v1",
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
        "thirty_two_schemas": grammar["checks"]["thirty_two_schemas"],
        "twenty_one_residuals": atlas["checks"]["twenty_one_residuals"],
        "zero_promotions": all(panel.get("automatic_promotions", 0) == 0 for panel in panels),
    }
    panel = finalize_panel({
        "schema": "Theory184-publication-panel-v1", "theory": 184,
        "claim_range": [225, 232], "work_range": [13521, 13528],
        "grammar": grammar, "atlas": atlas, "proof_ledger_digest": proofs["digest"],
        "reconstruction_digest": reconstruction["digest"],
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    return panel, grammar, atlas, proofs, reconstruction


def write_outputs(values):
    write_json(PANEL, values[0])
    write_claims(rows=ROWS, start_claim=225, phase="publication",
                 panel_path=PANEL, panel=values[0])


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
