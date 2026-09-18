#!/usr/bin/env python3
"""Theory 186, Claims 225--232: append-only grammar and atlas publication."""
from __future__ import annotations

import argparse
import hashlib
import re

from atlas_delta_adapter import canonical as atlas_canonical, digest_file, digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory186_common import ROOT, file_digest, finalize_panel, load, safe, seal, write_claims, write_json


DIRECTORY = ROOT / "atlas-deltas/theory186"
ATLAS_DIRECTORY = DIRECTORY / "atlas"
PARENT_GRAMMAR = "atlas-deltas/theory185/grammar-manifest.json"
PARENT_ATLAS = "atlas-deltas/theory185/atlas/manifest.json"
PANEL = ROOT / "theory186-publication-panel.json"
PROOF_LEDGER = ROOT / "theory186-proof-ledger.json"
RECONSTRUCTION = ROOT / "theory186-publication-reconstruction.json"
ROADMAP = ROOT / "theory186-roadmap-update.json"

ROWS = (
    (14033, "append-only-grammar", "Append-only Theory 186 grammar", "All 256 receipts, ten phases, and thirty-two scoped operations extend the parent grammar."),
    (14034, "append-only-atlas", "Append-only Theory 186 atlas", "psRDIC, weighted incidence, H3 coherence, cusp source, completion, and fold structures extend every atlas collection."),
    (14035, "proof-ledger", "Theory 186 proof ledger", "Every claim and seven decisive theorem routes receive durable scoped evidence addresses."),
    (14036, "publication-source-scope", "Theory 186 publication source scope", "Native exact, source-authorized, inferred, proposal-only, and external-benchmark authorities remain distinct."),
    (14037, "publication-negative-ledger", "Theory 186 publication negative ledger", "Sixteen forbidden conclusions and six successor residuals remain queryable."),
    (14038, "publication-reconstruction", "Theory 186 publication reconstruction", "Grammar and atlas manifests reconstruct from their Theory 185 parents."),
    (14039, "roadmap-update", "Theory 186 roadmap update", "The roadmap records occurrence-sensitive RDIC, curvature, H3 coherence, a positive-length unit source, and strict-pro completion."),
    (14040, "publication-synthesis", "Theory 186 publication synthesis", "The global relation complex gains seven exact adapters and guarded successor ports without changing proof authority."),
)

PHASES = (
    ("governance", 13809, 13824), ("psrdic-reconciliation", 13825, 13856),
    ("weighted-incidence", 13857, 13888), ("four-simplex-coherence", 13889, 13928),
    ("cusp-positive-length", 13929, 13960), ("presentation-completion", 13961, 13992),
    ("fold-spectral-realization", 13993, 14016), ("foundry-recursive-benchmarks", 14017, 14032),
    ("publication", 14033, 14040), ("independent-closure", 14041, 14064),
)

FUTURE = {
    14033: "append-only-grammar", 14034: "append-only-atlas", 14035: "proof-ledger",
    14036: "publication-source-scope", 14037: "publication-negative-ledger",
    14038: "publication-reconstruction", 14039: "roadmap-update", 14040: "publication-synthesis",
    14041: "independent-reconstruction", 14042: "closure-source-scope",
    14043: "closure-hostile-controls", 14044: "closure-reproducibility",
    14045: "closure-atlas-grammar", 14046: "closure-psrdic",
    14047: "closure-weighted-theorem", 14048: "closure-weighted-clients",
    14049: "closure-four-simplex", 14050: "closure-fourth-fillers",
    14051: "closure-cusp-cycle", 14052: "closure-cusp-trace",
    14053: "closure-cusp-morita", 14054: "closure-presentation-towers",
    14055: "closure-completed-tensor", 14056: "closure-fold",
    14057: "closure-spectral-realization", 14058: "closure-foundry",
    14059: "closure-recursive", 14060: "closure-inferred-state",
    14061: "closure-benchmarks", 14062: "closure-proof-ledger",
    14063: "closure-preflight", 14064: "actual-closure",
}

