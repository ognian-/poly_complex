#!/usr/bin/env python3
"""Publish reconstructible Theory227 grammar, atlas, and halo deltas."""
from __future__ import annotations

import argparse
import hashlib
import json
import re
from pathlib import Path

from atlas_delta_adapter import canonical as atlas_canonical, digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory227_campaign import PHASES
from theory227_checkers import build as build_checkers
from theory227_common import (FIRST_WORK, LAST_WORK, ROOT, canonical, file_digest,
                              finalize_panel, load, safe, seal, valid_digest)


PARENT_GRAMMAR = "atlas-deltas/theory226/grammar-manifest.json"
PARENT_ATLAS = "atlas-deltas/theory226/atlas/manifest.json"
DIRECTORY = ROOT / "atlas-deltas/theory227"
ATLAS_DIRECTORY = DIRECTORY / "atlas"
HALO_DIRECTORY = ROOT / "halo-deltas/theory227"
COLLECTIONS = ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")
MODULE_PATHS = (
    "env-lean/EnvLean/CurvedReceiver227.lean", "env-lean/EnvLean/BuildingContext227.lean",
    "env-lean/EnvLean/NamedClients227.lean", "env-lean/EnvLean/Theory227Kernel.lean",
    "env-lean/Theory227Export.lean",
)
GUARDS = (
    "carrier, coefficient, receiver, and chain degree retained",
    "action, isotropy, orientation, occurrence, branch, and context retained",
    "native, cellular, chain-correspondence, quotient, and formal status separated",
    "algebraic, v-topological, solid, analytic, and measurable receivers separated",
    "source, computation, formal proof, review, and proposal authority separated",
    "residual and missing-input sorts retained", "search proposes only",
)
SCHEMAS = (
    ("CloseFullRotationOrbit", 2, "Full24AddressPacket", "harmonic_receiver", "bounded-exact"),
    ("BuildCurvedRelationDirac", 1, "CurvedRelationPacket", "harmonic_receiver", "bounded-exact"),
    ("FactorFullCapLeakage", 2, "Leakage24Packet", "harmonic_receiver", "bounded-exact"),
    ("CompleteLeakageFormally", 1, "Formal156Completion", "harmonic_receiver", "formal-exact-nonnative"),
    ("CompareNonlinearMoment", 2, "MomentCurvatureSeparator", "harmonic_receiver", "bounded-exact"),
    ("InduceSourceC4ToD8", 2, "D8ChainCorrespondence", "building_overlap", "bounded-exact"),
    ("EnumerateW33Apartments", 1, "FiniteApartmentCensus", "building_overlap", "finite-exact"),
    ("RetainNormalizerKernel", 1, "NormalizerExtensionPacket", "building_overlap", "finite-exact"),
    ("GlueFiniteApartmentNerve", 2, "FiniteOverlapPacket", "building_overlap", "finite-exact"),
    ("WhiskerPlanarRules", 2, "OneContextSystem", "planar_context", "bounded-exact"),
    ("CompleteContextPeaks", 1, "BoundedConfluentSystem", "planar_context", "evaluator-exact"),
    ("GuardSymmetryByCommonKernel", 2, "ConditionalSymmetrySchema", "surprise", "bounded-meta"),
    ("BuildNonCMProductDivisors", 2, "NonTateAmbientDivisorPacket", "named_clients", "source-exact"),
    ("BuildIdempotentProjective", 1, "RankStratifiedProjective", "named_clients", "bounded-exact"),
    ("DescendAlgebraicallyOnSplitVCover", 2, "AlgebraicDescentPacket", "named_clients", "source-exact"),
    ("RunThirdBlindSentinel", 1, "BlindSentinelPacket", "halo_live", "advisory"),
    ("RunThirdConditionedSentinel", 3, "ConditionedSentinelPacket", "halo_live", "advisory"),
    ("SearchRecursiveTypedConstructions", 2, "ParetoPortfolio", "search", "checked-proposal"),
    ("EmitThreeAutomataTrace", 2, "AutomataTrace", "engine", "checked-event"),
    ("AdjudicateEveryCandidate", 1, "ManualDecisionPacket", "adjudication", "manual-scoped"),
    ("ReviewExactnessAndProvenance", 1, "PublicationVerdict", "review", "manual-scoped"),
)


class PublicationError(RuntimeError):
    pass


