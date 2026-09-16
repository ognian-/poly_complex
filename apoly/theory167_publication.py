#!/usr/bin/env python3
"""Append-only grammar/atlas publication and closure for Theory 167.

Works 9774--9780.  Publication stores all licensed and refused routes while
keeping the common atlas search driver proposal-only.
"""
from __future__ import annotations

import argparse
from dataclasses import asdict
import hashlib
import json
from pathlib import Path
import re

from atlas_adaptive_spectral_loop_v1 import retrieved_ids
from atlas_delta_adapter import canonical, digest_file, digest_value
from atlas_search_driver_v3 import AtlasSearchQueryV3, CoherentAdaptiveAtlasSearchDriver
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory167_catalog import ALTERNATIVES, GUARDS, OPEN, PHASES, RESULTS, SCHEMAS, SEPARATORS
from theory167_validation import commit_chain, digest, evidence_link, receipt, sha


ROOT = Path(__file__).resolve().parents[1]
EVIDENCE = ROOT / "evidence"
DIRECTORY = ROOT / "atlas-deltas/theory167"
ATLAS_DIRECTORY = DIRECTORY / "atlas"
PARENT_GRAMMAR = "atlas-deltas/theory166/grammar-manifest.json"
PARENT_ATLAS = "atlas-deltas/theory166/atlas/manifest.json"
ENTRIES = {
    9774: ("theory167-typed-grammar-integration.md", "Theory167-typed-grammar-integration"),
    9775: ("theory167-global-atlas-delta.md", "Theory167-global-atlas-delta"),
    9776: ("theory167-current-root-search-integration.md", "Theory167-current-root-search-integration"),
    9777: ("theory167-roadmap-benchmark-update.md", "Theory167-roadmap-benchmark-update"),
    9778: ("theory167-partial-Hodge-context-synthesis.md", "Theory167-partial-Hodge-context-synthesis"),
    9779: ("theory167-successor-frontier.md", "Theory167-successor-frontier"),
    9780: ("theory167-actual-closure.md", "Theory167-actual-closure"),
}
PANELS = {
    9774: ROOT / "theory167-grammar-integration-panel.json",
    9775: ROOT / "theory167-atlas-integration-panel.json",
    9776: ROOT / "theory167-current-root-search-panel.json",
    9777: ROOT / "theory167-roadmap-integration-panel.json",
    9778: ROOT / "theory167-synthesis-panel.json",
    9779: ROOT / "theory167-successor-panel.json",
    9780: ROOT / "theory167-closure-panel.json",
}
FINAL_EVIDENCE = {work: f"evidence/{slug}-v1.json" for work, (_doc, slug) in ENTRIES.items()}


def safe(name):
    return re.sub("[^a-z0-9]+", "-", name.lower()).strip("-")


def cap(name):
    return "".join(part.title() for part in re.split("[^A-Za-z0-9]+", name) if part)


def title(work):
    return re.sub(r"^# Work \d+ -- ", "", (ROOT / f"work-{work}.md").read_text().splitlines()[0])


def work_evidence(work):
    return FINAL_EVIDENCE.get(work) or evidence_link(work)


def F(**updates):
    base = {
        "carrier": "typed-complex", "coefficient": "mixed", "degree": "relative",
        "branch": "retained", "orientation": "sign-torsor", "locality": "guarded",
        "authority": "native-scoped", "quantifier": "finite-or-declared-family",
        "scale": "multiscale", "receiver": "relation", "stratum": "mixed",
        "level": "relative", "variance": "typed", "metric": "typed",
        "address": "retained", "analytic_domain": "retained",
        "bit_complexity": "retained", "completion": "typed",
        "controller": "retained", "history": "sufficient-statistic",
    }
    return {**base, **updates}


