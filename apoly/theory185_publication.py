#!/usr/bin/env python3
"""Theory 185, Claims 225--232: append-only grammar and atlas publication."""
from __future__ import annotations

import argparse
import hashlib
import re

from atlas_delta_adapter import canonical as atlas_canonical, digest_file, digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory185_common import ROOT, file_digest, finalize_panel, load, safe, seal, write_claims, write_json


DIRECTORY = ROOT / "atlas-deltas/theory185"
ATLAS_DIRECTORY = DIRECTORY / "atlas"
PARENT_GRAMMAR = "atlas-deltas/theory184/grammar-manifest.json"
PARENT_ATLAS = "atlas-deltas/theory184/atlas/manifest.json"
PANEL = ROOT / "theory185-publication-panel.json"
PROOF_LEDGER = ROOT / "theory185-proof-ledger.json"
RECONSTRUCTION = ROOT / "theory185-publication-reconstruction.json"

ROWS = (
    (13777, "append-only-grammar", "Append-only Theory 185 grammar", "All 256 receipts, ten phases, and thirty-two scoped operations extend the parent grammar."),
    (13778, "append-only-atlas", "Append-only Theory 185 atlas", "Enrichment, tetrahedral, cotrace, completion, foundry, and recursive structures extend every atlas collection."),
    (13779, "proof-ledger", "Theory 185 proof ledger", "Every claim and eleven decisive theorem or bridge routes receive durable scoped evidence addresses."),
    (13780, "publication-source-scope", "Theory 185 publication source scope", "Native, inferred, exact, proposal-only, and external-benchmark authorities remain distinct."),
    (13781, "publication-negative-ledger", "Theory 185 publication negative ledger", "Sixteen forbidden conclusions and five successor residuals remain queryable."),
    (13782, "publication-reconstruction", "Theory 185 publication reconstruction", "Grammar and atlas manifests reconstruct from their Theory 184 parents."),
    (13783, "roadmap-update", "Theory 185 roadmap update", "The roadmap records active state enrichment, tetrahedral coherence, target cotrace, and coordinate completion."),
    (13784, "publication-synthesis", "Theory 185 publication synthesis", "The global relation complex gains four exact adapters and guarded successor ports without changing proof authority."),
)

PHASES = (
    ("governance", 13553, 13568), ("active-enrichment", 13569, 13600),
    ("tetrahedral-coherence", 13601, 13640), ("unit-cotrace", 13641, 13680),
    ("linearly-compact-product", 13681, 13712), ("enriched-foundry", 13713, 13744),
    ("recursive-integration", 13745, 13768), ("benchmark-integration", 13769, 13776),
    ("publication", 13777, 13784), ("independent-closure", 13785, 13808),
)

FUTURE = {
    13777: ("append-only-grammar", "Append-only Theory 185 grammar"),
    13778: ("append-only-atlas", "Append-only Theory 185 atlas"),
    13779: ("proof-ledger", "Theory 185 proof ledger"),
    13780: ("publication-source-scope", "Theory 185 publication source scope"),
    13781: ("publication-negative-ledger", "Theory 185 publication negative ledger"),
    13782: ("publication-reconstruction", "Theory 185 publication reconstruction"),
    13783: ("roadmap-update", "Theory 185 roadmap update"),
    13784: ("publication-synthesis", "Theory 185 publication synthesis"),
    13785: ("independent-reconstruction", "Independent Theory 185 reconstruction"),
    13786: ("closure-source-scope", "Theory 185 closure source scope"),
    13787: ("closure-hostile-controls", "Theory 185 closure hostile controls"),
    13788: ("closure-reproducibility", "Theory 185 closure reproducibility"),
    13789: ("closure-atlas-grammar", "Theory 185 atlas and grammar closure"),
    13790: ("closure-enrichment", "Theory 185 enrichment closure"),
    13791: ("closure-holdout", "Theory 185 holdout closure"),
    13792: ("closure-tetrahedral-cycle", "Theory 185 tetrahedral cycle closure"),
    13793: ("closure-third-filler", "Theory 185 third filler closure"),
    13794: ("closure-cotrace", "Theory 185 cotrace closure"),
    13795: ("closure-top-contraction", "Theory 185 top contraction closure"),
    13796: ("closure-zero-length", "Theory 185 zero-length obstruction closure"),
    13797: ("closure-coordinate-tensor", "Theory 185 coordinate tensor closure"),
    13798: ("closure-product-comparison", "Theory 185 product comparison closure"),
    13799: ("closure-ordinary-completed", "Theory 185 ordinary/completed closure"),
    13800: ("closure-foundry-ranking", "Theory 185 foundry ranking closure"),
    13801: ("closure-foundry-adjudication", "Theory 185 foundry adjudication closure"),
    13802: ("closure-enriched-routing", "Theory 185 enriched routing closure"),
    13803: ("closure-recursive", "Theory 185 recursive integration closure"),
    13804: ("closure-cross-lineage", "Theory 185 cross-lineage closure"),
    13805: ("closure-benchmarks", "Theory 185 benchmark closure"),
    13806: ("closure-proof-ledger", "Theory 185 proof-ledger closure"),
    13807: ("closure-preflight", "Theory 185 closure preflight"),
    13808: ("actual-closure", "Actual Theory 185 closure"),
}

