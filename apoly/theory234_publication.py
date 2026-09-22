#!/usr/bin/env python3
"""Publish Theory234 benchmark, grammar, coordinate, halo, and atlas deltas."""
from __future__ import annotations

import argparse
import copy
import hashlib
import json
import re

from atlas_delta_adapter import canonical as atlas_canonical, digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory234_campaign import PHASES
from theory234_common import (FIRST_WORK, LAST_WORK, ROOT, digest, file_digest,
                              finalize_panel, load, safe, seal, valid_digest, write_json)
from theory234_search import RULES


PARENT_GRAMMAR = "atlas-deltas/theory233/grammar-manifest.json"
PARENT_ATLAS = "atlas-deltas/theory233/atlas/manifest.json"
DIRECTORY = ROOT / "atlas-deltas/theory234"
ATLAS_DIRECTORY = DIRECTORY / "atlas"
HALO_DIRECTORY = ROOT / "halo-deltas/theory234"
COLLECTIONS = ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")
GUARDS = (
    "carrier, coefficient, order direction, grading, and authority retained",
    "measure, generator, complement, multiplicity, branch, and residual retained",
    "kernel-checked, finite exact, source-authorized, conditional, negative, and proposal statuses separated",
    "search proposes; reconstruction and manual adjudication promote",
)


class PublicationError(RuntimeError):
    pass


def json_bytes(value):
    return (json.dumps(value, sort_keys=True, indent=2, ensure_ascii=True) + "\n").encode()


def evidence_for(work):
    match = re.search(r"\((evidence/Theory234-[^)]+\.json)\)",
                      (ROOT / f"work-{work}.md").read_text())
    if not match or not (ROOT / match.group(1)).is_file():
        raise PublicationError(f"missing Work/evidence address {work}")
    return match.group(1)


def phase_bounds():
    for index, (name, *_rest) in enumerate(PHASES):
        first = FIRST_WORK + 32 * index
        yield name, first, first + 31


def completeness():
    phases, receipts = [], []
    for name, first, last in phase_bounds():
        path = f"theory234-{name}-phase-panel.json"; panel = load(path)
        if not valid_digest(panel) or panel["failures"]:
            raise PublicationError(f"invalid phase panel {path}")
        phases.append({"phase": name, "path": path, "digest": panel["digest"],
                       "sha256": file_digest(path), "work_range": [first, last]})
        for work in range(first, last + 1):
            evidence = evidence_for(work); row = load(evidence)
            if not valid_digest(row) or row["work"] != work or row["phase"] != name:
                raise PublicationError(f"receipt mismatch {work}")
            if row["panel_digest"] != panel["digest"] or not all(row["phase_checks"].values()):
                raise PublicationError(f"failed receipt {work}")
            receipts.append({"work": work, "evidence": evidence,
                             "sha256": file_digest(evidence), "document": row["document"]})
    return seal({"schema": "Theory234-campaign-completeness-v1",
                 "phase_panels": phases, "receipts": receipts,
                 "phase_count": len(phases), "receipt_count": len(receipts),
                 "work_range": [FIRST_WORK, LAST_WORK], "historical_work_replays": 0,
                 "automatic_promotions": 0})