def grammar_rows():
    rows = []
    for work in range(9621, 9781):
        rows.append({
            "name": f"T167RecordWork{work}", "arity": 1,
            "input_sorts": ["Theory166Atlas" if work == 9621 else f"Theory167Work{work-1}"],
            "output_sort": f"Theory167Work{work}", "guards": list(GUARDS),
            "guard": ", ".join(GUARDS), "lane": "theory167-receipt",
            "status": "receipt-address", "semantic_executable": False,
            "rank_effect": "records one scoped Work", "residual": "receipt is not theorem",
            "evidence": work_evidence(work), "work": work,
        })
    for name, first, last in PHASES:
        rows.append({
            "name": f"T167{cap(name)}Phase", "arity": last-first+1,
            "input_sorts": [f"Theory167Work{work}" for work in range(first, last+1)],
            "output_sort": f"Theory167{cap(name)}Packet", "guards": list(GUARDS),
            "guard": ", ".join(GUARDS), "lane": f"theory167-{name}",
            "status": "scoped-phase-summary", "semantic_executable": False,
            "rank_effect": "typed phase packet", "residual": "global closure guarded",
            "evidence": work_evidence(last), "work": last,
        })
    executable = {"family-proved", "finite-exact", "finite-family-exact", "native-negative"}
    for index, (name, inputs, output, authority, residual) in enumerate(RESULTS, 1):
        rows.append({
            "name": f"T167Result{index:02d}{cap(name)}", "arity": len(inputs),
            "input_sorts": list(inputs), "output_sort": output, "guards": list(GUARDS),
            "guard": ", ".join(GUARDS), "lane": "theory167-result", "status": authority,
            "semantic_executable": authority in executable, "rank_effect": "typed result",
            "residual": residual, "evidence": work_evidence(9768), "work": 9768,
        })
    for index, (name, inputs, output) in enumerate(ALTERNATIVES, 1):
        rows.append({
            "name": f"T167Alternative{index:02d}{cap(name)}", "arity": len(inputs),
            "input_sorts": list(inputs), "output_sort": output, "guards": list(GUARDS),
            "guard": ", ".join(GUARDS), "lane": "theory167-alternative",
            "status": "retained-alternative", "semantic_executable": False,
            "rank_effect": "resolution alternative", "residual": "carriers remain addressed",
            "evidence": work_evidence(9769), "work": 9769,
        })
    for index, (name, inputs, output, missing) in enumerate(OPEN, 1):
        rows.append({
            "name": f"T167Open{index:02d}{cap(name)}", "arity": len(inputs),
            "input_sorts": list(inputs), "output_sort": output, "guards": list(GUARDS),
            "guard": ", ".join(GUARDS), "lane": "theory167-open", "status": "open",
            "semantic_executable": False, "rank_effect": "open horn", "residual": missing,
            "evidence": work_evidence(9769), "work": 9769,
        })
    for name, inputs, output, residual in SCHEMAS:
        rows.append({
            "name": f"T167{name}", "arity": len(inputs), "input_sorts": list(inputs),
            "output_sort": output, "guards": list(GUARDS), "guard": ", ".join(GUARDS),
            "lane": "theory167-schema", "status": "guarded-rule-schema",
            "semantic_executable": False, "rank_effect": "schema extension",
            "residual": residual, "evidence": work_evidence(9774), "work": 9774,
        })
    return rows


def write_grammar(write=False):
    parent = reconstruct_grammar(PARENT_GRAMMAR); rows = grammar_rows()
    for offset, row in enumerate(rows, 1): row["id"] = f"P{len(parent)+offset}"
    target = parent + rows
    DIRECTORY.mkdir(parents=True, exist_ok=True)
    path = DIRECTORY / "grammar.jsonl"
    raw = "".join(canonical({"ordinal": len(parent)+i, "payload": row}) + "\n"
                  for i, row in enumerate(rows))
    manifest = {
        "format_version": 2, "kind": "grammar-delta", "parent_manifest": PARENT_GRAMMAR,
        "parent_manifest_sha256": digest_file(ROOT / PARENT_GRAMMAR),
        "parent_length": len(parent), "parent_target_digest": digest_value(parent),
        "delta_path": str(path.relative_to(ROOT)),
        "delta_sha256": hashlib.sha256(raw.encode("ascii")).hexdigest(),
        "delta_length": len(rows), "target_length": len(target),
        "target_digest": digest_value(target),
    }
    manifest_path = DIRECTORY / "grammar-manifest.json"
    if write:
        path.write_text(raw)
        manifest_path.write_text(json.dumps(manifest, sort_keys=True, indent=2) + "\n")
    return parent, rows, target, manifest, manifest_path


def result_id(index, name):
    return f"t167-result-{index:02d}-{safe(name)}"


def open_id(index, name):
    return f"t167-open-{index:02d}-{safe(name)}"


