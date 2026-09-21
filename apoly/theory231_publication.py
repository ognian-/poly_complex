#!/usr/bin/env python3
"""Publish Theory231 benchmark, grammar, coordinate, halo, and atlas deltas."""
from __future__ import annotations

import argparse
import copy
import hashlib
import json
import re

from atlas_delta_adapter import canonical as atlas_canonical, digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory231_campaign import PHASES
from theory231_common import (FIRST_WORK, LAST_WORK, ROOT, digest, file_digest,
                              finalize_panel, load, safe, seal, valid_digest)


PARENT_GRAMMAR = "atlas-deltas/theory230/grammar-manifest.json"
PARENT_ATLAS = "atlas-deltas/theory230/atlas/manifest.json"
DIRECTORY = ROOT / "atlas-deltas/theory231"
ATLAS_DIRECTORY = DIRECTORY / "atlas"
HALO_DIRECTORY = ROOT / "halo-deltas/theory231"
COLLECTIONS = ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")
GUARDS = (
    "carrier, coefficient, chain degree, Tate weight, filtration, parity, and authority retained",
    "action kernel, address fibre, variance, observer family, and receiver retained",
    "finite exact, kernel checked, source scoped, conditional, rejected, and proposal statuses separated",
    "search proposes; exact reconstruction and manual adjudication promote",
)
SCHEMAS = (
    ("GenerateDBSourceCompanion", 2, "MinimalDBSourceCompanion", "db_companion", "finite-exact"),
    ("CloseEvenDBProducts", 2, "ProductClosedDBCompanion", "db_companion", "finite-exact"),
    ("GuardKoszulParity", 2, "ParitySeparator", "db_companion", "finite-exact-negative"),
    ("TransportRootSymmetry", 2, "ConstantExceptionalEulerRows", "orlov_symmetry", "mixed-exact-source"),
    ("AnnihilateAugmentationTensor", 2, "VanishingPrimitiveEulerRows", "orlov_symmetry", "kernel-checked"),
    ("ProjectPrimitiveChernTwo", 2, "SymbolicRank343CH2Family", "orlov_symmetry", "source-scoped"),
    ("QuotientH1ActionKernel", 2, "H1MinimalNormalizerQuotient", "hecke_receiver", "finite-exact"),
    ("BuildMinimalConvolution", 1, "Rank128HeckeReceiver", "hecke_receiver", "finite-exact"),
    ("AttachExternalNewtonLabels", 2, "NewtonLabelledHeckeReceiver", "hecke_receiver", "guarded-schema"),
    ("UseDualizableAdjunction", 2, "AllTowerTensorLimitExchange", "tower_exchange", "kernel-checked-schema"),
    ("RejectFiniteTorAsDualizable", 2, "FiniteTorRlimNoGo", "tower_exchange", "rejected-control"),
    ("AddressContragredientCarrier", 2, "AddressedContragredientCarrier", "schober_coherence", "finite-exact"),
    ("ImposeDihedralCutCoherence", 1, "FourCutSixLiftReceiver", "schober_coherence", "finite-exact"),
    ("AuditExactSources", 1, "SourceScopedPacket", "corpus", "source-audit"),
    ("SearchObserverMinimalFoundry", 3, "TypedConstructionPortfolio", "search", "checked-proposal"),
    ("RecoverMaskedConstruction", 2, "MaskedRecoveryPacket", "search", "checked-proposal"),
    ("RejectHostileErasure", 2, "TypedSeparator", "search", "checked-proposal"),
    ("AdjudicateConstruction", 1, "ScopedAtlasDecision", "adjudication", "manual-scoped"),
    ("RunBlindBenchmarkHalo", 1, "BlindBenchmarkPacket", "halo", "manual-advisory"),
    ("RunConditionedCorpusHalo", 2, "ConditionedBenchmarkPacket", "halo", "manual-advisory"),
    ("FormalizeStableKernel", 1, "KernelCheckedPacket", "formal", "kernel-checked"),
    ("ReconstructFiniteClients", 1, "IndependentReconstruction", "checkers", "independent-review"),
    ("SynthesizeObserverMinimum", 2, "GuardedSynthesis", "synthesis", "mixed-authority"),
)


class PublicationError(RuntimeError):
    pass


def json_bytes(value):
    return (json.dumps(value, sort_keys=True, indent=2, ensure_ascii=True) + "\n").encode()