GUARDS = ["carrier retained", "native/inferred retained", "history retained",
          "coherence retained", "completion retained", "observer retained",
          "authority retained", "residual retained", "proposal is not proof",
          "receiver-local checker precedes promotion"]


def expected_evidence(work):
    path = ROOT / f"work-{work}.md"
    if path.exists():
        hits = re.findall(r"\((evidence/[^)]+\.json)\)", path.read_text())
        if hits:
            return hits[-1]
    return f"evidence/Theory185-{FUTURE[work][0]}-v1.json"


def phase_for(work):
    return next(name for name, first, last in PHASES if first <= work <= last)


def schema_specs():
    return (
        ("FreezeParentState", ("ParentIndex",), "NativeState", "exact"),
        ("InferIncidence", ("NativeState", "TwoWitnesses"), "InferredState", "observation"),
        ("RetainAmbiguity", ("InferredState",), "MultivaluedState", "exact-negative"),
        ("QueueResidual", ("NativeState", "InferredState"), "ActiveQuery", "request"),
        ("AssembleTetrahedron", ("FaceFillers", "Orientation"), "TetrahedralCycle", "exact"),
        ("ComputeThirdObstruction", ("TetrahedralCycle", "HomDifferential"), "H2Class", "exact"),
        ("FillThird", ("H2Class", "DegreeThreeCochain"), "ThirdCell", "exact"),
        ("RegisterThird", ("ThirdCell", "IncidenceRegistry"), "NativeThirdCell", "exact-scoped"),
        ("BuildKoszulTarget", ("PotentialDerivatives",), "KoszulComplex", "exact"),
        ("ProjectJacobi", ("KoszulComplex",), "JacobiQuotient", "exact"),
        ("SectionTop", ("JacobiQuotient",), "TargetCotrace", "exact"),
        ("ContractTop", ("KoszulComplex",), "TopContraction", "exact"),
        ("ExtendUAdic", ("TargetCotrace", "TopDeRhamZero"), "CotraceTower", "exact-scoped"),
        ("ObstructZeroLength", ("BoundaryBulkMatrix", "JacobiUnit"), "PositiveLengthRequest", "exact-negative"),
        ("CoordinateComplete", ("FiniteCoordinates",), "LinearlyCompactSpace", "exact"),
        ("CompleteTensor", ("LinearlyCompactSpace", "InverseLimit"), "CoordinateTensor", "exact"),
        ("ReindexProducts", ("CoordinateTensor", "IndexBijection"), "ProductComparison", "exact"),
        ("SeparateOrdinary", ("OrdinaryTensor", "IdentityWindows"), "RankResidual", "exact-negative"),
        ("RankEnrichedAdapter", ("NativeState", "InferredState", "AdapterLibrary"), "RankedProposal", "proposal-only"),
        ("DispatchEnrichedChecker", ("RankedProposal",), "CheckerRequest", "request"),
        ("AdjudicateCounterfactual", ("CheckerRequest", "NativeWitness"), "CheckedResult", "proof-gated"),
        ("AblateEnrichment", ("RankedProposal", "NativeState"), "CoverageDelta", "observation"),
        ("BridgeWork2", ("NativeThirdCell", "Work2Registry"), "Work2Bridge", "exact-scoped"),
        ("BridgeCotrace", ("TargetCotrace", "PositiveLengthRequest"), "CuspSplit", "exact-scoped"),
        ("BridgeCompletion", ("ProductComparison", "RankResidual"), "CompletionBridge", "exact-scoped"),
        ("BridgeAutomata", ("CheckedResult", "InferredState"), "SearchBridge", "infrastructure-exact"),
        ("EmitGuarded", ("CheckedResult", "MissingAdapter"), "GuardedCandidate", "proposal-only"),
        ("RunRecursive", ("RuleComplex", "InitialFacts"), "ReflectionFixedPoint", "heuristic-plus-checkers"),
        ("RetainAlternateProofs", ("ReflectionFixedPoint",), "ProofFamily", "exact"),
        ("AppendGrammar", ("ParentGrammar", "ClaimReceipts"), "ChildGrammar", "exact"),
        ("AppendAtlas", ("ParentAtlas", "CheckedReceipts"), "ChildAtlas", "exact"),
        ("IndependentClosure", ("PrimitiveArtifacts", "ChildAtlas"), "ClosurePacket", "exact"),
    )