def benchmark_bundle():
    parent = load("benchmark-clients/manifest-v11.json"); halo = load("theory234-halo.json")
    by_client = {}
    for row in halo["obligations"]:
        by_client.setdefault(row["client"], []).append(row)
    packets, entries = {}, []
    for entry in parent["clients"]:
        old = load(entry["path"]); packet = copy.deepcopy(old); packet.pop("digest", None)
        client, rows = entry["client_id"], by_client[entry["client_id"]]
        packet.update({
            "schema": "BenchmarkClientSpec-v12", "spec_version": 12,
            "previous_packet_digest": old["digest"],
            "campaign_state": {
                "campaign": "Theory234",
                "authority": "append-only extremal-response delta; all hard obligations remain open",
                "bounded_advances": [row["Theory234_gain"] for row in rows],
                "remaining_native_inputs": [row["remaining_native_input"] for row in rows],
                "hard_discharges": [],
                "next_exact_input": next((row["remaining_native_input"] for row in rows
                                           if row["conditioned_status"] != "no-discharge"),
                                          rows[0]["remaining_native_input"]),
            },
        })
        packet["version_pins"] = {**packet.get("version_pins", {}),
                                  "Theory234_governance_digest": load("theory234-governance.json")["digest"],
                                  "parent_v11_manifest_digest": parent["digest"],
                                  "authority_policy": "kernel, finite, source, conditional, negative, review, and proposal remain separate"}
        packet = seal(packet); path = f"benchmark-clients/{client}-v12.json"
        packets[path] = packet
        entries.append({"client_id": client, "path": path, "digest": packet["digest"],
                        "spec_version": 12})
    manifest = seal({"schema": "BenchmarkClientManifest-v12", "registry_version": 12,
                     "previous_manifest_path": "benchmark-clients/manifest-v11.json",
                     "previous_manifest_digest": parent["digest"], "clients": entries,
                     "policy": parent["policy"], "hard_discharge_count": 0,
                     "automatic_promotions": 0})
    return packets, manifest


def grammar_bundle():
    parent, rows = reconstruct_grammar(PARENT_GRAMMAR), []
    for name, first, last in phase_bounds():
        for work in range(first, last + 1):
            rows.append({"name": f"Theory234Work{work}", "arity": 1,
                         "input_sorts": ["ScopedEvidence"], "output_sort": "ClaimReceipt",
                         "guards": list(GUARDS), "lane": "theory234-receipt",
                         "status": "receipt-address", "semantic_executable": False,
                         "executor": None, "residual": "receipt is not itself a proof",
                         "evidence": evidence_for(work), "work": work})
        rows.append({"name": "Theory234Phase" + safe(name).title().replace("-", ""),
                     "arity": 1, "input_sorts": ["TypedClaimFamily"],
                     "output_sort": "ValidatedPhasePacket", "guards": list(GUARDS),
                     "lane": "theory234-phase", "status": "panel-backed",
                     "semantic_executable": False, "executor": None,
                     "residual": "authority remains claim-local", "evidence": evidence_for(last),
                     "work": last})
    for rule in RULES:
        rows.append({"name": "T234" + rule.name, "arity": len(rule.inputs),
                     "input_sorts": list(rule.inputs), "output_sort": rule.output,
                     "guards": list(GUARDS), "lane": "theory234-construction-schema",
                     "status": rule.authority, "semantic_executable": True,
                     "executor": "apoly/theory234_search.py",
                     "residual": ", ".join(rule.residuals) or "manual theorem promotion required",
                     "evidence": "theory234-search.json", "work": LAST_WORK})
    for index, row in enumerate(rows, 1):
        row["id"] = f"P{len(parent) + index}"
    raw = "".join(atlas_canonical({"ordinal": len(parent) + index, "payload": row}) + "\n"
                  for index, row in enumerate(rows)).encode("ascii")
    manifest = {"format_version": 2, "kind": "grammar-delta",
                "parent_manifest": PARENT_GRAMMAR,
                "parent_manifest_sha256": file_digest(PARENT_GRAMMAR),
                "parent_length": len(parent), "parent_target_digest": digest_value(parent),
                "delta_path": "atlas-deltas/theory234/grammar.jsonl",
                "delta_sha256": hashlib.sha256(raw).hexdigest(), "delta_length": len(rows),
                "target_length": len(parent) + len(rows),
                "target_digest": digest_value(parent + rows)}
    return rows, raw, manifest