def evidence_for(work):
    match = re.search(r"\((evidence/Theory231-[^)]+\.json)\)", (ROOT / f"work-{work}.md").read_text())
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
        path = f"theory231-{name}-phase-panel.json"; panel = load(path)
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
    return seal({"schema": "Theory231-campaign-completeness-v1",
                 "phase_panels": phases, "receipts": receipts,
                 "phase_count": len(phases), "receipt_count": len(receipts),
                 "work_range": [FIRST_WORK, LAST_WORK],
                 "historical_work_replays": 0, "automatic_promotions": 0})


def benchmark_bundle():
    parent = load("benchmark-clients/manifest-v8.json"); halo = load("theory231-halo.json")
    by_client = {}
    for row in halo["obligations"]:
        by_client.setdefault(row["client"], []).append(row)
    packets, entries = {}, []
    for entry in parent["clients"]:
        old = load(entry["path"]); packet = copy.deepcopy(old); packet.pop("digest", None)
        client, rows = entry["client_id"], by_client[entry["client_id"]]
        packet.update({
            "schema": "BenchmarkClientSpec-v9", "spec_version": 9,
            "previous_packet_digest": old["digest"],
            "campaign_state": {
                "campaign": "Theory231", "authority": "append-only scoped campaign delta; all hard obligations remain open",
                "bounded_advances": [row["Theory231_gain"] for row in rows],
                "remaining_native_inputs": [row["remaining_native_input"] for row in rows],
                "hard_discharges": [],
                "next_exact_input": next((row["remaining_native_input"] for row in rows if row["conditioned_status"] != "no-discharge"), rows[0]["remaining_native_input"]),
            },
        })
        packet["version_pins"] = {**packet.get("version_pins", {}),
                                  "Theory231_governance_digest": load("theory231-governance.json")["digest"],
                                  "parent_v8_manifest_digest": parent["digest"],
                                  "authority_policy": "exact, formal, source-scoped, conditional, review, and proposal remain separate"}
        packet = seal(packet); path = f"benchmark-clients/{client}-v9.json"
        packets[path] = packet
        entries.append({"client_id": client, "path": path, "digest": packet["digest"], "spec_version": 9})
    manifest = seal({"schema": "BenchmarkClientManifest-v9", "registry_version": 9,
                     "previous_manifest_path": "benchmark-clients/manifest-v8.json",
                     "previous_manifest_digest": parent["digest"], "clients": entries,
                     "policy": parent["policy"], "hard_discharge_count": 0, "automatic_promotions": 0})
    return packets, manifest


def grammar_bundle():
    parent, rows = reconstruct_grammar(PARENT_GRAMMAR), []
    for name, first, last in phase_bounds():
        for work in range(first, last + 1):
            rows.append({"name": f"Theory231Work{work}", "arity": 1,
                         "input_sorts": ["ScopedEvidence"], "output_sort": "ClaimReceipt",
                         "guards": list(GUARDS), "lane": "theory231-receipt", "status": "receipt-address",
                         "semantic_executable": False, "executor": None,
                         "residual": "receipt is not itself a proof", "evidence": evidence_for(work), "work": work})
        rows.append({"name": "Theory231Phase" + safe(name).title().replace("-", ""), "arity": 1,
                     "input_sorts": ["TypedClaimFamily"], "output_sort": "ValidatedPhasePacket",
                     "guards": list(GUARDS), "lane": "theory231-phase", "status": "panel-backed",
                     "semantic_executable": False, "executor": None,
                     "residual": "authority remains claim-local", "evidence": evidence_for(last), "work": last})
    for name, arity, output, module, status in SCHEMAS:
        rows.append({"name": "T231" + name, "arity": arity,
                     "input_sorts": ["TypedPacket"] * arity, "output_sort": output,
                     "guards": list(GUARDS), "lane": "theory231-construction-schema", "status": status,
                     "semantic_executable": True, "executor": f"apoly/theory231_{module}.py",
                     "residual": "manual theorem promotion required", "evidence": "theory231-synthesis.json", "work": LAST_WORK})
    for index, row in enumerate(rows, 1):
        row["id"] = f"P{len(parent) + index}"
    raw = "".join(atlas_canonical({"ordinal": len(parent) + index, "payload": row}) + "\n"
                  for index, row in enumerate(rows)).encode("ascii")
    manifest = {"format_version": 2, "kind": "grammar-delta", "parent_manifest": PARENT_GRAMMAR,
                "parent_manifest_sha256": file_digest(PARENT_GRAMMAR), "parent_length": len(parent),
                "parent_target_digest": digest_value(parent), "delta_path": "atlas-deltas/theory231/grammar.jsonl",
                "delta_sha256": hashlib.sha256(raw).hexdigest(), "delta_length": len(rows),
                "target_length": len(parent) + len(rows), "target_digest": digest_value(parent + rows)}
    return rows, raw, manifest


