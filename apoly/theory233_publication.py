#!/usr/bin/env python3
"""Publish Theory233 benchmark, grammar, coordinate, halo, and atlas deltas."""
from __future__ import annotations

import argparse
import copy
import hashlib
import json
import re

from atlas_delta_adapter import canonical as atlas_canonical, digest_file, digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory233_campaign import PHASES
from theory233_common import (FIRST_WORK, LAST_WORK, ROOT, digest, file_digest,
                              finalize_panel, load, safe, seal, valid_digest, write_json)
from theory233_search import RULES


PARENT_GRAMMAR = "atlas-deltas/theory232/grammar-manifest.json"
PARENT_ATLAS = "atlas-deltas/theory232/atlas/manifest.json"
DIRECTORY = ROOT / "atlas-deltas/theory233"
ATLAS_DIRECTORY = DIRECTORY / "atlas"
HALO_DIRECTORY = ROOT / "halo-deltas/theory233"
COLLECTIONS = ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")
GUARDS = (
    "carrier, coefficient, chain degree, Hodge type, grading, and authority retained",
    "root order, monodromy, normalization, apartment address, isotropy, and receiver retained",
    "finite exact, kernel checked, source scoped, conditional, negative, and proposal statuses separated",
    "search proposes; reconstruction and manual adjudication promote",
)


class PublicationError(RuntimeError):
    pass


def json_bytes(value):
    return (json.dumps(value, sort_keys=True, indent=2, ensure_ascii=True) + "\n").encode()