def coordinate(identifier, kind, carrier, coefficient, values, labels, observer,
               authority, evidence, guards=()):
    source = load(evidence); shape = [len(values)]
    typed = {"carrier": carrier, "coefficient": coefficient, "coordinate_type": kind,
             "observer": observer, "values": values,
             "axes": [{"name": "component", "labels": labels}]}
    return {"schema": "Theory234-coordinate-object-v1", "id": identifier,
            "coordinate_type": kind, "carrier": carrier, "coefficient": coefficient,
            "values": values, "axes": typed["axes"], "shape": shape,
            "normalization": "literal", "observer": observer, "authority": authority,
            "guards": list(guards), "symmetry": [],
            "provenance": {"extractor": "Theory234TypedCoordinate/v1", "path": evidence,
                           "source_digest": source["digest"]},
            "raw_value_hash": digest(values), "shape_hash": digest(shape),
            "typed_value_hash": digest(typed),
            "semantic_hash": digest({"typed": typed, "guards": list(guards),
                                     "authority": authority})}


def coordinate_bundle():
    rows = [
        coordinate("coord-t234-fold-hierarchy", "FoldHierarchyProfile", "observer-relative fold", "Z", [4, 2, 1], ["fold-kinds", "extremal-directions", "exact-criterion"], "descent hierarchy", "kernel-checked", "theory234-extremal-fold.json"),
        coordinate("coord-t234-finite-CK", "FiniteCKProfile", "Boolean cubes n=2,3", "Z", [4, 4, 6], ["clients", "dictators-n2", "dictators-n3"], "mutual information", "finite-exact", "theory234-bellman.json"),
        coordinate("coord-t234-cube-response", "ResponseFoldProfile", "three-dimensional Boolean cube", "Z", [8, 1, 7], ["states", "retained-coordinate-rank", "complement-state-dimension"], "conditional response", "finite-exact", "theory234-markov.json"),
        coordinate("coord-t234-building-response", "BuildingResponseProfile", "Sp4(F3) building walk", "Z", [80, 4, 2, 78], ["vertices", "degree", "type-states", "response-complement"], "Markov lumping", "finite-exact", "theory234-markov.json"),
        coordinate("coord-t234-Orlov-Betti", "GradedBettiProfile", "plane Koszul resolution", "Z", [1, 3, 3, 1], ["homological-0", "homological-1", "homological-2", "homological-3"], "graded free resolution", "finite-exact", "theory234-frontier.json", ["common internal shift unresolved"]),
        coordinate("coord-t234-collision", "ConfluentResponseProfile", "binary-octic augmentation", "Z", [7, 6, 7], ["smooth-rank", "raw-double-root-rank", "jet-completed-rank"], "evaluation response", "finite-exact", "theory234-frontier.json"),
        coordinate("coord-t234-U-central", "NilpotentCentralSeriesProfile", "U(F3) in Sp4(F3)", "Z", [81, 9, 3, 1], ["U", "derived", "third-lower-central", "terminal"], "group filtration", "finite-exact", "theory234-frontier.json"),
        coordinate("coord-t234-periodic", "NumericalPeriodProfile", "elliptic numerical K0 mod 24", "Z", [24, 2], ["twist-order", "rank"], "spherical transvection", "kernel-checked", "theory234-frontier.json"),
        coordinate("coord-t234-DB-character", "DifferentialCharacterProfile", "elliptic cellular torus", "Z", [2, 1], ["torsion-order", "nonzero-periods"], "R/Z character", "finite-exact", "theory234-frontier.json"),
        coordinate("coord-t234-base-change", "TorBaseChangeProfile", "K(2) tensor F2", "Z", [1, 1, 1], ["H0-dimension", "H1-dimension", "Tor1-dimension"], "derived base change", "finite-exact", "theory234-frontier.json"),
        coordinate("coord-t234-search", "RecursiveSearchProfile", "Theory234 grammar", "Z", [356, 51, 407, 44, 7, 11], ["inherited", "new", "total", "candidates", "masked", "hostiles"], "recursive synthesis", "checked-proposal", "theory234-search.json"),
        coordinate("coord-t234-adjudication", "CandidateDecisionProfile", "Theory234 portfolio", "Z", [44, 34, 10, 22], ["total", "admitted", "retained", "false-identifications"], "manual adjudication", "manual-scoped", "theory234-adjudication.json"),
        coordinate("coord-t234-halo", "BenchmarkHaloProfile", "four benchmark clients", "Z", [15, 13, 0], ["obligations", "structural-advances", "discharges"], "blind-first halo", "manual-advisory", "theory234-halo.json"),
        coordinate("coord-t234-corpus", "CorpusIntakeProfile", "assistant SQLite mirror", "Z", [38471, 2006, 2019, 36], ["papers", "mirrors", "extractions", "cards"], "read-only corpus audit", "source-audit", "theory234-corpus.json"),
        coordinate("coord-t234-lean", "FormalAuthorityProfile", "Theory234 Lean kernel", "Z", [75, 38, 0], ["declarations", "theorems", "unexpected-axioms"], "declaration export", "kernel-checked", "theory234-lean-build-receipt.json"),
        coordinate("coord-t234-sources", "SourceAuthorityProfile", "Courtade--Kumar source pair", "Z", [2, 4, 0], ["papers", "source-pdf-hashes", "replayed-external-bundles"], "source intake", "source-authorized", "theory234-governance.json"),
        coordinate("coord-t234-campaign", "CampaignProfile", "Theory234 append-only ledger", "Z", [20, 640, 0], ["phases", "works", "automatic-promotions"], "campaign completeness", "protocol-exact", "theory234-campaign-ledger.json"),
    ]
    raw = "".join(atlas_canonical(row) + "\n" for row in rows).encode("ascii")
    parent_count = load("theory233-coordinate-delta.json")["target_count"]
    meta = seal({"schema": "Theory234-coordinate-delta-v1", "parent_count": parent_count,
                 "parent_delta": "theory233-coordinate-delta.jsonl", "new_count": len(rows),
                 "target_count": parent_count + len(rows),
                 "jsonl": "theory234-coordinate-delta.jsonl",
                 "jsonl_sha256": hashlib.sha256(raw).hexdigest(), "records": rows})
    return rows, raw, meta