def coordinate(identifier, kind, carrier, coefficient, values, labels, observer, authority, evidence, guards=()):
    source = load(evidence); shape = [len(values)]
    typed = {"carrier": carrier, "coefficient": coefficient, "coordinate_type": kind,
             "observer": observer, "values": values, "axes": [{"name": "component", "labels": labels}]}
    return {"schema": "Theory231-coordinate-object-v1", "id": identifier,
            "coordinate_type": kind, "carrier": carrier, "coefficient": coefficient,
            "values": values, "axes": typed["axes"], "shape": shape, "normalization": "literal",
            "observer": observer, "authority": authority, "guards": list(guards), "symmetry": [],
            "provenance": {"extractor": "Theory231TypedCoordinate/v1", "path": evidence, "source_digest": source["digest"]},
            "raw_value_hash": digest(values), "shape_hash": digest(shape), "typed_value_hash": digest(typed),
            "semantic_hash": digest({"typed": typed, "guards": list(guards), "authority": authority})}


def coordinate_bundle():
    rows = [
        coordinate("coord-t231-db-companion", "MixedCompanionProfile", "finite even DB companion", "Q", [1, 3, 2, 1, 1], ["C0", "C1", "C2", "b2-rank", "B1-rank"], "mixed closure", "finite-exact", "theory231-db-companion.json"),
        coordinate("coord-t231-db-parity", "KoszulSeparatorProfile", "odd cyclic line", "Z", [1, 0], ["Koszul-rank", "ungraded-rank"], "parity hostile", "finite-exact-negative", "theory231-db-companion.json"),
        coordinate("coord-t231-mf343", "AugmentationAnnihilationProfile", "octic MF augmentation tensor", "Z", [512, 343, 343, 0, 1], ["raw", "basis", "identity-minor", "invariant-pairings", "hostile-pairings"], "root-invariant Euler rows", "mixed-exact-source", "theory231-orlov-symmetry.json"),
        coordinate("coord-t231-mf-gram", "TensorGramProfile", "threefold A7 augmentation", "Z", [7, 8, 343, 147], ["factor-rank", "factor-det", "tensor-rank", "det-exponent"], "augmentation Gram", "finite-exact", "theory231-orlov-symmetry.json"),
        coordinate("coord-t231-hecke", "ConvolutionReceiverProfile", "normalizer action groupoids", "Z", [256, 128, 64, 2], ["full", "minimal", "bare", "inflation-fibre"], "observer-minimal convolution", "finite-exact", "theory231-hecke-receiver.json"),
        coordinate("coord-t231-hecke-extended", "LabelledReceiverProfile", "H1 receiver x Weil x Newton control", "Z", [128, 8, 3, 3072], ["Hecke", "Weil", "Newton", "product"], "typed external extension", "finite-exact-control", "theory231-hecke-receiver.json"),
        coordinate("coord-t231-tower", "DualizableExchangeProfile", "perfect Q3 tower controls", "Z", [8, 3, 24, 0], ["horizons", "tensor-rank", "last-rank", "defects"], "tensor/Rlim exchange", "standard-theorem", "theory231-tower-exchange.json"),
        coordinate("coord-t231-schober", "AddressedCutProfile", "Z24 x Gr(2,4)(F3)", "Z", [24, 4, 6, 3120, 520, 130], ["addresses", "cuts", "lifts", "addressed", "cut", "bare"], "dihedral contragredient shadow", "finite-exact", "theory231-schober-coherence.json"),
        coordinate("coord-t231-search", "ObserverMinimumSearchProfile", "Theory231 foundry", "Z", [215, 41, 256, 35, 6, 8], ["inherited", "new", "total", "candidates", "masked", "hostiles"], "recursive typed synthesis", "checked-proposal", "theory231-search.json"),
        coordinate("coord-t231-adjudication", "CandidateDecisionProfile", "Theory231 portfolio", "Z", [35, 24, 11, 14], ["total", "admitted", "blocked", "false-identifications"], "manual adjudication", "manual-scoped", "theory231-adjudication.json"),
        coordinate("coord-t231-halo", "BenchmarkHaloProfile", "four benchmark clients", "Z", [15, 8, 0], ["obligations", "structural-advances", "discharges"], "blind-first halo", "manual-advisory", "theory231-halo.json"),
        coordinate("coord-t231-corpus", "CorpusIntakeProfile", "pinned source and Wave31 mirror", "Z", [7, 5, 4, 2002], ["source-pins", "families", "wave-markers", "mirrored"], "exact-source marker audit", "source-audit", "theory231-corpus.json"),
        coordinate("coord-t231-lean", "FormalAuthorityProfile", "Theory231 Lean kernel", "Z", [54, 27, 0], ["declarations", "theorems", "unexpected-axioms"], "declaration export", "kernel-checked", "theory231-lean-build-receipt.json"),
        coordinate("coord-t231-replay", "ReplayProfile", "Theory231 constructors", "Z", [14, 14, 0], ["modules", "exact", "failures"], "deterministic replay", "independent-review", "theory231-deterministic-replay.json"),
    ]
    raw = "".join(atlas_canonical(row) + "\n" for row in rows).encode("ascii")
    parent_count = load("theory230-coordinate-delta.json")["target_count"]
    meta = seal({"schema": "Theory231-coordinate-delta-v1", "parent_count": parent_count,
                 "parent_delta": "theory230-coordinate-delta.jsonl", "new_count": len(rows),
                 "target_count": parent_count + len(rows), "jsonl": "theory231-coordinate-delta.jsonl",
                 "jsonl_sha256": hashlib.sha256(raw).hexdigest(), "records": rows})
    return rows, raw, meta