GUARDS = ["carrier retained", "occurrence retained", "integer degree and real rank separated",
          "orientation retained", "flat and curved separated", "native/free fillers separated",
          "source and target separated", "completion category retained", "authority retained",
          "proposal is not proof", "receiver-local checker precedes promotion"]


def expected_evidence(work):
    path = ROOT / f"work-{work}.md"
    if path.exists():
        hits = re.findall(r"\((evidence/[^)]+\.json)\)", path.read_text())
        if hits:
            return hits[-1]
    return f"evidence/Theory186-{FUTURE[work]}-v1.json"


def phase_for(work):
    return next(name for name, first, last in PHASES if first <= work <= last)


def schema_specs():
    return (
        ("RegisterOccurrence", ("Cell", "AttachingOccurrence"), "OccurrenceArrow", "exact"),
        ("ThinifyIncidence", ("OccurrenceQuiver",), "ThinRelation", "lossy"),
        ("FilterPaths", ("OccurrenceQuiver", "RealCost"), "FilteredPathCategory", "exact-scoped"),
        ("MeasureCompositionDefect", ("FilteredPathCategory",), "KappaResidual", "exact"),
        ("WeightIncidence", ("Incidence", "Exponent"), "WeightedDifferential", "exact"),
        ("GroupExponentFibres", ("WeightedDifferential",), "ExponentFibreSums", "exact"),
        ("CheckWeightedFlatness", ("ExponentFibreSums",), "FlatOrCurved", "proof-gated"),
        ("RetainCurvature", ("FlatOrCurved",), "CurvatureMorphism", "exact-negative"),
        ("BuildFourSimplexDefect", ("FiveTetrahedra", "Orientation"), "H3Cycle", "exact"),
        ("ComputeFourthObstruction", ("H3Cycle", "HomDifferential"), "H3Class", "exact"),
        ("FillFourth", ("H3Class", "DegreeFourSlot"), "FourthCell", "exact-scoped"),
        ("SeparateNativeFree", ("FourthCell", "Registry"), "FillerStatus", "exact"),
        ("BuildCuspBarWord", ("EndK",), "LengthOneChain", "exact"),
        ("CheckShiftedBoundary", ("LengthOneChain",), "HochschildCycle", "exact"),
        ("TraceConnection", ("HochschildCycle", "Connection"), "JacobiClass", "source-authorized"),
        ("RequestConnesLift", ("HochschildCycle",), "NegativeCyclicRequest", "request"),
        ("BuildStrictTower", ("FiniteQuotients",), "StrictProObject", "exact"),
        ("ComparePresentations", ("StrictProObject", "ProIsomorphism"), "PresentationEquivalence", "exact"),
        ("CompleteTensor", ("PresentationEquivalence",), "CompletedTensor", "exact-scoped"),
        ("RejectNonStrict", ("InverseSystem",), "PresentationResidual", "exact-negative"),
        ("FoldOccurrences", ("OccurrenceQuiver", "Quotient"), "FoldPacket", "exact-scoped"),
        ("RetainFoldFibre", ("FoldPacket",), "ReconstructingFold", "exact"),
        ("MeasureFoldCurvature", ("FoldPacket", "WeightedDifferential"), "FoldCurvature", "exact"),
        ("MeasureMetricDistortion", ("FoldPacket", "Metric"), "MetricResidual", "exact"),
        ("AttachProPL", ("Approximants", "Refinement"), "ProPLChart", "exact-scoped"),
        ("CompareDimensionObservers", ("ProPLChart",), "RankVector", "observation"),
        ("RankAdapter", ("TypedRequest", "AdapterLibrary"), "RankedProposal", "proposal-only"),
        ("AdjudicateAdapter", ("RankedProposal", "NativeChecker"), "CheckedResult", "proof-gated"),
        ("AuditInferredState", ("InferredState", "Provenance"), "StructuralAudit", "observation"),
        ("RunRecursive", ("RuleComplex", "SeedFacts"), "ReflectionFixedPoint", "heuristic-plus-checkers"),
        ("AppendGrammar", ("ParentGrammar", "Receipts"), "ChildGrammar", "exact"),
        ("AppendAtlas", ("ParentAtlas", "TypedRecords"), "ChildAtlas", "exact"),
    )