def fibre(**updates):
    return {"carrier": "typed-complex", "coefficient": "retained", "grading": "retained",
            "orientation": "retained", "occurrence": "retained", "action": "retained",
            "observer_family": "retained", "receiver": "retained", "source_version": "retained",
            "residual_family": "retained", "authority": "scoped", "registry_version": "Theory234-v1",
            **updates}


def node(slug, name, status, carrier, rank=8, lineage="theory234-client", features=None):
    row = {"id": "t234-" + slug, "name": name, "rank": rank, "lineage": lineage,
           "status": status, "carrier": carrier, "fiber": fibre(authority=status, receiver=slug)}
    if features is not None:
        row["features"] = [features]
    return row


def atlas_additions(coordinates):
    out = {name: [] for name in COLLECTIONS}
    nodes, edges, cells, routes, residuals = (out[name] for name in COLLECTIONS)
    nodes.append(node("theory", "Theory234 extremal-response fold synthesis",
                      "mixed-authority", "theory234-synthesis.json", 150, "theory234"))
    edges.append({"id": "t234-e-parent", "source": "t233-theory", "target": "t234-theory",
                  "kind": "extremal-response-and-realization-extension", "strength": "append-only",
                  "lossy": False, "open_frontier": True, "reflects": True,
                  "guards": list(GUARDS), "evidence": "theory234-synthesis.json"})
    clients = (
        ("governance", "pinned governance and sources", "protocol-exact", "theory234-governance.json"),
        ("extremal", "infimal and supremal folds", "kernel-checked", "theory234-extremal-fold.json"),
        ("bellman", "four-moment Bellman client", "mixed-exact-source", "theory234-bellman.json"),
        ("markov", "response-complete Markov folds", "finite-exact", "theory234-markov.json"),
        ("comparison", "Bellman-spectral comparison cell", "guarded-comparison", "theory234-comparison.json"),
        ("frontier", "six realization relifts", "mixed-exact", "theory234-frontier.json"),
        ("corpus", "source and corpus intake", "source-audit", "theory234-corpus.json"),
        ("search", "recursive synthesis", "checked-proposal", "theory234-search.json"),
        ("adjudication", "manual adjudication", "manual-scoped", "theory234-adjudication.json"),
        ("halo", "recurrent benchmark halo", "manual-advisory", "theory234-halo.json"),
        ("formal", "selective Lean kernel", "kernel-checked", "theory234-lean-build-receipt.json"),
        ("reconstruction", "independent reconstruction", "independent-review", "theory234-independent-reconstruction.json"),
        ("review", "authority review", "independent-review", "theory234-review.json"),
        ("synthesis", "guarded synthesis", "mixed-authority", "theory234-synthesis.json"),
    )
    for slug, name, status, carrier in clients:
        nodes.append(node("client-" + slug, name, status, carrier))
        edges.append({"id": "t234-e-client-" + slug, "source": "t234-client-" + slug,
                      "target": "t234-theory", "kind": "validated-client-of-campaign",
                      "strength": status, "lossy": False, "open_frontier": True,
                      "reflects": True, "guards": list(GUARDS), "evidence": carrier})
    for row in coordinates:
        slug = row["id"].removeprefix("coord-t234-")
        nodes.append(node("coord-" + slug, row["coordinate_type"], row["authority"],
                          row["provenance"]["path"], 9, "theory234-coordinate", row["semantic_hash"]))
        edges.append({"id": "t234-e-coord-" + slug, "source": "t234-coord-" + slug,
                      "target": "t234-theory", "kind": "typed-coordinate-of-campaign",
                      "strength": row["authority"], "lossy": False, "open_frontier": False,
                      "reflects": True, "guards": list(GUARDS),
                      "evidence": row["provenance"]["path"]})
    for slug, path in (("blind-report", "theory234-blind-baseline.md"),
                       ("corpus-report", "theory234-corpus-report.md")):
        nodes.append(node(slug, slug.replace("-", " "), "advisory", path, 7,
                          "theory234-reader", file_digest(path)))
        edges.append({"id": "t234-e-" + slug, "source": "t234-" + slug,
                      "target": "t234-theory", "kind": "reader-report-of-campaign",
                      "strength": "advisory", "lossy": False, "open_frontier": True,
                      "reflects": True, "guards": list(GUARDS), "evidence": path})
    cell_rows = (
        ("fold", "exact, extremal, response-complete, and stochastic fold hierarchy", ["t234-client-extremal", "t234-client-markov"]),
        ("CK", "two Courtade--Kumar routes and guarded comparison", ["t234-client-bellman", "t234-client-comparison"]),
        ("building", "building Markov lump and U-resolved address fold", ["t234-client-markov", "t234-client-frontier"]),
        ("collision", "root and pole multiplicity-response schema", ["t234-client-frontier", "t234-client-search"]),
        ("realization", "Orlov, periodic, DB, and perfect base-change relifts", ["t234-client-frontier"]),
        ("foundry", "recursive synthesis and adjudication", ["t234-client-search", "t234-client-adjudication"]),
        ("halo", "blind benchmark and broad corpus intake", ["t234-client-halo", "t234-client-corpus"]),
        ("assurance", "formal and independent assurance", ["t234-client-formal", "t234-client-reconstruction", "t234-client-review"]),
    )
    for index, (slug, title, incidence) in enumerate(cell_rows):
        cells.append({"id": "t234-cell-" + slug, "name": title, "rank": 20 + index,
                      "status": "guarded-cross-chart", "incidence": incidence,
                      "fiber": fibre(authority="mixed-guarded", receiver=slug)})
    cells.append({"id": "t234-cell-unified", "name": "Theory234 extremal-response guarded synthesis",
                  "rank": 33, "status": "guarded-cross-chart",
                  "incidence": [row["id"] for row in cells],
                  "fiber": fibre(authority="mixed-guarded", receiver="unified")})
    search = load("theory234-search.json"); by_id = {r["candidate_id"]: r for r in search["retained_candidates"]}
    for index, decision in enumerate(load("theory234-adjudication.json")["decisions"], 1):
        candidate = by_id[decision["candidate_id"]]
        routes.append({"id": f"T234-ADJ-{index:03d}", "role": "manual-adjudication",
                       "status": decision["decision"], "evidence": "theory234-adjudication.json",
                       "route": [decision["candidate_id"]] + candidate["rules"],
                       "authority": candidate["authority"],
                       "residual": decision["missing"] + decision["residuals"]})
    for index, row in enumerate(load("theory234-halo.json")["obligations"], 1):
        routes.append({"id": f"T234-HALO-{index:02d}", "role": "benchmark-halo",
                       "status": row["conditioned_status"], "evidence": "theory234-halo.json",
                       "route": [row["client"], row["obligation_id"]],
                       "authority": "manual-advisory", "residual": row["remaining_native_input"]})
    for rule in RULES:
        routes.append({"id": "T234-SCHEMA-" + safe(rule.name).upper(),
                       "role": "construction-schema", "status": rule.authority,
                       "evidence": "apoly/theory234_search.py", "route": [rule.name, rule.output],
                       "authority": rule.authority,
                       "residual": ", ".join(rule.residuals) or "manual theorem promotion required"})
    for index, item in enumerate(load("theory234-synthesis.json")["successor_frontier"], 1):
        routes.append({"id": f"T234-SUCCESSOR-{index:02d}", "role": "ranked-successor",
                       "status": "open", "evidence": "theory234-synthesis.json",
                       "route": [item], "authority": "manual-scoped", "residual": item})
        residuals.append({"id": f"T234-RESIDUAL-SUCCESSOR-{index:02d}",
                          "carrier": "t234-theory", "observer": "successor native debt",
                          "kernel": item, "zero_means": item + " is discharged",
                          "status": "open", "guards": list(GUARDS),
                          "fiber": fibre(authority="proposal-only")})
    benchmark_manifest = load("benchmark-clients/manifest-v11.json")
    for entry in benchmark_manifest["clients"]:
        packet = load(entry["path"])
        for obligation in packet["hard_obligations"]:
            residuals.append({"id": "T234-RESIDUAL-BENCHMARK-" + safe(obligation["id"]).upper(),
                              "carrier": "t234-theory", "observer": entry["client_id"],
                              "kernel": obligation["id"],
                              "zero_means": "the standing hard obligation has a native proof",
                              "status": obligation["status"], "guards": list(GUARDS),
                              "fiber": fibre(authority="open", receiver=entry["client_id"])})
    return out