def fibre(**updates):
    return {"carrier": "typed-complex", "coefficient": "retained", "grading": "retained",
            "orientation": "retained", "occurrence": "retained", "action": "retained",
            "observer_family": "retained", "receiver": "retained", "source_version": "retained",
            "residual_family": "retained", "authority": "scoped", "registry_version": "Theory231-v1", **updates}


def node(slug, name, status, carrier, rank=8, lineage="theory231-client", features=None):
    row = {"id": "t231-" + slug, "name": name, "rank": rank, "lineage": lineage,
           "status": status, "carrier": carrier, "fiber": fibre(authority=status, receiver=slug)}
    if features is not None: row["features"] = [features]
    return row


def atlas_additions(coordinates, benchmark_packets):
    out = {name: [] for name in COLLECTIONS}
    nodes, edges, cells, routes, residuals = (out[name] for name in COLLECTIONS)
    nodes.append(node("theory", "Theory231 observer-minimal realization campaign", "mixed-authority", "theory231-synthesis.json", 147, "theory231"))
    edges.append({"id": "t231-e-parent", "source": "t230-theory", "target": "t231-theory",
                  "kind": "observer-minimal-native-realization-extension", "strength": "append-only",
                  "lossy": False, "open_frontier": True, "reflects": True, "guards": list(GUARDS), "evidence": "theory231-synthesis.json"})
    clients = (
        ("governance", "pinned governance", "protocol-exact", "theory231-governance.json"),
        ("db", "finite DB companions", "finite-exact", "theory231-db-companion.json"),
        ("orlov", "root-symmetric rank-343 client", "mixed-exact-source", "theory231-orlov-symmetry.json"),
        ("hecke", "minimal convolution receiver", "finite-exact", "theory231-hecke-receiver.json"),
        ("tower", "dualizable tower exchange", "kernel-checked-schema", "theory231-tower-exchange.json"),
        ("schober", "24-address coherence shadow", "finite-exact", "theory231-schober-coherence.json"),
        ("corpus", "source and corpus intake", "source-audit", "theory231-corpus.json"),
        ("search", "observer-minimal foundry", "checked-proposal", "theory231-search.json"),
        ("adjudication", "manual adjudication", "manual-scoped", "theory231-adjudication.json"),
        ("halo", "recurrent benchmark halo", "manual-advisory", "theory231-halo.json"),
        ("formal", "selective Lean kernel", "kernel-checked", "theory231-lean-build-receipt.json"),
        ("checkers", "independent reconstruction", "independent-review", "theory231-independent-reconstruction.json"),
        ("review", "scope review", "independent-review", "theory231-review.json"),
        ("synthesis", "guarded synthesis", "mixed-authority", "theory231-synthesis.json"),
    )
    for slug, name, status, carrier in clients:
        nodes.append(node("client-" + slug, name, status, carrier))
        edges.append({"id": "t231-e-client-" + slug, "source": "t231-client-" + slug,
                      "target": "t231-theory", "kind": "validated-client-of-campaign", "strength": status,
                      "lossy": False, "open_frontier": True, "reflects": True, "guards": list(GUARDS), "evidence": carrier})
    for row in coordinates:
        slug = row["id"].removeprefix("coord-t231-")
        nodes.append(node("coord-" + slug, row["coordinate_type"], row["authority"], row["provenance"]["path"], 9, "theory231-coordinate", row["semantic_hash"]))
        edges.append({"id": "t231-e-coord-" + slug, "source": "t231-coord-" + slug,
                      "target": "t231-theory", "kind": "typed-coordinate-of-campaign", "strength": row["authority"],
                      "lossy": False, "open_frontier": False, "reflects": True, "guards": list(GUARDS), "evidence": row["provenance"]["path"]})
    for slug, path in (("blind-report", "theory231-blind-baseline.md"), ("corpus-report", "theory231-corpus-report.md")):
        nodes.append(node(slug, slug.replace("-", " "), "advisory", path, 7, "theory231-reader", file_digest(path)))
        edges.append({"id": "t231-e-" + slug, "source": "t231-" + slug, "target": "t231-theory",
                      "kind": "reader-report-of-campaign", "strength": "advisory", "lossy": False,
                      "open_frontier": True, "reflects": True, "guards": list(GUARDS), "evidence": path})
    cell_rows = (
        ("db", "source companion and transgression", ["t231-client-db"]),
        ("orlov", "root symmetry and primitive cycles", ["t231-client-orlov"]),
        ("hecke", "observer kernel and convolution", ["t231-client-hecke"]),
        ("tower", "dualizable exchange and finite-Tor boundary", ["t231-client-tower"]),
        ("schober", "addressed variance and cut coherence", ["t231-client-schober"]),
        ("foundry", "recursive synthesis and adjudication", ["t231-client-search", "t231-client-adjudication"]),
        ("halo", "blind and conditioned benchmark halo", ["t231-client-halo", "t231-client-corpus"]),
        ("assurance", "formal and independent assurance", ["t231-client-formal", "t231-client-checkers", "t231-client-review"]),
    )
    for index, (slug, title, incidence) in enumerate(cell_rows):
        cells.append({"id": "t231-cell-" + slug, "name": title, "rank": 18 + index,
                      "status": "guarded-cross-chart", "incidence": incidence,
                      "fiber": fibre(authority="mixed-guarded", receiver=slug)})
    cells.append({"id": "t231-cell-unified", "name": "Theory231 guarded observer-minimal synthesis", "rank": 30,
                  "status": "guarded-cross-chart", "incidence": [row["id"] for row in cells],
                  "fiber": fibre(authority="mixed-guarded", receiver="unified")})
    search = load("theory231-search.json"); by_id = {row["candidate_id"]: row for row in search["retained_candidates"]}
    for index, decision in enumerate(load("theory231-adjudication.json")["decisions"], 1):
        candidate = by_id[decision["candidate_id"]]
        routes.append({"id": f"T231-ADJ-{index:03d}", "role": "manual-adjudication", "status": decision["decision"],
                       "evidence": "theory231-adjudication.json", "route": [decision["candidate_id"]] + candidate["rules"],
                       "authority": candidate["authority"], "residual": decision["missing"] + decision["residuals"]})
    for index, row in enumerate(load("theory231-halo.json")["obligations"], 1):
        routes.append({"id": f"T231-HALO-{index:02d}", "role": "benchmark-halo", "status": row["conditioned_status"],
                       "evidence": "theory231-halo.json", "route": [row["client"], row["obligation_id"]],
                       "authority": "manual-advisory", "residual": row["remaining_native_input"]})
    for name, _arity, output, module, status in SCHEMAS:
        routes.append({"id": "T231-SCHEMA-" + safe(name).upper(), "role": "construction-schema", "status": status,
                       "evidence": f"apoly/theory231_{module}.py", "route": [name, output],
                       "authority": status, "residual": "manual theorem promotion required"})
    for row in load("theory231-synthesis.json")["ranked_successors"]:
        routes.append({"id": f"T231-SUCCESSOR-{row['rank']:02d}", "role": "ranked-successor", "status": "open",
                       "evidence": "theory231-synthesis.json", "route": [row["name"]], "authority": "manual-scoped", "residual": row["scope"]})
        residuals.append({"id": f"T231-RESIDUAL-SUCCESSOR-{row['rank']:02d}", "carrier": "t231-theory",
                          "observer": "successor native debt", "kernel": row["name"],
                          "zero_means": row["scope"] + " is discharged", "status": "open",
                          "guards": list(GUARDS), "fiber": fibre(authority="proposal-only")})
    for packet in benchmark_packets.values():
        for obligation in packet["hard_obligations"]:
            residuals.append({"id": "T231-RESIDUAL-BENCHMARK-" + safe(obligation["id"]).upper(),
                              "carrier": "t231-theory", "observer": packet["client_id"], "kernel": obligation["id"],
                              "zero_means": "the standing hard obligation has a native proof", "status": obligation["status"],
                              "guards": list(GUARDS), "fiber": fibre(authority="open", receiver=packet["client_id"])})
    for slug, kernel in (
        ("DB-GEOMETRIC", "path-cdga map and filtered multiplicative Koszul retract"),
        ("RANK343-EXPLICIT", "explicit algebraic representatives and independent CH2 matrix"),
        ("PARAHORIC-LINK", "geometric link-to-parahoric functor and five downstream interfaces"),
        ("SCHOBER-BRAID", "categories, pseudonatural transformations, and braid cocycle"),
        ("NUCLEAR-OBJECT", "native object-level dualizability in the solid benchmark"),
    ):
        residuals.append({"id": "T231-RESIDUAL-" + slug, "carrier": "t231-theory", "observer": "typed native debt",
                          "kernel": kernel, "zero_means": "the named construction exists in its native receiver",
                          "status": "open", "guards": list(GUARDS), "fiber": fibre(authority="open")})
    return out


