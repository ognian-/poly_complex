#!/usr/bin/env python3
"""Publish and reconstruct the append-only Theory225 grammar, atlas, and halo."""
from __future__ import annotations

import argparse
import hashlib
import json
import re
from pathlib import Path

from atlas_delta_adapter import canonical as atlas_canonical, digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory225_campaign import PHASE_NAMES, PHASES
from theory225_checkers import build as build_checkers
from theory225_common import (FIRST_WORK, LAST_WORK, ROOT, canonical, file_digest,
                              finalize_panel, load, safe, seal, valid_digest)


PARENT_GRAMMAR = "atlas-deltas/theory224/grammar-manifest.json"
PARENT_ATLAS = "atlas-deltas/theory224/atlas/manifest.json"
DIRECTORY = ROOT / "atlas-deltas/theory225"
ATLAS_DIRECTORY = DIRECTORY / "atlas"
HALO_DIRECTORY = ROOT / "halo-deltas/theory225"
COLLECTIONS = ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")
MODULE_PATHS = (
    "env-lean/EnvLean/MetricShape225.lean",
    "env-lean/EnvLean/HarmonicReceiver225.lean",
    "env-lean/EnvLean/CoxeterBuilding225.lean",
    "env-lean/EnvLean/HaloAuthority225.lean",
    "env-lean/EnvLean/Theory225Kernel.lean",
)
GUARDS = (
    "carrier, coefficient, and receiver retained",
    "degree, slot, root, shade, and orientation retained",
    "parameter chamber, path, and choice data retained",
    "occurrence, action, stabilizer, and multiplicity retained",
    "residual family and native-realization debt retained",
    "source and target residual languages separated",
    "authority and boundedness retained",
    "search proposes only",
)
SCHEMAS = (
    ("BuildCanonicalMetricConnection", 2, "MetricConnection", "metric", "all-degree-exact"),
    ("ComputeCupShape", 3, "AddressedShapePacket", "metric", "all-degree-exact"),
    ("TestSimultaneousParallelism", 2, "SimultaneousParallelismVerdict", "metric", "all-chamber-negative"),
    ("BuildChosenSlotHilbertSystem", 3, "HilbertDirectSystem", "metric", "conditional-exact"),
    ("BuildOccurrenceComplex", 2, "OccurrenceChainComplex", "harmonic", "bounded-exact"),
    ("BuildRelationHodgeReceiver", 2, "RelationHodgeReceiver", "harmonic", "bounded-exact"),
    ("FactorMomentResidual", 2, "HarmonicMomentComparison", "harmonic", "bounded-exact"),
    ("BuildReverseLeakageCone", 2, "ReverseLeakageCone", "harmonic", "bounded-exact"),
    ("FactorCoxeterDiagonal", 2, "AllTypeCoxeterFactorTheorem", "coxeter", "source-scoped-exact"),
    ("BuildStabilizerTransfer", 3, "StabilizerNormalizedChainComparison", "coxeter", "bounded-exact"),
    ("DecomposeBuildingResidual", 2, "BuildingResidualPacket", "coxeter", "graph-exact"),
    ("AuditNativeLocalDiamonds", 2, "LocalDiamondAudit", "planar_local", "bounded-exact"),
    ("ConsumeBoundedSourceMethod", 2, "SourceMethodReceipt", "literature", "source-scoped"),
    ("RegisterBenchmarkClientV3", 1, "StableBenchmarkClient", "halo_registry", "protocol"),
    ("RunBlindSentinel", 2, "BlindSentinelPacket", "halo_live", "proposal-only"),
    ("RunConditionedSentinel", 3, "ConditionedSentinelPacket", "halo_live", "proposal-only"),
    ("TriggerBoundedDeepAttack", 2, "DeepAttackPacket", "halo_live", "bounded-exact"),
    ("AntiUnifyReceiverResidual", 2, "ReceiverIndexedResidualPattern", "engine", "checked-proposal"),
    ("ResynthesizeAffectedCharts", 2, "AffectedChartReceipt", "engine", "content-addressed"),
    ("EmitThreeAutomataEvent", 2, "ThreeAutomataEvent", "engine", "checked-event"),
    ("SearchMetricHarmonicBridge", 2, "ParetoPortfolio", "search", "proposal-only"),
    ("SearchCoxeterBuildingBridge", 2, "ParetoPortfolio", "search", "proposal-only"),
    ("AdjudicateRecurrentHalo", 1, "HaloAdjudication", "adjudication", "manual-scoped"),
    ("ReviewPublicationScope", 1, "PublicationVerdict", "review", "manual-scoped"),
    ("RecurBenchmarkHalo", 2, "RecurrentHaloDelta", "halo_live", "protocol"),
)


class PublicationError(RuntimeError):
    pass