def atlas_bundle(coordinates, coordinate_meta):
    parent = fast_materialize(PARENT_ATLAS); new = atlas_additions(coordinates)
    overlay = {key: value for key, value in parent.items() if key not in new}
    overlay.update({
        "format_version": 2, "identifier": "Coh_poly/Theory234-extremal-response-atlas/v1",
        "work": LAST_WORK, "parent": PARENT_ATLAS,
        "grammar": "atlas-deltas/theory234/grammar-manifest.json",
        "halo": "halo-deltas/theory234/manifest.json",
        "benchmark_registry": "benchmark-clients/manifest-v12.json",
        "coordinate_registry": {"parent_count": coordinate_meta["parent_count"],
                                "delta": coordinate_meta["jsonl"],
                                "count": coordinate_meta["target_count"]},
        "global_counts": {name: len(parent[name]) + len(new[name]) for name in COLLECTIONS},
        "new_counts": {name: len(new[name]) for name in COLLECTIONS},
        "global_frontiers": list(parent.get("global_frontiers", [])) +
                            [row["id"] for row in new["residual_signatures"]],
        "aggregate_theorem": load("theory234-synthesis.json")["central_theorem"],
        "authority": "kernel, exact, certified, source, conditional, negative, review, proposal, and open statuses remain separate",
    })
    target = dict(overlay); target.update({name: parent[name] + new[name] for name in COLLECTIONS})
    raws, collections, deltas = {}, {}, {}
    for name in COLLECTIONS:
        start, rows = len(parent[name]), new[name]
        raw = "".join(atlas_canonical({"collection": name, "ordinal": start + index,
                                      "payload": row}) + "\n" for index, row in enumerate(rows)).encode("ascii")
        raws[name] = raw
        collections[name] = {"parent_length": start, "delta_length": len(rows),
                             "target_length": start + len(rows),
                             "target_collection_digest": digest_value(parent[name] + rows)}
        deltas[name] = {"path": f"atlas-deltas/theory234/atlas/{name}.jsonl",
                        "file_sha256": hashlib.sha256(raw).hexdigest(),
                        "record_count": len(rows)}
    manifest = {"format_version": 2, "parent_manifest": PARENT_ATLAS,
                "parent_manifest_sha256": file_digest(PARENT_ATLAS),
                "parent_semantic_digest": digest_value(parent), "collections": collections,
                "deltas": deltas, "top_level_overlay": overlay,
                "target_semantic_digest": digest_value(target)}
    return parent, new, target, raws, manifest