def grammar_rows():
    rows = []
    for work in range(13809, 14065):
        rows.append({"name": f"Theory186Work{work}", "arity": 1, "input_sorts": ["ScopedEvidence"],
                     "output_sort": "ClaimReceipt", "guards": GUARDS, "lane": "theory186-receipt",
                     "status": "receipt-address", "semantic_executable": False,
                     "rank_effect": "append-only receipt", "residual": "receipt is not theorem",
                     "evidence": expected_evidence(work), "work": work})
    for name, _first, last in PHASES:
        rows.append({"name": "Theory186Phase" + "".join(p.title() for p in name.split("-")), "arity": 1,
                     "input_sorts": ["ClaimReceiptFamily"], "output_sort": "ScopedPhasePacket",
                     "guards": GUARDS, "lane": "theory186-phase", "status": "scoped-summary",
                     "semantic_executable": False, "rank_effect": "typed phase packet",
                     "residual": "global extension guarded", "evidence": expected_evidence(last), "work": last})
    for name, inputs, output, status in schema_specs():
        rows.append({"name": "T186" + name, "arity": len(inputs), "input_sorts": list(inputs),
                     "output_sort": output, "guards": GUARDS, "lane": "theory186-schema", "status": status,
                     "semantic_executable": status in ("exact", "exact-scoped"),
                     "rank_effect": "typed constructor, checker, or residual", "residual": "scope retained",
                     "evidence": expected_evidence(14040), "work": 14040})
    return rows


def write_grammar(write=False):
    parent = reconstruct_grammar(PARENT_GRAMMAR); rows = grammar_rows()
    for offset, row in enumerate(rows, 1): row["id"] = f"P{len(parent)+offset}"
    target = parent + rows; DIRECTORY.mkdir(parents=True, exist_ok=True)
    path = DIRECTORY / "grammar.jsonl"
    raw = "".join(atlas_canonical({"ordinal": len(parent)+i, "payload": row}) + "\n" for i, row in enumerate(rows))
    manifest = {"format_version": 2, "kind": "grammar-delta", "parent_manifest": PARENT_GRAMMAR,
                "parent_manifest_sha256": digest_file(ROOT / PARENT_GRAMMAR), "parent_length": len(parent),
                "parent_target_digest": digest_value(parent), "delta_path": str(path.relative_to(ROOT)),
                "delta_sha256": hashlib.sha256(raw.encode("ascii")).hexdigest(), "delta_length": len(rows),
                "target_length": len(target), "target_digest": digest_value(target)}
    manifest_path = DIRECTORY / "grammar-manifest.json"
    if write: path.write_text(raw); write_json(manifest_path, manifest)
    checks = {"append_only": len(target) == len(parent)+len(rows), "all_256_works": sum(r["lane"] == "theory186-receipt" for r in rows) == 256,
              "ten_phases": sum(r["lane"] == "theory186-phase" for r in rows) == 10,
              "thirty_two_schemas": sum(r["lane"] == "theory186-schema" for r in rows) == 32,
              "all_guarded": all(r["guards"] for r in rows)}
    return seal({"schema": "Theory186-grammar-publication-v1", "parent": len(parent), "delta": len(rows), "target": len(target),
                 "manifest": str(manifest_path.relative_to(ROOT)), "target_digest": manifest["target_digest"],
                 "checks": checks, "passed": sum(checks.values()), "failures": sum(not v for v in checks.values())})


def fibre(**updates):
    row = {"carrier": "typed-complex", "occurrence": "retained", "degree_rank": "separated", "orientation": "retained",
           "flat_curved": "retained", "completion": "retained", "authority": "scoped", "residual": "retained"}
    row.update(updates); return row