def atlas_bundle(coordinates, benchmark_packets, coordinate_meta):
    parent = fast_materialize(PARENT_ATLAS); new = atlas_additions(coordinates, benchmark_packets)
    overlay = {key: value for key, value in parent.items() if key not in new}
    overlay.update({
        "format_version": 2, "identifier": "Coh_poly/Theory231-observer-minimal-atlas/v1", "work": LAST_WORK,
        "parent": PARENT_ATLAS, "grammar": "atlas-deltas/theory231/grammar-manifest.json",
        "halo": "halo-deltas/theory231/manifest.json", "benchmark_registry": "benchmark-clients/manifest-v9.json",
        "coordinate_registry": {"parent_count": coordinate_meta["parent_count"], "delta": coordinate_meta["jsonl"], "count": coordinate_meta["target_count"]},
        "global_counts": {name: len(parent[name]) + len(new[name]) for name in COLLECTIONS},
        "new_counts": {name: len(new[name]) for name in COLLECTIONS},
        "global_frontiers": list(parent.get("global_frontiers", [])) + [row["id"] for row in new["residual_signatures"]],
        "aggregate_theorem": load("theory231-synthesis.json")["campaign_thesis"],
        "authority": "kernel, exact, source, conditional, review, proposal, and open statuses remain separate",
    })
    target = dict(overlay); target.update({name: parent[name] + new[name] for name in COLLECTIONS})
    raws, collections, deltas = {}, {}, {}
    for name in COLLECTIONS:
        start, rows = len(parent[name]), new[name]
        raw = "".join(atlas_canonical({"collection": name, "ordinal": start + index, "payload": row}) + "\n"
                      for index, row in enumerate(rows)).encode("ascii")
        raws[name] = raw
        collections[name] = {"parent_length": start, "delta_length": len(rows), "target_length": start + len(rows),
                             "target_collection_digest": digest_value(parent[name] + rows)}
        deltas[name] = {"path": f"atlas-deltas/theory231/atlas/{name}.jsonl",
                        "file_sha256": hashlib.sha256(raw).hexdigest(), "record_count": len(rows)}
    manifest = {"format_version": 2, "parent_manifest": PARENT_ATLAS,
                "parent_manifest_sha256": file_digest(PARENT_ATLAS), "parent_semantic_digest": digest_value(parent),
                "collections": collections, "deltas": deltas, "top_level_overlay": overlay,
                "target_semantic_digest": digest_value(target)}
    return parent, new, target, raws, manifest