def validate_atlas(parent, new, target):
    for name in COLLECTIONS:
        ids = [row["id"] for row in new[name]]
        if len(ids) != len(set(ids)) or set(ids).intersection(row["id"] for row in parent[name]):
            raise PublicationError(f"atlas ID collision: {name}")
    node_ids = {row["id"] for row in target["nodes"]}
    for row in new["edges"]:
        if row["source"] not in node_ids or row["target"] not in node_ids:
            raise PublicationError(f"edge endpoint missing: {row['id']}")
    relation_ids = node_ids | {row["id"] for row in target["edges"]} | {row["id"] for row in target["higher_cells"]}
    for row in new["higher_cells"]:
        if any(value not in relation_ids for value in row.get("incidence", [])):
            raise PublicationError(f"higher incidence missing: {row['id']}")


def halo_manifest():
    packets = []
    for path, kind in (("theory234-halo.json", "packet"),
                       ("theory234-halo-computation-panel.json", "packet"),
                       ("theory234-blind-baseline.md", "role-report"),
                       ("theory234-corpus-report.md", "role-report"),
                       ("theory234-corpus.json", "packet")):
        value = load(path) if path.endswith(".json") else None
        packets.append({"path": path, "kind": kind, "sha256": file_digest(path),
                        "digest": value.get("digest") if value else None})
    return seal({"schema": "Theory234-halo-delta-manifest-v1", "campaign": "Theory234",
                 "parent_manifest": "halo-deltas/theory233/manifest.json",
                 "parent_manifest_sha256": file_digest("halo-deltas/theory233/manifest.json"),
                 "blind_input_manifest": "benchmark-clients/manifest-v11.json",
                 "published_registry_manifest": "benchmark-clients/manifest-v12.json",
                 "blind_isolation": "logical input boundary with content pins; not process sandboxing",
                 "packet_count": len(packets), "packets": packets,
                 "automatic_promotions": 0})