def json_bytes(value):
    return (json.dumps(value, sort_keys=True, indent=2, ensure_ascii=True) + "\n").encode()


def expected(work):
    match = re.search(r"\((evidence/Theory227-[^)]+\.json)\)",
                      (ROOT / f"work-{work}.md").read_text())
    if not match or not (ROOT / match.group(1)).exists():
        raise PublicationError(f"missing Work/evidence address {work}")
    return match.group(1)


def phase_bounds():
    for index, (name, *_rest) in enumerate(PHASES):
        first = FIRST_WORK + 32 * index
        yield name, first, first + 31


def completeness():
    phase_rows, receipts = [], []
    for name, first, last in phase_bounds():
        path = f"theory227-{name}-phase-panel.json"; panel = load(path)
        if not valid_digest(panel) or panel["failures"]:
            raise PublicationError(f"invalid phase panel {path}")
        phase_rows.append({"phase": name, "path": path, "digest": panel["digest"],
                           "sha256": file_digest(path), "work_range": [first, last]})
        for work in range(first, last + 1):
            evidence = expected(work); row = load(evidence)
            if not valid_digest(row) or row["work"] != work or row["phase"] != name:
                raise PublicationError(f"receipt mismatch {work}")
            if row["panel_digest"] != panel["digest"] or not all(row["phase_checks"].values()):
                raise PublicationError(f"failed receipt {work}")
            receipts.append({"work": work, "evidence": evidence,
                             "sha256": file_digest(evidence), "document": row["document"]})
    return seal({
        "schema": "Theory227-campaign-completeness-v1", "phase_panels": phase_rows,
        "receipts": receipts, "phase_count": len(phase_rows), "receipt_count": len(receipts),
        "work_range": [FIRST_WORK, LAST_WORK], "historical_work_replays": 0,
        "automatic_promotions": 0,
    })


def parent_pins():
    return seal({"schema": "Theory227-parent-pins-v1", "pins": {
        "grammar_manifest_sha256": file_digest(PARENT_GRAMMAR),
        "grammar_target_digest": digest_value(reconstruct_grammar(PARENT_GRAMMAR)),
        "atlas_manifest_sha256": file_digest(PARENT_ATLAS),
        "atlas_target_digest": digest_value(fast_materialize(PARENT_ATLAS)),
        "Theory226_closure_sha256": file_digest("theory226-closure-panel.json"),
        "Theory226_closure_digest": load("theory226-closure-panel.json")["digest"],
        "campaign_contract_sha256": file_digest("theory227-campaign-contract.json"),
        "campaign_contract_digest": load("theory227-campaign-contract.json")["digest"],
        "frozen_benchmark_v4_sha256": file_digest("benchmark-clients/manifest-v4.json"),
        "frozen_benchmark_v4_digest": load("benchmark-clients/manifest-v4.json")["digest"],
    }})


def grammar_bundle(pins):
    parent, rows = reconstruct_grammar(PARENT_GRAMMAR), []
    for name, first, last in phase_bounds():
        for work in range(first, last + 1):
            rows.append({
                "name": f"Theory227Work{work}", "arity": 1,
                "input_sorts": ["ScopedEvidence"], "output_sort": "ClaimReceipt",
                "guards": list(GUARDS), "lane": "theory227-receipt", "status": "receipt-address",
                "semantic_executable": False, "executor": None,
                "residual": "receipt is not itself a proof", "evidence": expected(work), "work": work,
            })
        rows.append({
            "name": "Theory227Phase" + safe(name).title().replace("-", ""), "arity": 1,
            "input_sorts": ["TypedClaimFamily"], "output_sort": "ValidatedPhasePacket",
            "guards": list(GUARDS), "lane": "theory227-phase", "status": "panel-backed",
            "semantic_executable": False, "executor": None,
            "residual": "authority remains claim-local", "evidence": expected(last), "work": last,
        })
    for name, arity, output, module, status in SCHEMAS:
        rows.append({
            "name": "T227" + name, "arity": arity,
            "input_sorts": ["TypedPacket"] * arity, "output_sort": output,
            "guards": list(GUARDS), "lane": "theory227-construction-schema", "status": status,
            "semantic_executable": True, "executor": f"apoly/theory227_{module}.py",
            "residual": "manual theorem promotion required", "evidence": "theory227-synthesis.json",
            "work": LAST_WORK,
        })
    for index, row in enumerate(rows, 1): row["id"] = f"P{len(parent) + index}"
    raw = "".join(atlas_canonical({"ordinal": len(parent) + index, "payload": row}) + "\n"
                  for index, row in enumerate(rows)).encode("ascii")
    p = pins["pins"]
    manifest = {
        "format_version": 2, "kind": "grammar-delta", "parent_manifest": PARENT_GRAMMAR,
        "parent_manifest_sha256": p["grammar_manifest_sha256"], "parent_length": len(parent),
        "parent_target_digest": p["grammar_target_digest"],
        "delta_path": "atlas-deltas/theory227/grammar.jsonl",
        "delta_sha256": hashlib.sha256(raw).hexdigest(), "delta_length": len(rows),
        "target_length": len(parent) + len(rows), "target_digest": digest_value(parent + rows),
    }
    return parent, rows, raw, manifest