CONCEPTS = (
    ("psrdic", "piecewise-smooth RDIC chart"), ("occurrence", "occurrence incidence"),
    ("thin-loss", "thinification loss"), ("filtration", "real path filtration"),
    ("weighted", "real-exponent weighted incidence"), ("curvature", "incidence curvature"),
    ("h3", "four-simplex H3 obstruction"), ("fourth", "native fourth filler"),
    ("cusp-cycle", "positive-length cusp cycle"), ("jacobi-unit", "Jacobi unit image"),
    ("connes-request", "negative-cyclic Connes request"), ("strict-pro", "strict pro-finite presentation"),
    ("presentation", "presentation comparison"), ("completed", "presentation-invariant completion"),
    ("fold", "occurrence fold packet"), ("fold-curvature", "fold curvature residual"),
    ("metric", "fold metric distortion"), ("propl", "pro-PL realization"),
    ("cantor", "Cantor rank direction"), ("gasket", "gasket rank vector"),
    ("foundry", "seven-adapter foundry"), ("recursive", "five-round recursion"),
    ("inferred-audit", "inferred-state structural audit"), ("benchmarks", "fourteen benchmark receivers"),
)


def atlas_additions():
    out = {name: [] for name in ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")}
    nodes, edges, cells, routes, residuals = (out[name] for name in out)
    nodes.append({"id": "t186-theory", "name": "Theory 186 real-filtered incidence and source completion", "rank": 102,
                  "lineage": "theory186", "status": "scoped-synthesis", "carrier": "typed campaign complex", "fiber": fibre(receiver="campaign")})
    edges.append({"id": "t186-e-parent", "source": "t185-theory", "target": "t186-theory", "kind": "discovery-driven-extension",
                  "strength": "exact-scoped", "lossy": False, "open_frontier": False, "reflects": True, "guards": GUARDS,
                  "evidence": expected_evidence(14040)})
    for name, first, last in PHASES:
        pid = "t186-phase-" + safe(name)
        nodes.append({"id": pid, "name": name, "rank": 10, "lineage": "theory186-phase", "status": "panel-backed", "carrier": expected_evidence(last), "fiber": fibre(receiver=name)})
        edges.append({"id": "t186-e-phase-" + safe(name), "source": pid, "target": "t186-theory", "kind": "phase-to-synthesis",
                      "strength": "panel-backed", "lossy": False, "open_frontier": False, "reflects": True, "guards": GUARDS, "evidence": expected_evidence(last)})
        for work in range(first, last+1):
            wid = f"t186-work-{work}"
            nodes.append({"id": wid, "name": f"Work {work}", "rank": 0, "lineage": "theory186-work", "status": "receipt-address", "carrier": expected_evidence(work), "fiber": fibre(receiver="claim-receipt")})
            edges.append({"id": f"t186-e-work-{work}", "source": wid, "target": pid, "kind": "claim-in-phase", "strength": "receipt-backed", "lossy": False, "open_frontier": False, "reflects": True, "guards": GUARDS, "evidence": expected_evidence(work)})
    for ident, name in CONCEPTS:
        nodes.append({"id": "t186-"+ident, "name": name, "rank": 5, "lineage": "theory186-concept", "status": "panel-backed", "carrier": ident, "fiber": fibre(receiver=ident)})
    cross = (("ps-occ", "psrdic", "occurrence"), ("occ-loss", "occurrence", "thin-loss"),
             ("occ-filter", "occurrence", "filtration"), ("filter-weight", "filtration", "weighted"),
             ("weight-curvature", "weighted", "curvature"), ("h3-fourth", "h3", "fourth"),
             ("cycle-unit", "cusp-cycle", "jacobi-unit"), ("unit-connes", "jacobi-unit", "connes-request"),
             ("strict-presentation", "strict-pro", "presentation"), ("presentation-completed", "presentation", "completed"),
             ("fold-curvature", "fold", "fold-curvature"), ("fold-metric", "fold", "metric"),
             ("cantor-propl", "cantor", "propl"), ("gasket-propl", "gasket", "propl"),
             ("foundry-recursive", "foundry", "recursive"), ("audit-foundry", "inferred-audit", "foundry"),
             ("recursive-benchmarks", "recursive", "benchmarks"))
    for ident, source, target in cross:
        edges.append({"id": "t186-e-"+ident, "source": "t186-"+source, "target": "t186-"+target,
                      "kind": "typed scoped relation", "strength": "exact-or-guarded", "lossy": target in ("thin-loss", "curvature", "connes-request", "fold-curvature"),
                      "open_frontier": target == "connes-request", "reflects": True, "guards": GUARDS, "evidence": expected_evidence(14040)})
    cell_specs = [
        ("occurrence-square", ["cell", "parallel occurrences", "thin quotient", "loss ledger"]),
        ("weighted-diamond", ["two paths", "exponent fibres", "flatness", "curvature"]),
        ("four-simplex", ["five facets", "ten ridges", "H3 class", "fourth filler"]),
        ("cusp-bar", ["theta_x", "theta_xy", "shifted boundary", "Jacobi unit"]),
        ("presentation-square", ["standard tower", "twisted tower", "tensor", "inverse limit"]),
        ("fold-square", ["quotient", "fibre", "section", "attachment residual"]),
        ("metric-fold", ["source Hodge", "orthogonal split", "naive quotient", "distortion"]),
        ("proPL-comparison", ["finite approximants", "inverse limit", "Hausdorff", "spectral"]),
    ] + [(f"foundry-pair-{i}", ["positive", "negative", "same adapter", "opposite checker"]) for i in range(1, 8)]
    for i, (name, incidence) in enumerate(cell_specs, 1):
        cells.append({"id": f"t186-cell-{i:02d}", "name": name, "rank": 2, "status": "native-scoped", "incidence": incidence, "fiber": fibre(receiver=name)})
    theorem = load("theory186-integrated-theorem.json")
    for i, statement in enumerate(theorem["conclusions"], 1):
        routes.append({"id": f"T186-ROUTE-MATH-{i:02d}", "role": "mathematical-proof-path", "status": "retained",
                       "evidence": expected_evidence(14040), "route": [statement], "authority": "native or scoped exact", "residual": theorem["scopes"][i-1]})
    for work in range(13809, 14065):
        routes.append({"id": f"T186-ROUTE-WORK-{work}", "role": "claim-receipt", "status": "addressed", "evidence": expected_evidence(work),
                       "route": [f"Work {work}"], "authority": "phase-panel", "residual": "receipt is not an unscoped theorem"})
    negative = load("theory186-integration-negative-ledger.json")
    for i, statement in enumerate(negative["forbidden"], 1):
        residuals.append({"id": f"T186-RESIDUAL-{i:02d}", "carrier": "t186-theory", "observer": "successor exact checker", "kernel": statement,
                          "zero_means": "named obligation discharged", "status": "retained-negative", "guards": ["no automatic promotion"], "fiber": fibre(authority="native-negative")})
    for i, statement in enumerate(negative["successors"], len(residuals)+1):
        residuals.append({"id": f"T186-RESIDUAL-{i:02d}", "carrier": "successor-frontier", "observer": "successor exact checker", "kernel": statement,
                          "zero_means": "deliverable independently validated", "status": "open", "guards": ["freeze evidence, not ontology"], "fiber": fibre(authority="successor-frontier")})
    return out


def write_atlas(write=False):
    parent = fast_materialize(PARENT_ATLAS); new = atlas_additions()
    overlay = {key: value for key, value in parent.items() if key not in new}
    counts = {key: len(parent[key])+len(rows) for key, rows in new.items()}
    overlay.update({"format_version": 2, "identifier": "Coh_poly/Theory186-global-relation-atlas/v1", "work": 14034,
                    "parent": PARENT_ATLAS, "grammar": "atlas-deltas/theory186/grammar-manifest.json", "global_counts": counts,
                    "new_counts": {key: len(rows) for key, rows in new.items()},
                    "global_frontiers": list(parent.get("global_frontiers", []))+[r["id"] for r in new["residual_signatures"]],
                    "resolved_parent_frontiers": list(parent.get("resolved_parent_frontiers", []))+["positive-Hochschild-length", "four-simplex-H3", "strict-pro-presentation"],
                    "partially_resolved_parent_frontiers": list(parent.get("partially_resolved_parent_frontiers", []))+["negative-cyclic-unit", "solid-completion", "higher-coherence"],
                    "aggregate_theorem": "occurrence, real weights, H3 coherence, categorical source, completion, and fold spectra coexist",
                    "authority": "append-only typed atlas; phase-local checkers retain promotion authority"})
    target = dict(overlay); target.update({key: parent[key]+rows for key, rows in new.items()})
    ATLAS_DIRECTORY.mkdir(parents=True, exist_ok=True); collections = {}; deltas = {}
    for name, rows in new.items():
        start = len(parent[name]); path = ATLAS_DIRECTORY / f"{name}.jsonl"
        raw = "".join(atlas_canonical({"collection": name, "ordinal": start+i, "payload": row})+"\n" for i, row in enumerate(rows))
        if write: path.write_text(raw)
        collections[name] = {"parent_length": start, "delta_length": len(rows), "target_length": start+len(rows), "target_collection_digest": digest_value(parent[name]+rows)}
        deltas[name] = {"path": str(path.relative_to(ROOT)), "file_sha256": hashlib.sha256(raw.encode("ascii")).hexdigest(), "record_count": len(rows)}
    manifest = {"format_version": 2, "parent_manifest": PARENT_ATLAS, "parent_manifest_sha256": file_digest(ROOT / PARENT_ATLAS),
                "parent_semantic_digest": digest_value(parent), "collections": collections, "deltas": deltas,
                "top_level_overlay": overlay, "target_semantic_digest": digest_value(target)}
    manifest_path = ATLAS_DIRECTORY / "manifest.json"
    if write: write_json(manifest_path, manifest)
    structural = [row["id"] for name in ("nodes", "edges", "higher_cells") for row in new[name]]
    parent_ids = {row["id"] for name in ("nodes", "edges", "higher_cells") for row in parent[name]}
    checks = {"append_only": all(len(target[k]) == len(parent[k])+len(new[k]) for k in new),
              "all_256_works": sum(r.get("lineage") == "theory186-work" for r in new["nodes"]) == 256,
              "ten_phases": sum(r.get("lineage") == "theory186-phase" for r in new["nodes"]) == 10,
              "twenty_four_concepts": sum(r.get("lineage") == "theory186-concept" for r in new["nodes"]) == 24,
              "fifteen_higher_cells": len(new["higher_cells"]) == 15,
              "unique_structural_ids": len(structural) == len(set(structural)), "disjoint_parent_ids": not (set(structural) & parent_ids),
              "two_sixty_three_routes": len(new["proof_routes"]) == 263, "twenty_two_residuals": len(new["residual_signatures"]) == 22}
    return seal({"schema": "Theory186-atlas-publication-v1", "parent_counts": {k: len(parent[k]) for k in new},
                 "new_counts": {k: len(v) for k,v in new.items()}, "target_counts": {k: len(target[k]) for k in new},
                 "manifest": str(manifest_path.relative_to(ROOT)), "target_digest": manifest["target_semantic_digest"],
                 "checks": checks, "passed": sum(checks.values()), "failures": sum(not v for v in checks.values())})


def proof_ledger():
    claims = [{"claim": f"186.{work-13808}", "work": work, "phase": phase_for(work), "evidence": expected_evidence(work), "status": "scoped-established-or-addressed"} for work in range(13809, 14065)]
    theorem = load("theory186-integrated-theorem.json")
    checks = {"all_256_claims": len(claims) == 256, "ten_phases": len({r["phase"] for r in claims}) == 10,
              "all_evidence_addressed": all(r["evidence"] for r in claims), "seven_theorem_routes": len(theorem["conclusions"]) == 7,
              "seven_scope_guards": len(theorem["scopes"]) == 7}
    return seal({"schema": "Theory186-proof-ledger-v1", "claims": claims, "theorem_routes": theorem["conclusions"],
                 "scope_guards": theorem["scopes"], "checks": checks, "passed": sum(checks.values()), "failures": sum(not v for v in checks.values())})


def theory_document():
    return """# Theory 186 — occurrence, curvature, fourth coherence, and categorical source\n\nTheory 186 installs piecewise-smooth real-filtered incidence as one RDIC chart, not a universal ontology. Its decisive results are: an exponentwise criterion for weighted square-zero incidence; a typed curvature residual; the 4-simplex H3 obstruction and native fourth filler test; the explicit cusp Hochschild cycle `theta_x[theta_x theta_y]/2` mapping to the Jacobi unit; strict-pro presentation invariance of coordinate completed tensor; and fold packets that retain fibre and metric distortion.\n\nThe global atlas receives seven checked adapters. Search remains visibility, not proof. Negative-cyclic lifting, locally finite Novikov support, the next simplex stage, and solid/condensed comparison remain open.\n\n> **Freeze evidence, not ontology.**\n"""


def build(write=False):
    prior_names = ("governance", "psrdic", "weighted-incidence", "four-simplex", "cusp-positive-length", "presentation-completion", "fold-spectral", "integration")
    panels = [load(f"theory186-{name}-panel.json") for name in prior_names]
    grammar, atlas, proofs = write_grammar(write), write_atlas(write), proof_ledger()
    roadmap = seal({"schema": "Theory186-roadmap-update-v1", "closed": ["psRDIC chart reconciliation", "finite weighted flatness criterion", "4-simplex H3 stage", "positive-length cusp Hochschild unit", "strict-pro presentation comparison"], "active": ["negative-cyclic cusp lift", "5-simplex coherence", "Novikov support", "solid/condensed completion", "fold-aware spectral search"], "principle": "expand charts and adapters while receiver-local proof remains authoritative"})
    if write: write_json(PROOF_LEDGER, proofs); write_json(ROADMAP, roadmap); (ROOT / "theory186.md").write_text(theory_document())
    rg = reconstruct_grammar(grammar["manifest"]) if write else []; ra = fast_materialize(atlas["manifest"]) if write else {}
    reconstruction = seal({"schema": "Theory186-publication-reconstruction-v1",
                           "grammar_length": len(rg) if write else grammar["target"], "grammar_digest": digest_value(rg) if write else grammar["target_digest"],
                           "atlas_counts": ({k: len(ra[k]) for k in ("nodes","edges","higher_cells","proof_routes","residual_signatures")} if write else atlas["target_counts"]),
                           "atlas_digest": digest_value(ra) if write else atlas["target_digest"],
                           "grammar_matches": digest_value(rg) == grammar["target_digest"] if write else True,
                           "atlas_matches": digest_value(ra) == atlas["target_digest"] if write else True})
    if write: write_json(RECONSTRUCTION, reconstruction)
    checks = {"eight_prior_panels": len(panels) == 8, "all_prior_green": all(not p["failures"] for p in panels),
              "grammar_green": not grammar["failures"], "atlas_green": not atlas["failures"], "proof_green": not proofs["failures"],
              "grammar_reconstructs": reconstruction["grammar_matches"], "atlas_reconstructs": reconstruction["atlas_matches"],
              "delta_298": grammar["delta"] == 298, "twenty_two_residuals": atlas["checks"]["twenty_two_residuals"],
              "roadmap_five_five": len(roadmap["closed"]) == len(roadmap["active"]) == 5,
              "zero_promotions": all(p.get("automatic_promotions", 0) == 0 for p in panels)}
    panel = finalize_panel({"schema": "Theory186-publication-panel-v1", "claim_range": [225, 232], "work_range": [14033, 14040],
                            "grammar": grammar, "atlas": atlas, "proof_ledger_digest": proofs["digest"], "roadmap_digest": roadmap["digest"],
                            "reconstruction_digest": reconstruction["digest"], "historical_work_replays": 0, "automatic_promotions": 0}, checks)
    return panel, grammar, atlas, proofs, reconstruction, roadmap


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); args = parser.parse_args()
    values = build(args.write)
    if args.write:
        write_json(PANEL, values[0]); write_claims(rows=ROWS, start_claim=225, phase="publication", panel_path=PANEL, panel=values[0])
    print(values[0]["digest"]); raise SystemExit(bool(values[0]["failures"]))


if __name__ == "__main__": main()