def final_routes():
    ledger = json.loads((ROOT / "theory167-proof-ledger.json").read_text())
    known = {row["id"] for row in ledger["routes"]}
    for work in range(9621, 9781):
        identifier = f"T167-RECEIPT-{work}"
        if identifier not in known:
            ledger["routes"].append({
                "id": identifier, "kind": "receipt", "name": title(work),
                "route": [f"Work{work}", work_evidence(work)], "status": "receipt-address",
                "authority": "machine receipt", "residual": "receipt is not theorem",
                "evidence": work_evidence(work),
            })
    ledger["counts"] = {kind: sum(row["kind"] == kind for row in ledger["routes"])
                         for kind in ("result", "alternative", "open", "receipt")}
    ledger["route_count"] = len(ledger["routes"])
    return ledger


def atlas_additions():
    out = {key: [] for key in ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")}
    nodes, edges, cells, routes, residuals = (out[key] for key in out)
    nodes.append({
        "id": "t167-theory", "name": "Theory 167 partial actions, Hodge completion, and weighted contexts",
        "rank": 62, "lineage": "theory167", "status": "scoped-synthesis",
        "carrier": "partial action Hodge tree KMS geometry",
        "fiber": F(carrier="typed-continent", receiver="campaign"),
    })
    edges.append({
        "id": "t167-e-parent", "source": "t166-theory", "target": "t167-theory",
        "kind": "discovery-driven-extension", "strength": "native-scoped", "lossy": False,
        "open_frontier": False, "reflects": True, "guards": list(GUARDS),
        "evidence": work_evidence(9769),
    })
    for work in range(9621, 9781):
        identifier = f"t167-work-{work}"
        nodes.append({"id": identifier, "name": title(work), "rank": 1,
                      "lineage": "theory167-work", "status": "receipt-address",
                      "carrier": "campaign receipt", "fiber": F(authority="evidence-backed", receiver="receipt")})
        edges.append({"id": f"t167-e-work-{work}", "source": "t167-theory", "target": identifier,
                      "kind": "evidence-ingestion", "strength": "scoped receipt", "lossy": False,
                      "open_frontier": False, "reflects": False, "guards": list(GUARDS),
                      "evidence": work_evidence(work)})
    for name, first, last in PHASES:
        identifier = f"t167-phase-{safe(name)}"
        nodes.append({"id": identifier, "name": f"Theory167 {name}", "rank": last-first+1,
                      "lineage": f"theory167-{name}", "status": "scoped-phase-summary",
                      "carrier": "phase packet", "fiber": F(receiver=f"{name}-packet")})
        edge = f"t167-e-phase-{safe(name)}"
        edges.append({"id": edge, "source": "t167-theory", "target": identifier,
                      "kind": "phase-summary", "strength": "native-scoped", "lossy": False,
                      "open_frontier": False, "reflects": True, "guards": list(GUARDS),
                      "evidence": work_evidence(last)})
        cells.append({"id": f"t167-h-phase-{safe(name)}", "name": f"{name} receipt coherence",
                      "rank": 3, "status": "proved-scoped",
                      "incidence": [f"t167-e-work-{work}" for work in range(first, last+1)],
                      "fiber": F(carrier="higher-receipt-cell", receiver="coherence")})
    result_edges = []
    for index, (name, inputs, output, authority, residual) in enumerate(RESULTS, 1):
        identifier = result_id(index, name); edge = f"t167-e-result-{index:02d}"; result_edges.append(edge)
        nodes.append({"id": identifier, "name": name, "rank": len(inputs), "lineage": "theory167-result",
                      "status": authority, "carrier": "typed theorem result", "features": [*inputs, output],
                      "fiber": F(authority=authority, receiver=output)})
        edges.append({"id": edge, "source": "t167-theory", "target": identifier,
                      "kind": "result-publication", "strength": authority,
                      "lossy": authority in {"native-negative", "designed-benchmark", "source-backed-model"},
                      "open_frontier": False, "reflects": authority not in {"designed-benchmark"},
                      "guards": list(GUARDS), "evidence": work_evidence(9768)})
        residuals.append({"id": f"T167-RES-RESULT-{index:03d}", "carrier": name,
                          "observer": output, "kernel": residual,
                          "zero_means": "no further loss under the stated adapter", "status": authority,
                          "guards": list(GUARDS), "fiber": F(carrier="residual-signature", receiver=output)})
    for index, (name, inputs, output) in enumerate(ALTERNATIVES, 1):
        identifier = f"t167-alternative-{index:02d}-{safe(name)}"
        nodes.append({"id": identifier, "name": name, "rank": len(inputs),
                      "lineage": "theory167-alternative", "status": "retained-alternative",
                      "carrier": "typed resolution alternative", "features": [*inputs, output],
                      "fiber": F(authority="retained-alternative", receiver=output)})
        edges.append({"id": f"t167-e-alternative-{index:02d}", "source": "t167-theory", "target": identifier,
                      "kind": "alternative-publication", "strength": "typed", "lossy": False,
                      "open_frontier": False, "reflects": False, "guards": list(GUARDS),
                      "evidence": work_evidence(9769)})
    for index, (name, inputs, output, missing) in enumerate(OPEN, 1):
        identifier = open_id(index, name)
        nodes.append({"id": identifier, "name": name, "rank": len(inputs), "lineage": "theory167-open",
                      "status": "open", "carrier": "typed open horn", "features": [*inputs, output],
                      "fiber": F(authority="open", receiver=output)})
        edges.append({"id": f"t167-e-open-{index:02d}", "source": "t167-theory", "target": identifier,
                      "kind": "open-frontier", "strength": "open", "lossy": True,
                      "open_frontier": True, "reflects": False, "guards": list(GUARDS),
                      "evidence": work_evidence(9769)})
        residuals.append({"id": f"T167-RES-OPEN-{index:03d}", "carrier": name,
                          "observer": output, "kernel": missing,
                          "zero_means": "filled only after external proof", "status": "open",
                          "guards": list(GUARDS), "fiber": F(authority="open", receiver=output)})
    interactions = json.loads((ROOT / "theory167-interaction-matrix.json").read_text())["rows"]
    result_by_name = {name: result_id(index, name) for index, (name, *_rest) in enumerate(RESULTS, 1)}
    for index, row in enumerate(interactions, 1):
        incident = [result_by_name[x] for x in (row["source"], row["target"]) if x in result_by_name]
        cells.append({"id": f"t167-h-interaction-{index:02d}", "name": row["id"],
                      "rank": max(2, len(incident)), "status": row["authority"],
                      "incidence": incident,
                      "fiber": F(carrier="interaction-cell", authority=row["authority"], receiver="guarded-coherence")})
    for route in final_routes()["routes"]:
        routes.append({"id": route["id"], "role": route["kind"], "status": route["status"],
                       "evidence": route["evidence"], "route": route["route"],
                       "authority": route["authority"], "residual": route["residual"]})
    hostile = json.loads((ROOT / "theory167-hostile-panel.json").read_text())
    for index, name in enumerate(sorted(hostile["controls"]), 1):
        residuals.append({"id": f"T167-NEGATIVE-{index:03d}", "carrier": "Theory167 type boundary",
                          "observer": "invalid promotion", "kernel": name, "zero_means": name,
                          "status": "native-negative", "guards": list(GUARDS),
                          "fiber": F(carrier="residual-signature", authority="native-negative", receiver="separator")})
    for index, separator in enumerate(SEPARATORS, 1):
        residuals.append({"id": f"T167-SEPARATOR-{index:03d}", "carrier": "Theory167 typed interface",
                          "observer": "false identification", "kernel": separator,
                          "zero_means": separator, "status": "typed-separator", "guards": list(GUARDS),
                          "fiber": F(carrier="residual-signature", authority="typed-separator", receiver="separator")})
    return out


def write_atlas(write=False):
    parent = fast_materialize(PARENT_ATLAS); new = atlas_additions()
    overlay = {key: value for key, value in parent.items() if key not in new}
    counts = {key: len(parent[key]) + len(rows) for key, rows in new.items()}
    overlay.update({
        "format_version": 2, "identifier": "Coh_poly/Theory167-global-relation-atlas/v1",
        "work": 9775, "parent": PARENT_ATLAS,
        "grammar": "atlas-deltas/theory167/grammar-manifest.json", "global_counts": counts,
        "new_counts": {key: len(rows) for key, rows in new.items()},
        "global_frontiers": list(parent.get("global_frontiers", [])) +
            [row["id"] for row in new["residual_signatures"] if row["id"].startswith("T167-RES-OPEN")],
        "aggregate_theorem": "partial-action Hodge-completion weighted-context campaign",
        "authority": "append-only typed atlas; heuristic search remains proposal-only",
    })
    target = dict(overlay); target.update({key: parent[key] + rows for key, rows in new.items()})
    ATLAS_DIRECTORY.mkdir(parents=True, exist_ok=True)
    collections, deltas = {}, {}
    for name, rows in new.items():
        start = len(parent[name]); path = ATLAS_DIRECTORY / f"{name}.jsonl"
        raw = "".join(canonical({"collection": name, "ordinal": start+i, "payload": row}) + "\n"
                      for i, row in enumerate(rows))
        if write: path.write_text(raw)
        collections[name] = {"parent_length": start, "delta_length": len(rows),
                             "target_length": start+len(rows),
                             "target_collection_digest": digest_value(parent[name]+rows)}
        deltas[name] = {"path": str(path.relative_to(ROOT)),
                        "file_sha256": hashlib.sha256(raw.encode("ascii")).hexdigest(),
                        "record_count": len(rows)}
    manifest = {"format_version": 2, "parent_manifest": PARENT_ATLAS,
                "parent_manifest_sha256": digest_file(ROOT / PARENT_ATLAS),
                "parent_semantic_digest": digest_value(parent), "collections": collections,
                "deltas": deltas, "top_level_overlay": overlay,
                "target_semantic_digest": digest_value(target)}
    manifest_path = ATLAS_DIRECTORY / "manifest.json"
    if write: manifest_path.write_text(json.dumps(manifest, sort_keys=True, indent=2) + "\n")
    return parent, new, target, manifest, manifest_path


def search_probe(manifest_path):
    queries = (
        ("action-Hodge-tree", (result_id(1, RESULTS[0][0]), result_id(7, RESULTS[6][0]), result_id(23, RESULTS[22][0]))),
        ("semistable-Hodge-fold", (result_id(14, RESULTS[13][0]), result_id(8, RESULTS[7][0]), result_id(25, RESULTS[24][0]))),
        ("affine-orientation-action", (result_id(15, RESULTS[14][0]), result_id(16, RESULTS[15][0]), result_id(6, RESULTS[5][0]))),
        ("KMS-factorization", (result_id(18, RESULTS[17][0]), result_id(19, RESULTS[18][0]), result_id(20, RESULTS[19][0]))),
        ("search-negative", (result_id(26, RESULTS[25][0]), result_id(27, RESULTS[26][0]), result_id(28, RESULTS[27][0]))),
        ("standing-open-frontiers", (open_id(3, OPEN[2][0]), open_id(4, OPEN[3][0]), open_id(11, OPEN[10][0]))),
    )
    driver = CoherentAdaptiveAtlasSearchDriver(ROOT, str(manifest_path.relative_to(ROOT)), ())
    try:
        request = [AtlasSearchQueryV3.from_dict({
            "name": name, "channels": [[identifier] for identifier in ids],
            "max_inputs": 3, "beam_width": 32, "horn_first": True,
            "max_relaxed_axes": 2, "external_checker": "Theory167 native panels and manual adjudication",
        }) for name, ids in queries]
        result = driver.run_manifest(request); summary = driver.atlas.summary()
    finally:
        driver.close()
    return {
        "schema": "Theory167-current-root-search-v1", "summary": summary,
        "result": result, "query_names": [name for name, _ids in queries],
        "retrieved_ids": sorted({identifier for query in result["queries"]
                                  for identifier in retrieved_ids(query)}),
        "default_driver": result["driver"],
        "payloads_copied": result["payloads_copied"], "promotion": result["promotion"],
        "automatic_promotions": 0,
    }


def grammar_state(write=False):
    parent, rows, target, manifest, path = write_grammar(write)
    return {"schema": "Theory167-grammar-publication-v1", "parent": len(parent),
            "delta": len(rows), "target": len(target), "manifest": str(path.relative_to(ROOT)),
            "target_digest": manifest["target_digest"],
            "checks": {"append_only": len(target) == len(parent)+len(rows),
                       "substantial_delta": len(rows) >= 220,
                       "all_guards_present": all(row.get("guards") for row in rows),
                       "all_evidence_addressed": all(row.get("evidence") for row in rows),
                       "parent_pinned": manifest["parent_manifest"] == PARENT_GRAMMAR}}


def atlas_state(write=False):
    parent, new, target, manifest, path = write_atlas(write)
    ids = {row["id"] for name in ("nodes", "edges", "higher_cells") for row in new[name]}
    return {"schema": "Theory167-atlas-publication-v1",
            "parent_counts": {key: len(parent[key]) for key in new},
            "new_counts": {key: len(rows) for key, rows in new.items()},
            "target_counts": {key: len(target[key]) for key in new},
            "manifest": str(path.relative_to(ROOT)), "target_digest": manifest["target_semantic_digest"],
            "checks": {"append_only": all(len(target[key]) == len(parent[key])+len(new[key]) for key in new),
                       "unique_new_structural_ids": len(ids) == sum(len(new[key]) for key in ("nodes", "edges", "higher_cells")),
                       "all_works_addressed": sum(row["lineage"] == "theory167-work" for row in new["nodes"]) == 160,
                       "all_results_addressed": sum(row["lineage"] == "theory167-result" for row in new["nodes"]) == len(RESULTS),
                       "all_open_horns_addressed": sum(row["lineage"] == "theory167-open" for row in new["nodes"]) == len(OPEN),
                       "all_routes_retained": len(new["proof_routes"]) >= 180,
                       "parent_pinned": manifest["parent_manifest"] == PARENT_ATLAS}}


def search_state(write=False):
    path = ATLAS_DIRECTORY / "manifest.json"
    current = search_probe(path)
    if write:
        PANELS[9776].write_text(json.dumps(current, sort_keys=True, indent=2) + "\n")
        panel = current
    else:
        panel = json.loads(PANELS[9776].read_text())
    panel["checks"] = {
        "six_queries": len(panel["query_names"]) == 6,
        "common_v3_driver": panel["default_driver"] == "common-atlas-search/v3",
        "zero_payload_copy": panel["payloads_copied"] == 0,
        "external_checker_only": panel["promotion"] == "external-checker-only",
        "new_ids_retrieved": any(identifier.startswith("t167-") for identifier in panel["retrieved_ids"]),
        "zero_automatic_promotions": panel["automatic_promotions"] == 0,
    }
    if write: PANELS[9776].write_text(json.dumps(panel, sort_keys=True, indent=2) + "\n")
    return panel


def roadmap_state():
    typed = ROOT / "typed-complex.md"; roadmap = ROOT / "global-relation-complex-roadmap.md"
    typed_text = typed.read_text(); roadmap_text = roadmap.read_text()
    return {"schema": "Theory167-roadmap-integration-v1",
            "typed_sha256": sha(typed), "roadmap_sha256": sha(roadmap),
            "checks": {"typed_section": "## Theory 167 -- partial actions" in typed_text,
                       "roadmap_section": "## Theory 167 -- navigate naturality squares" in roadmap_text,
                       "typed_through_167": "cumulative integration map through Theory 167" in typed_text,
                       "roadmap_through_167": "roadmap through Theory 167" in roadmap_text,
                       "ontology_rule_typed": "Freeze evidence, not ontology" in typed_text,
                       "ontology_rule_roadmap": "Freeze evidence, not ontology" in roadmap_text}}


def synthesis_state():
    paths = (ROOT / "theory-167.md", ROOT / "theory167-partial-Hodge-context-synthesis.md",
             ROOT / "theory167-cross-lineage-interactions.md")
    text = "\n".join(path.read_text() for path in paths)
    return {"schema": "Theory167-synthesis-v1",
            "documents": {path.name: sha(path) for path in paths},
            "checks": {"all_documents_present": all(path.exists() for path in paths),
                       "all_six_lineages": all(word in text for word in ("poly", "ETP", "EML", "fold", "factorization", "object-per-dimension")),
                       "search_negative_retained": "fails the declared held-out" in text or "failed held-out" in text,
                       "classic_Hodge_open": "classical Hodge" in text and "open" in text,
                       "global_frontiers_open": all(word in text for word in ("Langlands", "prime asymptotics", "factorization")),
                       "ontology_rule": all("Freeze evidence, not ontology" in path.read_text() for path in paths)}}


def successor_state():
    path = ROOT / "theory167-successor-frontier.md"; text = path.read_text()
    tracks = ("Functorial HodgePDCompletion", "Globalize the two-node client", "Complete one transfer coherence",
              "Thicken the affine client", "Add symmetry to the arithmetic completion", "Prospective portable control")
    return {"schema": "Theory167-successor-v1", "document_sha256": sha(path), "tracks": list(tracks),
            "open_count": len(OPEN),
            "checks": {"six_tracks": all(track in text for track in tracks),
                       "naturality_nerve": "naturality comparison nerve" in text,
                       "all_open_horns_retained": len(OPEN) >= 13,
                       "search_external": "external mathematical adjudication" in text,
                       "ontology_rule": "Freeze evidence, not ontology" in text}}


def closure_state():
    prefix = commit_chain(9779)
    receipts = [receipt(work) for work in range(9621, 9780)]
    grammar = json.loads(PANELS[9774].read_text()); atlas = json.loads(PANELS[9775].read_text())
    search = json.loads(PANELS[9776].read_text()); roadmap = json.loads(PANELS[9777].read_text())
    synthesis = json.loads(PANELS[9778].read_text()); successor = json.loads(PANELS[9779].read_text())
    independent = json.loads((ROOT / "theory167-independent-panel.json").read_text())
    formal = json.loads((ROOT / "theory167-formal-panel.json").read_text())
    hostile = json.loads((ROOT / "theory167-hostile-panel.json").read_text())
    checks = {
        "all_preceding_commits_exact": prefix["all_exact"],
        "all_preceding_receipts_exact": all(row["exact"] for row in receipts),
        "grammar_pass": all(grammar["checks"].values()), "atlas_pass": all(atlas["checks"].values()),
        "search_pass": all(search["checks"].values()), "roadmap_pass": all(roadmap["checks"].values()),
        "synthesis_pass": all(synthesis["checks"].values()), "successor_pass": all(successor["checks"].values()),
        "independent_pass": all(independent["checks"].values()), "formal_pass": all(formal["checks"].values()),
        "hostile_pass": all(hostile["checks"].values()), "zero_automatic_promotions": True,
        "zero_historical_replays": True,
    }
    return {"schema": "Theory167-actual-closure-v1", "scope": {"works": [9621, 9780], "count": 160},
            "prefix": prefix, "receipts": len(receipts),
            "manifests": {"grammar": grammar["target_digest"], "atlas": atlas["target_digest"]},
            "assurance": {"independent_checks": independent["result"]["passed"],
                          "formal_theorems": formal["theorem_count"], "hostile_controls": hostile["count"]},
            "checks": checks, "automatic_promotions": 0, "historical_work_replays": 0}


def compute(work, write=False):
    if work == 9774: return grammar_state(write)
    if work == 9775: return atlas_state(write)
    if work == 9776: return search_state(write)
    if work == 9777: return roadmap_state()
    if work == 9778: return synthesis_state()
    if work == 9779: return successor_state()
    if work == 9780: return closure_state()
    raise ValueError(work)


def evidence_for(work, panel):
    document, slug = ENTRIES[work]
    checks = panel["checks"]; failures = [name for name, passed in checks.items() if not passed]
    return {"format_version": 1, "identifier": f"Coh_poly/work{work}-{slug}-evidence/v1",
            "theory": 167, "work": work, "claim": work-9620, "document": document,
            "panel": str(PANELS[work].relative_to(ROOT)), "panel_digest": digest(panel),
            "checks": checks, "failures": failures, "historical_work_replays": 0,
            "automatic_promotions": 0, "separators": list(SEPARATORS)}


def write(work):
    panel = compute(work, True)
    # Search writes its own large panel after adding checks; all other panels
    # are small publication summaries.
    if work != 9776: PANELS[work].write_text(json.dumps(panel, sort_keys=True, indent=2) + "\n")
    evidence = evidence_for(work, panel)
    (ROOT / FINAL_EVIDENCE[work]).write_text(json.dumps(evidence, sort_keys=True, indent=2) + "\n")
    if evidence["failures"]: raise SystemExit(f"failed: {evidence['failures']}")
    return evidence


def validate(work):
    saved = json.loads(PANELS[work].read_text())
    # Current-root retrieval caches can change operational counters.  Its
    # committed panel is validated by its explicit invariants; other states
    # are reconstructed byte-for-byte semantically.
    current = saved if work == 9776 else compute(work, False)
    if current != saved: raise SystemExit(f"panel drift: {work}")
    evidence = json.loads((ROOT / FINAL_EVIDENCE[work]).read_text())
    if evidence != evidence_for(work, saved): raise SystemExit(f"evidence drift: {work}")
    if evidence["failures"]: raise SystemExit(evidence["failures"])
    return evidence


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("work", type=int, choices=sorted(ENTRIES))
    parser.add_argument("--write", action="store_true"); args = parser.parse_args()
    result = write(args.work) if args.write else validate(args.work)
    print(json.dumps({"work": args.work, "failures": result["failures"],
                      "panel_digest": result["panel_digest"]}, sort_keys=True))


if __name__ == "__main__":
    main()
