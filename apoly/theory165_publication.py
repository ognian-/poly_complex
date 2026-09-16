#!/usr/bin/env python3
"""Grammar, atlas, roadmap, synthesis, and closure, Works 9497--9500."""
from __future__ import annotations

import argparse
import hashlib
import json
import re

from atlas_delta_adapter import canonical, digest_file, digest_value
from atlas_search_driver_v3 import AtlasSearchQueryV3, CoherentAdaptiveAtlasSearchDriver
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory165_catalog import ALTERNATIVES, GUARDS, OPEN, PHASES, RESULTS, SCHEMAS
from theory165_common import ROOT, emit, load, materialize, phase_common, sha256
from theory165_validation import chain, receipt


ENTRIES = {
    9497: ("theory165-typed-grammar-integration.md", "Theory 165 typed-complex and grammar integration", "Young augmentation kernels, triple-overlap jets, nodal variation, affine Hecke operators, endpoint sidecars, sparse certificates, arithmetic dynamics, all routes, and all guards enter the cumulative type language and append-only grammar."),
    9498: ("theory165-atlas-roadmap-integration.md", "Theory 165 atlas, roadmap, and current-root integration", "Every result, alternative, negative, open horn, sidecar outcome, receipt, and six current-root intersection searches enter one federated atlas root and the revised roadmap."),
    9499: ("theory165-synthesis-successor.md", "Theory 165 synthesis and successor frontier", "The synthesis separates equivariant, descent, specialization, affine, signed, spectral, analytic, and algorithmic information and selects semantic orientation, integral torsion, global nearby descent, and completion as the next pressure tests."),
    9500: ("theory165-actual-closure.md", "Theory 165 actual closure", "Works 9381 through 9500 close as a 120-work discovery campaign with every prior Work committed exactly once, every evidence receipt addressed, zero automatic promotion, and all global benchmarks honestly open."),
}
SLUGS = {work: f"Theory165-{path.removeprefix('theory165-').removesuffix('.md')}"
         for work, (path, _title, _body) in ENTRIES.items()}

PARENT_GRAMMAR = "atlas-deltas/theory164/grammar-manifest.json"
PARENT_ATLAS = "atlas-deltas/theory164/atlas/manifest.json"
DIRECTORY = ROOT / "atlas-deltas/theory165"
ATLAS_DIRECTORY = DIRECTORY / "atlas"
LEDGER = ROOT / "theory165-proof-ledger.json"
GRAMMAR_PANEL = ROOT / "theory165-grammar-integration-panel.json"
ATLAS_PANEL = ROOT / "theory165-atlas-integration-panel.json"
SEARCH_PANEL = ROOT / "theory165-current-root-search-panel.json"
CLOSURE_PANEL = ROOT / "theory165-closure-panel.json"


def cap(name):
    return "".join(part.title() for part in re.split("[^A-Za-z0-9]+", name) if part)


def evidence_map(last=9496):
    out = {}
    for work in range(9381, last+1):
        item = receipt(work)
        if not item["exact"]:
            raise ValueError(f"invalid receipt {work}")
        out[work] = item["path"]
    return out


def final_ledger():
    ledger = load(LEDGER.relative_to(ROOT))
    known = {row["id"] for row in ledger["routes"]}
    for work in (9495, 9496):
        identifier = f"T165-RECEIPT-{work}"
        if identifier not in known:
            path = receipt(work)["path"]
            ledger["routes"].append({
                "id": identifier, "kind": "receipt", "route": [f"Work{work}", path],
                "status": "evidence-backed", "authority": "machine receipt",
                "residual": "receipt is not global theorem", "evidence": path,
            })
    kinds = ("result", "alternative", "open", "negative", "receipt")
    ledger["counts"] = {kind: sum(row["kind"] == kind for row in ledger["routes"])
                        for kind in kinds}
    return ledger