def json_bytes(value):
    return (json.dumps(value, sort_keys=True, indent=2, ensure_ascii=True) + "\n").encode()


def expected(work):
    path = ROOT / f"work-{work}.md"
    matches = re.findall(r"\((evidence/[^)]+\.json)\)", path.read_text())
    if not matches or not (ROOT / matches[-1]).exists():
        raise PublicationError(f"missing Work/evidence address {work}")
    return matches[-1]


def phase_bounds():
    for index, name in enumerate(PHASE_NAMES):
        first = FIRST_WORK + 32 * index
        yield name, first, first + 31


def completeness():
    panels, receipts = [], []
    for name, first, last in phase_bounds():
        path = f"theory225-{name}-phase-panel.json"
        panel = load(path)
        if not valid_digest(panel) or panel["failures"]:
            raise PublicationError(f"invalid phase panel {path}")
        panels.append({"phase": name, "path": path, "digest": panel["digest"],
                       "sha256": file_digest(path), "works": [first, last]})
        for work in range(first, last + 1):
            evidence = expected(work)
            receipt = load(evidence)
            if receipt.get("work") != work or receipt.get("phase") != name:
                raise PublicationError(f"receipt mismatch {work}")
            if receipt.get("panel_digest") != panel["digest"] or not all(
                    receipt["phase_checks"].values()):
                raise PublicationError(f"failed receipt {work}")
            receipts.append({"work": work, "evidence": evidence,
                             "sha256": file_digest(evidence), "document": receipt["document"]})
    return seal({
        "schema": "Theory225-campaign-completeness-v1", "phase_panels": panels,
        "receipts": receipts, "phase_count": len(panels), "receipt_count": len(receipts),
        "work_range": [FIRST_WORK, LAST_WORK], "historical_work_replays": 0,
        "historical_artifact_backtests": 0, "automatic_promotions": 0,
    })


def parent_pins():
    return seal({"schema": "Theory225-parent-pins-v1", "pins": {
        "grammar_manifest_sha256": file_digest(PARENT_GRAMMAR),
        "grammar_target_digest": digest_value(reconstruct_grammar(PARENT_GRAMMAR)),
        "atlas_manifest_sha256": file_digest(PARENT_ATLAS),
        "atlas_target_digest": digest_value(fast_materialize(PARENT_ATLAS)),
        "Theory224_closure_sha256": file_digest("theory224-closure-panel.json"),
        "Theory224_closure_digest": load("theory224-closure-panel.json")["digest"],
        "campaign_contract_sha256": file_digest("theory225-campaign-contract.json"),
        "campaign_contract_digest": load("theory225-campaign-contract.json")["digest"],
        "frozen_benchmark_v2_sha256": file_digest("benchmark-clients/manifest-v2.json"),
        "frozen_benchmark_v2_digest": load("benchmark-clients/manifest-v2.json")["digest"],
    }})