def fibre(**updates):
    return {"carrier": "typed-complex", "coefficient": "retained", "grading": "retained",
            "orientation": "retained", "occurrence": "retained", "action": "retained",
            "receiver": "retained", "residual_family": "retained", "authority": "scoped",
            "registry_version": "Theory227-v1", **updates}


def node(slug, name, status, carrier, rank=8, lineage="theory227-client", features=None):
    row = {"id": "t227-" + slug, "name": name, "rank": rank, "lineage": lineage,
           "status": status, "carrier": carrier, "fiber": fibre(authority=status, receiver=slug)}
    if features is not None: row["features"] = [features]
    return row


def atlas_additions(synthesis, ranking):
    out = {name: [] for name in COLLECTIONS}
    nodes, edges, cells, routes, residuals = (out[name] for name in COLLECTIONS)
    nodes.append(node("theory", "Theory227 full-orbit receivers and guarded globalization",
                      "mixed-authority", "theory227-synthesis.json", rank=143, lineage="theory227"))
    edges.append({"id": "t227-e-parent", "source": "t226-theory", "target": "t227-theory",
                  "kind": "full-orbit-overlap-context-third-halo-extension", "strength": "append-only",
                  "lossy": False, "open_frontier": True, "reflects": True,
                  "guards": list(GUARDS), "evidence": expected(FIRST_WORK)})
    for name, _first, last in phase_bounds():
        slug = "phase-" + safe(name)
        nodes.append(node(slug, f"Theory227 {name}", "panel-backed",
                          f"theory227-{name}-phase-panel.json", rank=10, lineage="theory227-phase"))
        edges.append({"id": "t227-e-" + slug, "source": "t227-" + slug,
                      "target": "t227-theory", "kind": "phase-to-synthesis",
                      "strength": "validated", "lossy": False, "open_frontier": False,
                      "reflects": True, "guards": list(GUARDS), "evidence": expected(last)})
    clients = (
        ("harmonic-receiver", "Full-orbit harmonic receiver audit", "bounded-exact-obstruction"),
        ("building-overlap", "W(3,3) overlap and normalizer audit", "finite-exact"),
        ("planar-context", "One-context planar completion", "bounded-exact"),
        ("named-clients", "Named Hodge and algebraic-descent clients", "bounded-source-exact"),
        ("sources", "Claim-local source registry", "source-scoped"),
        ("halo-registry", "Benchmark registry v5", "protocol"),
        ("search", "Recursive typed construction search", "checked-proposal"),
        ("surprise", "Orthogonal surprise lane", "mixed-bounded"),
        ("deep-attacks", "Two structural attacks", "mixed-bounded"),
        ("engine", "Incremental three-automata engine", "checked-event"),
        ("halo-live", "Third recurrent halo", "manual-scoped"),
        ("adjudication", "Complete candidate adjudication", "manual-scoped"),
        ("review", "Independent exact/provenance review", "manual-scoped"),
        ("synthesis", "Guarded Theory227 synthesis", "mixed-authority"),
    )
    for slug, name, status in clients:
        nodes.append(node("client-" + slug, name, status, f"theory227-{slug}.json"))
        edges.append({"id": "t227-e-client-" + slug, "source": "t227-client-" + slug,
                      "target": "t227-theory", "kind": "client-in-campaign", "strength": status,
                      "lossy": False, "open_frontier": True, "reflects": True,
                      "guards": list(GUARDS), "evidence": f"theory227-{slug}.json"})
    manifest = load("benchmark-clients/manifest.json")
    for index, entry in enumerate(manifest["clients"], 1):
        spec, slug = load(entry["path"]), safe(entry["client_id"])
        nid = "t227-benchmark-" + slug
        nodes.append(node("benchmark-" + slug, entry["client_id"], "stable-hard-state-open",
                          entry["path"], rank=5, lineage="theory227-benchmark",
                          features=[row["id"] for row in spec["hard_obligations"]]))
        edges.append({"id": f"t227-e-benchmark-{index}", "source": nid,
                      "target": "t227-client-halo-registry", "kind": "stable-client-in-halo",
                      "strength": "append-only-v5", "lossy": False, "open_frontier": True,
                      "reflects": True, "guards": list(GUARDS), "evidence": entry["path"]})
        for obligation in spec["hard_obligations"]:
            residuals.append({"id": "T227-RESIDUAL-BENCHMARK-" + obligation["id"],
                              "carrier": nid, "observer": "benchmark native debt",
                              "kernel": obligation["statement"], "zero_means": obligation["discharge_test"],
                              "status": "open", "guards": list(GUARDS),
                              "fiber": fibre(authority="standing-hard-obligation",
                                             expected_type=obligation["expected_type"])})
    coordinates = (
        ("FullOrbitSize", 24, "harmonic-receiver", "bounded-exact"),
        ("CurvatureRanks", [6, 4], "harmonic-receiver", "bounded-exact"),
        ("LeakageProfile", [51, 144, 39, 12, 105], "harmonic-receiver", "bounded-exact"),
        ("FormalCompletionDimension", 156, "harmonic-receiver", "formal-exact-nonnative"),
        ("NativeClosureDimensions", [12, 55], "harmonic-receiver", "bounded-exact"),
        ("MomentRanks", [6, 8, 4], "harmonic-receiver", "bounded-exact"),
        ("W33FaceCounts", [40, 40, 160, 1620], "building-overlap", "finite-exact"),
        ("BuildingHomologyRanks", [81, 80], "building-overlap", "integral-exact"),
        ("NormalizerExtensionOrders", [4, 32, 8], "building-overlap", "finite-exact"),
        ("InducedSourceDimensions", [12, 18, 8], "building-overlap", "chain-exact"),
        ("PlanarContextProfile", [53432, 638, 102, 88, 0, 114, 500], "planar-context", "bounded-exact"),
        ("NonTateAmbientHodgeProfile", [1, 4, 1], "named-clients", "source-exact"),
        ("DivisorIntersectionProfile", [3, 2, -2], "named-clients", "source-exact"),
        ("ProjectiveComponentRank", [1, 0], "named-clients", "bounded-exact"),
        ("SplitCechProfile", [1, 2, 4, 1], "named-clients", "algebraic-source-exact"),
        ("SearchProfile", [111, 15, 5], "search", "checked-proposal"),
        ("HaloProfile", [15, 4, 2, 0], "halo-live", "manual-scoped"),
        ("LeanProfile", [90, 28], "formal", "kernel-checked"),
    )
    for name, values, client, authority in coordinates:
        evidence = ("theory227-lean-build-receipt.json" if client == "formal"
                    else f"theory227-{client}.json")
        slug = "coordinate-" + safe(name)
        nodes.append(node(slug, name, authority, evidence, rank=1,
                          lineage="theory227-coordinate", features=values))
        edges.append({"id": "t227-e-" + slug, "source": "t227-" + slug,
                      "target": "t227-theory", "kind": "typed-coordinate-in-atlas",
                      "strength": authority, "lossy": False, "open_frontier": False,
                      "reflects": True, "guards": list(GUARDS), "evidence": evidence})
    for relative in MODULE_PATHS:
        slug = "formal-" + safe(Path(relative).stem)
        nodes.append(node(slug, Path(relative).stem, "kernel-checked", relative,
                          rank=2, lineage="theory227-formal", features=file_digest(relative)))
        edges.append({"id": "t227-e-" + slug, "source": "t227-" + slug,
                      "target": "t227-theory", "kind": "formal-module-of-campaign",
                      "strength": "kernel-checked", "lossy": False, "open_frontier": False,
                      "reflects": True, "guards": list(GUARDS),
                      "evidence": "theory227-lean-build-receipt.json"})
    cell_rows = (
        ("harmonic", "full-orbit curvature/leakage/native obstruction", ["t227-client-harmonic-receiver"]),
        ("building", "source-changing D8 correspondence and W33 overlaps", ["t227-client-building-overlap"]),
        ("planar", "one-context evaluator completion", ["t227-client-planar-context"]),
        ("named", "non-Tate ambient and algebraic descent controls", ["t227-client-named-clients"]),
        ("search", "recursive search and automata", ["t227-client-search", "t227-client-engine"]),
        ("halo", "third blind-conditioned benchmark recurrence", ["t227-client-halo-live", "t227-client-halo-registry"]),
        ("symmetry", "symmetry/action before completion guard", ["t227-cell-harmonic", "t227-cell-building", "t227-cell-planar"]),
        ("unified", "Theory227 guarded synthesis", ["t227-cell-harmonic", "t227-cell-building", "t227-cell-planar", "t227-cell-named", "t227-cell-search", "t227-cell-halo"]),
    )
    for index, (slug, name, incidence) in enumerate(cell_rows):
        cells.append({"id": "t227-cell-" + slug, "name": name, "rank": 16 + index,
                      "status": "guarded-cross-chart", "incidence": incidence,
                      "fiber": fibre(authority="mixed-guarded", receiver=slug)})
    adjudication = load("theory227-adjudication.json")
    for index, row in enumerate(adjudication["candidate_adjudications"], 1):
        routes.append({"id": f"T227-ADJ-{index:03d}", "role": "manual-adjudication",
                       "status": row["conclusion"], "evidence": "theory227-adjudication.json",
                       "route": [row["candidate_id"]] + row["rules"],
                       "authority": row["authority_after"], "residual": row["missing"]})
    for client, packet in load("theory227-halo-live.json")["sentinel_deltas"].items():
        routes.append({"id": "T227-HALO-" + safe(client).upper(), "role": "benchmark-halo",
                       "status": "hard-state-open", "evidence": packet["path"],
                       "route": [client, "blind", "conditioned", "manual adjudication"],
                       "authority": "manual-scoped", "residual": "standing obligations remain open"})
    for name, _arity, output, module, status in SCHEMAS:
        routes.append({"id": "T227-SCHEMA-" + safe(name).upper(), "role": "construction-schema",
                       "status": status, "evidence": f"apoly/theory227_{module}.py",
                       "route": [name, output], "authority": status,
                       "residual": "manual theorem promotion required"})
    for row in ranking["candidates"]:
        routes.append({"id": f"T227-SUCCESSOR-{row['rank']:02d}", "role": "ranked-successor",
                       "status": "open", "evidence": "theory227-successor-ranking.json",
                       "route": [row["frontier"]], "authority": "manual-scoped",
                       "residual": row["aim"]})
        residuals.append({"id": f"T227-RESIDUAL-SUCCESSOR-{row['rank']:02d}",
                          "carrier": "t227-theory", "observer": "successor native debt",
                          "kernel": row["frontier"], "zero_means": row["aim"] + " is discharged",
                          "status": "open", "guards": list(GUARDS),
                          "fiber": fibre(authority="proposal-only")})
    specific = (
        ("HARMONIC-SOURCE", "source presentation license and target moment repair"),
        ("BUILDING-GLOBAL", "measurable boundary and full normalizer action groupoid"),
        ("PLANAR-PRESENTATION", "unbounded contextual and cyclic presentation completeness"),
        ("HODGE-HIGHER", "higher-codimension primitive cycle or obstruction"),
        ("SOLID-DESCENT", "nonsplit solid/condensed effective descent"),
    )
    for slug, kernel in specific:
        residuals.append({"id": "T227-RESIDUAL-" + slug, "carrier": "t227-theory",
                          "observer": "typed native debt", "kernel": kernel,
                          "zero_means": "the named missing construction is supplied in its native receiver",
                          "status": "open", "guards": list(GUARDS),
                          "fiber": fibre(authority="open")})
    return out