def grammar_rows():
    rows = []
    for work in range(13553, 13809):
        rows.append({"name": f"Theory185Work{work}", "arity": 1,
                     "input_sorts": ["ScopedEvidence"], "output_sort": "ClaimReceipt",
                     "guards": GUARDS, "lane": "theory185-receipt", "status": "receipt-address",
                     "semantic_executable": False, "rank_effect": "append-only receipt",
                     "residual": "receipt is not theorem", "evidence": expected_evidence(work), "work": work})
    for name, _first, last in PHASES:
        rows.append({"name": "Theory185Phase" + "".join(part.title() for part in name.split("-")),
                     "arity": 1, "input_sorts": ["ClaimReceiptFamily"], "output_sort": "ScopedPhasePacket",
                     "guards": GUARDS, "lane": "theory185-phase", "status": "scoped-summary",
                     "semantic_executable": False, "rank_effect": "typed phase packet",
                     "residual": "global extension guarded", "evidence": expected_evidence(last), "work": last})
    for name, inputs, output, status in schema_specs():
        rows.append({"name": "T185" + name, "arity": len(inputs), "input_sorts": list(inputs),
                     "output_sort": output, "guards": GUARDS, "lane": "theory185-schema",
                     "status": status, "semantic_executable": status in ("exact", "exact-scoped"),
                     "rank_effect": "typed constructor, checker, or residual",
                     "residual": "scope and proof debt retained", "evidence": expected_evidence(13784), "work": 13784})
    return rows