def assurance():
    panel, result = build_checkers(False)
    lean, replay = load("theory225-lean-build-receipt.json"), load("theory225-deterministic-replay.json")
    checks = {
        "checker_panel_reconstructed": canonical(panel) == canonical(
            load("theory225-checkers-computation-panel.json")),
        "checker_result_reconstructed": canonical(result) == canonical(load("theory225-checkers.json")),
        "lean_receipt_valid": valid_digest(lean), "deterministic_replay_valid": valid_digest(replay),
        "fifty_eight_replay_checks": len(replay["checks"]) == 58 and all(replay["checks"].values()),
        "five_source_hashes_current": len(lean["sources"]) == 5 and all(
            row["sha256"] == file_digest(row["path"]) for row in lean["sources"]),
        "one_hundred_eighty_one_declarations": lean["declaration_count"] == 181,
        "no_unexpected_axioms": not lean["unexpected_axioms"],
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    if not all(checks.values()):
        raise PublicationError(f"assurance mismatch: {checks}")
    return seal({
        "schema": "Theory225-publication-assurance-v1", "checks": checks,
        "checker_digest": result["digest"], "Lean_digest": lean["digest"],
        "replay_digest": replay["digest"],
        "authority": "selective kernel export, deterministic replay, source pins, and independent role review",
        "historical_work_replays": 0, "automatic_promotions": 0,
    }), lean


def ranking_packet(synthesis):
    return seal({
        "schema": "Theory225-successor-ranking-v1", "parent": synthesis["digest"],
        "candidates": synthesis["successor_ranking"],
        "primary_recommendation": synthesis["successor_ranking"][0]["frontier"],
        "governing_rule": "freeze evidence, not ontology", "automatic_promotions": 0,
    })


def grammar_bundle(pins):
    parent, rows = reconstruct_grammar(PARENT_GRAMMAR), []
    for name, first, last in phase_bounds():
        for work in range(first, last + 1):
            rows.append({
                "name": f"Theory225Work{work}", "arity": 1,
                "input_sorts": ["ScopedEvidence"], "output_sort": "ClaimReceipt",
                "guards": list(GUARDS), "lane": "theory225-receipt", "status": "receipt-address",
                "semantic_executable": False, "executor": None,
                "residual": "receipt is not itself a proof", "evidence": expected(work), "work": work,
            })
        rows.append({
            "name": "Theory225Phase" + name.title().replace("_", ""), "arity": 1,
            "input_sorts": ["TypedClaimFamily"], "output_sort": "ValidatedPhasePacket",
            "guards": list(GUARDS), "lane": "theory225-phase", "status": "panel-backed",
            "semantic_executable": False, "executor": None,
            "residual": "authority remains claim-local", "evidence": expected(last), "work": last,
        })
    for name, arity, output, module, status in SCHEMAS:
        rows.append({
            "name": "T225" + name, "arity": arity,
            "input_sorts": ["TypedPacket"] * arity, "output_sort": output,
            "guards": list(GUARDS), "lane": "theory225-construction-schema", "status": status,
            "semantic_executable": True, "executor": f"apoly/theory225_{module}.py",
            "residual": "manual theorem promotion required", "evidence": "theory225-synthesis.json",
            "work": LAST_WORK,
        })
    for index, row in enumerate(rows, 1):
        row["id"] = f"P{len(parent) + index}"
    raw = "".join(atlas_canonical({"ordinal": len(parent) + index, "payload": row}) + "\n"
                  for index, row in enumerate(rows)).encode("ascii")
    p = pins["pins"]
    manifest = {
        "format_version": 2, "kind": "grammar-delta", "parent_manifest": PARENT_GRAMMAR,
        "parent_manifest_sha256": p["grammar_manifest_sha256"], "parent_length": len(parent),
        "parent_target_digest": p["grammar_target_digest"],
        "delta_path": "atlas-deltas/theory225/grammar.jsonl",
        "delta_sha256": hashlib.sha256(raw).hexdigest(), "delta_length": len(rows),
        "target_length": len(parent) + len(rows), "target_digest": digest_value(parent + rows),
    }
    return parent, rows, raw, manifest


def fibre(**updates):
    return {
        "carrier": "typed-complex", "coefficient": "retained", "grading": "retained",
        "orientation": "retained", "shape": "retained", "residual_family": "retained",
        "occurrence": "retained", "native_debt": "retained", "authority": "scoped",
        "registry_version": "Theory225-v1", **updates,
    }


def client_node(slug, name, status):
    return {
        "id": "t225-client-" + slug, "name": name, "rank": 7,
        "lineage": "theory225-client", "status": status,
        "carrier": f"theory225-{slug}.json", "fiber": fibre(receiver=slug, authority=status),
    }


def atlas_additions(lean, synthesis, ranking):
    out = {name: [] for name in COLLECTIONS}
    nodes, edges, cells, routes, residuals = (out[name] for name in COLLECTIONS)
    nodes.append({
        "id": "t225-theory", "name": "Theory225 metric shape, relation harmonics, Coxeter transfer, and recurrent halo",
        "rank": 141, "lineage": "theory225", "status": "exact-formal-source-manual-open-separated",
        "carrier": "metric fibres, harmonic relations, finite Coxeter intervals, local planar laws, recurrent sentinels",
        "features": ["all-degree metric shape", "relation-Hodge leakage", "stabilizer localization",
                     "bounded planar nonconfluence", "blind-conditioned benchmark recurrence"],
        "fiber": fibre(receiver="campaign-synthesis"),
    })
    edges.append({
        "id": "t225-e-parent", "source": "t224-theory", "target": "t225-theory",
        "kind": "metric-harmonic-Coxeter-recurrent-halo-extension", "strength": "append-only",
        "lossy": False, "open_frontier": True, "reflects": True, "guards": list(GUARDS),
        "evidence": expected(LAST_WORK),
    })
    for name, _first, last in phase_bounds():
        node = "t225-phase-" + name
        nodes.append({
            "id": node, "name": f"Theory225 {name}", "rank": 10,
            "lineage": "theory225-phase", "status": "panel-backed",
            "carrier": f"theory225-{name}-phase-panel.json",
            "fiber": fibre(receiver="validated-phase"),
        })
        edges.append({
            "id": "t225-e-phase-" + name, "source": node, "target": "t225-theory",
            "kind": "phase-to-synthesis", "strength": "validated", "lossy": False,
            "open_frontier": False, "reflects": True, "guards": list(GUARDS),
            "evidence": expected(last),
        })
    clients = (
        ("metric", "Varying-Gram metric and shape geometry", "all-degree-mixed-exact"),
        ("harmonic", "Occurrence and relation-Hodge receiver", "bounded-exact"),
        ("coxeter", "Finite-real-Coxeter and building transfer", "mixed-exact-source-scoped"),
        ("planar-local", "Bounded licensed planar local system", "bounded-exact-negative"),
        ("literature", "Bounded source-method consumption", "source-scoped"),
        ("halo-registry", "Append-only v3 benchmark registry", "protocol"),
        ("halo-live", "Fresh blind-conditioned recurrent halo", "manual-proposal"),
        ("search", "Metric-harmonic-Coxeter construction search", "proposal-only"),
        ("engine", "Incremental three-automata engine", "checked-proposal"),
        ("adjudication", "Manual candidate adjudication", "manual-scoped"),
        ("review", "Independent attacker and skeptic review", "manual-scoped"),
        ("synthesis", "Theory225 guarded synthesis", "mixed-authority"),
    )
    for slug, name, status in clients:
        nodes.append(client_node(slug, name, status))
        edges.append({
            "id": "t225-e-client-" + slug, "source": "t225-client-" + slug,
            "target": "t225-theory", "kind": "client-in-campaign", "strength": status,
            "lossy": False, "open_frontier": True, "reflects": True,
            "guards": list(GUARDS), "evidence": f"theory225-{slug}.json",
        })
    manifest = load("benchmark-clients/manifest.json")
    for index, entry in enumerate(manifest["clients"], 1):
        spec, slug = load(entry["path"]), safe(entry["client_id"])
        node = "t225-benchmark-" + slug
        nodes.append({
            "id": node, "name": entry["client_id"], "rank": 5,
            "lineage": "theory225-benchmark", "status": "stable-hard-state-open",
            "carrier": entry["path"], "features": [item["id"] for item in spec["hard_obligations"]],
            "fiber": fibre(receiver="benchmark-halo", authority="standing-client-v3"),
        })
        edges.append({
            "id": f"t225-e-benchmark-{index}", "source": node,
            "target": "t225-client-halo-registry", "kind": "stable-client-in-halo",
            "strength": "append-only-v3", "lossy": False, "open_frontier": True,
            "reflects": True, "guards": list(GUARDS), "evidence": entry["path"],
        })
        for obligation in spec["hard_obligations"]:
            residuals.append({
                "id": "T225-RESIDUAL-BENCHMARK-" + obligation["id"], "carrier": node,
                "observer": "benchmark native debt", "kernel": obligation["statement"],
                "zero_means": obligation["discharge_test"], "status": "open", "guards": list(GUARDS),
                "fiber": fibre(authority="standing-hard-obligation",
                               expected_type=obligation["expected_type"]),
            })
    metric, harmonic = load("theory225-metric.json"), load("theory225-harmonic.json")
    coxeter, planar = load("theory225-coxeter.json"), load("theory225-planar-local.json")
    halo, search = load("theory225-halo-live.json"), load("theory225-search.json")
    coords = (
        ("CupShapeRanks", [0, 1, 3, 12], "metric", "bounded-exact"),
        ("CupLineCorrelation", "1/x", "metric", "all-degree-exact"),
        ("SimultaneousSlotSystemRanks", [10, 11], "metric", "symbolic-exact"),
        ("PinchingExcess", "2(x+2)/(x(x-1)(x+1))", "metric", "symbolic-exact"),
        ("RelationHarmonicDimensions", [6, 51], "harmonic", "bounded-exact"),
        ("RelationLaplacianRanks", [6, 4], "harmonic", "bounded-exact"),
        ("ReverseLeakageProfile", [37, 14, 5], "harmonic", "bounded-exact"),
        ("CrossSlotDifferenceRanks", harmonic["compressed_common_arrows"]["cross_slot_difference_ranks_from_slot_zero"], "harmonic", "bounded-exact"),
        ("B2ConeHomology", ["C4", "Z", "0", "0"], "coxeter", "integral-exact"),
        ("BuildingRelativeRanks", [[row["q"], row["relative_apartment_rank"]] for row in coxeter["thick_building_residual"]["finite_rows"]], "coxeter", "graph-exact"),
        ("PlanarLocalProfile", [planar["baseline"][key] for key in ("reachable_configurations", "oriented_relation_edges", "critical_two_choice_pairs", "joinable_critical_pairs", "unjoinable_critical_pairs")], "planar-local", "bounded-exact"),
        ("SearchPortfolioProfile", [search["rule_count"], len(search["pilots"]), len(search["masked_recovery"])], "search", "checked-proposal"),
        ("HaloStateProfile", [halo["hard_obligations"], len(halo["hard_discharges"]), len(halo["soft_advances"])], "halo-live", "manual-scoped"),
        ("LeanDeclarationCount", lean["declaration_count"], "formal", "kernel-checked"),
    )
    for name, values, client, authority in coords:
        evidence = f"theory225-{client}.json" if client != "formal" else "theory225-lean-build-receipt.json"
        node = "t225-coordinate-" + safe(name)
        nodes.append({
            "id": node, "name": name, "rank": 1, "lineage": "theory225-coordinate",
            "status": authority, "carrier": evidence, "features": [values],
            "fiber": fibre(receiver="typed-coordinate", authority=authority, values=values),
        })
        edges.append({
            "id": "t225-e-coordinate-" + safe(name), "source": node, "target": "t225-theory",
            "kind": "coordinate-in-registry", "strength": "typed-addressed", "lossy": False,
            "open_frontier": False, "reflects": True, "guards": list(GUARDS), "evidence": evidence,
        })
    for relative in MODULE_PATHS:
        slug, module = Path(relative).stem.lower(), "EnvLean." + Path(relative).stem
        node = "t225-formal-" + slug
        count = sum(row["module"] == module for row in lean["declarations"])
        nodes.append({
            "id": node, "name": module, "rank": 2, "lineage": "theory225-formal",
            "status": "kernel-checked", "carrier": relative,
            "features": [f"{count} exported declarations"],
            "fiber": fibre(receiver="Lean-kernel", authority="kernel-checked",
                           source_sha256=file_digest(relative)),
        })
        edges.append({
            "id": "t225-e-formal-" + slug, "source": node, "target": "t225-theory",
            "kind": "formal-module-of-campaign", "strength": "kernel-checked-build", "lossy": False,
            "open_frontier": False, "reflects": True, "guards": list(GUARDS),
            "evidence": "theory225-lean-build-receipt.json",
        })
    cell_rows = (
        ("metric", "varying-Gram metric connection", ["t225-client-metric"]),
        ("shape", "normal cup-shape and multislot obstruction", ["t225-cell-metric"]),
        ("harmonic", "relation-Hodge receiver", ["t225-client-harmonic"]),
        ("leakage", "native reverse-leakage cone", ["t225-cell-harmonic"]),
        ("coxeter", "parabolic Coxeter factor family", ["t225-client-coxeter"]),
        ("stabilizer", "localized stabilizer transfer", ["t225-cell-coxeter"]),
        ("building", "apartment and thickness residual", ["t225-cell-stabilizer"]),
        ("planar", "bounded local critical-pair system", ["t225-client-planar-local"]),
        ("registry", "append-only recurrent benchmark registry", ["t225-client-halo-registry"]),
        ("halo", "blind-conditioned fresh sentinel complex", ["t225-client-halo-live", "t225-cell-registry"]),
        ("engine", "incremental search and three automata", ["t225-client-engine", "t225-client-search"]),
        ("unified", "Theory225 guarded synthesis", ["t225-cell-shape", "t225-cell-leakage", "t225-cell-building", "t225-cell-planar", "t225-cell-halo", "t225-cell-engine"]),
    )
    for index, (slug, name, incidence) in enumerate(cell_rows):
        cells.append({
            "id": "t225-cell-" + slug, "name": name, "rank": 16 + min(index, 8),
            "status": "guarded-cross-chart", "incidence": incidence,
            "fiber": fibre(receiver=slug, authority="mixed-guarded"),
        })
    for name, _arity, output, module, status in SCHEMAS:
        routes.append({
            "id": "T225-SCHEMA-" + safe(name).upper(), "role": "construction-schema",
            "status": status, "evidence": f"apoly/theory225_{module}.py",
            "route": [name, output], "authority": status,
            "residual": "manual theorem promotion required",
        })
    adjudication = load("theory225-adjudication.json")
    for index, row in enumerate(adjudication["adjudications"], 1):
        routes.append({
            "id": f"T225-ADJ-{index:03d}", "role": "manual-adjudication",
            "status": row["conclusion_class"], "evidence": "theory225-adjudication.json",
            "route": [row["candidate_id"]] + [item["path"] for item in row["checker_references"]],
            "authority": row["authority_after"], "residual": row["unresolved_obligations"],
        })
    for client, packet in halo["sentinel_deltas"].items():
        routes.append({
            "id": "T225-HALO-" + safe(client).upper(), "role": "recurrent-benchmark-halo",
            "status": "hard-state-unchanged", "evidence": packet["path"],
            "route": [client, "blind sentinel", "conditioned sentinel", "manual adjudication"],
            "authority": "proposal/manual-scoped", "residual": "named benchmark obligations remain open",
        })
    for row in ranking["candidates"]:
        routes.append({
            "id": f"T225-SUCCESSOR-{row['rank']:02d}", "role": "ranked-manual-successor",
            "status": "open", "evidence": "theory225-successor-ranking.json",
            "route": [row["frontier"]], "authority": "manual synthesis", "residual": row["aim"],
        })
        residuals.append({
            "id": f"T225-RESIDUAL-SUCCESSOR-{row['rank']:02d}", "carrier": "t225-theory",
            "observer": "construction/native debt", "kernel": row["frontier"],
            "zero_means": row["aim"] + " is discharged", "status": "open",
            "guards": list(GUARDS), "fiber": fibre(authority="proposal"),
        })
    residuals.extend((
        {"id": "T225-RESIDUAL-MULTISLOT", "carrier": "t225-theory",
         "observer": "metric-compatible parallelism", "kernel": "coefficient rank 10, augmented rank 11",
         "zero_means": "a slot-mixing metric connection absorbs the 1/x correlation defect",
         "status": "open", "guards": list(GUARDS), "fiber": fibre(authority="symbolic-exact")},
        {"id": "T225-RESIDUAL-REVERSE-LEAKAGE", "carrier": "t225-theory",
         "observer": "native harmonic restriction", "kernel": "stack rank 37; cone homology (14,5)",
         "zero_means": "one same-carrier native projection cancels all addressed leakage",
         "status": "open", "guards": list(GUARDS), "fiber": fibre(authority="bounded-exact")},
        {"id": "T225-RESIDUAL-ISOTROPY", "carrier": "t225-theory",
         "observer": "integral stabilizer transfer", "kernel": "H0=C4 and fixed-point obstruction",
         "zero_means": "an integral native equivariant realization is constructed",
         "status": "open", "guards": list(GUARDS), "fiber": fibre(authority="bounded-exact")},
        {"id": "T225-RESIDUAL-THICKNESS", "carrier": "t225-theory",
         "observer": "building relative homology", "kernel": "relative rank q^4-1",
         "zero_means": "normalizer-equivariant panels and local groups globalize the apartment",
         "status": "open", "guards": list(GUARDS), "fiber": fibre(authority="graph-exact")},
        {"id": "T225-RESIDUAL-LOCAL-CONFLUENCE", "carrier": "t225-theory",
         "observer": "licensed local rewrite system", "kernel": "58 unjoinable critical pairs",
         "zero_means": "licensed relations form a checked complete bounded presentation",
         "status": "open", "guards": list(GUARDS), "fiber": fibre(authority="bounded-exact")},
        {"id": "T225-RESIDUAL-PROVENANCE", "carrier": "t225-theory",
         "observer": "halo execution provenance", "kernel": "raw agent transport logs not retained",
         "zero_means": "future infrastructure preserves raw chronological role transport",
         "status": "open", "guards": list(GUARDS), "fiber": fibre(authority="protocol-limit")},
    ))
    return out


def atlas_bundle(lean, synthesis, ranking, pins):
    parent = fast_materialize(PARENT_ATLAS)
    new = atlas_additions(lean, synthesis, ranking)
    overlay = {key: value for key, value in parent.items() if key not in new}
    overlay.update({
        "format_version": 2,
        "identifier": "Coh_poly/Theory225-metric-harmonic-Coxeter-recurrent-halo-atlas/v1",
        "work": LAST_WORK, "parent": PARENT_ATLAS,
        "grammar": "atlas-deltas/theory225/grammar-manifest.json",
        "halo": "halo-deltas/theory225/manifest.json",
        "global_counts": {name: len(parent[name]) + len(new[name]) for name in COLLECTIONS},
        "new_counts": {name: len(new[name]) for name in COLLECTIONS},
        "global_frontiers": list(parent.get("global_frontiers", []))
                            + [row["id"] for row in new["residual_signatures"]],
        "aggregate_theorem": synthesis["aggregate_theorem"],
        "authority": "kernel, exact, bounded, source-scoped, conditional, manual, proposal, and open remain separate",
    })
    target = dict(overlay)
    target.update({name: parent[name] + new[name] for name in COLLECTIONS})
    raws, collections, deltas = {}, {}, {}
    for name in COLLECTIONS:
        start, rows = len(parent[name]), new[name]
        raw = "".join(atlas_canonical({"collection": name, "ordinal": start + index, "payload": row}) + "\n"
                      for index, row in enumerate(rows)).encode("ascii")
        raws[name] = raw
        collections[name] = {
            "parent_length": start, "delta_length": len(rows), "target_length": start + len(rows),
            "target_collection_digest": digest_value(parent[name] + rows),
        }
        deltas[name] = {
            "path": f"atlas-deltas/theory225/atlas/{name}.jsonl",
            "file_sha256": hashlib.sha256(raw).hexdigest(), "record_count": len(rows),
        }
    p = pins["pins"]
    manifest = {
        "format_version": 2, "parent_manifest": PARENT_ATLAS,
        "parent_manifest_sha256": p["atlas_manifest_sha256"],
        "parent_semantic_digest": p["atlas_target_digest"], "collections": collections,
        "deltas": deltas, "top_level_overlay": overlay,
        "target_semantic_digest": digest_value(target),
    }
    return parent, new, target, raws, manifest


def halo_manifest():
    rows = []
    for path in sorted((ROOT / "halo-runs/theory225").glob("*.json")):
        packet = load(path)
        if not valid_digest(packet):
            raise PublicationError(f"invalid halo packet digest: {path}")
        rows.append({"path": str(path.relative_to(ROOT)), "schema": packet["schema"],
                     "digest": packet["digest"], "sha256": file_digest(path)})
    if len(rows) != 28:
        raise PublicationError(f"expected 28 halo packets, found {len(rows)}")
    return seal({
        "schema": "Theory225-halo-delta-manifest-v1", "campaign": "Theory225",
        "run_manifest": "halo-runs/theory225/run-manifest.json", "packets": rows,
        "packet_count": len(rows), "raw_agent_transport_logs_retained": False,
        "authority": "digest-chained integrator packets; not raw collaboration transcripts",
        "automatic_promotions": 0,
    })


def validate_atlas(parent, new, target):
    for name in COLLECTIONS:
        parent_ids = {row["id"] for row in parent[name]}
        ids = [row["id"] for row in new[name]]
        if len(ids) != len(set(ids)) or parent_ids.intersection(ids):
            raise PublicationError(f"atlas ID collision: {name}")
    node_ids = {row["id"] for row in target["nodes"]}
    relation_ids = node_ids | {row["id"] for row in target["edges"]} | {
        row["id"] for row in target["higher_cells"]}
    if any(row["source"] not in node_ids or row["target"] not in node_ids for row in new["edges"]):
        raise PublicationError("dangling atlas edge")
    if any(item not in relation_ids for row in new["higher_cells"] for item in row["incidence"]):
        raise PublicationError("dangling higher incidence")
    if any(row["carrier"] not in node_ids for row in new["residual_signatures"]):
        raise PublicationError("dangling residual carrier")
    if target["global_counts"] != {name: len(target[name]) for name in COLLECTIONS}:
        raise PublicationError("atlas count mismatch")


def install(outputs):
    for path, data in outputs.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        if path.exists() and path.read_bytes() != data:
            raise PublicationError(f"immutable output differs: {path.relative_to(ROOT)}")
        if not path.exists():
            path.write_bytes(data)


def synthesis_document(panel, synthesis, ranking, atlas_manifest):
    results = "\n".join(
        f"{index}. **{row['name']}** — {row['statement']} ({row['authority']})."
        for index, row in enumerate(synthesis["mathematical_results"], 1))
    engine = "\n".join(f"- {row}." for row in synthesis["engine_results"])
    successors = "\n".join(
        f"{row['rank']}. **{row['frontier']}** — {row['aim']}." for row in ranking["candidates"])
    counts, benchmark = atlas_manifest["top_level_overlay"]["global_counts"], synthesis["benchmark_state"]
    return f"""# Theory 225: Metric Shape, Relation Harmonics, Coxeter Transfer, and Recurrent Halos

Theory225 is the first full campaign under the recurrent benchmark-halo protocol. It develops the
metric, harmonic, Coxeter/building, and bounded planar frontiers while keeping exact statements,
source premises, native-realization debts, and search proposals separate. The governing rule is
**freeze evidence, not ontology**.

## Aggregate theorem

{synthesis['aggregate_theorem']}

## Mathematical results

{results}

## Search and recurrent halo

{engine}

The four fresh blind/conditioned sentinels preserve all {benchmark['hard_obligations']} hard
obligations with {benchmark['hard_discharges']} discharges. Two bounded partial advances and two
informative no-ops sharpen the next typed inputs without changing benchmark truth state.

## Global atlas

The append-only atlas now contains {counts['nodes']} nodes, {counts['edges']} edges,
{counts['higher_cells']} higher cells, {counts['proof_routes']} proof routes, and
{counts['residual_signatures']} residual signatures. Metric shape, harmonic leakage, isotropy,
building thickness, local confluence, and benchmark debt remain heterogeneous searchable fibres.

## Successor frontier

{successors}

## Closure

Publication panel: `{panel['digest']}`. The 640-work ledger, 20 phase panels, 28 halo packets,
58 deterministic reconstruction checks, 181-declaration selective Lean export, independent role
review, grammar reconstruction, and atlas reconstruction pass. The Lean files are reusable algebraic
kernels, not formalizations of every matrix, analytic, source, or chronology claim. No classical
Hodge theorem, categorical Kähler conjecture, thick-building rigidity theorem, solid-perfectoid
comparison, complete planar presentation, or analytic completion is claimed.
"""


def build(write=False):
    synthesis = load("theory225-synthesis.json")
    pins, complete = parent_pins(), completeness()
    assurance_packet, lean = assurance()
    ranking, halo = ranking_packet(synthesis), halo_manifest()
    _parent_grammar, grammar_rows, grammar_raw, grammar_manifest = grammar_bundle(pins)
    atlas_parent, atlas_new, atlas_target, atlas_raw, atlas_manifest = atlas_bundle(
        lean, synthesis, ranking, pins)
    validate_atlas(atlas_parent, atlas_new, atlas_target)
    benchmark_count = sum(row["id"].startswith("T225-RESIDUAL-BENCHMARK-")
                          for row in atlas_new["residual_signatures"])
    checks = {
        "parent_pins_valid": valid_digest(pins),
        "frozen_v2_manifest_retained": pins["pins"]["frozen_benchmark_v2_digest"]
            == "55cee5737b3ace9a63b86493d5f5ffdee01cb906683b1d16f62bd73dd815491f",
        "campaign_complete": complete["receipt_count"] == 640 and complete["phase_count"] == 20,
        "formal_assurance": all(assurance_packet["checks"].values()),
        "twenty_five_executable_schemas": sum(row["semantic_executable"] for row in grammar_rows)
            == len(SCHEMAS) == 25,
        "fourteen_typed_coordinates": sum(row.get("lineage") == "theory225-coordinate"
            for row in atlas_new["nodes"]) == 14,
        "twelve_cross_chart_cells": len(atlas_new["higher_cells"]) == 12,
        "fifteen_benchmark_residuals": benchmark_count == 15,
        "twenty_eight_halo_packets": halo["packet_count"] == 28,
        "atlas_referential_integrity": True,
        "metric_obstruction_retained": load("theory225-metric.json")["simultaneous_slot_obstruction"]
            ["linear_systems"]["two_distinct_slots"]["augmented_rank"] == 11,
        "harmonic_leakage_retained": load("theory225-harmonic.json")["reverse_leakage_cone"]
            ["two_term_homology"] == [14, 5],
        "planar_nonconfluence_retained": load("theory225-planar-local.json")["baseline"]
            ["unjoinable_critical_pairs"] == 58,
        "fifteen_hard_obligations_open": synthesis["benchmark_state"]["hard_obligations"] == 15
            and synthesis["benchmark_state"]["hard_discharges"] == 0,
        "seven_successors_retained": len(ranking["candidates"]) == 7,
        "historical_work_replays_zero": complete["historical_work_replays"] == 0,
        "automatic_promotions_zero": complete["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory225-publication-panel-v1", "theory": 225,
        "parent_pins_digest": pins["digest"], "completeness_digest": complete["digest"],
        "assurance_digest": assurance_packet["digest"], "ranking_digest": ranking["digest"],
        "halo_manifest_digest": halo["digest"],
        "grammar_target_digest": grammar_manifest["target_digest"],
        "atlas_target_digest": atlas_manifest["target_semantic_digest"],
        "historical_work_replays": 0, "historical_artifact_backtests": 0,
        "automatic_promotions": 0,
    }, checks)
    if panel["failures"]:
        raise PublicationError(f"publication panel failed: {checks}")
    outputs = {
        ROOT / "theory225-parent-pins.json": json_bytes(pins),
        ROOT / "theory225-campaign-completeness.json": json_bytes(complete),
        ROOT / "theory225-publication-assurance.json": json_bytes(assurance_packet),
        ROOT / "theory225-successor-ranking.json": json_bytes(ranking),
        ROOT / "theory225-closure-panel.json": json_bytes(panel),
        ROOT / "theory-225.md": synthesis_document(panel, synthesis, ranking, atlas_manifest).encode(),
        DIRECTORY / "grammar.jsonl": grammar_raw,
        DIRECTORY / "grammar-manifest.json": json_bytes(grammar_manifest),
        ATLAS_DIRECTORY / "manifest.json": json_bytes(atlas_manifest),
        HALO_DIRECTORY / "manifest.json": json_bytes(halo),
    }
    for name, raw in atlas_raw.items():
        outputs[ATLAS_DIRECTORY / f"{name}.jsonl"] = raw
    if write:
        install(outputs)
        grammar = reconstruct_grammar("atlas-deltas/theory225/grammar-manifest.json")
        atlas = fast_materialize("atlas-deltas/theory225/atlas/manifest.json")
        if digest_value(grammar) != grammar_manifest["target_digest"]:
            raise PublicationError("installed grammar reconstruction failed")
        if digest_value(atlas) != atlas_manifest["target_semantic_digest"]:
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