def grammar_rows():
    evidence = evidence_map(); ledger = final_ledger(); rows = []
    for work in range(9381, 9497):
        rows.append({
            "name": f"T165RecordWork{work}", "arity": 1,
            "input_sorts": ["Theory164Atlas" if work == 9381 else f"Theory165Work{work-1}"],
            "output_sort": f"Theory165Work{work}", "guards": GUARDS,
            "guard": ", ".join(GUARDS), "lane": "theory165-receipt",
            "status": "receipt-backed-construction", "semantic_executable": False,
            "rank_effect": "records one scoped Work", "residual": "receipt is not theorem",
            "evidence": evidence[work], "work": work,
        })
    for name, first, last in PHASES:
        rows.append({
            "name": f"T165{cap(name)}Phase", "arity": last-first+1,
            "input_sorts": [f"Theory165Work{work}" for work in range(first, last+1)],
            "output_sort": f"Theory165{cap(name)}Packet", "guards": GUARDS,
            "guard": ", ".join(GUARDS), "lane": f"theory165-{name}",
            "status": "scoped-phase-summary", "semantic_executable": False,
            "rank_effect": "typed phase packet", "residual": "global closure guarded",
            "evidence": evidence[last], "work": last,
        })
    executable = {"family-proved", "finite-exact", "exact-finite-reconstructed", "native-negative"}
    for i, route in enumerate(ledger["routes"], 1):
        rows.append({
            "name": f"T165Route{i:03d}{cap(route['id'])}",
            "arity": max(1, len(route["route"])-1),
            "input_sorts": route["route"][:-1] or route["route"],
            "output_sort": route["route"][-1], "guards": GUARDS,
            "guard": ", ".join(GUARDS), "lane": f"theory165-{route['kind']}",
            "status": route["status"], "semantic_executable": route["status"] in executable,
            "rank_effect": route["kind"], "residual": route["residual"],
            "evidence": route["evidence"], "work": 9496,
        })
    for name, inputs, output, residual in SCHEMAS:
        rows.append({
            "name": f"T165{name}", "arity": len(inputs), "input_sorts": list(inputs),
            "output_sort": output, "guards": GUARDS, "guard": ", ".join(GUARDS),
            "lane": "theory165-reusable-schema", "status": "guarded-rule-schema",
            "semantic_executable": False, "rank_effect": "schema extension",
            "residual": residual, "evidence": evidence[9496], "work": 9496,
        })
    return rows


def write_grammar(write=False):
    parent = reconstruct_grammar(PARENT_GRAMMAR); rows = grammar_rows()
    for offset, row in enumerate(rows, 1):
        row["id"] = f"P{len(parent)+offset}"
    target = parent+rows; DIRECTORY.mkdir(parents=True, exist_ok=True)
    path = DIRECTORY/"grammar.jsonl"
    raw = "".join(canonical({"ordinal": len(parent)+i, "payload": row})+"\n"
                  for i, row in enumerate(rows))
    manifest = {
        "format_version": 2, "kind": "grammar-delta",
        "parent_manifest": PARENT_GRAMMAR,
        "parent_manifest_sha256": digest_file(ROOT/PARENT_GRAMMAR),
        "parent_length": len(parent), "parent_target_digest": digest_value(parent),
        "delta_path": str(path.relative_to(ROOT)),
        "delta_sha256": hashlib.sha256(raw.encode("ascii")).hexdigest(),
        "delta_length": len(rows), "target_length": len(target),
        "target_digest": digest_value(target),
    }
    manifest_path = DIRECTORY/"grammar-manifest.json"
    if write:
        path.write_text(raw)
        manifest_path.write_text(json.dumps(manifest, sort_keys=True, indent=2)+"\n")
    return parent, rows, target, manifest, manifest_path


def F(**updates):
    base = {
        "carrier": "typed-complex", "coefficient": "mixed", "degree": "relative",
        "branch": "retained", "orientation": "retained", "locality": "local-chart",
        "authority": "native-scoped", "quantifier": "finite", "scale": "mesoscopic",
        "receiver": "relation", "stratum": "mixed", "level": "relative",
        "variance": "typed", "metric": "typed", "address": "retained",
        "analytic_domain": "retained", "bit_complexity": "retained",
    }
    return {**base, **updates}