def validate_atlas(parent, new, target):
    for name in COLLECTIONS:
        ids = [row["id"] for row in new[name]]
        if len(ids) != len(set(ids)) or set(ids).intersection(row["id"] for row in parent[name]):
            raise PublicationError(f"atlas ID collision: {name}")
    node_ids = {row["id"] for row in target["nodes"]}
    relation_ids = node_ids | {row["id"] for row in target["edges"]} | {row["id"] for row in target["higher_cells"]}
    if any(row["source"] not in node_ids or row["target"] not in node_ids for row in new["edges"]):
        raise PublicationError("dangling atlas edge")
    if any(item not in relation_ids for row in new["higher_cells"] for item in row["incidence"]):
        raise PublicationError("dangling higher incidence")
    if any(row["carrier"] not in node_ids for row in new["residual_signatures"]):
        raise PublicationError("dangling residual carrier")
    if target["global_counts"] != {name: len(target[name]) for name in COLLECTIONS}:
        raise PublicationError("atlas count mismatch")


def halo_manifest():
    rows = []
    for path in ("theory231-halo.json", "theory231-halo-computation-panel.json",
                 "theory231-blind-baseline.md", "theory231-corpus-report.md", "theory231-corpus.json"):
        rows.append({"path": path, "sha256": file_digest(path),
                     "digest": load(path)["digest"] if path.endswith(".json") else None,
                     "kind": "packet" if path.endswith(".json") else "role-report"})
    return seal({"schema": "Theory231-halo-delta-manifest-v1", "campaign": "Theory231",
                 "parent_manifest": "halo-deltas/theory230/manifest.json",
                 "parent_manifest_sha256": file_digest("halo-deltas/theory230/manifest.json"),
                 "packets": rows, "packet_count": len(rows),
                 "blind_input_manifest": "benchmark-clients/manifest-v8.json",
                 "published_registry_manifest": "benchmark-clients/manifest-v9.json",
                 "blind_isolation": "logical input boundary with content pins; not process sandboxing",
                 "automatic_promotions": 0})