def atlas_bundle(synthesis, ranking, pins):
    parent = fast_materialize(PARENT_ATLAS); new = atlas_additions(synthesis, ranking)
    overlay = {key: value for key, value in parent.items() if key not in new}
    overlay.update({
        "format_version": 2,
        "identifier": "Coh_poly/Theory227-full-orbit-overlap-third-halo-atlas/v1",
        "work": LAST_WORK, "parent": PARENT_ATLAS,
        "grammar": "atlas-deltas/theory227/grammar-manifest.json",
        "halo": "halo-deltas/theory227/manifest.json",
        "global_counts": {name: len(parent[name]) + len(new[name]) for name in COLLECTIONS},
        "new_counts": {name: len(new[name]) for name in COLLECTIONS},
        "global_frontiers": list(parent.get("global_frontiers", []))
                            + [row["id"] for row in new["residual_signatures"]],
        "aggregate_theorem": synthesis["aggregate_theorem"]["statement"],
        "authority": "kernel, exact, source, review, proposal, and open statuses remain separate",
    })
    target = dict(overlay); target.update({name: parent[name] + new[name] for name in COLLECTIONS})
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
        deltas[name] = {"path": f"atlas-deltas/theory227/atlas/{name}.jsonl",
                        "file_sha256": hashlib.sha256(raw).hexdigest(), "record_count": len(rows)}
    p = pins["pins"]
    manifest = {"format_version": 2, "parent_manifest": PARENT_ATLAS,
                "parent_manifest_sha256": p["atlas_manifest_sha256"],
                "parent_semantic_digest": p["atlas_target_digest"],
                "collections": collections, "deltas": deltas,
                "top_level_overlay": overlay, "target_semantic_digest": digest_value(target)}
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
    for path in sorted((ROOT / "halo-runs/theory227").glob("*.json")):
        packet = load(path)
        if not valid_digest(packet): raise PublicationError(f"invalid halo packet {path}")
        rows.append({"path": str(path.relative_to(ROOT)), "schema": packet["schema"],
                     "digest": packet["digest"], "sha256": file_digest(path)})
    if len(rows) != 28: raise PublicationError(f"expected 28 halo packets, found {len(rows)}")
    return seal({"schema": "Theory227-halo-delta-manifest-v1", "campaign": "Theory227",
                 "parent_manifest": "halo-deltas/theory226/manifest.json",
                 "parent_manifest_sha256": file_digest("halo-deltas/theory226/manifest.json"),
                 "run_manifest": "halo-runs/theory227/run-manifest.json", "packets": rows,
                 "packet_count": len(rows), "raw_agent_transport_logs_retained": False,
                 "automatic_promotions": 0})


