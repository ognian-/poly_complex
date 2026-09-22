#!/usr/bin/env python3
"""Publish Theory235 benchmark, grammar, coordinate, halo, and atlas deltas."""
from __future__ import annotations

import argparse
import copy
import hashlib
import json
import re

from atlas_delta_adapter import canonical as atlas_canonical, digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory235_campaign import PHASES
from theory235_common import (FIRST_WORK, LAST_WORK, ROOT, digest, file_digest,
                              finalize_panel, load, safe, seal, valid_digest, write_json)
from theory235_search import RULES


PARENT_GRAMMAR = "atlas-deltas/theory234/grammar-manifest.json"
PARENT_ATLAS = "atlas-deltas/theory234/atlas/manifest.json"
DIRECTORY = ROOT / "atlas-deltas/theory235"
ATLAS_DIRECTORY = DIRECTORY / "atlas"
HALO_DIRECTORY = ROOT / "halo-deltas/theory235"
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
    match = re.search(r"\((evidence/Theory235-[^)]+\.json)\)",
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
        path = f"theory235-{name}-phase-panel.json"; panel = load(path)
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
    return seal({"schema": "Theory235-campaign-completeness-v1",
                 "phase_panels": phases, "receipts": receipts,
                 "phase_count": len(phases), "receipt_count": len(receipts),
                 "work_range": [FIRST_WORK, LAST_WORK], "historical_work_replays": 0,
                 "automatic_promotions": 0})


def benchmark_bundle():
    parent = load("benchmark-clients/manifest-v12.json"); halo = load("theory235-halo.json")
    by_client = {}
    for row in halo["obligations"]:
        by_client.setdefault(row["client"], []).append(row)
    packets, entries = {}, []
    for entry in parent["clients"]:
        old = load(entry["path"]); packet = copy.deepcopy(old); packet.pop("digest", None)
        client, rows = entry["client_id"], by_client[entry["client_id"]]
        packet.update({
            "schema": "BenchmarkClientSpec-v13", "spec_version": 13,
            "previous_packet_digest": old["digest"],
            "campaign_state": {
                "campaign": "Theory235",
                "authority": "append-only base-cycle response delta; all hard obligations remain open",
                "bounded_advances": [row["Theory235_gain"] for row in rows],
                "remaining_native_inputs": [row["remaining_native_input"] for row in rows],
                "hard_discharges": [],
                "next_exact_input": next((row["remaining_native_input"] for row in rows
                                           if row["conditioned_status"] != "no-discharge"),
                                          rows[0]["remaining_native_input"]),
            },
        })
        packet["version_pins"] = {**packet.get("version_pins", {}),
                                  "Theory235_governance_digest": load("theory235-governance.json")["digest"],
                                  "parent_v12_manifest_digest": parent["digest"],
                                  "authority_policy": "kernel, finite, source, conditional, negative, review, and proposal remain separate"}
        packet = seal(packet); path = f"benchmark-clients/{client}-v13.json"
        packets[path] = packet
        entries.append({"client_id": client, "path": path, "digest": packet["digest"],
                        "spec_version": 13})
    manifest = seal({"schema": "BenchmarkClientManifest-v13", "registry_version": 13,
                     "previous_manifest_path": "benchmark-clients/manifest-v12.json",
                     "previous_manifest_digest": parent["digest"], "clients": entries,
                     "policy": parent["policy"], "hard_discharge_count": 0,
                     "automatic_promotions": 0})
    return packets, manifest


def grammar_bundle():
    parent, rows = reconstruct_grammar(PARENT_GRAMMAR), []
    for name, first, last in phase_bounds():
        for work in range(first, last + 1):
            rows.append({"name": f"Theory235Work{work}", "arity": 1,
                         "input_sorts": ["ScopedEvidence"], "output_sort": "ClaimReceipt",
                         "guards": list(GUARDS), "lane": "theory235-receipt",
                         "status": "receipt-address", "semantic_executable": False,
                         "executor": None, "residual": "receipt is not itself a proof",
                         "evidence": evidence_for(work), "work": work})
        rows.append({"name": "Theory235Phase" + safe(name).title().replace("-", ""),
                     "arity": 1, "input_sorts": ["TypedClaimFamily"],
                     "output_sort": "ValidatedPhasePacket", "guards": list(GUARDS),
                     "lane": "theory235-phase", "status": "panel-backed",
                     "semantic_executable": False, "executor": None,
                     "residual": "authority remains claim-local", "evidence": evidence_for(last),
                     "work": last})
    for rule in RULES:
        rows.append({"name": "T235" + rule.name, "arity": len(rule.inputs),
                     "input_sorts": list(rule.inputs), "output_sort": rule.output,
                     "guards": list(GUARDS), "lane": "theory235-construction-schema",
                     "status": rule.authority, "semantic_executable": True,
                     "executor": "apoly/theory235_search.py",
                     "residual": ", ".join(rule.residuals) or "manual theorem promotion required",
                     "evidence": "theory235-search.json", "work": LAST_WORK})
    for index, row in enumerate(rows, 1):
        row["id"] = f"P{len(parent) + index}"
    raw = "".join(atlas_canonical({"ordinal": len(parent) + index, "payload": row}) + "\n"
                  for index, row in enumerate(rows)).encode("ascii")
    manifest = {"format_version": 2, "kind": "grammar-delta",
                "parent_manifest": PARENT_GRAMMAR,
                "parent_manifest_sha256": file_digest(PARENT_GRAMMAR),
                "parent_length": len(parent), "parent_target_digest": digest_value(parent),
                "delta_path": "atlas-deltas/theory235/grammar.jsonl",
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
    return {"schema": "Theory235-coordinate-object-v1", "id": identifier,
            "coordinate_type": kind, "carrier": carrier, "coefficient": coefficient,
            "values": values, "axes": typed["axes"], "shape": shape,
            "normalization": "literal", "observer": observer, "authority": authority,
            "guards": list(guards), "symmetry": [],
            "provenance": {"extractor": "Theory235TypedCoordinate/v1", "path": evidence,
                           "source_digest": source["digest"]},
            "raw_value_hash": digest(values), "shape_hash": digest(shape),
            "typed_value_hash": digest(typed),
            "semantic_hash": digest({"typed": typed, "guards": list(guards),
                                     "authority": authority})}


def coordinate_bundle():
    rows = [
        coordinate("coord-t235-transient-cycle", "TransientCycleProfile", "base powers modulo 869", "Z", [869, 11, 79], ["modulus", "tail", "cycle"], "primary-coprime decomposition", "finite-exact", "theory235-base-cycle.json"),
        coordinate("coord-t235-deck-response", "DeckResponseProfile", "integer exponent on logarithm cover", "Z", [1, 5, 4], ["value-descends", "sample-exponent", "highest-jet-order"], "branch value/response separation", "analytic-exact", "theory235-base-cycle.json", ["exponent-direction jet; branch retained"]),
        coordinate("coord-t235-digit-carry", "DigitCarryProfile", "base-four normalization witness", "Z", [4, 5, 1], ["base", "input-width", "all-relations-hold"], "carry incidence", "finite-exact", "theory235-base-cycle.json"),
        coordinate("coord-t235-residue-automaton", "DirectedAutomatonProfile", "decimal residues modulo seven", "Z", [7, 10, 10, 0], ["states", "digits", "out-degree", "reversible"], "directed residue dynamics", "finite-exact", "theory235-base-cycle.json"),
        coordinate("coord-t235-cross-base", "CrossBaseHomologyProfile", "four base charts", "Z", [4, 6, 4, 1, 3, 0, 0], ["vertices", "edges", "triangles", "tetrahedra", "graph-H1", "triangle-H1", "tetrahedron-H2"], "comparison fillers", "finite-exact", "theory235-base-cycle.json"),
        coordinate("coord-t235-AKS-firewall", "PseudoprimeWitnessProfile", "single cyclic polynomial fold below 700", "Z", [3, 341, 561, 645], ["count", "first", "second", "third"], "primality firewall", "finite-exact-negative", "theory235-base-cycle.json", ["not an AKS certificate"]),
        coordinate("coord-t235-syndrome", "SyndromeFibreProfile", "binary parity syndrome", "Z", [8, 4, 2, 2], ["fine-states", "coarse-states", "minimum-fibre", "maximum-fibre"], "independent third response carrier", "finite-exact", "theory235-base-cycle.json"),
        coordinate("coord-t235-syndrome-entropy", "HiddenResponseEntropyProfile", "syndrome Markov refinement", "Z", [4, 0, 5, 2], ["increment-count", "strong-lump-loss-numerator", "hidden-loss-fifths", "base-lift-factor"], "dynamic response loss", "finite-exact", "theory235-corpus.json", ["hidden 111 increment changes the second profile"]),
        coordinate("coord-t235-bellman-KL", "ConvexDualProfile", "Bernoulli entropy", "Z", [5, 2], ["exact-samples", "dual-variables"], "Fenchel gap equals Bernoulli KL", "analytic-exact", "theory235-frontier.json", ["not a global Courtade--Kumar proof identification"]),
        coordinate("coord-t235-U-Cayley", "CayleyGraphProfile", "U(F3) in Sp4(F3)", "Z", [81, 324, 4, 6], ["vertices", "directed-edges", "undirected-degree", "diameter"], "root-generator graph", "finite-exact", "theory235-frontier.json"),
        coordinate("coord-t235-U-congruence", "CongruenceFibreProfile", "U(Z/9) to U(F3)", "Z", [6561, 81, 81], ["source-order", "target-order", "fibre-order"], "first congruence reduction", "finite-exact", "theory235-frontier.json"),
        coordinate("coord-t235-A1-response", "VanishingResponseProfile", "A1 family u^2=t", "Z", [343, 342, 343, -1], ["smooth-rank", "collision-rank", "jet-completed-rank", "vanishing-monodromy"], "nearby/vanishing response", "analytic-exact", "theory235-frontier.json"),
        coordinate("coord-t235-MF-degrees", "GradedMatrixFactorizationProfile", "split-octic plane Koszul MF", "Z", [0, 6, 6, 6, 3, 3, 3, 9], ["even-0", "even-1", "even-2", "even-3", "odd-0", "odd-1", "odd-2", "odd-3"], "internal generator degrees", "finite-exact", "theory235-frontier.json"),
        coordinate("coord-t235-periodic", "NumericalPeriodProfile", "formal dg orbit receiver", "Z", [24, 4], ["period", "matrix-entry-count"], "guarded periodicity", "kernel-checked", "theory235-frontier.json", ["formal orbit is not a native Kahler receiver"]),
        coordinate("coord-t235-DB-character", "DifferentialCharacterProfile", "elliptic Abel--Jacobi chain", "Z", [2, 1], ["torsion-order", "nonzero-periods"], "Deligne--Beilinson transgression", "finite-exact", "theory235-frontier.json"),
        coordinate("coord-t235-base-change", "TorBaseChangeProfile", "universal K(pi) special fibre", "Z", [1, 1, 1], ["H0-dimension", "H1-dimension", "Tor1-dimension"], "finite-free derived base change", "finite-exact", "theory235-frontier.json", ["solid/perfectoid lift remains open"]),
        coordinate("coord-t235-corpus", "CorpusIntakeProfile", "assistant SQLite mirror", "Z", [38471, 2006, 2019, 36, 13], ["papers", "mirrors", "extractions", "cards", "candidates"], "read-only corpus audit", "source-audit", "theory235-corpus.json"),
        coordinate("coord-t235-search", "RecursiveSearchProfile", "Theory235 grammar", "Z", [407, 72, 479, 63, 9, 15], ["inherited", "new", "total", "candidates", "masked", "hostiles"], "recursive synthesis", "checked-proposal", "theory235-search.json"),
        coordinate("coord-t235-adjudication", "CandidateDecisionProfile", "search plus corpus portfolio", "Z", [63, 13, 50, 13, 28], ["search", "corpus", "admitted-search", "blocked-search", "false-identifications"], "manual adjudication", "manual-scoped", "theory235-adjudication.json"),
        coordinate("coord-t235-halo", "BenchmarkHaloProfile", "four benchmark clients", "Z", [15, 10, 0], ["obligations", "structural-advances", "hard-discharges"], "blind-first halo", "manual-advisory", "theory235-halo.json"),
        coordinate("coord-t235-lean", "FormalAuthorityProfile", "Theory235 Lean kernel", "Z", [112, 58, 0], ["declarations", "theorems", "unexpected-axioms"], "declaration export", "kernel-checked", "theory235-lean-build-receipt.json"),
        coordinate("coord-t235-campaign", "CampaignProfile", "Theory235 append-only ledger", "Z", [20, 640, 0], ["phases", "works", "automatic-promotions"], "campaign completeness", "protocol-exact", "theory235-campaign-ledger.json"),
    ]
    raw = "".join(atlas_canonical(row) + "\n" for row in rows).encode("ascii")
    parent_count = load("theory234-coordinate-delta.json")["target_count"]
    meta = seal({"schema": "Theory235-coordinate-delta-v1", "parent_count": parent_count,
                 "parent_delta": "theory234-coordinate-delta.jsonl", "new_count": len(rows),
                 "target_count": parent_count + len(rows),
                 "jsonl": "theory235-coordinate-delta.jsonl",
                 "jsonl_sha256": hashlib.sha256(raw).hexdigest(), "records": rows})
    return rows, raw, meta


def fibre(**updates):
    return {"carrier": "typed-complex", "coefficient": "retained", "grading": "retained",
            "orientation": "retained", "occurrence": "retained", "action": "retained",
            "observer_family": "retained", "receiver": "retained", "source_version": "retained",
            "residual_family": "retained", "authority": "scoped", "registry_version": "Theory235-v1",
            **updates}


def node(slug, name, status, carrier, rank=8, lineage="theory235-client", features=None):
    row = {"id": "t235-" + slug, "name": name, "rank": rank, "lineage": lineage,
           "status": status, "carrier": carrier, "fiber": fibre(authority=status, receiver=slug)}
    if features is not None:
        row["features"] = [features]
    return row


def atlas_additions(coordinates):
    out = {name: [] for name in COLLECTIONS}
    nodes, edges, cells, routes, residuals = (out[name] for name in COLLECTIONS)
    nodes.append(node("theory", "Theory235 base-cycle EML response-fold synthesis",
                      "mixed-authority", "theory235-synthesis.json", 150, "theory235"))
    edges.append({"id": "t235-e-parent", "source": "t234-theory", "target": "t235-theory",
                  "kind": "base-cycle-response-and-realization-extension", "strength": "append-only",
                  "lossy": False, "open_frontier": True, "reflects": True,
                  "guards": list(GUARDS), "evidence": "theory235-synthesis.json"})
    clients = (
        ("governance", "pinned governance and sources", "protocol-exact", "theory235-governance.json"),
        ("base-cycle", "base-cycle EML response fold", "mixed-exact", "theory235-base-cycle.json"),
        ("frontier", "seven guarded successor receivers", "mixed-exact", "theory235-frontier.json"),
        ("corpus", "source and corpus intake", "source-audit", "theory235-corpus.json"),
        ("search", "recursive synthesis", "checked-proposal", "theory235-search.json"),
        ("adjudication", "manual adjudication", "manual-scoped", "theory235-adjudication.json"),
        ("halo", "recurrent benchmark halo", "manual-advisory", "theory235-halo.json"),
        ("formal", "selective Lean kernel", "kernel-checked", "theory235-lean-build-receipt.json"),
        ("reconstruction", "independent reconstruction", "independent-review", "theory235-independent-reconstruction.json"),
        ("review", "authority review", "independent-review", "theory235-review.json"),
        ("synthesis", "guarded synthesis", "mixed-authority", "theory235-synthesis.json"),
    )
    for slug, name, status, carrier in clients:
        nodes.append(node("client-" + slug, name, status, carrier))
        edges.append({"id": "t235-e-client-" + slug, "source": "t235-client-" + slug,
                      "target": "t235-theory", "kind": "validated-client-of-campaign",
                      "strength": status, "lossy": False, "open_frontier": True,
                      "reflects": True, "guards": list(GUARDS), "evidence": carrier})
    for row in coordinates:
        slug = row["id"].removeprefix("coord-t235-")
        nodes.append(node("coord-" + slug, row["coordinate_type"], row["authority"],
                          row["provenance"]["path"], 9, "theory235-coordinate", row["semantic_hash"]))
        edges.append({"id": "t235-e-coord-" + slug, "source": "t235-coord-" + slug,
                      "target": "t235-theory", "kind": "typed-coordinate-of-campaign",
                      "strength": row["authority"], "lossy": False, "open_frontier": False,
                      "reflects": True, "guards": list(GUARDS),
                      "evidence": row["provenance"]["path"]})
    for slug, path in (("blind-report", "theory235-blind-baseline.md"),
                       ("corpus-report", "theory235-corpus-report.md")):
        nodes.append(node(slug, slug.replace("-", " "), "advisory", path, 7,
                          "theory235-reader", file_digest(path)))
        edges.append({"id": "t235-e-" + slug, "source": "t235-" + slug,
                      "target": "t235-theory", "kind": "reader-report-of-campaign",
                      "strength": "advisory", "lossy": False, "open_frontier": True,
                      "reflects": True, "guards": list(GUARDS), "evidence": path})
    cell_rows = (
        ("base-cycle", "digit, carry, branch, phase, and residue response carrier", ["t235-client-base-cycle"]),
        ("third-carrier", "arithmetic, collision, and syndrome response comparison", ["t235-client-base-cycle", "t235-client-frontier"]),
        ("cross-base", "comparison graph, triangular coherences, and tetrahedral filler", ["t235-client-base-cycle", "t235-client-formal"]),
        ("automata", "directed residue, syndrome, and corpus-derived automata", ["t235-client-base-cycle", "t235-client-corpus"]),
        ("geometric", "Bellman, congruence, and A1 response receivers", ["t235-client-frontier", "t235-client-halo"]),
        ("realization", "graded MF, periodic, DB, and finite-free base-change relifts", ["t235-client-frontier"]),
        ("foundry", "recursive synthesis and adjudication", ["t235-client-search", "t235-client-adjudication"]),
        ("halo", "blind benchmark and broad corpus intake", ["t235-client-halo", "t235-client-corpus"]),
        ("assurance", "formal and independent assurance", ["t235-client-formal", "t235-client-reconstruction", "t235-client-review"]),
    )
    for index, (slug, title, incidence) in enumerate(cell_rows):
        cells.append({"id": "t235-cell-" + slug, "name": title, "rank": 20 + index,
                      "status": "guarded-cross-chart", "incidence": incidence,
                      "fiber": fibre(authority="mixed-guarded", receiver=slug)})
    cells.append({"id": "t235-cell-unified", "name": "Theory235 base-cycle response guarded synthesis",
                  "rank": 33, "status": "guarded-cross-chart",
                  "incidence": [row["id"] for row in cells],
                  "fiber": fibre(authority="mixed-guarded", receiver="unified")})
    search = load("theory235-search.json"); by_id = {r["candidate_id"]: r for r in search["retained_candidates"]}
    for index, decision in enumerate(load("theory235-adjudication.json")["decisions"], 1):
        candidate = by_id[decision["candidate_id"]]
        routes.append({"id": f"T235-ADJ-{index:03d}", "role": "manual-adjudication",
                       "status": decision["decision"], "evidence": "theory235-adjudication.json",
                       "route": [decision["candidate_id"]] + candidate["rules"],
                       "authority": candidate["authority"],
                       "residual": decision["missing"] + decision["residuals"]})
    for index, row in enumerate(load("theory235-halo.json")["obligations"], 1):
        routes.append({"id": f"T235-HALO-{index:02d}", "role": "benchmark-halo",
                       "status": row["conditioned_status"], "evidence": "theory235-halo.json",
                       "route": [row["client"], row["obligation_id"]],
                       "authority": "manual-advisory", "residual": row["remaining_native_input"]})
    for rule in RULES:
        routes.append({"id": "T235-SCHEMA-" + safe(rule.name).upper(),
                       "role": "construction-schema", "status": rule.authority,
                       "evidence": "apoly/theory235_search.py", "route": [rule.name, rule.output],
                       "authority": rule.authority,
                       "residual": ", ".join(rule.residuals) or "manual theorem promotion required"})
    for index, item in enumerate(load("theory235-synthesis.json")["successor_frontier"], 1):
        routes.append({"id": f"T235-SUCCESSOR-{index:02d}", "role": "ranked-successor",
                       "status": "open", "evidence": "theory235-synthesis.json",
                       "route": [item], "authority": "manual-scoped", "residual": item})
        residuals.append({"id": f"T235-RESIDUAL-SUCCESSOR-{index:02d}",
                          "carrier": "t235-theory", "observer": "successor native debt",
                          "kernel": item, "zero_means": item + " is discharged",
                          "status": "open", "guards": list(GUARDS),
                          "fiber": fibre(authority="proposal-only")})
    benchmark_manifest = load("benchmark-clients/manifest-v12.json")
    for entry in benchmark_manifest["clients"]:
        packet = load(entry["path"])
        for obligation in packet["hard_obligations"]:
            residuals.append({"id": "T235-RESIDUAL-BENCHMARK-" + safe(obligation["id"]).upper(),
                              "carrier": "t235-theory", "observer": entry["client_id"],
                              "kernel": obligation["id"],
                              "zero_means": "the standing hard obligation has a native proof",
                              "status": obligation["status"], "guards": list(GUARDS),
                              "fiber": fibre(authority="open", receiver=entry["client_id"])})
    return out


def atlas_bundle(coordinates, coordinate_meta):
    parent = fast_materialize(PARENT_ATLAS); new = atlas_additions(coordinates)
    overlay = {key: value for key, value in parent.items() if key not in new}
    overlay.update({
        "format_version": 2, "identifier": "Coh_poly/Theory235-base-cycle-response-atlas/v1",
        "work": LAST_WORK, "parent": PARENT_ATLAS,
        "grammar": "atlas-deltas/theory235/grammar-manifest.json",
        "halo": "halo-deltas/theory235/manifest.json",
        "benchmark_registry": "benchmark-clients/manifest-v13.json",
        "coordinate_registry": {"parent_count": coordinate_meta["parent_count"],
                                "delta": coordinate_meta["jsonl"],
                                "count": coordinate_meta["target_count"]},
        "global_counts": {name: len(parent[name]) + len(new[name]) for name in COLLECTIONS},
        "new_counts": {name: len(new[name]) for name in COLLECTIONS},
        "global_frontiers": list(parent.get("global_frontiers", [])) +
                            [row["id"] for row in new["residual_signatures"]],
        "aggregate_theorem": load("theory235-synthesis.json")["central_theorem"],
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
        deltas[name] = {"path": f"atlas-deltas/theory235/atlas/{name}.jsonl",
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
    for path, kind in (("theory235-halo.json", "packet"),
                       ("theory235-halo-computation-panel.json", "packet"),
                       ("theory235-blind-baseline.md", "role-report"),
                       ("theory235-corpus-report.md", "role-report"),
                       ("theory235-corpus.json", "packet")):
        value = load(path) if path.endswith(".json") else None
        packets.append({"path": path, "kind": kind, "sha256": file_digest(path),
                        "digest": value.get("digest") if value else None})
    return seal({"schema": "Theory235-halo-delta-manifest-v1", "campaign": "Theory235",
                 "parent_manifest": "halo-deltas/theory234/manifest.json",
                 "parent_manifest_sha256": file_digest("halo-deltas/theory234/manifest.json"),
                 "blind_input_manifest": "benchmark-clients/manifest-v12.json",
                 "published_registry_manifest": "benchmark-clients/manifest-v13.json",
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
    halo = halo_manifest(); replay = load("theory235-replay.json")
    assurance = seal({
        "schema": "Theory235-publication-assurance-v1",
        "Lean_digest": load("theory235-lean-build-receipt.json")["digest"],
        "reconstruction_digest": load("theory235-independent-reconstruction.json")["digest"],
        "review_digest": load("theory235-review.json")["digest"],
        "replay_digest": replay["digest"],
        "checks": {"Lean_clean": not load("theory235-lean-build-receipt.json")["unexpected_axioms"],
                   "reconstruction_green": load("theory235-reconstruction-computation-panel.json")["failures"] == 0,
                   "review_green": load("theory235-review-computation-panel.json")["failures"] == 0,
                   "replay_green": load("theory235-replay-computation-panel.json")["failures"] == 0},
        "blind_isolation": "logical input boundary", "historical_work_replays": 0,
        "automatic_promotions": 0})
    checks = {
        "twenty_phase_panels": complete["phase_count"] == 20,
        "all_640_receipts": complete["receipt_count"] == 640,
        "grammar_parent_exact": grammar_manifest["parent_length"] == len(reconstruct_grammar(PARENT_GRAMMAR)),
        "grammar_delta_732": grammar_manifest["delta_length"] == 640 + 20 + len(RULES) == 732,
        "grammar_reconstructs": digest_value(reconstruct_grammar(PARENT_GRAMMAR) + grammar_rows) == grammar_manifest["target_digest"],
        "twenty_two_coordinates": coordinate_meta["new_count"] == 22,
        "coordinate_parent_297": coordinate_meta["parent_count"] == 297,
        "atlas_parent_exact": atlas_manifest["parent_semantic_digest"] == digest_value(parent),
        "atlas_target_exact": atlas_manifest["target_semantic_digest"] == digest_value(target),
        "v13_registry_constructed": benchmark_manifest["registry_version"] == 13,
        "all_benchmark_obligations_open": all(ob["status"] == "open" for packet in benchmark_packets.values() for ob in packet["hard_obligations"]),
        "halo_manifest_five_packets": halo["packet_count"] == 5,
        "assurance_all_green": all(assurance["checks"].values()),
        "zero_replays_and_promotions": complete["historical_work_replays"] == complete["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory235-publication-panel-v1", "theory": 235,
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
        ROOT / "theory235-campaign-completeness.json": json_bytes(complete),
        ROOT / "theory235-publication-assurance.json": json_bytes(assurance),
        ROOT / "theory235-coordinate-delta.json": json_bytes(coordinate_meta),
        ROOT / "theory235-coordinate-delta.jsonl": coordinate_raw,
        ROOT / "theory235-closure-panel.json": json_bytes(panel),
        DIRECTORY / "grammar.jsonl": grammar_raw,
        DIRECTORY / "grammar-manifest.json": json_bytes(grammar_manifest),
        ATLAS_DIRECTORY / "manifest.json": json_bytes(atlas_manifest),
        HALO_DIRECTORY / "manifest.json": json_bytes(halo),
        ROOT / "benchmark-clients/manifest-v13.json": json_bytes(benchmark_manifest),
        ROOT / "benchmark-clients/manifest.json": json_bytes(benchmark_manifest),
    }
    for path, packet in benchmark_packets.items():
        outputs[ROOT / path] = json_bytes(packet)
    for name, raw in atlas_raw.items():
        outputs[ATLAS_DIRECTORY / f"{name}.jsonl"] = raw
    if write:
        install(outputs, mutable=("benchmark-clients/manifest.json",))
        if digest_value(reconstruct_grammar("atlas-deltas/theory235/grammar-manifest.json")) != grammar_manifest["target_digest"]:
            raise PublicationError("installed grammar reconstruction failed")
        if digest_value(fast_materialize("atlas-deltas/theory235/atlas/manifest.json")) != atlas_manifest["target_semantic_digest"]:
            raise PublicationError("installed atlas reconstruction failed")
    return panel


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel = build(args.write)
    print(json.dumps({"failures": panel["failures"], "checks": panel["checks"],
                      "atlas_target": panel["atlas_target_digest"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))
