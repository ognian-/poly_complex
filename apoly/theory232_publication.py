#!/usr/bin/env python3
"""Publish Theory232 benchmark, grammar, coordinate, halo, and atlas deltas."""
from __future__ import annotations

import argparse
import copy
import hashlib
import json
import re

from atlas_delta_adapter import canonical as atlas_canonical, digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory232_campaign import PHASES
from theory232_common import (FIRST_WORK, LAST_WORK, ROOT, digest, file_digest,
                              finalize_panel, load, safe, seal, valid_digest)


PARENT_GRAMMAR = "atlas-deltas/theory231/grammar-manifest.json"
PARENT_ATLAS = "atlas-deltas/theory231/atlas/manifest.json"
DIRECTORY = ROOT / "atlas-deltas/theory232"
ATLAS_DIRECTORY = DIRECTORY / "atlas"
HALO_DIRECTORY = ROOT / "halo-deltas/theory232"
COLLECTIONS = ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")
GUARDS = (
    "carrier, coefficient, chain degree, Tate weight, filtration, parity, and authority retained",
    "special fibre, action kernel, isotropy, branch, coherence, observer, and receiver retained",
    "finite exact, kernel checked, source scoped, conditional, rejected, and proposal statuses separated",
    "search proposes; explicit witnesses, reconstruction, and manual adjudication promote",
)
SCHEMAS = (
    ("ConstructFermatPlaneFamily", 2, "FermatPlaneFamily", "fermat_cycles", "finite-exact"),
    ("ComputePlaneIntersectionKernel", 2, "PlaneIntersectionKernel", "fermat_cycles", "finite-exact"),
    ("FormPrimitiveAugmentationCycles", 2, "Rank343PrimitiveCycles", "fermat_cycles", "finite-exact"),
    ("CompareCycleEulerHodge", 3, "CycleEulerHodgeDiagram", "fermat_cycles", "mixed-exact-source"),
    ("GuardSpecialFibreTransport", 2, "TransportResidual", "fermat_cycles", "rejected-overclaim"),
    ("BuildDBPathContraction", 2, "FilteredDBPath", "db_path", "finite-exact"),
    ("EmbedCyclicCompanion", 2, "NativeCyclicCompanion", "db_path", "finite-exact"),
    ("GuardRelativeAmbientChains", 2, "RelativeChainSeparator", "db_path", "finite-exact-negative"),
    ("BuildFiniteParahoricGroupoid", 2, "FiniteParahoricReceiver", "parahoric_shadow", "finite-exact"),
    ("ComputeInertiaTraceRows", 1, "IsotropyTraceSeparator", "parahoric_shadow", "finite-exact"),
    ("BuildHeckeCorner", 1, "FiniteHeckeCorner", "parahoric_shadow", "finite-exact"),
    ("AttachWeilNewtonShadow", 3, "WeilNewtonShadow", "parahoric_shadow", "guarded-control"),
    ("CategorifyFourCutSquare", 2, "CategorifiedCutSquare", "schober_category", "finite-categorical"),
    ("ComputeDicyclicCocycle", 2, "ProjectiveCoherenceClass", "schober_category", "finite-categorical"),
    ("SeparateK0FromCoherence", 2, "DecategorificationSeparator", "schober_category", "finite-exact-negative"),
    ("InstantiateNuclearExchange", 2, "NativeNuclearExchange", "nuclear_exchange", "source-scoped-theorem"),
    ("GuardDualityLevel", 2, "DualityLevelSeparator", "nuclear_exchange", "rejected-overclaim"),
    ("AuditExactSources", 1, "SourceScopedPacket", "corpus", "source-audit"),
    ("SearchWitnessCompleteRealization", 3, "TypedConstructionPortfolio", "search", "checked-proposal"),
    ("RecoverMaskedConstruction", 2, "MaskedRecoveryPacket", "search", "checked-proposal"),
    ("RejectHostileErasure", 2, "TypedSeparator", "search", "checked-proposal"),
    ("AdjudicateConstruction", 1, "ScopedAtlasDecision", "adjudication", "manual-scoped"),
    ("RunBlindConditionedHalo", 2, "BenchmarkHaloPacket", "halo", "manual-advisory"),
    ("FormalizeStableKernel", 1, "KernelCheckedPacket", "formal", "kernel-checked"),
    ("ReconstructRealizationClients", 1, "IndependentReconstruction", "checkers", "independent-review"),
    ("SynthesizeWitnessCompletePattern", 2, "GuardedSynthesis", "synthesis", "mixed-authority"),
)