def install(outputs, mutable=()):
    mutable = {ROOT / path for path in mutable}
    for path, data in outputs.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        if path.exists() and path.read_bytes() != data and path not in mutable:
            raise PublicationError(f"immutable output differs: {path.relative_to(ROOT)}")
        if not path.exists() or path.read_bytes() != data:
            path.write_bytes(data)


def build(write=False):
    complete = completeness(); benchmark_packets, benchmark_manifest = benchmark_bundle()
    grammar_rows, grammar_raw, grammar_manifest = grammar_bundle()
    coordinates, coordinate_raw, coordinate_meta = coordinate_bundle()
    parent, new, target, atlas_raw, atlas_manifest = atlas_bundle(coordinates, benchmark_packets, coordinate_meta)
    validate_atlas(parent, new, target); halo = halo_manifest()
    assurance = seal({
        "schema": "Theory231-publication-assurance-v1",
        "checker_digest": load("theory231-independent-reconstruction.json")["digest"],
        "replay_digest": load("theory231-deterministic-replay.json")["digest"],
        "Lean_digest": load("theory231-lean-build-receipt.json")["digest"],
        "review_digest": load("theory231-review.json")["digest"],
        "checks": {
            "checker_green": load("theory231-checkers-computation-panel.json")["failures"] == 0,
            "replay_green": load("theory231-replay-computation-panel.json")["failures"] == 0,
            "Lean_green": not load("theory231-lean-build-receipt.json")["unexpected_axioms"],
            "review_green": load("theory231-review-computation-panel.json")["failures"] == 0,
        },
        "blind_isolation": "logical role with immutable v8 inputs; not cryptographic process isolation",
        "historical_work_replays": 0, "automatic_promotions": 0,
    })
    benchmark_residuals = sum(row["id"].startswith("T231-RESIDUAL-BENCHMARK-") for row in new["residual_signatures"])
    checks = {
        "campaign_complete": complete["receipt_count"] == 640 and complete["phase_count"] == 20,
        "assurance_green": all(assurance["checks"].values()),
        "twenty_three_executable_schemas": sum(row["semantic_executable"] for row in grammar_rows) == len(SCHEMAS) == 23,
        "fourteen_typed_coordinates": len(coordinates) == 14 and sum(row.get("lineage") == "theory231-coordinate" for row in new["nodes"]) == 14,
        "nine_cross_chart_cells": len(new["higher_cells"]) == 9,
        "fifteen_benchmark_residuals": benchmark_residuals == 15,
        "five_halo_artifacts": halo["packet_count"] == 5,
        "thirty_five_candidates_adjudicated": len(load("theory231-adjudication.json")["decisions"]) == 35,
        "fifteen_hard_obligations_open": sum(len(packet["hard_obligations"]) for packet in benchmark_packets.values()) == 15 and benchmark_manifest["hard_discharge_count"] == 0,
        "seven_successors_retained": len(load("theory231-synthesis.json")["ranked_successors"]) == 7,
        "immutable_blind_parent": load("theory231-halo.json")["frozen_benchmark"]["path"] == "benchmark-clients/manifest-v8.json",
        "v9_registry_constructed": benchmark_manifest["registry_version"] == 9,
        "zero_replays_and_promotions": complete["historical_work_replays"] == complete["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory231-publication-panel-v1", "theory": 231,
        "completeness_digest": complete["digest"], "assurance_digest": assurance["digest"],
        "coordinate_delta_digest": coordinate_meta["digest"], "halo_manifest_digest": halo["digest"],
        "benchmark_manifest_digest": benchmark_manifest["digest"],
        "grammar_target_digest": grammar_manifest["target_digest"],
        "atlas_target_digest": atlas_manifest["target_semantic_digest"],
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    if panel["failures"]:
        raise PublicationError(f"publication checks failed: {checks}")
    counts = atlas_manifest["top_level_overlay"]["global_counts"]; synthesis = load("theory231-synthesis.json")
    discovery_lines = "\n".join(f"- **{row['name']}.** {row['statement']}" for row in synthesis["discoveries"])
    successor_lines = "\n".join(f"{row['rank']}. **{row['name']}** — {row['scope']}." for row in synthesis["ranked_successors"])
    document = f"""# Theory 231: Observer-Minimal Native Realization

{synthesis['campaign_thesis'].capitalize()}.

## Main discoveries

{discovery_lines}

## Global relation complex

Fourteen typed coordinates and 23 executable schemas make the new companions, symmetry
annihilators, convolution quotients, tower guards, and addressed cut relations directly queryable.
The reconstructed atlas now contains {counts['nodes']} nodes, {counts['edges']} edges,
{counts['higher_cells']} higher cells, {counts['proof_routes']} proof routes, and
{counts['residual_signatures']} residual signatures.

## Successor frontier

{successor_lines}

## Closure

The 640-work ledger, 20 phase panels, 27 Lean theorems, five independent exact rebuilds,
14-module deterministic replay, benchmark-v9 publication, grammar reconstruction, and atlas
reconstruction pass. The full geometric DB comparison, explicit rank-343 subvarieties,
link-to-parahoric lift, schober braid pseudonaturality, and native nuclear-solid benchmark
instance remain open. No standing hard obligation is discharged.
"""
    roadmap = """# Theory 231 roadmap update

Theory 231 turns five previously separate repairs into one useful search principle: retain the
smallest source companion, invariant-annihilator subobject, observer-kernel quotient,
dualizability guard, or addressed variance datum demanded by the observer. This is a method for
finding constructions, not a universal ontology.

The next campaign should first materialize a symmetry-complete pilot of the rank-343 symbolic
cycles and construct the geometric DB filtered comparison. In parallel it should build the
link-to-parahoric functor, categorify one schober braid square, instantiate nuclear-solid
object duality, and recursively search the atlas for new observer-kernel/augmentation pairs.
The blind benchmark halo and read-only 2026 corpus intake remain recurrent lanes.

> **Freeze evidence, not ontology.**
"""
    outputs = {
        ROOT / "theory231-campaign-completeness.json": json_bytes(complete),
        ROOT / "theory231-publication-assurance.json": json_bytes(assurance),
        ROOT / "theory231-coordinate-delta.json": json_bytes(coordinate_meta),
        ROOT / "theory231-coordinate-delta.jsonl": coordinate_raw,
        ROOT / "theory231-closure-panel.json": json_bytes(panel),
        ROOT / "theory-231.md": document.encode(), ROOT / "theory231-roadmap-update.md": roadmap.encode(),
        DIRECTORY / "grammar.jsonl": grammar_raw, DIRECTORY / "grammar-manifest.json": json_bytes(grammar_manifest),
        ATLAS_DIRECTORY / "manifest.json": json_bytes(atlas_manifest), HALO_DIRECTORY / "manifest.json": json_bytes(halo),
        ROOT / "benchmark-clients/manifest-v9.json": json_bytes(benchmark_manifest),
        ROOT / "benchmark-clients/manifest.json": json_bytes(benchmark_manifest),
    }
    for path, packet in benchmark_packets.items(): outputs[ROOT / path] = json_bytes(packet)
    for name, raw in atlas_raw.items(): outputs[ATLAS_DIRECTORY / f"{name}.jsonl"] = raw
    if write:
        install(outputs, mutable=("benchmark-clients/manifest.json",))
        if digest_value(reconstruct_grammar("atlas-deltas/theory231/grammar-manifest.json")) != grammar_manifest["target_digest"]:
            raise PublicationError("installed grammar reconstruction failed")
        if digest_value(fast_materialize("atlas-deltas/theory231/atlas/manifest.json")) != atlas_manifest["target_semantic_digest"]:
            raise PublicationError("installed atlas reconstruction failed")
    return panel


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel = build(args.write)
    print(json.dumps({"failures": panel["failures"], "checks": panel["checks"],
                      "atlas_target": panel["atlas_target_digest"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