def install(outputs, mutable=()):
    mutable = set(mutable)
    for path, raw in outputs.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        relative = str(path.relative_to(ROOT))
        if path.exists() and relative not in mutable and path.read_bytes() != raw:
            raise PublicationError(f"append-only output already differs: {relative}")
        path.write_bytes(raw)


def build(write=False):
    complete = completeness()
    benchmark_packets, benchmark_manifest = benchmark_bundle()
    grammar_rows, grammar_raw, grammar_manifest = grammar_bundle()
    coordinates, coordinate_raw, coordinate_meta = coordinate_bundle()
    parent, new, target, atlas_raw, atlas_manifest = atlas_bundle(coordinates, coordinate_meta)
    validate_atlas(parent, new, target)
    halo = halo_manifest(); replay = load("theory234-replay.json")
    assurance = seal({
        "schema": "Theory234-publication-assurance-v1",
        "Lean_digest": load("theory234-lean-build-receipt.json")["digest"],
        "reconstruction_digest": load("theory234-independent-reconstruction.json")["digest"],
        "review_digest": load("theory234-review.json")["digest"],
        "replay_digest": replay["digest"],
        "checks": {"Lean_clean": not load("theory234-lean-build-receipt.json")["unexpected_axioms"],
                   "reconstruction_green": load("theory234-reconstruction-computation-panel.json")["failures"] == 0,
                   "review_green": load("theory234-review-computation-panel.json")["failures"] == 0,
                   "replay_green": load("theory234-replay-computation-panel.json")["failures"] == 0},
        "blind_isolation": "logical input boundary", "historical_work_replays": 0,
        "automatic_promotions": 0})
    checks = {
        "twenty_phase_panels": complete["phase_count"] == 20,
        "all_640_receipts": complete["receipt_count"] == 640,
        "grammar_parent_exact": grammar_manifest["parent_length"] == len(reconstruct_grammar(PARENT_GRAMMAR)),
        "grammar_delta_711": grammar_manifest["delta_length"] == 640 + 20 + len(RULES) == 711,
        "grammar_reconstructs": digest_value(reconstruct_grammar(PARENT_GRAMMAR) + grammar_rows) == grammar_manifest["target_digest"],
        "seventeen_coordinates": coordinate_meta["new_count"] == 17,
        "coordinate_parent_280": coordinate_meta["parent_count"] == 280,
        "atlas_parent_exact": atlas_manifest["parent_semantic_digest"] == digest_value(parent),
        "atlas_target_exact": atlas_manifest["target_semantic_digest"] == digest_value(target),
        "v12_registry_constructed": benchmark_manifest["registry_version"] == 12,
        "all_benchmark_obligations_open": all(ob["status"] == "open" for packet in benchmark_packets.values() for ob in packet["hard_obligations"]),
        "halo_manifest_five_packets": halo["packet_count"] == 5,
        "assurance_all_green": all(assurance["checks"].values()),
        "zero_replays_and_promotions": complete["historical_work_replays"] == complete["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory234-publication-panel-v1", "theory": 234,
        "completeness_digest": complete["digest"], "assurance_digest": assurance["digest"],
        "coordinate_delta_digest": coordinate_meta["digest"],
        "halo_manifest_digest": halo["digest"],
        "benchmark_manifest_digest": benchmark_manifest["digest"],
        "grammar_target_digest": grammar_manifest["target_digest"],
        "atlas_target_digest": atlas_manifest["target_semantic_digest"],
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    if panel["failures"]:
        raise PublicationError(f"publication checks failed: {checks}")
    outputs = {
        ROOT / "theory234-campaign-completeness.json": json_bytes(complete),
        ROOT / "theory234-publication-assurance.json": json_bytes(assurance),
        ROOT / "theory234-coordinate-delta.json": json_bytes(coordinate_meta),
        ROOT / "theory234-coordinate-delta.jsonl": coordinate_raw,
        ROOT / "theory234-closure-panel.json": json_bytes(panel),
        DIRECTORY / "grammar.jsonl": grammar_raw,
        DIRECTORY / "grammar-manifest.json": json_bytes(grammar_manifest),
        ATLAS_DIRECTORY / "manifest.json": json_bytes(atlas_manifest),
        HALO_DIRECTORY / "manifest.json": json_bytes(halo),
        ROOT / "benchmark-clients/manifest-v12.json": json_bytes(benchmark_manifest),
        ROOT / "benchmark-clients/manifest.json": json_bytes(benchmark_manifest),
    }
    for path, packet in benchmark_packets.items():
        outputs[ROOT / path] = json_bytes(packet)
    for name, raw in atlas_raw.items():
        outputs[ATLAS_DIRECTORY / f"{name}.jsonl"] = raw
    if write:
        install(outputs, mutable=("benchmark-clients/manifest.json",))
        if digest_value(reconstruct_grammar("atlas-deltas/theory234/grammar-manifest.json")) != grammar_manifest["target_digest"]:
            raise PublicationError("installed grammar reconstruction failed")
        if digest_value(fast_materialize("atlas-deltas/theory234/atlas/manifest.json")) != atlas_manifest["target_semantic_digest"]:
            raise PublicationError("installed atlas reconstruction failed")
    return panel


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel = build(args.write)
    print(json.dumps({"failures": panel["failures"], "checks": panel["checks"],
                      "atlas_target": panel["atlas_target_digest"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))