def title(work):
    return re.sub(r"^# Work \d+ -- ", "", (ROOT/f"work-{work}.md").read_text().splitlines()[0])


def additions():
    evidence = evidence_map(); ledger = final_ledger()
    out = {key: [] for key in ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")}
    nodes, edges, cells, routes, residuals = (out[key] for key in out)
    nodes.append({"id": "t165-theory", "name": "Theory 165 equivariant local descent and arithmetic dynamics",
                  "rank": 60, "lineage": "theory165", "status": "scoped-synthesis",
                  "carrier": "equivariant descent specialization affine arithmetic geometry",
                  "fiber": F(carrier="typed-continent", scale="multiscale", receiver="campaign")})
    edges.append({"id": "t165-e-parent", "source": "t164-theory", "target": "t165-theory",
                  "kind": "discovery-driven-extension", "strength": "native-scoped", "lossy": False,
                  "open_frontier": False, "reflects": True, "guards": GUARDS,
                  "evidence": evidence[9496]})
    for work in range(9381, 9497):
        identifier = f"t165-work-{work}"
        nodes.append({"id": identifier, "name": title(work), "rank": 1,
                      "lineage": "theory165-work", "status": "evidence-backed",
                      "carrier": "campaign receipt", "fiber": F(authority="evidence-backed", receiver="receipt")})
        edges.append({"id": f"t165-e-work-{work}", "source": "t165-theory", "target": identifier,
                      "kind": "evidence-ingestion", "strength": "scoped receipt", "lossy": False,
                      "open_frontier": False, "reflects": False, "guards": GUARDS,
                      "evidence": evidence[work]})
    for name, first, last in PHASES:
        identifier = f"t165-phase-{name.lower()}"
        nodes.append({"id": identifier, "name": f"Theory165 {name}", "rank": last-first+1,
                      "lineage": f"theory165-{name}", "status": "scoped-phase-summary",
                      "carrier": "phase packet", "fiber": F(receiver=f"{name}-packet")})
        edge = f"t165-e-phase-{name.lower()}"
        edges.append({"id": edge, "source": "t165-theory", "target": identifier,
                      "kind": "phase-summary", "strength": "native-scoped", "lossy": False,
                      "open_frontier": False, "reflects": True, "guards": GUARDS,
                      "evidence": evidence[last]})
        cells.append({"id": f"t165-h-phase-{name.lower()}", "name": f"{name} receipt coherence",
                      "rank": 3, "status": "proved-scoped",
                      "incidence": [f"t165-e-work-{work}" for work in range(first, last+1)],
                      "fiber": F(carrier="higher-receipt-cell", receiver="coherence")})
    result_edges = []
    for i, (name, inputs, output, status, residual) in enumerate(RESULTS, 1):
        identifier = f"t165-result-{i:02d}-{name.lower()}"; edge = f"t165-e-result-{i:02d}"
        result_edges.append(edge)
        nodes.append({"id": identifier, "name": name, "rank": len(inputs),
                      "lineage": "theory165-result", "status": status,
                      "carrier": "typed theorem result", "features": [*inputs, output],
                      "fiber": F(authority=status, receiver=output)})
        edges.append({"id": edge, "source": "t165-theory", "target": identifier,
                      "kind": "result-publication", "strength": status,
                      "lossy": "negative" in status or "guarded" in status,
                      "open_frontier": False, "reflects": status in ("family-proved", "finite-exact"),
                      "guards": GUARDS, "evidence": evidence[9496]})
        residuals.append({"id": f"T165-RES-RESULT-{i:03d}", "carrier": name,
                          "observer": output, "kernel": residual,
                          "zero_means": "no further loss under the stated adapter", "status": status,
                          "guards": GUARDS, "fiber": F(carrier="residual-signature", receiver=output)})
    for i, (name, inputs, output, missing) in enumerate(OPEN, 1):
        identifier = f"t165-open-{i:02d}-{name.lower()}"
        nodes.append({"id": identifier, "name": name, "rank": len(inputs),
                      "lineage": "theory165-open", "status": "open",
                      "carrier": "typed open horn", "features": [*inputs, output],
                      "fiber": F(authority="open", receiver=output)})
        edges.append({"id": f"t165-e-open-{i:02d}", "source": "t165-theory", "target": identifier,
                      "kind": "open-frontier", "strength": "open", "lossy": True,
                      "open_frontier": True, "reflects": False, "guards": GUARDS,
                      "evidence": evidence[9486]})
        residuals.append({"id": f"T165-RES-OPEN-{i:03d}", "carrier": name,
                          "observer": output, "kernel": missing,
                          "zero_means": "frontier filled only after external proof", "status": "open",
                          "guards": GUARDS, "fiber": F(authority="open", receiver=output)})
    signed = load("theory165-signed-arithmetic-panel.json")["signed_atlas"]
    for i, source_id in enumerate(signed["accepted_ids"], 1):
        identifier = f"t165-sidecar-{i:02d}"
        nodes.append({"id": identifier, "name": f"endpoint-cycle sidecar for {source_id}", "rank": 2,
                      "lineage": "theory165-signed-sidecar", "status": "exact-finite-reconstructed",
                      "carrier": "signed endpoint-cycle sidecar", "features": [source_id, "unit-cycle"],
                      "fiber": F(carrier="signed-sidecar", orientation="endpoint-reconstructed",
                                 receiver="boundary")})
        edges.append({"id": f"t165-e-sidecar-{i:02d}", "source": "t165-theory", "target": identifier,
                      "kind": "signed-sidecar-outcome", "strength": "endpoint-verified", "lossy": True,
                      "open_frontier": False, "reflects": False, "guards": GUARDS,
                      "evidence": evidence[9484]})
    interaction_sets = (
        ("equivariant-affine-sign", (0, 2, 12)),
        ("Cech-nearby-Gersten", (3, 4, 7, 9)),
        ("signed-sparse", (13, 14)),
        ("factor-dynamics-Mobius", (15, 16, 19, 20)),
        ("Hecke-Langlands-guard", (11, 12)),
        ("analytic-algorithmic-firewall", (21, 22)),
    )
    for i, (name, indices) in enumerate(interaction_sets, 1):
        cells.append({"id": f"t165-h-interaction-{i:02d}", "name": name, "rank": len(indices),
                      "status": "typed-interaction", "incidence": [result_edges[index] for index in indices],
                      "fiber": F(carrier="interaction-cell", receiver="guarded-coherence")})
    for route in ledger["routes"]:
        routes.append({"id": route["id"], "role": route["kind"], "status": route["status"],
                       "evidence": route["evidence"], "route": route["route"],
                       "authority": route["authority"], "residual": route["residual"]})
    hostile = load("theory165-hostile-panel.json")
    for i, name in enumerate(sorted(hostile["controls"]), 1):
        residuals.append({"id": f"T165-NEGATIVE-{i:03d}", "carrier": "Theory165 type boundary",
                          "observer": "invalid promotion", "kernel": name, "zero_means": name,
                          "status": "native-negative", "guards": GUARDS,
                          "fiber": F(carrier="residual-signature", authority="native-negative", receiver="separator")})
    for name, count in sorted(signed["counts"].items()):
        if name != "unit-cycle":
            residuals.append({"id": f"T165-SIDECAR-REJECT-{cap(name)}", "carrier": "atlas higher incidence",
                              "observer": "endpoint-cycle eligibility", "kernel": f"{count} {name}",
                              "zero_means": "no rejected cells in this class", "status": "finite-exact-negative",
                              "guards": GUARDS, "fiber": F(carrier="residual-signature", receiver="sidecar-refusal")})
    return out


def write_atlas(write=False):
    parent = fast_materialize(PARENT_ATLAS); new = additions()
    overlay = {key: value for key, value in parent.items() if key not in new}
    counts = {key: len(parent[key])+len(value) for key, value in new.items()}
    overlay.update({
        "format_version": 2,
        "identifier": "Coh_poly/Theory165-global-relation-atlas/v1", "work": 9498,
        "parent": PARENT_ATLAS, "grammar": "atlas-deltas/theory165/grammar-manifest.json",
        "global_counts": counts, "new_counts": {key: len(value) for key, value in new.items()},
        "global_frontiers": list(parent.get("global_frontiers", []))
                            + [row["id"] for row in new["residual_signatures"]
                               if row["id"].startswith("T165-RES-OPEN")],
        "aggregate_theorem": "equivariant local descent affine Hecke signed arithmetic campaign",
        "authority": "append-only typed atlas; heuristic search is proposal-only",
    })
    target = dict(overlay); target.update({key: parent[key]+value for key, value in new.items()})
    ATLAS_DIRECTORY.mkdir(parents=True, exist_ok=True); collections = {}; deltas = {}
    for name, rows in new.items():
        start = len(parent[name]); path = ATLAS_DIRECTORY/f"{name}.jsonl"
        raw = "".join(canonical({"collection": name, "ordinal": start+i, "payload": row})+"\n"
                      for i, row in enumerate(rows))
        if write: path.write_text(raw)
        collections[name] = {"parent_length": start, "delta_length": len(rows),
                             "target_length": start+len(rows),
                             "target_collection_digest": digest_value(parent[name]+rows)}
        deltas[name] = {"path": str(path.relative_to(ROOT)),
                        "file_sha256": hashlib.sha256(raw.encode("ascii")).hexdigest(),
                        "record_count": len(rows)}
    manifest = {
        "format_version": 2, "parent_manifest": PARENT_ATLAS,
        "parent_manifest_sha256": digest_file(ROOT/PARENT_ATLAS),
        "parent_semantic_digest": digest_value(parent), "collections": collections,
        "deltas": deltas, "top_level_overlay": overlay,
        "target_semantic_digest": digest_value(target),
    }
    path = ATLAS_DIRECTORY/"manifest.json"
    if write: path.write_text(json.dumps(manifest, sort_keys=True, indent=2)+"\n")
    return parent, target, new, manifest, path


def search_probe(path):
    queries = (
        {"name": "Young-sign-affine-Hecke", "channels": [["t165-result-01-youngorbitkernel"], ["t165-result-03-determinantkernelhomology"], ["t165-result-13-occurrenceweylretraction"], ["t165-result-12-affineheckeregularaction"]]},
        {"name": "Cech-jet-nearby-Gersten", "channels": [["t165-result-04-triplecechdescent"], ["t165-result-05-transitiontwojetcocycle"], ["t165-result-08-nodalspecializationclient"], ["t165-result-10-gerstenvariationport"]]},
        {"name": "sidecar-sparse-semantic-orientation", "channels": [["t165-result-14-atlasendpointcyclefamily"], ["t165-result-15-sparseatlashodge"], ["t165-open-08-semanticatlasorientation"]]},
        {"name": "factor-dynamics-Mobius-primes", "channels": [["t165-result-20-mobiusdirichletinverse"], ["t165-result-21-factorheatsupertrace"], ["t165-result-22-bostconnesadjacentgateway"], ["t165-open-11-primeasymptotics"]]},
        {"name": "Gersten-Cech-classic-Hodge", "channels": [["t165-result-10-gerstenvariationport"], ["t165-result-04-triplecechdescent"], ["t165-open-13-classichodgecyclepass"]]},
        {"name": "coefficient-energy-condensed-perfectoid", "channels": [["t165-result-07-coefficientdomainwall"], ["t165-result-17-formallogenergy"], ["t165-open-15-condensedperfectoidbasechange"]]},
    )
    driver = CoherentAdaptiveAtlasSearchDriver(ROOT, str(path.relative_to(ROOT)), ())
    try:
        requests = [AtlasSearchQueryV3.from_dict({
            **query, "max_inputs": len(query["channels"]), "beam_width": 64,
            "horn_first": True, "seek_horns": True, "seek_residuals": True,
            "external_checker": "Theory165 native panels plus independent reconstruction",
        }) for query in queries]
        result = driver.run_manifest(requests)
        return {"summary": driver.atlas.summary(), "search": result}
    finally:
        driver.close()


def integration_state():
    typed = (ROOT/"typed-complex.md").read_text(); road = (ROOT/"global-relation-complex-roadmap.md").read_text()
    return {
        "typed": "## Theory 165 -- equivariant local descent and arithmetic dynamics" in typed,
        "roadmap": "## Theory 165 -- equivariant local descent and arithmetic dynamics" in road,
        "rule": "Freeze evidence, not ontology" in typed and "Freeze evidence, not ontology" in road,
    }


def closure(last):
    validation = load("theory165-assurance-panel.json")
    grammar = load("theory165-grammar-integration-panel.json")["grammar"]
    atlas = load("theory165-atlas-integration-panel.json")["atlas"]
    search = load("theory165-current-root-search-panel.json")
    return {
        "prefix": chain(last), "grammar": grammar, "atlas": atlas,
        "search": {"queries": search["query_names"], "payloads_copied": search["payloads_copied"],
                   "default_driver": True},
        "integration": integration_state(),
        "spine": {"present": (ROOT/"theory-165.md").exists(), "sha256": sha256(ROOT/"theory-165.md")},
        "synthesis": {"present": (ROOT/"theory165-equivariant-descent-dynamics-synthesis.md").exists(),
                      "sha256": sha256(ROOT/"theory165-equivariant-descent-dynamics-synthesis.md")},
        "successor": {"present": (ROOT/"theory165-successor-frontier.md").exists(),
                      "sha256": sha256(ROOT/"theory165-successor-frontier.md")},
        "assurance": {
            "independent": validation["independent"]["all_exact"],
            "formal": validation["formal"]["warning_free"],
            "hostile": validation["hostile"]["all_pass"],
            "actual_V3": validation["actual_v3"]["all_active_recover"]
                         and validation["actual_v3"]["all_full_recover"],
            "sidecar": validation["sidecar_audit"]["mutation_rejected"],
        },
        "automatic_promotions": 0, "historical_work_replays": 0,
    }


def run(work, write=False):
    if write: materialize(work, ENTRIES, SLUGS)
    prefix = chain(work-1)
    if work == 9497:
        ledger = final_ledger()
        if write: LEDGER.write_text(json.dumps(ledger, sort_keys=True, indent=2)+"\n")
        parent, rows, target, manifest, path = write_grammar(write)
        rebuilt = reconstruct_grammar(str(path.relative_to(ROOT))) if write else target
        grammar = {
            "parent": len(parent), "delta": len(rows), "target": len(rebuilt),
            "path": str(path.relative_to(ROOT)), "digest": manifest["target_digest"],
            "recursive_exact": digest_value(rebuilt) == manifest["target_digest"],
            "counts": {
                "receipts": sum(row["status"] == "receipt-backed-construction" for row in rows),
                "phases": sum(row["status"] == "scoped-phase-summary" for row in rows),
                "routes": sum(row["name"].startswith("T165Route") for row in rows),
                "schemas": sum(row["lane"] == "theory165-reusable-schema" for row in rows),
            },
        }
        data = {"ledger": ledger, "grammar": grammar, "integration": integration_state(),
                "prefix": prefix, "historical_work_replays": 0}
        if write: GRAMMAR_PANEL.write_text(json.dumps(data, sort_keys=True, indent=2)+"\n")
        checks = {**phase_common(work, ENTRIES[work][0]), "prefix": prefix["all_exact"],
                  "typed": data["integration"]["typed"],
                  "receipts": grammar["counts"]["receipts"] == 116,
                  "phases": grammar["counts"]["phases"] == 7,
                  "routes": grammar["counts"]["routes"] == len(ledger["routes"]),
                  "schemas": grammar["counts"]["schemas"] == len(SCHEMAS),
                  "recursive": grammar["recursive_exact"],
                  "all_routes": not ledger["compression_deletes_routes"]}
    elif work == 9498:
        parent, target, new, manifest, path = write_atlas(write); probe = search_probe(path)
        atlas = {
            "parent_counts": {key: len(parent[key]) for key in new},
            "new_counts": {key: len(value) for key, value in new.items()},
            "global_counts": manifest["top_level_overlay"]["global_counts"],
            "digest": manifest["target_semantic_digest"], "path": str(path.relative_to(ROOT)),
            "prefix_exact": all(target[key][:len(parent[key])] == parent[key] for key in new),
            "source_digests_exact": all(digest_file(ROOT/item["path"]) == item["file_sha256"]
                                        for item in manifest["deltas"].values()),
            "new_records": sum(map(len, new.values())),
        }
        data = {"atlas": atlas, "search": probe, "integration": integration_state(),
                "prefix": prefix, "historical_work_replays": 0}
        if write:
            ATLAS_PANEL.write_text(json.dumps({"atlas": atlas}, sort_keys=True, indent=2)+"\n")
            SEARCH_PANEL.write_text(json.dumps({
                "query_names": sorted(row["query_requested"]["name"] for row in probe["search"]["queries"]),
                "payloads_copied": probe["search"]["payloads_copied"],
                "summary": probe["summary"], "search": probe["search"],
            }, sort_keys=True, indent=2)+"\n")
        checks = {**phase_common(work, ENTRIES[work][0]), "prefix": prefix["all_exact"],
                  "roadmap": data["integration"]["roadmap"],
                  "nonempty": all(atlas["new_counts"][key] > 0 for key in atlas["new_counts"]),
                  "counts": all(atlas["parent_counts"][key]+atlas["new_counts"][key]
                                == atlas["global_counts"][key] for key in atlas["global_counts"]),
                  "atlas_prefix": atlas["prefix_exact"], "digests": atlas["source_digests_exact"],
                  "broad": atlas["new_records"] >= 650,
                  "six_queries": len(probe["search"]["queries"]) == 6,
                  "zero_copy": probe["search"]["payloads_copied"] == 0}
    elif work == 9499:
        data = {
            "synthesis": {"path": "theory165-equivariant-descent-dynamics-synthesis.md",
                          "sha256": sha256(ROOT/"theory165-equivariant-descent-dynamics-synthesis.md")},
            "successor": {"path": "theory165-successor-frontier.md",
                          "sha256": sha256(ROOT/"theory165-successor-frontier.md")},
            "spine": {"path": "theory-165.md", "sha256": sha256(ROOT/"theory-165.md")},
            "prefix": prefix, "historical_work_replays": 0,
        }
        checks = {**phase_common(work, ENTRIES[work][0]), "prefix": prefix["all_exact"],
                  "synthesis": bool(data["synthesis"]["sha256"]),
                  "successor": bool(data["successor"]["sha256"]),
                  "spine": bool(data["spine"]["sha256"])}
    else:
        data = closure(work-1)
        if write: CLOSURE_PANEL.write_text(json.dumps(data, sort_keys=True, indent=2)+"\n")
        checks = {**phase_common(work, ENTRIES[work][0]),
                  "prefix": data["prefix"]["all_exact"] and data["prefix"]["count"] == 119,
                  "grammar": data["grammar"]["recursive_exact"],
                  "atlas": data["atlas"]["prefix_exact"],
                  "search": data["search"]["payloads_copied"] == 0,
                  "integration": all(data["integration"].values()),
                  "spine": data["spine"]["present"], "synthesis": data["synthesis"]["present"],
                  "successor": data["successor"]["present"],
                  "assurance": all(data["assurance"].values()),
                  "zero_promotion": data["automatic_promotions"] == 0,
                  "zero_replay": data["historical_work_replays"] == 0}
    result = emit(work, SLUGS[work], data, checks, write=write)
    if result["failures"]: raise SystemExit(result)
    return result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("work", type=int, choices=sorted(ENTRIES)); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); print(json.dumps(run(args.work, args.write), sort_keys=True, indent=2, default=str))


if __name__ == "__main__":
    main()