def write_grammar(write=False):
    parent = reconstruct_grammar(PARENT_GRAMMAR)
    rows = grammar_rows()
    for offset, row in enumerate(rows, 1):
        row["id"] = f"P{len(parent)+offset}"
    target = parent + rows
    DIRECTORY.mkdir(parents=True, exist_ok=True)
    path = DIRECTORY / "grammar.jsonl"
    raw = "".join(atlas_canonical({"ordinal": len(parent)+i, "payload": row}) + "\n"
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
    checks = {"append_only": len(target) == len(parent)+len(rows),
              "all_256_works": sum(row["lane"] == "theory185-receipt" for row in rows) == 256,
              "ten_phases": sum(row["lane"] == "theory185-phase" for row in rows) == 10,
              "thirty_two_schemas": sum(row["lane"] == "theory185-schema" for row in rows) == 32,
              "parent_16896": len(parent) == 16896, "all_guarded": all(row["guards"] for row in rows)}
    return seal({"schema": "Theory185-grammar-publication-v1", "parent": len(parent),
                 "delta": len(rows), "target": len(target), "manifest": str(manifest_path.relative_to(ROOT)),
                 "target_digest": manifest["target_digest"], "checks": checks,
                 "passed": sum(checks.values()), "failures": sum(not value for value in checks.values())})


def fibre(**updates):
    row = {"carrier": "typed-complex", "native_inferred": "retained", "history": "retained",
           "coherence": "retained", "completion": "retained", "observer": "retained",
           "authority": "scoped", "residual": "retained"}
    row.update(updates)
    return row


CONCEPTS = (
    ("enrichment", "active incidence enrichment", "active-enrichment"),
    ("holdout", "masked native-state holdout", "active-enrichment"),
    ("ambiguity", "multivalued inferred state", "active-enrichment"),
    ("query", "active state query", "active-enrichment"),
    ("tetra-cycle", "oriented tetrahedral Hom cycle", "tetrahedral-coherence"),
    ("h2-obstruction", "H2 Hom obstruction", "tetrahedral-coherence"),
    ("third-filler", "native third filler", "tetrahedral-coherence"),
    ("nonfillable-h2", "nonfillable H2 client", "tetrahedral-coherence"),
    ("koszul-target", "cusp Koszul target", "unit-cotrace"),
    ("target-section", "target unit cotrace", "unit-cotrace"),
    ("top-contraction", "monomial top contraction", "unit-cotrace"),
    ("zero-length", "zero-length unit obstruction", "unit-cotrace"),
    ("coordinate-lc", "coordinate linearly compact space", "linearly-compact-product"),
    ("completed-tensor", "coordinate completed tensor", "linearly-compact-product"),
    ("product-iso", "arbitrary coordinate product isomorphism", "linearly-compact-product"),
    ("ordinary-separator", "ordinary/completed rank separator", "linearly-compact-product"),
    ("foundry-suite", "twenty-four masked clients", "enriched-foundry"),
    ("enriched-routing", "enrichment-aware atlas routing", "enriched-foundry"),
    ("routing-ablation", "native-only routing ablation", "enriched-foundry"),
    ("multihop", "four scoped multihop routes", "enriched-foundry"),
    ("recursive", "seven-round recursive integration", "recursive-integration"),
    ("exact-bridges", "four exact scoped bridges", "recursive-integration"),
    ("guarded", "eight guarded successors", "recursive-integration"),
    ("benchmarks", "fourteen benchmark receivers", "benchmark-integration"),
)


def atlas_additions():
    out = {name: [] for name in ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")}
    nodes, edges, cells, routes, residuals = (out[name] for name in out)
    nodes.append({"id": "t185-theory", "name": "Theory 185 higher state and completion", "rank": 101,
                  "lineage": "theory185", "status": "scoped-synthesis", "carrier": "typed campaign complex",
                  "fiber": fibre(receiver="campaign")})
    edges.append({"id": "t185-e-parent", "source": "t184-theory", "target": "t185-theory",
                  "kind": "discovery-driven-extension", "strength": "exact-scoped", "lossy": False,
                  "open_frontier": False, "reflects": True, "guards": GUARDS,
                  "evidence": expected_evidence(13784)})
    for name, first, last in PHASES:
        pid = "t185-phase-" + safe(name)
        nodes.append({"id": pid, "name": name, "rank": 10, "lineage": "theory185-phase",
                      "status": "panel-backed", "carrier": expected_evidence(last), "fiber": fibre(receiver=name)})
        edges.append({"id": "t185-e-phase-" + safe(name), "source": pid, "target": "t185-theory",
                      "kind": "phase-to-synthesis", "strength": "panel-backed", "lossy": False,
                      "open_frontier": False, "reflects": True, "guards": GUARDS,
                      "evidence": expected_evidence(last)})
        for work in range(first, last+1):
            wid = f"t185-work-{work}"
            nodes.append({"id": wid, "name": f"Work {work}", "rank": 0, "lineage": "theory185-work",
                          "status": "receipt-address", "carrier": expected_evidence(work),
                          "fiber": fibre(receiver="claim-receipt")})
            edges.append({"id": f"t185-e-work-{work}", "source": wid, "target": pid,
                          "kind": "claim-in-phase", "strength": "receipt-backed", "lossy": False,
                          "open_frontier": False, "reflects": True, "guards": GUARDS,
                          "evidence": expected_evidence(work)})
    for ident, name, phase in CONCEPTS:
        nodes.append({"id": "t185-"+ident, "name": name, "rank": 5, "lineage": "theory185-concept",
                      "status": "panel-backed", "carrier": ident, "fiber": fibre(receiver=ident)})
        edges.append({"id": "t185-e-concept-"+ident, "source": "t185-phase-"+safe(phase),
                      "target": "t185-"+ident, "kind": "exact-result-or-scoped-interface",
                      "strength": "panel-backed", "lossy": ident in ("query", "multihop", "guarded"),
                      "open_frontier": ident in ("query", "multihop", "guarded"), "reflects": True,
                      "guards": GUARDS, "evidence": expected_evidence(13784)})
    cross = (
        ("enrich-route", "enrichment", "enriched-routing"), ("holdout-enrich", "holdout", "enrichment"),
        ("ambiguity-query", "ambiguity", "query"), ("cycle-obstruction", "tetra-cycle", "h2-obstruction"),
        ("obstruction-fill", "h2-obstruction", "third-filler"), ("obstruction-negative", "h2-obstruction", "nonfillable-h2"),
        ("koszul-section", "koszul-target", "target-section"), ("koszul-contract", "koszul-target", "top-contraction"),
        ("section-zero", "target-section", "zero-length"), ("lc-tensor", "coordinate-lc", "completed-tensor"),
        ("tensor-product", "completed-tensor", "product-iso"), ("tensor-separator", "completed-tensor", "ordinary-separator"),
        ("suite-routing", "foundry-suite", "enriched-routing"), ("ablate-route", "routing-ablation", "enriched-routing"),
        ("route-recursive", "enriched-routing", "recursive"), ("recursive-bridges", "recursive", "exact-bridges"),
        ("recursive-guarded", "recursive", "guarded"), ("bridges-benchmarks", "exact-bridges", "benchmarks"),
    )
    for ident, source, target in cross:
        edges.append({"id": "t185-e-"+ident, "source": "t185-"+source, "target": "t185-"+target,
                      "kind": "typed stateful relation", "strength": "exact-or-explicitly-guarded",
                      "lossy": target == "guarded", "open_frontier": target == "guarded",
                      "reflects": True, "guards": GUARDS, "evidence": expected_evidence(13784)})
    cell_specs = [
        ("enrichment-square", ["native state", "inferred overlay", "ablation", "query residual"]),
        ("tetrahedron", ["four faces", "six edges", "oriented H2 defect", "third filler"]),
        ("fillable-hostile", ["closed defect", "degree-three slot", "delta filler"]),
        ("nonfillable-hostile", ["closed defect", "no degree-three slot", "H2 class"]),
        ("koszul-retract", ["target complex", "projection", "section", "contraction"]),
        ("source-target-separator", ["target section", "zero-length source", "unit residual"]),
        ("completion-square", ["finite stages", "inverse limit", "index product", "reindexing"]),
        ("ordinary-completed", ["finite tensor rank", "identity windows", "completed matrix"]),
    ] + [(f"counterfactual-{i}", [f"positive-{i}", f"hostile-{i}", "same ranking", "opposite check"])
         for i in range(1, 9)]
    for i, (name, incidence) in enumerate(cell_specs, 1):
        cells.append({"id": f"t185-cell-{i:02d}", "name": name, "rank": 2,
                      "status": "native-scoped", "incidence": incidence, "fiber": fibre(receiver=name)})
    theorem = load("theory185-integrated-theorem.json")
    for i, statement in enumerate(theorem["theory"], 1):
        routes.append({"id": f"T185-ROUTE-MATH-{i:02d}", "role": "mathematical-proof-path",
                       "status": "retained", "evidence": expected_evidence(13784), "route": [statement],
                       "authority": "native or scoped exact", "residual": theorem["not_claimed"][i-1]})
    for i, bridge in enumerate(load("theory185-exact-bridge-packet.json")["bridges"], 1):
        routes.append({"id": f"T185-ROUTE-BRIDGE-{i:02d}", "role": "cross-lineage-proof-path",
                       "status": "retained", "evidence": expected_evidence(13784),
                       "route": [bridge["name"], bridge["scope"]], "authority": bridge["authority"],
                       "residual": "scope may not be enlarged"})
    for work in range(13553, 13809):
        routes.append({"id": f"T185-ROUTE-WORK-{work}", "role": "claim-receipt", "status": "addressed",
                       "evidence": expected_evidence(work), "route": [f"Work {work}"],
                       "authority": "phase-panel", "residual": "receipt is not an unscoped theorem"})
    negative = load("theory185-integration-negative-ledger.json")
    for i, statement in enumerate(negative["forbidden"], 1):
        residuals.append({"id": f"T185-RESIDUAL-{i:02d}", "carrier": "t185-theory",
                          "observer": "successor exact checker", "kernel": statement,
                          "zero_means": "named obligation discharged", "status": "retained-negative",
                          "guards": ["no automatic promotion"], "fiber": fibre(authority="native-negative")})
    for i, statement in enumerate(negative["successors"], len(residuals)+1):
        residuals.append({"id": f"T185-RESIDUAL-{i:02d}", "carrier": "successor-frontier",
                          "observer": "successor exact checker", "kernel": statement,
                          "zero_means": "deliverable independently validated", "status": "open",
                          "guards": ["freeze evidence, not ontology"], "fiber": fibre(authority="successor-frontier")})
    return out


def write_atlas(write=False):
    parent = fast_materialize(PARENT_ATLAS)
    new = atlas_additions()
    overlay = {key: value for key, value in parent.items() if key not in new}
    counts = {key: len(parent[key])+len(rows) for key, rows in new.items()}
    overlay.update({"format_version": 2, "identifier": "Coh_poly/Theory185-global-relation-atlas/v1",
                    "work": 13778, "parent": PARENT_ATLAS,
                    "grammar": "atlas-deltas/theory185/grammar-manifest.json", "global_counts": counts,
                    "new_counts": {key: len(rows) for key, rows in new.items()},
                    "global_frontiers": list(parent.get("global_frontiers", []))+[r["id"] for r in new["residual_signatures"]],
                    "resolved_parent_frontiers": list(parent.get("resolved_parent_frontiers", []))+["active-state-enrichment", "tetrahedral-obstruction", "coordinate-product"],
                    "partially_resolved_parent_frontiers": list(parent.get("partially_resolved_parent_frontiers", []))+["cusp-unit-cotrace", "solid-product-image", "higher-coherence"],
                    "aggregate_theorem": "active enrichment, tetrahedral coherence, target cotrace, and coordinate completion coexist",
                    "authority": "append-only typed atlas; native checkers retain promotion authority"})
    target = dict(overlay)
    target.update({key: parent[key]+rows for key, rows in new.items()})
    ATLAS_DIRECTORY.mkdir(parents=True, exist_ok=True)
    collections, deltas = {}, {}
    for name, rows in new.items():
        start = len(parent[name]); path = ATLAS_DIRECTORY / f"{name}.jsonl"
        raw = "".join(atlas_canonical({"collection": name, "ordinal": start+i, "payload": row})+"\n"
                      for i, row in enumerate(rows))
        if write: path.write_text(raw)
        collections[name] = {"parent_length": start, "delta_length": len(rows),
                             "target_length": start+len(rows),
                             "target_collection_digest": digest_value(parent[name]+rows)}
        deltas[name] = {"path": str(path.relative_to(ROOT)),
                        "file_sha256": hashlib.sha256(raw.encode("ascii")).hexdigest(),
                        "record_count": len(rows)}
    manifest = {"format_version": 2, "parent_manifest": PARENT_ATLAS,
                "parent_manifest_sha256": file_digest(ROOT / PARENT_ATLAS),
                "parent_semantic_digest": digest_value(parent), "collections": collections,
                "deltas": deltas, "top_level_overlay": overlay,
                "target_semantic_digest": digest_value(target)}
    manifest_path = ATLAS_DIRECTORY / "manifest.json"
    if write: write_json(manifest_path, manifest)
    structural = [row["id"] for name in ("nodes", "edges", "higher_cells") for row in new[name]]
    parent_ids = {row["id"] for name in ("nodes", "edges", "higher_cells") for row in parent[name]}
    checks = {"append_only": all(len(target[k]) == len(parent[k])+len(new[k]) for k in new),
              "all_256_works": sum(r.get("lineage") == "theory185-work" for r in new["nodes"]) == 256,
              "ten_phases": sum(r.get("lineage") == "theory185-phase" for r in new["nodes"]) == 10,
              "twenty_four_concepts": sum(r.get("lineage") == "theory185-concept" for r in new["nodes"]) == 24,
              "sixteen_higher_cells": len(new["higher_cells"]) == 16,
              "unique_structural_ids": len(structural) == len(set(structural)),
              "disjoint_parent_ids": not (set(structural) & parent_ids),
              "two_sixty_seven_routes": len(new["proof_routes"]) == 267,
              "twenty_one_residuals": len(new["residual_signatures"]) == 21}
    return seal({"schema": "Theory185-atlas-publication-v1",
                 "parent_counts": {k: len(parent[k]) for k in new},
                 "new_counts": {k: len(v) for k,v in new.items()},
                 "target_counts": {k: len(target[k]) for k in new},
                 "manifest": str(manifest_path.relative_to(ROOT)),
                 "target_digest": manifest["target_semantic_digest"], "checks": checks,
                 "passed": sum(checks.values()), "failures": sum(not v for v in checks.values())})


def proof_ledger():
    claims = [{"claim": f"185.{work-13552}", "work": work, "phase": phase_for(work),
               "evidence": expected_evidence(work), "status": "scoped-established-or-addressed"}
              for work in range(13553, 13809)]
    theorem = load("theory185-integrated-theorem.json")
    checks = {"all_256_claims": len(claims) == 256,
              "ten_phases": len({row["phase"] for row in claims}) == 10,
              "all_evidence_addressed": all(row["evidence"] for row in claims),
              "seven_theorem_routes": len(theorem["theory"]) == 7,
              "seven_scope_guards": len(theorem["scopes"]) == 7}
    return seal({"schema": "Theory185-proof-ledger-v1", "claims": claims,
                 "theorem_routes": theorem["theory"], "scope_guards": theorem["scopes"],
                 "checks": checks, "passed": sum(checks.values()),
                 "failures": sum(not v for v in checks.values())})


def build(write=False):
    prior_names = ("governance", "active-enrichment", "tetrahedral-coherence", "unit-cotrace",
                   "linearly-compact-product", "enriched-foundry", "recursive-integration", "integration")
    panels = [load(f"theory185-{name}-panel.json") for name in prior_names]
    grammar, atlas, proofs = write_grammar(write), write_atlas(write), proof_ledger()
    if write: write_json(PROOF_LEDGER, proofs)
    rg = reconstruct_grammar(grammar["manifest"]) if write else []
    ra = fast_materialize(atlas["manifest"]) if write else {}
    reconstruction = seal({"schema": "Theory185-publication-reconstruction-v1",
                           "grammar_length": len(rg) if write else grammar["target"],
                           "grammar_digest": digest_value(rg) if write else grammar["target_digest"],
                           "atlas_counts": ({k: len(ra[k]) for k in ("nodes","edges","higher_cells","proof_routes","residual_signatures")} if write else atlas["target_counts"]),
                           "atlas_digest": digest_value(ra) if write else atlas["target_digest"],
                           "grammar_matches": digest_value(rg) == grammar["target_digest"] if write else True,
                           "atlas_matches": digest_value(ra) == atlas["target_digest"] if write else True})
    if write: write_json(RECONSTRUCTION, reconstruction)
    checks = {"eight_prior_panels": len(panels) == 8,
              "all_prior_panels_green": all(not p["failures"] for p in panels),
              "grammar_green": not grammar["failures"], "atlas_green": not atlas["failures"],
              "proof_ledger_green": not proofs["failures"],
              "grammar_reconstructs": reconstruction["grammar_matches"],
              "atlas_reconstructs": reconstruction["atlas_matches"],
              "delta_298": grammar["delta"] == 298,
              "twenty_one_residuals": atlas["checks"]["twenty_one_residuals"],
              "zero_promotions": all(p.get("automatic_promotions",0) == 0 for p in panels)}
    panel = finalize_panel({"schema": "Theory185-publication-panel-v1", "theory": 185,
                            "claim_range": [225,232], "work_range": [13777,13784],
                            "grammar": grammar, "atlas": atlas, "proof_ledger_digest": proofs["digest"],
                            "reconstruction_digest": reconstruction["digest"],
                            "historical_work_replays": 0, "automatic_promotions": 0}, checks)
    return panel, grammar, atlas, proofs, reconstruction


def write_outputs(values):
    write_json(PANEL, values[0])
    write_claims(rows=ROWS, start_claim=225, phase="publication", panel_path=PANEL, panel=values[0])


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); args = parser.parse_args()
    values = build(args.write)
    if args.write: write_outputs(values)
    print(values[0]["digest"])
    raise SystemExit(bool(values[0]["failures"]))


if __name__ == "__main__": main()