class PublicationError(RuntimeError):
    pass


def json_bytes(value):
    return (json.dumps(value, sort_keys=True, indent=2, ensure_ascii=True) + "\n").encode()


def evidence_for(work):
    match = re.search(r"\((evidence/Theory232-[^)]+\.json)\)",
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
        path = f"theory232-{name}-phase-panel.json"; panel = load(path)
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
    return seal({"schema": "Theory232-campaign-completeness-v1",
                 "phase_panels": phases, "receipts": receipts,
                 "phase_count": len(phases), "receipt_count": len(receipts),
                 "work_range": [FIRST_WORK, LAST_WORK],
                 "historical_work_replays": 0, "automatic_promotions": 0})


def benchmark_bundle():
    parent = load("benchmark-clients/manifest-v9.json"); halo = load("theory232-halo.json")
    by_client = {}
    for row in halo["obligations"]:
        by_client.setdefault(row["client"], []).append(row)
    packets, entries = {}, []
    for entry in parent["clients"]:
        old = load(entry["path"]); packet = copy.deepcopy(old); packet.pop("digest", None)
        client, rows = entry["client_id"], by_client[entry["client_id"]]
        packet.update({
            "schema": "BenchmarkClientSpec-v10", "spec_version": 10,
            "previous_packet_digest": old["digest"],
            "campaign_state": {
                "campaign": "Theory232",
                "authority": "append-only explicit-realization delta; all hard obligations remain open",
                "bounded_advances": [row["Theory232_gain"] for row in rows],
                "remaining_native_inputs": [row["remaining_native_input"] for row in rows],
                "hard_discharges": [],
                "next_exact_input": next((row["remaining_native_input"] for row in rows
                                           if row["conditioned_status"] != "no-discharge"),
                                          rows[0]["remaining_native_input"]),
            },
        })
        packet["version_pins"] = {**packet.get("version_pins", {}),
                                  "Theory232_governance_digest": load("theory232-governance.json")["digest"],
                                  "parent_v9_manifest_digest": parent["digest"],
                                  "authority_policy": "exact, formal, source-scoped, conditional, review, and proposal remain separate"}
        packet = seal(packet); path = f"benchmark-clients/{client}-v10.json"
        packets[path] = packet
        entries.append({"client_id": client, "path": path, "digest": packet["digest"],
                        "spec_version": 10})
    manifest = seal({"schema": "BenchmarkClientManifest-v10", "registry_version": 10,
                     "previous_manifest_path": "benchmark-clients/manifest-v9.json",
                     "previous_manifest_digest": parent["digest"], "clients": entries,
                     "policy": parent["policy"], "hard_discharge_count": 0,
                     "automatic_promotions": 0})
    return packets, manifest


def grammar_bundle():
    parent, rows = reconstruct_grammar(PARENT_GRAMMAR), []
    for name, first, last in phase_bounds():
        for work in range(first, last + 1):
            rows.append({"name": f"Theory232Work{work}", "arity": 1,
                         "input_sorts": ["ScopedEvidence"], "output_sort": "ClaimReceipt",
                         "guards": list(GUARDS), "lane": "theory232-receipt",
                         "status": "receipt-address", "semantic_executable": False,
                         "executor": None, "residual": "receipt is not itself a proof",
                         "evidence": evidence_for(work), "work": work})
        rows.append({"name": "Theory232Phase" + safe(name).title().replace("-", ""),
                     "arity": 1, "input_sorts": ["TypedClaimFamily"],
                     "output_sort": "ValidatedPhasePacket", "guards": list(GUARDS),
                     "lane": "theory232-phase", "status": "panel-backed",
                     "semantic_executable": False, "executor": None,
                     "residual": "authority remains claim-local",
                     "evidence": evidence_for(last), "work": last})
    for name, arity, output, module, status in SCHEMAS:
        rows.append({"name": "T232" + name, "arity": arity,
                     "input_sorts": ["TypedPacket"] * arity, "output_sort": output,
                     "guards": list(GUARDS), "lane": "theory232-construction-schema",
                     "status": status, "semantic_executable": True,
                     "executor": f"apoly/theory232_{module}.py",
                     "residual": "manual theorem promotion required",
                     "evidence": "theory232-synthesis.json", "work": LAST_WORK})
    for index, row in enumerate(rows, 1):
        row["id"] = f"P{len(parent) + index}"
    raw = "".join(atlas_canonical({"ordinal": len(parent) + index, "payload": row}) + "\n"
                  for index, row in enumerate(rows)).encode("ascii")
    manifest = {"format_version": 2, "kind": "grammar-delta",
                "parent_manifest": PARENT_GRAMMAR,
                "parent_manifest_sha256": file_digest(PARENT_GRAMMAR),
                "parent_length": len(parent), "parent_target_digest": digest_value(parent),
                "delta_path": "atlas-deltas/theory232/grammar.jsonl",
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
    return {"schema": "Theory232-coordinate-object-v1", "id": identifier,
            "coordinate_type": kind, "carrier": carrier, "coefficient": coefficient,
            "values": values, "axes": typed["axes"], "shape": shape,
            "normalization": "literal", "observer": observer, "authority": authority,
            "guards": list(guards), "symmetry": [],
            "provenance": {"extractor": "Theory232TypedCoordinate/v1", "path": evidence,
                           "source_digest": source["digest"]},
            "raw_value_hash": digest(values), "shape_hash": digest(shape),
            "typed_value_hash": digest(typed),
            "semantic_hash": digest({"typed": typed, "guards": list(guards),
                                     "authority": authority})}


def coordinate_bundle():
    rows = [
        coordinate("coord-t232-fermat", "FermatCycleProfile", "paired-coordinate planes on X_F", "Z", [512, 343, 117649, 343, 2499], ["planes", "cycles", "pairings", "rank", "det-two-exponent"], "cycle-class Gram", "finite-exact", "theory232-fermat-cycles.json"),
        coordinate("coord-t232-cycle-comparison", "CycleEulerHodgeProfile", "Fermat augmentation lattice", "Z", [512, 343, 0, 64, 833], ["raw-planes", "primitive-rank", "exceptional-Euler-rank", "Hodge-scale", "det-base8-exponent"], "C^TQC comparison", "mixed-exact-source", "theory232-fermat-cycles.json"),
        coordinate("coord-t232-db", "DBPathComparisonProfile", "finite Tate interval path", "Q", [4, 18, 6, 1, 1, 0], ["A-basis", "contraction-tests", "cyclic-generators", "b-rank", "B-rank", "mixed-defect"], "filtered path contraction", "finite-exact", "theory232-db-path.json"),
        coordinate("coord-t232-parahoric", "FiniteParahoricProfile", "C//Q finite action groupoid", "Z", [16, 8, 128, 16, 8], ["group-order", "objects", "algebra-dimension", "inertia", "Hecke-dimension"], "isotropy and convolution", "finite-exact", "theory232-parahoric-shadow.json"),
        coordinate("coord-t232-Weil-Newton", "ExtendedReceiverProfile", "finite parahoric x Weil x Newton", "Z", [128, 8, 3, 3072, 384], ["base", "Weil", "Newton", "dimension", "inertia-addresses"], "external typed extension", "finite-exact-control", "theory232-parahoric-shadow.json"),
        coordinate("coord-t232-schober", "DicyclicCoherenceProfile", "24 finite categories", "Z", [24, 130, 3120, 110592, 1128, 184], ["categories", "simples-each", "addresses", "cocycle-triples", "minus-entries", "hostile-failures"], "projective categorical coherence", "finite-categorical", "theory232-schober-category.json"),
        coordinate("coord-t232-nuclear", "NuclearExchangeProfile", "three-point Cech and solid category", "Z", [1, 2, 7, 20, 61, 0], ["rank--1", "rank-0", "rank-1", "rank-2", "rank-3", "homology-max"], "dualizable limit exchange", "source-scoped-theorem", "theory232-nuclear-exchange.json"),
        coordinate("coord-t232-search", "WitnessFoundryProfile", "Theory232 recursive foundry", "Z", [256, 47, 303, 41, 6, 10], ["inherited", "new", "total", "candidates", "masked", "hostiles"], "witness-complete synthesis", "checked-proposal", "theory232-search.json"),
        coordinate("coord-t232-adjudication", "CandidateDecisionProfile", "Theory232 portfolio", "Z", [41, 27, 14, 16], ["total", "admitted", "blocked", "false-identifications"], "manual adjudication", "manual-scoped", "theory232-adjudication.json"),
        coordinate("coord-t232-halo", "BenchmarkHaloProfile", "four benchmark clients", "Z", [15, 10, 0], ["obligations", "structural-advances", "discharges"], "blind-first halo", "manual-advisory", "theory232-halo.json"),
        coordinate("coord-t232-corpus", "CorpusIntakeProfile", "eight pins and Wave31 mirror", "Z", [8, 2002, 1944, 806, 85], ["source-pins", "mirrored", "pass1", "cohort", "cards"], "exact-source marker audit", "source-audit", "theory232-corpus.json"),
        coordinate("coord-t232-lean", "FormalAuthorityProfile", "Theory232 Lean kernel", "Z", [69, 38, 0], ["declarations", "theorems", "unexpected-axioms"], "declaration export", "kernel-checked", "theory232-lean-build-receipt.json"),
        coordinate("coord-t232-replay", "ReplayProfile", "Theory232 constructors", "Z", [14, 14, 0], ["modules", "exact", "failures"], "deterministic replay", "independent-review", "theory232-deterministic-replay.json"),
        coordinate("coord-t232-campaign", "CampaignProfile", "Theory232 append-only ledger", "Z", [20, 640, 0], ["phases", "works", "automatic-promotions"], "campaign completeness", "protocol-exact", "theory232-campaign-ledger.json"),
    ]
    raw = "".join(atlas_canonical(row) + "\n" for row in rows).encode("ascii")
    parent_count = load("theory231-coordinate-delta.json")["target_count"]
    meta = seal({"schema": "Theory232-coordinate-delta-v1", "parent_count": parent_count,
                 "parent_delta": "theory231-coordinate-delta.jsonl", "new_count": len(rows),
                 "target_count": parent_count + len(rows),
                 "jsonl": "theory232-coordinate-delta.jsonl",
                 "jsonl_sha256": hashlib.sha256(raw).hexdigest(), "records": rows})
    return rows, raw, meta


def fibre(**updates):
    return {"carrier": "typed-complex", "coefficient": "retained",
            "grading": "retained", "orientation": "retained",
            "occurrence": "retained", "action": "retained",
            "observer_family": "retained", "receiver": "retained",
            "source_version": "retained", "residual_family": "retained",
            "authority": "scoped", "registry_version": "Theory232-v1", **updates}


def node(slug, name, status, carrier, rank=8, lineage="theory232-client", features=None):
    row = {"id": "t232-" + slug, "name": name, "rank": rank,
           "lineage": lineage, "status": status, "carrier": carrier,
           "fiber": fibre(authority=status, receiver=slug)}
    if features is not None:
        row["features"] = [features]
    return row


def atlas_additions(coordinates, benchmark_packets):
    out = {name: [] for name in COLLECTIONS}
    nodes, edges, cells, routes, residuals = (out[name] for name in COLLECTIONS)
    nodes.append(node("theory", "Theory232 witness-complete explicit realization campaign",
                      "mixed-authority", "theory232-synthesis.json", 148, "theory232"))
    edges.append({"id": "t232-e-parent", "source": "t231-theory", "target": "t232-theory",
                  "kind": "witness-complete-explicit-realization-extension",
                  "strength": "append-only", "lossy": False, "open_frontier": True,
                  "reflects": True, "guards": list(GUARDS),
                  "evidence": "theory232-synthesis.json"})
    clients = (
        ("governance", "pinned governance", "protocol-exact", "theory232-governance.json"),
        ("fermat", "explicit Fermat cycle lattice", "finite-exact", "theory232-fermat-cycles.json"),
        ("db", "filtered DB path comparison", "finite-exact", "theory232-db-path.json"),
        ("parahoric", "finite parahoric sheaf/function shadow", "finite-exact", "theory232-parahoric-shadow.json"),
        ("schober", "categorified dicyclic coherence", "finite-categorical", "theory232-schober-category.json"),
        ("nuclear", "native nuclear category exchange", "source-scoped-theorem", "theory232-nuclear-exchange.json"),
        ("corpus", "source and corpus intake", "source-audit", "theory232-corpus.json"),
        ("search", "witness-complete recursive foundry", "checked-proposal", "theory232-search.json"),
        ("adjudication", "manual adjudication", "manual-scoped", "theory232-adjudication.json"),
        ("halo", "recurrent benchmark halo", "manual-advisory", "theory232-halo.json"),
        ("formal", "selective Lean kernel", "kernel-checked", "theory232-lean-build-receipt.json"),
        ("checkers", "independent reconstruction", "independent-review", "theory232-independent-reconstruction.json"),
        ("review", "scope review", "independent-review", "theory232-review.json"),
        ("synthesis", "guarded synthesis", "mixed-authority", "theory232-synthesis.json"),
    )
    for slug, name, status, carrier in clients:
        nodes.append(node("client-" + slug, name, status, carrier))
        edges.append({"id": "t232-e-client-" + slug,
                      "source": "t232-client-" + slug, "target": "t232-theory",
                      "kind": "validated-client-of-campaign", "strength": status,
                      "lossy": False, "open_frontier": True, "reflects": True,
                      "guards": list(GUARDS), "evidence": carrier})
    for row in coordinates:
        slug = row["id"].removeprefix("coord-t232-")
        nodes.append(node("coord-" + slug, row["coordinate_type"], row["authority"],
                          row["provenance"]["path"], 9, "theory232-coordinate",
                          row["semantic_hash"]))
        edges.append({"id": "t232-e-coord-" + slug,
                      "source": "t232-coord-" + slug, "target": "t232-theory",
                      "kind": "typed-coordinate-of-campaign", "strength": row["authority"],
                      "lossy": False, "open_frontier": False, "reflects": True,
                      "guards": list(GUARDS), "evidence": row["provenance"]["path"]})
    for slug, path in (("blind-report", "theory232-blind-baseline.md"),
                       ("corpus-report", "theory232-corpus-report.md")):
        nodes.append(node(slug, slug.replace("-", " "), "advisory", path, 7,
                          "theory232-reader", file_digest(path)))
        edges.append({"id": "t232-e-" + slug, "source": "t232-" + slug,
                      "target": "t232-theory", "kind": "reader-report-of-campaign",
                      "strength": "advisory", "lossy": False, "open_frontier": True,
                      "reflects": True, "guards": list(GUARDS), "evidence": path})
    cell_rows = (
        ("fermat", "cycle matrix, Hodge Gram, and Euler annihilator", ["t232-client-fermat"]),
        ("db", "path contraction and cyclic comparison", ["t232-client-db"]),
        ("parahoric", "groupoid, trace, Hecke, Weil, and Newton", ["t232-client-parahoric"]),
        ("schober", "four-cut category and dicyclic coherence", ["t232-client-schober"]),
        ("nuclear", "category duality and descent exchange", ["t232-client-nuclear"]),
        ("foundry", "recursive synthesis and adjudication", ["t232-client-search", "t232-client-adjudication"]),
        ("halo", "blind and conditioned benchmark halo", ["t232-client-halo", "t232-client-corpus"]),
        ("assurance", "formal and independent assurance", ["t232-client-formal", "t232-client-checkers", "t232-client-review"]),
    )
    for index, (slug, title, incidence) in enumerate(cell_rows):
        cells.append({"id": "t232-cell-" + slug, "name": title, "rank": 19 + index,
                      "status": "guarded-cross-chart", "incidence": incidence,
                      "fiber": fibre(authority="mixed-guarded", receiver=slug)})
    cells.append({"id": "t232-cell-unified",
                  "name": "Theory232 witness-complete guarded synthesis", "rank": 31,
                  "status": "guarded-cross-chart", "incidence": [row["id"] for row in cells],
                  "fiber": fibre(authority="mixed-guarded", receiver="unified")})
    search = load("theory232-search.json")
    by_id = {row["candidate_id"]: row for row in search["retained_candidates"]}
    for index, decision in enumerate(load("theory232-adjudication.json")["decisions"], 1):
        candidate = by_id[decision["candidate_id"]]
        routes.append({"id": f"T232-ADJ-{index:03d}", "role": "manual-adjudication",
                       "status": decision["decision"], "evidence": "theory232-adjudication.json",
                       "route": [decision["candidate_id"]] + candidate["rules"],
                       "authority": candidate["authority"],
                       "residual": decision["missing"] + decision["residuals"]})
    for index, row in enumerate(load("theory232-halo.json")["obligations"], 1):
        routes.append({"id": f"T232-HALO-{index:02d}", "role": "benchmark-halo",
                       "status": row["conditioned_status"], "evidence": "theory232-halo.json",
                       "route": [row["client"], row["obligation_id"]],
                       "authority": "manual-advisory",
                       "residual": row["remaining_native_input"]})
    for name, _arity, output, module, status in SCHEMAS:
        routes.append({"id": "T232-SCHEMA-" + safe(name).upper(),
                       "role": "construction-schema", "status": status,
                       "evidence": f"apoly/theory232_{module}.py", "route": [name, output],
                       "authority": status, "residual": "manual theorem promotion required"})
    for row in load("theory232-synthesis.json")["ranked_successors"]:
        routes.append({"id": f"T232-SUCCESSOR-{row['rank']:02d}",
                       "role": "ranked-successor", "status": "open",
                       "evidence": "theory232-synthesis.json", "route": [row["name"]],
                       "authority": "manual-scoped", "residual": row["scope"]})
        residuals.append({"id": f"T232-RESIDUAL-SUCCESSOR-{row['rank']:02d}",
                          "carrier": "t232-theory", "observer": "successor native debt",
                          "kernel": row["name"], "zero_means": row["scope"] + " is discharged",
                          "status": "open", "guards": list(GUARDS),
                          "fiber": fibre(authority="proposal-only")})
    for packet in benchmark_packets.values():
        for obligation in packet["hard_obligations"]:
            residuals.append({"id": "T232-RESIDUAL-BENCHMARK-" + safe(obligation["id"]).upper(),
                              "carrier": "t232-theory", "observer": packet["client_id"],
                              "kernel": obligation["id"],
                              "zero_means": "the standing hard obligation has a native proof",
                              "status": obligation["status"], "guards": list(GUARDS),
                              "fiber": fibre(authority="open", receiver=packet["client_id"])})
    for slug, kernel in (
        ("FERMAT-TRANSPORT", "boundary-bulk identification and flat spread beyond the Fermat fibre"),
        ("DB-GEOMETRIC", "actual mixed-Hodge path object and all-degree filtered Guccione retract"),
        ("PARAHORIC-LINK", "geometric finite-link restriction and five downstream interfaces"),
        ("SCHOBER-GEOMETRIC", "source SOD, spherical monad, microlocal data, and choice independence"),
        ("NUCLEAR-OBJECT", "native object-level dualizable nuclear generator"),
    ):
        residuals.append({"id": "T232-RESIDUAL-" + slug, "carrier": "t232-theory",
                          "observer": "typed native debt", "kernel": kernel,
                          "zero_means": "the named construction exists in its native receiver",
                          "status": "open", "guards": list(GUARDS),
                          "fiber": fibre(authority="open")})
    return out


def atlas_bundle(coordinates, benchmark_packets, coordinate_meta):
    parent = fast_materialize(PARENT_ATLAS); new = atlas_additions(coordinates, benchmark_packets)
    overlay = {key: value for key, value in parent.items() if key not in new}
    overlay.update({
        "format_version": 2,
        "identifier": "Coh_poly/Theory232-witness-complete-atlas/v1", "work": LAST_WORK,
        "parent": PARENT_ATLAS, "grammar": "atlas-deltas/theory232/grammar-manifest.json",
        "halo": "halo-deltas/theory232/manifest.json",
        "benchmark_registry": "benchmark-clients/manifest-v10.json",
        "coordinate_registry": {"parent_count": coordinate_meta["parent_count"],
                                "delta": coordinate_meta["jsonl"],
                                "count": coordinate_meta["target_count"]},
        "global_counts": {name: len(parent[name]) + len(new[name]) for name in COLLECTIONS},
        "new_counts": {name: len(new[name]) for name in COLLECTIONS},
        "global_frontiers": list(parent.get("global_frontiers", [])) +
                            [row["id"] for row in new["residual_signatures"]],
        "aggregate_theorem": load("theory232-synthesis.json")["campaign_thesis"],
        "authority": "kernel, exact, source, conditional, review, proposal, and open statuses remain separate",
    })
    target = dict(overlay)
    target.update({name: parent[name] + new[name] for name in COLLECTIONS})
    raws, collections, deltas = {}, {}, {}
    for name in COLLECTIONS:
        start, rows = len(parent[name]), new[name]
        raw = "".join(atlas_canonical({"collection": name, "ordinal": start + index,
                                      "payload": row}) + "\n"
                      for index, row in enumerate(rows)).encode("ascii")
        raws[name] = raw
        collections[name] = {"parent_length": start, "delta_length": len(rows),
                             "target_length": start + len(rows),
                             "target_collection_digest": digest_value(parent[name] + rows)}
        deltas[name] = {"path": f"atlas-deltas/theory232/atlas/{name}.jsonl",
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
    relation_ids = node_ids | {row["id"] for row in target["edges"]} | \
        {row["id"] for row in target["higher_cells"]}
    if any(row["source"] not in node_ids or row["target"] not in node_ids
           for row in new["edges"]):
        raise PublicationError("dangling atlas edge")
    if any(item not in relation_ids for row in new["higher_cells"]
           for item in row["incidence"]):
        raise PublicationError("dangling higher incidence")
    if any(row["carrier"] not in node_ids for row in new["residual_signatures"]):
        raise PublicationError("dangling residual carrier")
    if target["global_counts"] != {name: len(target[name]) for name in COLLECTIONS}:
        raise PublicationError("atlas count mismatch")


def halo_manifest():
    rows = []
    for path in ("theory232-halo.json", "theory232-halo-computation-panel.json",
                 "theory232-blind-baseline.md", "theory232-corpus-report.md",
                 "theory232-corpus.json"):
        rows.append({"path": path, "sha256": file_digest(path),
                     "digest": load(path)["digest"] if path.endswith(".json") else None,
                     "kind": "packet" if path.endswith(".json") else "role-report"})
    return seal({"schema": "Theory232-halo-delta-manifest-v1",
                 "campaign": "Theory232",
                 "parent_manifest": "halo-deltas/theory231/manifest.json",
                 "parent_manifest_sha256": file_digest("halo-deltas/theory231/manifest.json"),
                 "packets": rows, "packet_count": len(rows),
                 "blind_input_manifest": "benchmark-clients/manifest-v9.json",
                 "published_registry_manifest": "benchmark-clients/manifest-v10.json",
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
    complete = completeness()
    benchmark_packets, benchmark_manifest = benchmark_bundle()
    grammar_rows, grammar_raw, grammar_manifest = grammar_bundle()
    coordinates, coordinate_raw, coordinate_meta = coordinate_bundle()
    parent, new, target, atlas_raw, atlas_manifest = atlas_bundle(
        coordinates, benchmark_packets, coordinate_meta)
    validate_atlas(parent, new, target); halo = halo_manifest()
    assurance = seal({
        "schema": "Theory232-publication-assurance-v1",
        "checker_digest": load("theory232-independent-reconstruction.json")["digest"],
        "replay_digest": load("theory232-deterministic-replay.json")["digest"],
        "Lean_digest": load("theory232-lean-build-receipt.json")["digest"],
        "review_digest": load("theory232-review.json")["digest"],
        "checks": {
            "checker_green": load("theory232-checkers-computation-panel.json")["failures"] == 0,
            "replay_green": load("theory232-replay-computation-panel.json")["failures"] == 0,
            "Lean_green": not load("theory232-lean-build-receipt.json")["unexpected_axioms"],
            "review_green": load("theory232-review-computation-panel.json")["failures"] == 0,
        },
        "blind_isolation": "logical role with immutable v9 inputs; not cryptographic process isolation",
        "historical_work_replays": 0, "automatic_promotions": 0,
    })
    benchmark_residuals = sum(row["id"].startswith("T232-RESIDUAL-BENCHMARK-")
                              for row in new["residual_signatures"])
    checks = {
        "campaign_complete": complete["receipt_count"] == 640 and complete["phase_count"] == 20,
        "assurance_green": all(assurance["checks"].values()),
        "twenty_six_executable_schemas": sum(row["semantic_executable"] for row in grammar_rows) == len(SCHEMAS) == 26,
        "fourteen_typed_coordinates": len(coordinates) == 14 and sum(row.get("lineage") == "theory232-coordinate" for row in new["nodes"]) == 14,
        "nine_cross_chart_cells": len(new["higher_cells"]) == 9,
        "fifteen_benchmark_residuals": benchmark_residuals == 15,
        "five_halo_artifacts": halo["packet_count"] == 5,
        "forty_one_candidates_adjudicated": len(load("theory232-adjudication.json")["decisions"]) == 41,
        "fifteen_hard_obligations_open": sum(len(packet["hard_obligations"])
                                             for packet in benchmark_packets.values()) == 15 and
                                           benchmark_manifest["hard_discharge_count"] == 0,
        "eight_successors_retained": len(load("theory232-synthesis.json")["ranked_successors"]) == 8,
        "immutable_blind_parent": load("theory232-halo.json")["frozen_benchmark"]["path"] == "benchmark-clients/manifest-v9.json",
        "v10_registry_constructed": benchmark_manifest["registry_version"] == 10,
        "zero_replays_and_promotions": complete["historical_work_replays"] == complete["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory232-publication-panel-v1", "theory": 232,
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
    counts = atlas_manifest["top_level_overlay"]["global_counts"]
    synthesis = load("theory232-synthesis.json")
    discovery_lines = "\n".join(
        f"- **{row['name']}.** {row['statement']}" for row in synthesis["discoveries"])
    successor_lines = "\n".join(
        f"{row['rank']}. **{row['name']}** -- {row['scope']}."
        for row in synthesis["ranked_successors"])
    document = f"""# Theory 232: Witness-Complete Explicit Realization

{synthesis['campaign_thesis'].capitalize()}.

## Main discoveries

{discovery_lines}

## Global relation complex

Fourteen typed coordinates and 26 executable schemas make the cycle matrices, DB contraction,
isotropy traces, dicyclic coherence, nuclear duality, hostile projections, and native debts
directly queryable. The reconstructed atlas now contains {counts['nodes']} nodes,
{counts['edges']} edges, {counts['higher_cells']} higher cells,
{counts['proof_routes']} proof routes, and {counts['residual_signatures']} residual signatures.

## Successor frontier

{successor_lines}

## Closure

The 640-work ledger, 20 phase panels, 38 Lean theorems, five independent exact rebuilds,
14-module deterministic replay, benchmark-v10 publication, grammar reconstruction, and atlas
reconstruction pass. Flat transport beyond the Fermat fibre, the boundary--bulk class match,
the geometric DB comparison, link-to-parahoric functor, geometric schober, and object-level
nuclear duality remain open. No standing hard obligation is discharged.
"""
    roadmap = """# Theory 232 roadmap update

Theory 232 turns the observer-minimal principle into a stricter realization discipline: retain an
explicit carrier, a reconstructible witness matrix, a hostile quotient that exposes lost data,
and the exact native interface still absent. The Fermat cycle lattice demonstrates the payoff:
the same rank-343 augmentation pattern is now an honest special-fibre Hodge intersection theorem,
while its transport and boundary--bulk identification remain visible rather than assumed.

The next campaign should first compute one labelled boundary--bulk/plane comparison and probe a
flat spread or correspondence. In parallel it should replace the finite DB source by the actual
geometric mixed-Hodge object, construct the finite-link-to-parahoric functor, attach a source SOD
or spherical monad to the dicyclic coherence class, and identify an object-level compact-dualizable
nuclear generator. Witness-complete recursive search, blind benchmark halo, and read-only 2026
corpus intake remain recurrent lanes.

> **Freeze evidence, not ontology.**
"""
    outputs = {
        ROOT / "theory232-campaign-completeness.json": json_bytes(complete),
        ROOT / "theory232-publication-assurance.json": json_bytes(assurance),
        ROOT / "theory232-coordinate-delta.json": json_bytes(coordinate_meta),
        ROOT / "theory232-coordinate-delta.jsonl": coordinate_raw,
        ROOT / "theory232-closure-panel.json": json_bytes(panel),
        ROOT / "theory-232.md": document.encode(),
        ROOT / "theory232-roadmap-update.md": roadmap.encode(),
        DIRECTORY / "grammar.jsonl": grammar_raw,
        DIRECTORY / "grammar-manifest.json": json_bytes(grammar_manifest),
        ATLAS_DIRECTORY / "manifest.json": json_bytes(atlas_manifest),
        HALO_DIRECTORY / "manifest.json": json_bytes(halo),
        ROOT / "benchmark-clients/manifest-v10.json": json_bytes(benchmark_manifest),
        ROOT / "benchmark-clients/manifest.json": json_bytes(benchmark_manifest),
    }
    for path, packet in benchmark_packets.items():
        outputs[ROOT / path] = json_bytes(packet)
    for name, raw in atlas_raw.items():
        outputs[ATLAS_DIRECTORY / f"{name}.jsonl"] = raw
    if write:
        install(outputs, mutable=("benchmark-clients/manifest.json",))
        if digest_value(reconstruct_grammar("atlas-deltas/theory232/grammar-manifest.json")) != grammar_manifest["target_digest"]:
            raise PublicationError("installed grammar reconstruction failed")
        if digest_value(fast_materialize("atlas-deltas/theory232/atlas/manifest.json")) != atlas_manifest["target_semantic_digest"]:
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