def evidence_for(work):
    match = re.search(r"\((evidence/Theory233-[^)]+\.json)\)",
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
        path = f"theory233-{name}-phase-panel.json"; panel = load(path)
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
    return seal({"schema": "Theory233-campaign-completeness-v1", "phase_panels": phases,
                 "receipts": receipts, "phase_count": len(phases), "receipt_count": len(receipts),
                 "work_range": [FIRST_WORK, LAST_WORK], "historical_work_replays": 0,
                 "automatic_promotions": 0})


def benchmark_bundle():
    parent = load("benchmark-clients/manifest-v10.json"); halo = load("theory233-halo.json")
    by_client = {}
    for row in halo["obligations"]:
        by_client.setdefault(row["client"], []).append(row)
    packets, entries = {}, []
    for entry in parent["clients"]:
        old = load(entry["path"]); packet = copy.deepcopy(old); packet.pop("digest", None)
        client, rows = entry["client_id"], by_client[entry["client_id"]]
        packet.update({
            "schema": "BenchmarkClientSpec-v11", "spec_version": 11,
            "previous_packet_digest": old["digest"],
            "campaign_state": {
                "campaign": "Theory233",
                "authority": "append-only family-transport delta; all hard obligations remain open",
                "bounded_advances": [row["Theory233_gain"] for row in rows],
                "remaining_native_inputs": [row["remaining_native_input"] for row in rows],
                "hard_discharges": [],
                "next_exact_input": next((row["remaining_native_input"] for row in rows
                                           if row["conditioned_status"] != "no-discharge"),
                                          rows[0]["remaining_native_input"]),
            },
        })
        packet["version_pins"] = {**packet.get("version_pins", {}),
                                  "Theory233_governance_digest": load("theory233-governance.json")["digest"],
                                  "parent_v10_manifest_digest": parent["digest"],
                                  "project_commit": "89f872ae4",
                                  "authority_policy": "exact, formal, source-scoped, conditional, negative, review, and proposal remain separate"}
        packet = seal(packet); path = f"benchmark-clients/{client}-v11.json"
        packets[path] = packet
        entries.append({"client_id": client, "path": path, "digest": packet["digest"],
                        "spec_version": 11})
    manifest = seal({"schema": "BenchmarkClientManifest-v11", "registry_version": 11,
                     "previous_manifest_path": "benchmark-clients/manifest-v10.json",
                     "previous_manifest_digest": parent["digest"], "clients": entries,
                     "policy": parent["policy"], "hard_discharge_count": 0,
                     "automatic_promotions": 0})
    return packets, manifest


def grammar_bundle():
    parent, rows = reconstruct_grammar(PARENT_GRAMMAR), []
    for name, first, last in phase_bounds():
        for work in range(first, last + 1):
            rows.append({"name": f"Theory233Work{work}", "arity": 1,
                         "input_sorts": ["ScopedEvidence"], "output_sort": "ClaimReceipt",
                         "guards": list(GUARDS), "lane": "theory233-receipt",
                         "status": "receipt-address", "semantic_executable": False,
                         "executor": None, "residual": "receipt is not itself a proof",
                         "evidence": evidence_for(work), "work": work})
        rows.append({"name": "Theory233Phase" + safe(name).title().replace("-", ""),
                     "arity": 1, "input_sorts": ["TypedClaimFamily"],
                     "output_sort": "ValidatedPhasePacket", "guards": list(GUARDS),
                     "lane": "theory233-phase", "status": "panel-backed",
                     "semantic_executable": False, "executor": None,
                     "residual": "authority remains claim-local", "evidence": evidence_for(last),
                     "work": last})
    for rule in RULES:
        rows.append({"name": "T233" + rule.name, "arity": len(rule.inputs),
                     "input_sorts": list(rule.inputs), "output_sort": rule.output,
                     "guards": list(GUARDS), "lane": "theory233-construction-schema",
                     "status": rule.authority, "semantic_executable": True,
                     "executor": "apoly/theory233_search.py",
                     "residual": ", ".join(rule.residuals) or "manual theorem promotion required",
                     "evidence": "theory233-search.json", "work": LAST_WORK})
    for index, row in enumerate(rows, 1):
        row["id"] = f"P{len(parent) + index}"
    raw = "".join(atlas_canonical({"ordinal": len(parent) + index, "payload": row}) + "\n"
                  for index, row in enumerate(rows)).encode("ascii")
    manifest = {"format_version": 2, "kind": "grammar-delta", "parent_manifest": PARENT_GRAMMAR,
                "parent_manifest_sha256": file_digest(PARENT_GRAMMAR), "parent_length": len(parent),
                "parent_target_digest": digest_value(parent),
                "delta_path": "atlas-deltas/theory233/grammar.jsonl",
                "delta_sha256": hashlib.sha256(raw).hexdigest(), "delta_length": len(rows),
                "target_length": len(parent) + len(rows), "target_digest": digest_value(parent + rows)}
    return rows, raw, manifest


def coordinate(identifier, kind, carrier, coefficient, values, labels, observer,
               authority, evidence, guards=()):
    source = load(evidence); shape = [len(values)]
    typed = {"carrier": carrier, "coefficient": coefficient, "coordinate_type": kind,
             "observer": observer, "values": values,
             "axes": [{"name": "component", "labels": labels}]}
    return {"schema": "Theory233-coordinate-object-v1", "id": identifier,
            "coordinate_type": kind, "carrier": carrier, "coefficient": coefficient,
            "values": values, "axes": typed["axes"], "shape": shape,
            "normalization": "literal", "observer": observer, "authority": authority,
            "guards": list(guards), "symmetry": [],
            "provenance": {"extractor": "Theory233TypedCoordinate/v1", "path": evidence,
                           "source_digest": source["digest"]},
            "raw_value_hash": digest(values), "shape_hash": digest(shape),
            "typed_value_hash": digest(typed),
            "semantic_hash": digest({"typed": typed, "guards": list(guards), "authority": authority})}


def coordinate_bundle():
    rows = [
        coordinate("coord-t233-split-cycles", "SplitFamilyCycleProfile", "smooth split-octic family", "Z", [512, 343, 117649, 2499], ["planes", "cycle-rank", "pairings", "det-two-exponent"], "fibrewise cycle Gram", "algebraic-geometric", "theory233-boundary-bulk.json"),
        coordinate("coord-t233-boundary-bulk", "BoundaryBulkComparisonProfile", "root augmentation tensor", "Z", [8, 7, 343, 4096], ["degree", "binary-rank", "tensor-rank", "Gram-ratio"], "normalized evaluation", "kernel-plus-source", "theory233-boundary-bulk.json"),
        coordinate("coord-t233-monodromy", "MonodromyLocalSystemProfile", "Aug(Z8)^tensor3", "Z", [8, 3, 343], ["labels-per-factor", "factors", "rank"], "S8^3 descent", "finite-exact", "theory233-boundary-bulk.json"),
        coordinate("coord-t233-db", "GeometricDBProfile", "elliptic blowup", "Z", [64, 2, 1], ["discriminant", "torsion-order", "nonzero-products"], "Abel-Jacobi", "source-scoped", "theory233-geometric-db.json"),
        coordinate("coord-t233-building", "C2BuildingProfile", "Sp4(F3) building", "Z", [51840, 40, 40, 160, 1620, 81], ["group-order", "lines", "planes", "chambers", "apartments", "fibre"], "incidence and apartment fold", "finite-exact", "theory233-building-link.json"),
        coordinate("coord-t233-building-spectrum", "BuildingSpectrumProfile", "C2 bipartite incidence graph", "Z", [1, 24, 15, 30], ["top-multiplicity", "sqrt6-multiplicity", "NNt-zero", "adjacency-zero"], "incidence spectrum", "finite-exact", "theory233-building-link.json"),
        coordinate("coord-t233-spherical", "SphericalTwistProfile", "numerical K0 of elliptic curve", "Z", [1, 1, 24], ["Ext0", "Ext1", "T24-residual"], "twist and duality", "derived-geometric", "theory233-native-receivers.json"),
        coordinate("coord-t233-solid", "PerfectSolidObjectProfile", "K(pi)", "Z", [2, 1], ["finite-free-terms", "differentials"], "object duality", "standard-categorical", "theory233-native-receivers.json"),
        coordinate("coord-t233-search", "RecursiveFoundryProfile", "Theory233 foundry", "Z", [303, 53, 356, 47, 6, 11], ["inherited", "new", "total", "candidates", "masked", "hostiles"], "recursive synthesis", "checked-proposal", "theory233-search.json"),
        coordinate("coord-t233-adjudication", "CandidateDecisionProfile", "Theory233 portfolio", "Z", [47, 35, 12, 18], ["total", "admitted", "retained", "false-identifications"], "manual adjudication", "manual-scoped", "theory233-adjudication.json"),
        coordinate("coord-t233-halo", "BenchmarkHaloProfile", "four benchmark clients", "Z", [15, 12, 0], ["obligations", "structural-advances", "discharges"], "blind-first halo", "manual-advisory", "theory233-halo.json"),
        coordinate("coord-t233-corpus", "CorpusIntakeProfile", "assistant SQLite mirror", "Z", [38471, 2006, 2019, 36], ["papers", "mirrors", "extractions", "cards"], "read-only corpus audit", "source-audit", "theory233-corpus.json"),
        coordinate("coord-t233-lean", "FormalAuthorityProfile", "Theory233 Lean kernel", "Z", [83, 46, 0], ["declarations", "theorems", "unexpected-axioms"], "declaration export", "kernel-checked", "theory233-lean-build-receipt.json"),
        coordinate("coord-t233-campaign", "CampaignProfile", "Theory233 append-only ledger", "Z", [20, 640, 0], ["phases", "works", "automatic-promotions"], "campaign completeness", "protocol-exact", "theory233-campaign-ledger.json"),
    ]
    raw = "".join(atlas_canonical(row) + "\n" for row in rows).encode("ascii")
    parent_count = load("theory232-coordinate-delta.json")["target_count"]
    meta = seal({"schema": "Theory233-coordinate-delta-v1", "parent_count": parent_count,
                 "parent_delta": "theory232-coordinate-delta.jsonl", "new_count": len(rows),
                 "target_count": parent_count + len(rows), "jsonl": "theory233-coordinate-delta.jsonl",
                 "jsonl_sha256": hashlib.sha256(raw).hexdigest(), "records": rows})
    return rows, raw, meta


def fibre(**updates):
    return {"carrier": "typed-complex", "coefficient": "retained", "grading": "retained",
            "orientation": "retained", "occurrence": "retained", "action": "retained",
            "observer_family": "retained", "receiver": "retained", "source_version": "retained",
            "residual_family": "retained", "authority": "scoped", "registry_version": "Theory233-v1",
            **updates}


def node(slug, name, status, carrier, rank=8, lineage="theory233-client", features=None):
    row = {"id": "t233-" + slug, "name": name, "rank": rank, "lineage": lineage,
           "status": status, "carrier": carrier, "fiber": fibre(authority=status, receiver=slug)}
    if features is not None:
        row["features"] = [features]
    return row


def atlas_additions(coordinates):
    out = {name: [] for name in COLLECTIONS}
    nodes, edges, cells, routes, residuals = (out[name] for name in COLLECTIONS)
    nodes.append(node("theory", "Theory233 boundary-bulk and flat-transport realization",
                      "mixed-authority", "theory233-synthesis.json", 149, "theory233"))
    edges.append({"id": "t233-e-parent", "source": "t232-theory", "target": "t233-theory",
                  "kind": "family-transport-native-realization-extension", "strength": "append-only",
                  "lossy": False, "open_frontier": True, "reflects": True,
                  "guards": list(GUARDS), "evidence": "theory233-synthesis.json"})
    clients = (
        ("governance", "pinned governance", "protocol-exact", "theory233-governance.json"),
        ("boundary", "split-family boundary-bulk comparison", "algebraic-geometric", "theory233-boundary-bulk.json"),
        ("db", "geometric DB torsion witness", "source-scoped", "theory233-geometric-db.json"),
        ("building", "Sp4(F3) building link", "finite-exact", "theory233-building-link.json"),
        ("native", "spherical and solid native receivers", "mixed-exact", "theory233-native-receivers.json"),
        ("corpus", "source and corpus intake", "source-audit", "theory233-corpus.json"),
        ("search", "recursive foundry", "checked-proposal", "theory233-search.json"),
        ("adjudication", "manual adjudication", "manual-scoped", "theory233-adjudication.json"),
        ("halo", "recurrent benchmark halo", "manual-advisory", "theory233-halo.json"),
        ("formal", "selective Lean kernel", "kernel-checked", "theory233-lean-build-receipt.json"),
        ("checkers", "independent reconstruction", "independent-review", "theory233-independent-reconstruction.json"),
        ("review", "scope review", "independent-review", "theory233-review.json"),
        ("synthesis", "guarded synthesis", "mixed-authority", "theory233-synthesis.json"),
    )
    for slug, name, status, carrier in clients:
        nodes.append(node("client-" + slug, name, status, carrier))
        edges.append({"id": "t233-e-client-" + slug, "source": "t233-client-" + slug,
                      "target": "t233-theory", "kind": "validated-client-of-campaign",
                      "strength": status, "lossy": False, "open_frontier": True,
                      "reflects": True, "guards": list(GUARDS), "evidence": carrier})
    for row in coordinates:
        slug = row["id"].removeprefix("coord-t233-")
        nodes.append(node("coord-" + slug, row["coordinate_type"], row["authority"],
                          row["provenance"]["path"], 9, "theory233-coordinate", row["semantic_hash"]))
        edges.append({"id": "t233-e-coord-" + slug, "source": "t233-coord-" + slug,
                      "target": "t233-theory", "kind": "typed-coordinate-of-campaign",
                      "strength": row["authority"], "lossy": False, "open_frontier": False,
                      "reflects": True, "guards": list(GUARDS), "evidence": row["provenance"]["path"]})
    for slug, path in (("blind-report", "theory233-blind-baseline.md"),
                       ("corpus-report", "theory233-corpus-report.md")):
        nodes.append(node(slug, slug.replace("-", " "), "advisory", path, 7,
                          "theory233-reader", file_digest(path)))
        edges.append({"id": "t233-e-" + slug, "source": "t233-" + slug,
                      "target": "t233-theory", "kind": "reader-report-of-campaign",
                      "strength": "advisory", "lossy": False, "open_frontier": True,
                      "reflects": True, "guards": list(GUARDS), "evidence": path})
    cell_rows = (
        ("hodge", "flat planes, augmentation tensor, and Orlov residual", ["t233-client-boundary"]),
        ("db", "geometric DB observer and path residual", ["t233-client-db"]),
        ("building", "building, apartment, U-torsor, and parahoric link", ["t233-client-building"]),
        ("native", "spherical cut, periodicity separator, and perfect solid object", ["t233-client-native"]),
        ("foundry", "recursive synthesis and adjudication", ["t233-client-search", "t233-client-adjudication"]),
        ("halo", "blind benchmark and broad corpus intake", ["t233-client-halo", "t233-client-corpus"]),
        ("assurance", "formal and independent assurance", ["t233-client-formal", "t233-client-checkers", "t233-client-review"]),
    )
    for index, (slug, title, incidence) in enumerate(cell_rows):
        cells.append({"id": "t233-cell-" + slug, "name": title, "rank": 20 + index,
                      "status": "guarded-cross-chart", "incidence": incidence,
                      "fiber": fibre(authority="mixed-guarded", receiver=slug)})
    cells.append({"id": "t233-cell-unified", "name": "Theory233 flat-transport guarded synthesis",
                  "rank": 32, "status": "guarded-cross-chart",
                  "incidence": [row["id"] for row in cells],
                  "fiber": fibre(authority="mixed-guarded", receiver="unified")})
    search = load("theory233-search.json"); by_id = {r["candidate_id"]: r for r in search["retained_candidates"]}
    for index, decision in enumerate(load("theory233-adjudication.json")["decisions"], 1):
        candidate = by_id[decision["candidate_id"]]
        routes.append({"id": f"T233-ADJ-{index:03d}", "role": "manual-adjudication",
                       "status": decision["decision"], "evidence": "theory233-adjudication.json",
                       "route": [decision["candidate_id"]] + candidate["rules"],
                       "authority": candidate["authority"],
                       "residual": decision["missing"] + decision["residuals"]})
    for index, row in enumerate(load("theory233-halo.json")["obligations"], 1):
        routes.append({"id": f"T233-HALO-{index:02d}", "role": "benchmark-halo",
                       "status": row["conditioned_status"], "evidence": "theory233-halo.json",
                       "route": [row["client"], row["obligation_id"]], "authority": "manual-advisory",
                       "residual": row["remaining_native_input"]})
    for rule in RULES:
        routes.append({"id": "T233-SCHEMA-" + safe(rule.name).upper(),
                       "role": "construction-schema", "status": rule.authority,
                       "evidence": "apoly/theory233_search.py", "route": [rule.name, rule.output],
                       "authority": rule.authority,
                       "residual": ", ".join(rule.residuals) or "manual theorem promotion required"})
    for row in load("theory233-synthesis.json")["ranked_successors"]:
        routes.append({"id": f"T233-SUCCESSOR-{row['rank']:02d}", "role": "ranked-successor",
                       "status": "open", "evidence": "theory233-synthesis.json",
                       "route": [row["name"]], "authority": "manual-scoped", "residual": row["scope"]})
        residuals.append({"id": f"T233-RESIDUAL-SUCCESSOR-{row['rank']:02d}",
                          "carrier": "t233-theory", "observer": "successor native debt",
                          "kernel": row["name"], "zero_means": row["scope"] + " is discharged",
                          "status": "open", "guards": list(GUARDS),
                          "fiber": fibre(authority="proposal-only")})
    benchmark_manifest = load("benchmark-clients/manifest-v10.json")
    for entry in benchmark_manifest["clients"]:
        packet = load(entry["path"])
        for obligation in packet["hard_obligations"]:
            residuals.append({"id": "T233-RESIDUAL-BENCHMARK-" + safe(obligation["id"]).upper(),
                              "carrier": "t233-theory", "observer": entry["client_id"],
                              "kernel": obligation["id"],
                              "zero_means": "the standing hard obligation has a native proof",
                              "status": obligation["status"], "guards": list(GUARDS),
                              "fiber": fibre(authority="open", receiver=entry["client_id"])})
    for slug, kernel in (
        ("ORLOV-GRADING", "precise graded Orlov plane identification"),
        ("FULL-MODULI", "transport beyond the split-octic locus"),
        ("DB-CHAIN", "explicit geometric mixed-Hodge chain adapter"),
        ("AFFINE-PARAHORIC", "U-resolved motivic affine-link functor"),
        ("PERIODIC-SCHOBER", "24-periodic four-cut spherical receiver"),
        ("SOLID-BASECHANGE", "nontrivial completion/base-change for K(pi)"),
        ("SPECTRAL-INCIDENCE", "incidence reconstruction for every spectral identification"),
    ):
        residuals.append({"id": "T233-RESIDUAL-" + slug, "carrier": "t233-theory",
                          "observer": "typed native debt", "kernel": kernel,
                          "zero_means": "the named construction exists in its native receiver",
                          "status": "open", "guards": list(GUARDS),
                          "fiber": fibre(authority="open")})
    return out


def atlas_bundle(coordinates, coordinate_meta):
    parent = fast_materialize(PARENT_ATLAS); new = atlas_additions(coordinates)
    overlay = {key: value for key, value in parent.items() if key not in new}
    overlay.update({
        "format_version": 2, "identifier": "Coh_poly/Theory233-flat-transport-atlas/v1",
        "work": LAST_WORK, "parent": PARENT_ATLAS,
        "grammar": "atlas-deltas/theory233/grammar-manifest.json",
        "halo": "halo-deltas/theory233/manifest.json",
        "benchmark_registry": "benchmark-clients/manifest-v11.json",
        "coordinate_registry": {"parent_count": coordinate_meta["parent_count"],
                                "delta": coordinate_meta["jsonl"], "count": coordinate_meta["target_count"]},
        "global_counts": {name: len(parent[name]) + len(new[name]) for name in COLLECTIONS},
        "new_counts": {name: len(new[name]) for name in COLLECTIONS},
        "global_frontiers": list(parent.get("global_frontiers", [])) +
                            [row["id"] for row in new["residual_signatures"]],
        "aggregate_theorem": load("theory233-synthesis.json")["campaign_thesis"],
        "authority": "kernel, exact, algebraic-geometric, source, conditional, negative, review, proposal, and open statuses remain separate",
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
        deltas[name] = {"path": f"atlas-deltas/theory233/atlas/{name}.jsonl",
                        "file_sha256": hashlib.sha256(raw).hexdigest(), "record_count": len(rows)}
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
    for path, kind in (("theory233-halo.json", "packet"),
                       ("theory233-halo-computation-panel.json", "packet"),
                       ("theory233-blind-baseline.md", "role-report"),
                       ("theory233-corpus-report.md", "role-report"),
                       ("theory233-corpus.json", "packet")):
        value = load(path) if path.endswith(".json") else None
        packets.append({"path": path, "kind": kind, "sha256": file_digest(path),
                        "digest": value.get("digest") if value else None})
    return seal({"schema": "Theory233-halo-delta-manifest-v1", "campaign": "Theory233",
                 "parent_manifest": "halo-deltas/theory232/manifest.json",
                 "parent_manifest_sha256": file_digest("halo-deltas/theory232/manifest.json"),
                 "blind_input_manifest": "benchmark-clients/manifest-v10.json",
                 "published_registry_manifest": "benchmark-clients/manifest-v11.json",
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
    halo = halo_manifest()
    replay = load("theory233-deterministic-replay.json")
    assurance = seal({
        "schema": "Theory233-publication-assurance-v1",
        "Lean_digest": load("theory233-lean-build-receipt.json")["digest"],
        "checker_digest": load("theory233-independent-reconstruction.json")["digest"],
        "review_digest": load("theory233-review.json")["digest"],
        "replay_digest": replay["digest"],
        "checks": {"Lean_clean": not load("theory233-lean-build-receipt.json")["unexpected_axioms"],
                   "checker_green": load("theory233-checkers-computation-panel.json")["failures"] == 0,
                   "review_green": load("theory233-review-computation-panel.json")["failures"] == 0,
                   "replay_green": load("theory233-replay-computation-panel.json")["failures"] == 0},
        "blind_isolation": "logical input boundary", "historical_work_replays": 0,
        "automatic_promotions": 0})
    checks = {
        "twenty_phase_panels": complete["phase_count"] == 20,
        "all_640_receipts": complete["receipt_count"] == 640,
        "grammar_parent_exact": grammar_manifest["parent_length"] == 36374,
        "grammar_delta_713": grammar_manifest["delta_length"] == 640 + 20 + len(RULES) == 713,
        "grammar_reconstructs": digest_value(reconstruct_grammar(PARENT_GRAMMAR) + grammar_rows) == grammar_manifest["target_digest"],
        "fourteen_coordinates": coordinate_meta["new_count"] == 14,
        "coordinate_count_280": coordinate_meta["target_count"] == 280,
        "atlas_parent_exact": atlas_manifest["parent_semantic_digest"] == digest_value(parent),
        "atlas_target_exact": atlas_manifest["target_semantic_digest"] == digest_value(target),
        "v11_registry_constructed": benchmark_manifest["registry_version"] == 11,
        "all_benchmark_obligations_open": all(ob["status"] == "open" for packet in benchmark_packets.values() for ob in packet["hard_obligations"]),
        "halo_manifest_five_packets": halo["packet_count"] == 5,
        "assurance_all_green": all(assurance["checks"].values()),
        "zero_replays_and_promotions": complete["historical_work_replays"] == complete["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory233-publication-panel-v1", "theory": 233,
        "completeness_digest": complete["digest"], "assurance_digest": assurance["digest"],
        "coordinate_delta_digest": coordinate_meta["digest"], "halo_manifest_digest": halo["digest"],
        "benchmark_manifest_digest": benchmark_manifest["digest"],
        "grammar_target_digest": grammar_manifest["target_digest"],
        "atlas_target_digest": atlas_manifest["target_semantic_digest"],
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    if panel["failures"]:
        raise PublicationError(f"publication checks failed: {checks}")
    outputs = {
        ROOT / "theory233-campaign-completeness.json": json_bytes(complete),
        ROOT / "theory233-publication-assurance.json": json_bytes(assurance),
        ROOT / "theory233-coordinate-delta.json": json_bytes(coordinate_meta),
        ROOT / "theory233-coordinate-delta.jsonl": coordinate_raw,
        ROOT / "theory233-closure-panel.json": json_bytes(panel),
        DIRECTORY / "grammar.jsonl": grammar_raw,
        DIRECTORY / "grammar-manifest.json": json_bytes(grammar_manifest),
        ATLAS_DIRECTORY / "manifest.json": json_bytes(atlas_manifest),
        HALO_DIRECTORY / "manifest.json": json_bytes(halo),
        ROOT / "benchmark-clients/manifest-v11.json": json_bytes(benchmark_manifest),
        ROOT / "benchmark-clients/manifest.json": json_bytes(benchmark_manifest),
    }
    for path, packet in benchmark_packets.items():
        outputs[ROOT / path] = json_bytes(packet)
    for name, raw in atlas_raw.items():
        outputs[ATLAS_DIRECTORY / f"{name}.jsonl"] = raw
    if write:
        install(outputs, mutable=("benchmark-clients/manifest.json",))
        if digest_value(reconstruct_grammar("atlas-deltas/theory233/grammar-manifest.json")) != grammar_manifest["target_digest"]:
            raise PublicationError("installed grammar reconstruction failed")
        if digest_value(fast_materialize("atlas-deltas/theory233/atlas/manifest.json")) != atlas_manifest["target_semantic_digest"]:
            raise PublicationError("installed atlas reconstruction failed")
    return panel


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel = build(args.write)
    print(json.dumps({"failures": panel["failures"], "checks": panel["checks"],
                      "atlas_target": panel["atlas_target_digest"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))
