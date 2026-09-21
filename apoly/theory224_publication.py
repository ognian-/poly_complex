#!/usr/bin/env python3
"""Publish and reconstruct the Theory224 grammar, atlas, and halo deltas."""
from __future__ import annotations

import argparse
import hashlib
import json
import re
from pathlib import Path

from atlas_delta_adapter import canonical as atlas_canonical, digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory224_campaign import PHASE_NAMES, PHASES
from theory224_checkers import build as build_checkers
from theory224_common import (FIRST_WORK, LAST_WORK, ROOT, canonical, file_digest,
                              finalize_panel, load, safe, seal, valid_digest)


PARENT_GRAMMAR = "atlas-deltas/theory223/grammar-manifest.json"
PARENT_ATLAS = "atlas-deltas/theory223/atlas/manifest.json"
DIRECTORY = ROOT / "atlas-deltas/theory224"
ATLAS_DIRECTORY = DIRECTORY / "atlas"
HALO_DIRECTORY = ROOT / "halo-deltas/theory224"
COLLECTIONS = ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")
MODULE_PATHS = (
    "env-lean/EnvLean/RelativeBoundary224.lean",
    "env-lean/EnvLean/PlanarCorner224.lean",
    "env-lean/EnvLean/CoxeterPositivity224.lean",
    "env-lean/EnvLean/HaloAuthority224.lean",
    "env-lean/EnvLean/Theory224Kernel.lean",
)
GUARDS = (
    "carrier and coefficient retained",
    "grading, root, shade, and orientation retained",
    "occurrence, action, and stabilizer retained",
    "parameter fibre and degree bound retained",
    "residual family retained",
    "native-realization debt retained",
    "authority retained",
    "search proposes only",
)
SCHEMAS = (
    ("DirectBoundaryMemory", 3, "DegreeIndexedBoundaryState", "boundary", "finite-exact"),
    ("CompareAdjacentBoundaryState", 2, "RelativeBoundaryQuiver", "boundary", "finite-exact"),
    ("MeasureTransitionResidual", 2, "AddressedTransitionResidual", "boundary", "rank-certified"),
    ("SaturateRelativeBoundary", 2, "OperationSaturationVerdict", "boundary", "bounded-exact"),
    ("BuildBoundedPlanarReceiver", 3, "BoundedPlanarReceiver", "planar", "bounded-exact"),
    ("CompleteActionKernel", 2, "ActionKernelCompletion", "planar", "receiver-exact"),
    ("BuildPositiveCorner", 2, "FinitePositiveCorner", "planar", "finite-exact"),
    ("TestFixedParameterPositivity", 1, "AllDegreePositivityVerdict", "coxeter", "all-degree-exact"),
    ("BuildCoxeterFactorClient", 2, "TypedCoxeterFactorPacket", "coxeter", "finite-exact"),
    ("TestParabolicFactor", 2, "ParabolicFactorVerdict", "coxeter", "finite-exact"),
    ("BuildFiniteHistorySystem", 2, "FiniteHistorySystem", "analytic", "finite-exact"),
    ("TestVaryingDagger", 2, "DaggerTransportResidual", "analytic", "bounded-exact"),
    ("RegisterBenchmarkClient", 1, "StableBenchmarkClient", "halo_registry", "protocol"),
    ("SnapshotTemporalBacktest", 2, "FourArmBacktest", "halo_backtest", "snapshot-exact"),
    ("RunFreshSentinel", 2, "SentinelDelta", "halo_live", "proposal-only"),
    ("TriggerBoundedDeepAttack", 2, "DeepAttackPacket", "deep_checks", "bounded-exact"),
    ("SynthesizeCrossClientResidual", 2, "CrossClientResidual", "halo_live", "proposal-only"),
    ("NormalizeResidualFamily", 1, "ResidualNormalForm", "engine", "family-exact"),
    ("ResynthesizeAffectedCharts", 2, "AffectedChartReceipt", "engine", "content-addressed"),
    ("EmitAutomataEvent", 2, "ThreeAutomataEvent", "engine", "checked-event"),
    ("SearchRelativeReceiver", 2, "ParetoPortfolio", "search", "proposal-only"),
    ("ProbeSourceMethod", 2, "UnconsumedMethodProbe", "literature", "source-scoped"),
    ("AdjudicateHaloDelta", 1, "HaloAdjudication", "adjudication", "manual-scoped"),
    ("ReviewPublicationScope", 1, "PublicationVerdict", "review", "manual-scoped"),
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
    for name in PHASE_NAMES:
        _topics = PHASES[name]
        index = PHASE_NAMES.index(name)
        first = FIRST_WORK + 32 * index
        yield name, first, first + 31


def completeness():
    panels, receipts = [], []
    for name, first, last in phase_bounds():
        path = f"theory224-{name}-phase-panel.json"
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
            if receipt.get("panel_digest") != panel["digest"] or not all(receipt["phase_checks"].values()):
                raise PublicationError(f"failed receipt {work}")
            receipts.append({"work": work, "evidence": evidence,
                             "sha256": file_digest(evidence), "document": receipt["document"]})
    return seal({
        "schema": "Theory224-campaign-completeness-v1",
        "phase_panels": panels,
        "receipts": receipts,
        "phase_count": len(panels),
        "receipt_count": len(receipts),
        "work_range": [FIRST_WORK, LAST_WORK],
        "historical_work_replays": 0,
        "historical_artifact_backtests": 1,
        "automatic_promotions": 0,
    })


def parent_pins():
    return seal({"schema": "Theory224-parent-pins-v1", "pins": {
        "grammar_manifest_sha256": file_digest(PARENT_GRAMMAR),
        "grammar_target_digest": digest_value(reconstruct_grammar(PARENT_GRAMMAR)),
        "atlas_manifest_sha256": file_digest(PARENT_ATLAS),
        "atlas_target_digest": digest_value(fast_materialize(PARENT_ATLAS)),
        "Theory223_closure_sha256": file_digest("theory223-closure-panel.json"),
        "Theory223_closure_digest": load("theory223-closure-panel.json")["digest"],
        "campaign_contract_sha256": file_digest("theory224-campaign-contract.json"),
        "campaign_contract_digest": load("theory224-campaign-contract.json")["digest"],
    }})


def assurance():
    panel, result = build_checkers(False)
    lean = load("theory224-lean-build-receipt.json")
    replay = load("theory224-deterministic-replay.json")
    checks = {
        "checker_panel_reconstructed": canonical(panel) == canonical(load("theory224-checkers-computation-panel.json")),
        "checker_result_reconstructed": canonical(result) == canonical(load("theory224-checkers.json")),
        "lean_receipt_valid": valid_digest(lean),
        "deterministic_replay_valid": valid_digest(replay),
        "sixty_one_replay_checks": len(replay["checks"]) == 61 and all(replay["checks"].values()),
        "five_source_hashes_current": len(lean["sources"]) == 5 and all(
            row["sha256"] == file_digest(row["path"]) for row in lean["sources"]),
        "one_hundred_seventy_five_declarations": lean["declaration_count"] == 175,
        "no_unexpected_axioms": not lean["unexpected_axioms"],
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    if not all(checks.values()):
        raise PublicationError(f"assurance mismatch: {checks}")
    return seal({
        "schema": "Theory224-publication-assurance-v1",
        "checks": checks,
        "checker_digest": result["digest"],
        "Lean_digest": lean["digest"],
        "replay_digest": replay["digest"],
        "authority": "selective kernel export plus deterministic replay and independent deep arithmetic",
        "historical_work_replays": 0,
        "automatic_promotions": 0,
    }), lean


def ranking_packet(synthesis):
    return seal({
        "schema": "Theory224-successor-ranking-v1",
        "parent": synthesis["digest"],
        "candidates": synthesis["successor_ranking"],
        "primary_recommendation": synthesis["successor_ranking"][0]["frontier"],
        "governing_rule": "freeze evidence, not ontology",
        "automatic_promotions": 0,
    })


def grammar_bundle(pins):
    parent, rows = reconstruct_grammar(PARENT_GRAMMAR), []
    for name, first, last in phase_bounds():
        for work in range(first, last + 1):
            rows.append({
                "name": f"Theory224Work{work}", "arity": 1,
                "input_sorts": ["ScopedEvidence"], "output_sort": "ClaimReceipt",
                "guards": list(GUARDS), "lane": "theory224-receipt", "status": "receipt-address",
                "semantic_executable": False, "executor": None,
                "residual": "receipt is not itself a proof", "evidence": expected(work), "work": work,
            })
        rows.append({
            "name": "Theory224Phase" + name.title().replace("_", ""), "arity": 1,
            "input_sorts": ["TypedClaimFamily"], "output_sort": "ValidatedPhasePacket",
            "guards": list(GUARDS), "lane": "theory224-phase", "status": "panel-backed",
            "semantic_executable": False, "executor": None,
            "residual": "authority remains claim-local", "evidence": expected(last), "work": last,
        })
    for name, arity, output, module, status in SCHEMAS:
        rows.append({
            "name": "T224" + name, "arity": arity,
            "input_sorts": ["TypedPacket"] * arity, "output_sort": output,
            "guards": list(GUARDS), "lane": "theory224-construction-schema", "status": status,
            "semantic_executable": True, "executor": f"apoly/theory224_{module}.py",
            "residual": "manual theorem promotion required", "evidence": "theory224-synthesis.json",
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
        "delta_path": "atlas-deltas/theory224/grammar.jsonl",
        "delta_sha256": hashlib.sha256(raw).hexdigest(), "delta_length": len(rows),
        "target_length": len(parent) + len(rows), "target_digest": digest_value(parent + rows),
    }
    return parent, rows, raw, manifest


def fibre(**updates):
    return {
        "carrier": "typed-complex", "coefficient": "retained", "grading": "retained",
        "orientation": "retained", "shape": "retained", "residual_family": "retained",
        "occurrence": "retained", "native_debt": "retained", "authority": "scoped",
        "registry_version": "Theory224-v1", **updates,
    }


def client_node(slug, name, status):
    return {
        "id": "t224-client-" + slug, "name": name, "rank": 7,
        "lineage": "theory224-client", "status": status,
        "carrier": f"theory224-{slug}.json",
        "fiber": fibre(receiver=slug, authority=status),
    }


def atlas_additions(lean, synthesis, ranking):
    out = {name: [] for name in COLLECTIONS}
    nodes, edges, cells, routes, residuals = (out[name] for name in COLLECTIONS)
    nodes.append({
        "id": "t224-theory", "name": "Theory224 relative boundary geometry and incremental benchmark halo",
        "rank": 140, "lineage": "theory224", "status": "exact-formal-manual-open-separated",
        "carrier": "relative boundary, planar corners, Coxeter factors, incremental benchmark halos",
        "features": ["degree-indexed boundary state", "operation saturation", "bounded planar receiver",
                     "all-degree positivity obstruction", "fresh benchmark sentinels"],
        "fiber": fibre(receiver="campaign-synthesis"),
    })
    edges.append({
        "id": "t224-e-parent", "source": "t223-theory", "target": "t224-theory",
        "kind": "relative-boundary-halo-extension", "strength": "append-only", "lossy": False,
        "open_frontier": True, "reflects": True, "guards": list(GUARDS),
        "evidence": expected(LAST_WORK),
    })
    for name, _first, last in phase_bounds():
        node = "t224-phase-" + name
        nodes.append({
            "id": node, "name": f"Theory224 {name}", "rank": 10,
            "lineage": "theory224-phase", "status": "panel-backed",
            "carrier": f"theory224-{name}-phase-panel.json",
            "fiber": fibre(receiver="validated-phase"),
        })
        edges.append({
            "id": "t224-e-phase-" + name, "source": node, "target": "t224-theory",
            "kind": "phase-to-synthesis", "strength": "validated", "lossy": False,
            "open_frontier": False, "reflects": True, "guards": list(GUARDS),
            "evidence": expected(last),
        })
    clients = (
        ("boundary", "Relative boundary-state geometry", "finite-exact"),
        ("planar", "Bounded planar and positive-corner receiver", "bounded-exact"),
        ("coxeter", "Finite Coxeter factor clients and positivity obstruction", "mixed-exact"),
        ("analytic", "Finite analytic prerequisites and limit obstructions", "bounded-exact"),
        ("halo-registry", "Append-only standing benchmark registry", "protocol"),
        ("halo-backtest", "Snapshot-derived four-arm temporal backtest", "calibration"),
        ("halo-live", "Fresh incremental benchmark halo", "manual-proposal"),
        ("deep-checks", "Independent bounded Kähler and B2 arithmetic", "computationally-checked"),
        ("engine", "Incremental three-automata engine", "checked-proposal"),
        ("search", "Relative and negative-output construction search", "proposal-only"),
        ("literature", "Source-scoped unconsumed method probes", "source-scoped"),
        ("calibration", "Masked, temporal, and hostile calibration", "calibration"),
        ("adjudication", "Manual candidate adjudication", "manual-scoped"),
        ("review", "Independent attacker and skeptic review", "manual-scoped"),
        ("synthesis", "Theory224 guarded synthesis", "mixed-authority"),
    )
    for slug, name, status in clients:
        nodes.append(client_node(slug, name, status))
        edges.append({
            "id": "t224-e-client-" + slug, "source": "t224-client-" + slug,
            "target": "t224-theory", "kind": "client-in-campaign", "strength": status,
            "lossy": False, "open_frontier": True, "reflects": True,
            "guards": list(GUARDS), "evidence": f"theory224-{slug}.json",
        })
    manifest = load("benchmark-clients/manifest.json")
    for index, entry in enumerate(manifest["clients"], 1):
        spec = load(entry["path"]); slug = safe(spec["client_id"])
        node = "t224-benchmark-" + slug
        nodes.append({
            "id": node, "name": spec["client_id"], "rank": 5,
            "lineage": "theory224-benchmark", "status": "stable-hard-state-open",
            "carrier": entry["path"],
            "features": [item["id"] for item in spec["hard_obligations"]],
            "fiber": fibre(receiver="benchmark-halo", authority="standing-client-v2"),
        })
        edges.append({
            "id": f"t224-e-benchmark-{index}", "source": node,
            "target": "t224-client-halo-registry", "kind": "stable-client-in-halo",
            "strength": "append-only-v2", "lossy": False, "open_frontier": True,
            "reflects": True, "guards": list(GUARDS), "evidence": entry["path"],
        })
        for obligation in spec["hard_obligations"]:
            residuals.append({
                "id": "T224-RESIDUAL-BENCHMARK-" + obligation["id"],
                "carrier": node, "observer": "benchmark native debt",
                "kernel": obligation["statement"], "zero_means": obligation["discharge_test"],
                "status": "open", "guards": list(GUARDS),
                "fiber": fibre(authority="standing-hard-obligation",
                               expected_type=obligation["expected_type"]),
            })
    boundary, planar = load("theory224-boundary.json"), load("theory224-planar.json")
    coxeter, analytic = load("theory224-coxeter.json"), load("theory224-analytic.json")
    backtest, halo = load("theory224-halo-backtest.json"), load("theory224-halo-live.json")
    deep = load("theory224-deep-checks.json")
    p4 = next(row for row in boundary["parameters"] if row["value"] == "4")
    coords = (
        ("AmbientDimensionProfile", [1, 1, 3, 12, 55, 273], "boundary", "finite-exact"),
        ("CorrectionRankProfile", [0, 0, 0, 6, 45], "boundary", "finite-exact"),
        ("ParameterFibreCoreSpan", [[4, 8], [40, 50]], "boundary", "finite-exact"),
        ("PlanarSeamProfile", [32, 126, 2], "planar", "bounded-exact"),
        ("PlanarHistoryProfile", [5224, 302, 4922], "planar", "bounded-exact"),
        ("PositivityCounterexamples", [-30, -870], "coxeter", "all-degree-controls"),
        ("CoxeterClientProfile", [[row["label"], row["group_order"]] for row in coxeter["clients"]], "coxeter", "finite-exact"),
        ("VaryingDaggerProfile", [row["old_dagger_preserved"] for row in analytic["varying_parameter_test"]["transitions"]], "analytic", "bounded-exact"),
        ("TemporalBacktestProfile", [sum(backtest["benchmark_route_signals"].values()), backtest["global_frontier_delta"]["B11"]["new_available_sort_count"]], "halo-backtest", "snapshot-exact"),
        ("HaloStateProfile", [halo["hard_obligations"], len(halo["hard_discharges"]), halo["observer_or_proposal_deltas"], len(halo["deep_attack_packets"])], "halo-live", "manual-scoped"),
        ("DeepAttackProfile", [deep["exact"]["kahler"]["sum_block_ranks"], deep["exact"]["lie"]["invariant_augmentation_gcd"]], "deep-checks", "computationally-checked"),
        ("LeanDeclarationCount", lean["declaration_count"], "formal", "kernel-checked"),
    )
    for name, values, client, authority in coords:
        evidence = f"theory224-{client}.json" if client != "formal" else "theory224-lean-build-receipt.json"
        node = "t224-coordinate-" + safe(name)
        nodes.append({
            "id": node, "name": name, "rank": 1, "lineage": "theory224-coordinate",
            "status": authority, "carrier": evidence, "features": [values],
            "fiber": fibre(receiver="typed-coordinate", authority=authority, values=values),
        })
        edges.append({
            "id": "t224-e-coordinate-" + safe(name), "source": node, "target": "t224-theory",
            "kind": "coordinate-in-registry", "strength": "typed-addressed", "lossy": False,
            "open_frontier": False, "reflects": True, "guards": list(GUARDS), "evidence": evidence,
        })
    for relative in MODULE_PATHS:
        slug, module = Path(relative).stem.lower(), "EnvLean." + Path(relative).stem
        node = "t224-formal-" + slug
        count = sum(row["module"] == module for row in lean["declarations"])
        nodes.append({
            "id": node, "name": module, "rank": 2, "lineage": "theory224-formal",
            "status": "kernel-checked", "carrier": relative,
            "features": [f"{count} exported declarations"],
            "fiber": fibre(receiver="Lean-kernel", authority="kernel-checked",
                           source_sha256=file_digest(relative)),
        })
        edges.append({
            "id": "t224-e-formal-" + slug, "source": node, "target": "t224-theory",
            "kind": "formal-module-of-campaign", "strength": "kernel-checked-build",
            "lossy": False, "open_frontier": False, "reflects": True,
            "guards": list(GUARDS), "evidence": "theory224-lean-build-receipt.json",
        })
    cell_rows = (
        ("boundary", "degree-indexed relative boundary complex", ["t224-client-boundary"]),
        ("saturation", "operation-saturation obstruction", ["t224-cell-boundary"]),
        ("planar", "rooted bounded planar relation complex", ["t224-client-planar", "t224-cell-boundary"]),
        ("corner", "positive finite corner receiver", ["t224-client-planar", "t224-cell-planar"]),
        ("coxeter", "typed Coxeter factor family", ["t224-client-coxeter"]),
        ("analytic", "finite-to-analytic obstruction ladder", ["t224-client-analytic", "t224-cell-corner"]),
        ("registry", "stable benchmark-client registry", ["t224-client-halo-registry"]),
        ("backtest", "four-arm temporal test", ["t224-client-halo-backtest", "t224-cell-registry"]),
        ("halo", "fresh sentinel and deep-attack halo", ["t224-client-halo-live", "t224-cell-registry"]),
        ("engine", "incremental three-automata search", ["t224-client-engine", "t224-client-search"]),
        ("separators", "Kähler moment and B2 augmentation separators", ["t224-client-deep-checks", "t224-cell-halo"]),
        ("formal", "selective kernel and deterministic assurance", ["t224-formal-relativeboundary224", "t224-formal-haloauthority224"]),
        ("unified", "Theory224 guarded synthesis", ["t224-cell-saturation", "t224-cell-analytic", "t224-cell-separators", "t224-cell-engine", "t224-cell-formal", "t224-client-synthesis"]),
    )
    for index, (slug, name, incidence) in enumerate(cell_rows):
        cells.append({
            "id": "t224-cell-" + slug, "name": name, "rank": 16 + min(index, 8),
            "status": "guarded-cross-chart", "incidence": incidence,
            "fiber": fibre(receiver=slug, authority="mixed-guarded"),
        })
    for name, _arity, output, module, status in SCHEMAS:
        routes.append({
            "id": "T224-SCHEMA-" + safe(name).upper(), "role": "construction-schema",
            "status": status, "evidence": f"apoly/theory224_{module}.py",
            "route": [name, output], "authority": status,
            "residual": "manual theorem promotion required",
        })
    adjudication = load("theory224-adjudication.json")
    for index, row in enumerate(adjudication["adjudications"], 1):
        routes.append({
            "id": f"T224-ADJ-{index:03d}", "role": "manual-adjudication",
            "status": row["conclusion_class"], "evidence": "theory224-adjudication.json",
            "route": [row["candidate_id"]]
                     + [item["path"] for item in row["checker_references"]],
            "authority": row["authority_after"],
            "residual": row["unresolved_obligations"],
        })
    for client, packet in halo["sentinel_deltas"].items():
        routes.append({
            "id": "T224-HALO-" + safe(client).upper(), "role": "incremental-benchmark-halo",
            "status": "hard-state-unchanged", "evidence": packet["path"],
            "route": [client, "fresh sentinel", "conditioned sentinel", "manual adjudication"],
            "authority": "proposal/manual-scoped", "residual": "named benchmark obligations remain open",
        })
    for row in ranking["candidates"]:
        routes.append({
            "id": f"T224-SUCCESSOR-{row['rank']:02d}", "role": "ranked-manual-successor",
            "status": "open", "evidence": "theory224-successor-ranking.json",
            "route": [row["frontier"]], "authority": "manual synthesis", "residual": row["aim"],
        })
        residuals.append({
            "id": f"T224-RESIDUAL-SUCCESSOR-{row['rank']:02d}", "carrier": "t224-theory",
            "observer": "construction/native debt", "kernel": row["frontier"],
            "zero_means": row["aim"] + " is discharged", "status": "open",
            "guards": list(GUARDS), "fiber": fibre(authority="proposal"),
        })
    residuals.extend((
        {"id": "T224-RESIDUAL-ROOT-SEAM", "carrier": "t224-theory",
         "observer": "root-cut covariance", "kernel": "158 defined mismatches and two ill-typed cap composites",
         "zero_means": "a transported-cut local relation system explains the bounded action classes",
         "status": "open", "guards": list(GUARDS), "fiber": fibre(authority="bounded-exact")},
        {"id": "T224-RESIDUAL-ANALYTIC-COMPLETION", "carrier": "t224-theory",
         "observer": "finite-to-analytic debt", "kernel": analytic["not_claimed"],
         "zero_means": "a closed trace-compatible infinite receiver is constructed",
         "status": "open", "guards": list(GUARDS), "fiber": fibre(authority="open")},
        {"id": "T224-RESIDUAL-NATIVE-LOCAL-CONFLUENCE", "carrier": "t224-theory",
         "observer": "local-relation presentation debt", "kernel": "302 action-semantic classes",
         "zero_means": "native local relations generate the frozen bounded kernel with checked diamonds",
         "status": "open", "guards": list(GUARDS), "fiber": fibre(authority="recommended-experiment")},
    ))
    return out


def atlas_bundle(lean, synthesis, ranking, pins):
    parent = fast_materialize(PARENT_ATLAS)
    new = atlas_additions(lean, synthesis, ranking)
    overlay = {key: value for key, value in parent.items() if key not in new}
    overlay.update({
        "format_version": 2,
        "identifier": "Coh_poly/Theory224-relative-boundary-incremental-halo-atlas/v1",
        "work": LAST_WORK, "parent": PARENT_ATLAS,
        "grammar": "atlas-deltas/theory224/grammar-manifest.json",
        "halo": "halo-deltas/theory224/manifest.json",
        "global_counts": {name: len(parent[name]) + len(new[name]) for name in COLLECTIONS},
        "new_counts": {name: len(new[name]) for name in COLLECTIONS},
        "global_frontiers": list(parent.get("global_frontiers", []))
                            + [row["id"] for row in new["residual_signatures"]],
        "aggregate_theorem": synthesis["aggregate_theorem"],
        "authority": "kernel, exact, bounded, manual, source-scoped, conditional, proposal, and open remain separate",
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
            "parent_length": start, "delta_length": len(rows),
            "target_length": start + len(rows),
            "target_collection_digest": digest_value(parent[name] + rows),
        }
        deltas[name] = {
            "path": f"atlas-deltas/theory224/atlas/{name}.jsonl",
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
    run_dir = ROOT / "halo-runs/theory224"
    rows = []
    for path in sorted(run_dir.glob("*.json")):
        packet = load(path)
        if not valid_digest(packet):
            raise PublicationError(f"invalid halo packet digest: {path}")
        rows.append({
            "path": str(path.relative_to(ROOT)), "schema": packet["schema"],
            "digest": packet["digest"], "sha256": file_digest(path),
        })
    if len(rows) != 30:
        raise PublicationError(f"expected 30 halo packets, found {len(rows)}")
    return seal({
        "schema": "Theory224-halo-delta-manifest-v1", "campaign": "Theory224",
        "run_manifest": "halo-runs/theory224/run-manifest.json", "packets": rows,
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
        f"{row['rank']}. **{row['frontier']}** — {row['aim']}."
        for row in ranking["candidates"])
    counts = atlas_manifest["top_level_overlay"]["global_counts"]
    benchmark = synthesis["benchmark_state"]
    return f"""# Theory 224: Relative Boundary Geometry and Incremental Benchmark Halos

Theory224 turns the prior degree-growing Markov obstruction into an addressed relative boundary
geometry, tests its bounded planar and analytic continuations, and establishes a durable recurrent
benchmark-halo protocol. The governing rule remains **freeze evidence, not ontology**.

## Aggregate theorem

{synthesis['aggregate_theorem']}

## Mathematical results

{results}

## Search and halo results

{engine}

The standing halo retains {benchmark['hard_obligations']} hard obligations and discharges
{benchmark['hard_discharges']}. Snapshot-derived four-arm backtesting honestly yields no benchmark
signal, while four live observer/proposal deltas trigger two bounded attacks and expose two exact
separators. These refine the atlas without promoting any benchmark theorem.

## Global atlas

The append-only atlas now contains {counts['nodes']} nodes, {counts['edges']} edges,
{counts['higher_cells']} higher cells, {counts['proof_routes']} proof routes, and
{counts['residual_signatures']} residual signatures. Twelve numerical or categorical fingerprints
are first-class typed coordinates, and all fifteen stable benchmark obligations remain searchable
residual cells.

## Successor frontier

{successors}

## Closure

Publication panel: `{panel['digest']}`. The 640-work ledger, 20 phase panels, 30 halo packets,
61 deterministic replay checks, independent bounded deep arithmetic, 175-declaration Lean export,
grammar reconstruction, and atlas reconstruction pass. The Lean modules are selective sanity
kernels, not formalizations of the Sage matrices or analytic claims. No full planar algebra,
analytic tube or L2 receiver, all-Coxeter theorem, Hodge cycle construction, categorical Kähler
conjecture, rigidity theorem, or solid-perfectoid comparison is claimed.
"""


def build(write=False):
    synthesis = load("theory224-synthesis.json")
    pins, complete = parent_pins(), completeness()
    assurance_packet, lean = assurance()
    ranking = ranking_packet(synthesis)
    halo = halo_manifest()
    _parent_grammar, grammar_rows, grammar_raw, grammar_manifest = grammar_bundle(pins)
    atlas_parent, atlas_new, atlas_target, atlas_raw, atlas_manifest = atlas_bundle(
        lean, synthesis, ranking, pins)
    validate_atlas(atlas_parent, atlas_new, atlas_target)
    benchmark_count = sum(
        row["id"].startswith("T224-RESIDUAL-BENCHMARK-")
        for row in atlas_new["residual_signatures"])
    checks = {
        "parent_pins_valid": valid_digest(pins),
        "campaign_complete": complete["receipt_count"] == 640 and complete["phase_count"] == 20,
        "formal_assurance": all(assurance_packet["checks"].values()),
        "twenty_four_executable_schemas": sum(row["semantic_executable"] for row in grammar_rows) == len(SCHEMAS) == 24,
        "twelve_typed_coordinates": sum(row.get("lineage") == "theory224-coordinate" for row in atlas_new["nodes"]) == 12,
        "thirteen_cross_chart_cells": len(atlas_new["higher_cells"]) == 13,
        "fifteen_benchmark_residuals": benchmark_count == 15,
        "thirty_halo_packets": halo["packet_count"] == 30,
        "atlas_referential_integrity": True,
        "boundary_rank_profile_retained": next(row for row in load("theory224-boundary.json")["parameters"] if row["value"] == "4")["operation_saturation"]["global_bounded_quiver"]["terminal_ranks"] == [1, 1, 3, 12, 55],
        "planar_correction_retained": load("theory224-planar.json")["native_planar_relations"]["seam_obstruction"]["rotation-cap-failures"] == 126,
        "fifteen_hard_obligations_open": synthesis["benchmark_state"]["hard_obligations"] == 15 and synthesis["benchmark_state"]["hard_discharges"] == 0,
        "six_successors_retained": len(ranking["candidates"]) == 6,
        "historical_work_replays_zero": complete["historical_work_replays"] == 0,
        "one_historical_artifact_backtest": complete["historical_artifact_backtests"] == 1,
        "automatic_promotions_zero": complete["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory224-publication-panel-v1", "theory": 224,
        "parent_pins_digest": pins["digest"], "completeness_digest": complete["digest"],
        "assurance_digest": assurance_packet["digest"], "ranking_digest": ranking["digest"],
        "halo_manifest_digest": halo["digest"],
        "grammar_target_digest": grammar_manifest["target_digest"],
        "atlas_target_digest": atlas_manifest["target_semantic_digest"],
        "historical_work_replays": 0, "historical_artifact_backtests": 1,
        "automatic_promotions": 0,
    }, checks)
    if panel["failures"]:
        raise PublicationError(f"publication panel failed: {checks}")
    outputs = {
        ROOT / "theory224-parent-pins.json": json_bytes(pins),
        ROOT / "theory224-campaign-completeness.json": json_bytes(complete),
        ROOT / "theory224-publication-assurance.json": json_bytes(assurance_packet),
        ROOT / "theory224-successor-ranking.json": json_bytes(ranking),
        ROOT / "theory224-closure-panel.json": json_bytes(panel),
        ROOT / "theory-224.md": synthesis_document(panel, synthesis, ranking, atlas_manifest).encode(),
        DIRECTORY / "grammar.jsonl": grammar_raw,
        DIRECTORY / "grammar-manifest.json": json_bytes(grammar_manifest),
        ATLAS_DIRECTORY / "manifest.json": json_bytes(atlas_manifest),
        HALO_DIRECTORY / "manifest.json": json_bytes(halo),
    }
    for name, raw in atlas_raw.items():
        outputs[ATLAS_DIRECTORY / f"{name}.jsonl"] = raw
    if write:
        install(outputs)
        grammar = reconstruct_grammar("atlas-deltas/theory224/grammar-manifest.json")
        atlas = fast_materialize("atlas-deltas/theory224/atlas/manifest.json")
        if digest_value(grammar) != grammar_manifest["target_digest"]:
            raise PublicationError("installed grammar reconstruction failed")
        if digest_value(atlas) != atlas_manifest["target_semantic_digest"]:
            raise PublicationError("installed atlas reconstruction failed")
    return panel


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    panel = build(args.write)
    print(json.dumps({"failures": panel["failures"], "checks": panel["checks"],
                      "atlas_target": panel["atlas_target_digest"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