def install(outputs):
    for path, data in outputs.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        if path.exists() and path.read_bytes() != data:
            raise PublicationError(f"immutable output differs: {path.relative_to(ROOT)}")
        if not path.exists(): path.write_bytes(data)


def build(write=False):
    synthesis = load("theory227-synthesis.json")
    ranking = seal({"schema": "Theory227-successor-ranking-v1", "parent": synthesis["digest"],
                    "candidates": synthesis["successor_ranking"],
                    "primary_recommendation": synthesis["successor_ranking"][0]["frontier"],
                    "governing_rule": "freeze evidence, not ontology", "automatic_promotions": 0})
    pins, complete, halo = parent_pins(), completeness(), halo_manifest()
    checker_panel, checker = build_checkers(False)
    replay = load("theory227-deterministic-replay.json")
    lean = load("theory227-lean-build-receipt.json")
    assurance = seal({
        "schema": "Theory227-publication-assurance-v1",
        "checker_digest": checker["digest"], "replay_digest": replay["digest"],
        "Lean_digest": lean["digest"], "review_digest": load("theory227-review.json")["digest"],
        "checks": {"checker_green": checker_panel["failures"] == 0,
                   "replay_green": load("theory227-replay-computation-panel.json")["failures"] == 0,
                   "Lean_green": valid_digest(lean) and not lean["unexpected_axioms"],
                   "review_green": load("theory227-review-computation-panel.json")["failures"] == 0},
        "historical_work_replays": 0, "automatic_promotions": 0,
    })
    _gp, grammar_rows, grammar_raw, grammar_manifest = grammar_bundle(pins)
    atlas_parent, atlas_new, atlas_target, atlas_raw, atlas_manifest = atlas_bundle(synthesis, ranking, pins)
    validate_atlas(atlas_parent, atlas_new, atlas_target)
    benchmark_residuals = sum(row["id"].startswith("T227-RESIDUAL-BENCHMARK-")
                              for row in atlas_new["residual_signatures"])
    checks = {
        "parent_pins_valid": valid_digest(pins),
        "campaign_complete": complete["receipt_count"] == 640 and complete["phase_count"] == 20,
        "assurance_green": all(assurance["checks"].values()),
        "twenty_one_executable_schemas": sum(row["semantic_executable"] for row in grammar_rows) == len(SCHEMAS) == 21,
        "eighteen_typed_coordinates": sum(row.get("lineage") == "theory227-coordinate" for row in atlas_new["nodes"]) == 18,
        "eight_cross_chart_cells": len(atlas_new["higher_cells"]) == 8,
        "fifteen_benchmark_residuals": benchmark_residuals == 15,
        "twenty_eight_halo_packets": halo["packet_count"] == 28,
        "fifteen_candidates_adjudicated": len(load("theory227-adjudication.json")["candidate_adjudications"]) == 15,
        "fifteen_hard_obligations_open": synthesis["benchmark_state"]["hard_obligations"] == 15
            and not synthesis["benchmark_state"]["hard_discharges"],
        "five_successors_retained": len(ranking["candidates"]) == 5,
        "zero_replays_and_promotions": complete["historical_work_replays"] == complete["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory227-publication-panel-v1", "theory": 227,
        "parent_pins_digest": pins["digest"], "completeness_digest": complete["digest"],
        "assurance_digest": assurance["digest"], "ranking_digest": ranking["digest"],
        "halo_manifest_digest": halo["digest"], "grammar_target_digest": grammar_manifest["target_digest"],
        "atlas_target_digest": atlas_manifest["target_semantic_digest"],
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    if panel["failures"]: raise PublicationError(f"publication checks failed: {checks}")
    counts = atlas_manifest["top_level_overlay"]["global_counts"]
    discovery_lines = "\n".join(f"- {row}" for row in synthesis["discovery_summary"])
    successor_lines = "\n".join(f"{row['rank']}. **{row['frontier']}** — {row['aim']}."
                                  for row in ranking["candidates"])
    document = f"""# Theory 227: Full-Orbit Receivers and Guarded Globalization

{synthesis['aggregate_theorem']['statement']}

## Main discoveries

{discovery_lines}

## Recurrent benchmark halo

Independent blind and conditioned roles sharpened all four standing benchmarks. Exactly two
structural attacks were run. All 15 hard obligations remain open; automatic promotions are zero.

## Global relation atlas

The reconstructed atlas contains {counts['nodes']} nodes, {counts['edges']} edges,
{counts['higher_cells']} higher cells, {counts['proof_routes']} proof routes, and
{counts['residual_signatures']} residual signatures. Chain correspondences remain distinct from
cellular maps, algebraic descent from solid descent, and bounded completion from source licensing.

## Successor frontier

{successor_lines}

## Closure

The 640-work ledger, 20 phase panels, 28 halo packets, selective Lean export, deterministic
replay, independent exactness/provenance reviews, grammar reconstruction, and atlas reconstruction
pass. No source-native harmonic receiver, measurable rigidity theorem, complete planar
presentation, higher-codimension Hodge theorem, or solid/perfectoid descent theorem is claimed.
"""
    outputs = {
        ROOT / "theory227-parent-pins.json": json_bytes(pins),
        ROOT / "theory227-campaign-completeness.json": json_bytes(complete),
        ROOT / "theory227-publication-assurance.json": json_bytes(assurance),
        ROOT / "theory227-successor-ranking.json": json_bytes(ranking),
        ROOT / "theory227-closure-panel.json": json_bytes(panel),
        ROOT / "theory-227.md": document.encode(),
        DIRECTORY / "grammar.jsonl": grammar_raw,
        DIRECTORY / "grammar-manifest.json": json_bytes(grammar_manifest),
        ATLAS_DIRECTORY / "manifest.json": json_bytes(atlas_manifest),
        HALO_DIRECTORY / "manifest.json": json_bytes(halo),
    }
    for name, raw in atlas_raw.items(): outputs[ATLAS_DIRECTORY / f"{name}.jsonl"] = raw
    if write:
        install(outputs)
        if digest_value(reconstruct_grammar("atlas-deltas/theory227/grammar-manifest.json")) != grammar_manifest["target_digest"]:
            raise PublicationError("installed grammar reconstruction failed")
        if digest_value(fast_materialize("atlas-deltas/theory227/atlas/manifest.json")) != atlas_manifest["target_semantic_digest"]:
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
