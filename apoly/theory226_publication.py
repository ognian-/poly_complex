#!/usr/bin/env python3
"""Publish and reconstruct the append-only Theory226 grammar, atlas, and halo."""
from __future__ import annotations

import argparse
import hashlib
import json
import re
from pathlib import Path

from atlas_delta_adapter import canonical as atlas_canonical, digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory226_campaign import PHASE_NAMES
from theory226_checkers import build as build_checkers
from theory226_common import (FIRST_WORK, LAST_WORK, ROOT, canonical, file_digest,
                              finalize_panel, load, safe, seal, valid_digest)


PARENT_GRAMMAR = "atlas-deltas/theory225/grammar-manifest.json"
PARENT_ATLAS = "atlas-deltas/theory225/atlas/manifest.json"
DIRECTORY = ROOT / "atlas-deltas/theory226"
ATLAS_DIRECTORY = DIRECTORY / "atlas"
HALO_DIRECTORY = ROOT / "halo-deltas/theory226"
COLLECTIONS = ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")
MODULE_PATHS = (
    "env-lean/EnvLean/HarmonicNative226.lean",
    "env-lean/EnvLean/SlotMetric226.lean",
    "env-lean/EnvLean/PlanarCompletion226.lean",
    "env-lean/EnvLean/BuildingPair226.lean",
    "env-lean/EnvLean/Theory226Kernel.lean",
)
GUARDS = (
    "carrier, coefficient, and receiver retained",
    "degree, slot, action, orientation, and occurrence retained",
    "native, quotient, formal-completion, and dilation status separated",
    "branch, parameter chamber, and multiplicity retained where present",
    "residual family and native-realization debt retained",
    "authority and boundedness retained",
    "search proposes only",
)
SCHEMAS = (
    ("ProveNativeHarmonicRetractionNoGo", 2, "NativeNoGoCertificate", "harmonic_native", "bounded-exact"),
    ("FactorAddressedLeakage", 2, "MinimalLeakageFactor", "harmonic_native", "bounded-exact"),
    ("CompleteLeakageCone", 2, "FormalAcyclicCompletion", "harmonic_extension", "formal-exact"),
    ("BuildNativeArrowClosure", 2, "NativeClosurePacket", "harmonic_extension", "bounded-exact"),
    ("FactorGreenTransgression", 3, "GreenDefectFactorization", "harmonic_extension", "bounded-exact"),
    ("SaturateFiniteSymmetry", 2, "EquivariantGreenPacket", "harmonic_extension", "bounded-exact"),
    ("BuildAddressedMetricDilation", 3, "AddressedMetricLift", "harmonic_extension", "conditional-exact"),
    ("BuildSlotMixingConnection", 2, "MetricConnection", "slot_mixing", "symbolic-exact"),
    ("CompleteLicensedCriticalPairs", 2, "BoundedConfluentSystem", "planar_completion", "bounded-exact"),
    ("BuildSquierCompletionShapes", 2, "HigherCompletionPacket", "planar_completion", "bounded-exact"),
    ("BuildSymplecticW2", 1, "TypedThickBuilding", "lie_w2", "finite-exact"),
    ("ComputeApartmentNormalizer", 2, "NormalizerActionPacket", "lie_w2", "finite-exact"),
    ("RestrictBuildingHomology", 2, "RelativeCharacterPacket", "lie_w2", "rational-exact"),
    ("RegisterNamedHodgeControl", 1, "SameObjectCyclePeriodPacket", "named_clients", "bounded-source-exact"),
    ("RegisterNamedFiniteFreeControl", 1, "FiniteFreeTensorLimitPacket", "named_clients", "bounded-source-exact"),
    ("RegisterBenchmarkClientV4", 1, "StableBenchmarkClient", "halo_registry", "protocol"),
    ("RunSecondBlindSentinel", 2, "BlindSentinelPacket", "halo_live", "proposal-only"),
    ("RunSecondConditionedSentinel", 3, "ConditionedSentinelPacket", "halo_live", "proposal-only"),
    ("TriggerObstructionDeepAttack", 2, "DeepAttackPacket", "halo_live", "bounded-exact"),
    ("ResynthesizeAffectedCharts", 2, "AffectedChartReceipt", "engine", "content-addressed"),
    ("EmitThreeAutomataTrace", 2, "ThreeAutomataEvent", "engine", "checked-event"),
    ("SearchTypedNegativeConstruction", 2, "ParetoPortfolio", "search", "checked-proposal"),
    ("AdjudicateAllRetainedRoutes", 1, "AdjudicationPacket", "adjudication", "manual-scoped"),
    ("ReviewExactAndProvenance", 1, "PublicationVerdict", "review", "manual-scoped"),
    ("RecurBenchmarkHaloV4", 2, "RecurrentHaloDelta", "halo_live", "protocol"),
)


class PublicationError(RuntimeError):
    pass


def json_bytes(value):
    return (json.dumps(value, sort_keys=True, indent=2, ensure_ascii=True) + "\n").encode()


def expected(work):
    matches = re.findall(r"\((evidence/[^)]+\.json)\)", (ROOT / f"work-{work}.md").read_text())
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
        path = f"theory226-{name}-phase-panel.json"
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
        "schema": "Theory226-campaign-completeness-v1", "phase_panels": panels,
        "receipts": receipts, "phase_count": len(panels), "receipt_count": len(receipts),
        "work_range": [FIRST_WORK, LAST_WORK], "historical_work_replays": 0,
        "historical_artifact_backtests": 0, "automatic_promotions": 0,
    })


def parent_pins():
    return seal({"schema": "Theory226-parent-pins-v1", "pins": {
        "grammar_manifest_sha256": file_digest(PARENT_GRAMMAR),
        "grammar_target_digest": digest_value(reconstruct_grammar(PARENT_GRAMMAR)),
        "atlas_manifest_sha256": file_digest(PARENT_ATLAS),
        "atlas_target_digest": digest_value(fast_materialize(PARENT_ATLAS)),
        "Theory225_closure_sha256": file_digest("theory225-closure-panel.json"),
        "Theory225_closure_digest": load("theory225-closure-panel.json")["digest"],
        "campaign_contract_sha256": file_digest("theory226-campaign-contract.json"),
        "campaign_contract_digest": load("theory226-campaign-contract.json")["digest"],
        "frozen_benchmark_v3_sha256": file_digest("benchmark-clients/manifest-v3.json"),
        "frozen_benchmark_v3_digest": load("benchmark-clients/manifest-v3.json")["digest"],
    }})


def assurance():
    panel, result = build_checkers(False)
    lean = load("theory226-lean-build-receipt.json")
    replay = load("theory226-deterministic-replay.json")
    checks = {
        "checker_panel_reconstructed": canonical(panel) == canonical(load("theory226-checkers-computation-panel.json")),
        "checker_result_reconstructed": canonical(result) == canonical(load("theory226-checkers.json")),
        "lean_receipt_valid": valid_digest(lean),
        "deterministic_replay_valid": valid_digest(replay),
        "forty_two_replay_checks": replay["check_count"] == 42 and not replay["failures"],
        "six_source_hashes_current": len(lean["sources"]) == 6 and all(
            row["sha256"] == file_digest(row["path"]) for row in lean["sources"]),
        "fifty_nine_declarations": lean["declaration_count"] == 59,
        "twenty_one_theorems": lean["theorem_count"] == 21,
        "no_unexpected_axioms": not lean["unexpected_axioms"],
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    if not all(checks.values()):
        raise PublicationError(f"assurance mismatch: {checks}")
    return seal({
        "schema": "Theory226-publication-assurance-v1", "checks": checks,
        "checker_digest": result["digest"], "Lean_digest": lean["digest"],
        "replay_digest": replay["digest"],
        "authority": "selective kernel export, deterministic replay, source pins, and two independent reviews",
        "historical_work_replays": 0, "automatic_promotions": 0,
    }), lean


def ranking_packet(synthesis):
    return seal({
        "schema": "Theory226-successor-ranking-v1", "parent": synthesis["digest"],
        "candidates": synthesis["successor_ranking"],
        "primary_recommendation": synthesis["successor_ranking"][0]["frontier"],
        "governing_rule": "freeze evidence, not ontology", "automatic_promotions": 0,
    })


def grammar_bundle(pins):
    parent, rows = reconstruct_grammar(PARENT_GRAMMAR), []
    for name, first, last in phase_bounds():
        for work in range(first, last + 1):
            rows.append({
                "name": f"Theory226Work{work}", "arity": 1,
                "input_sorts": ["ScopedEvidence"], "output_sort": "ClaimReceipt",
                "guards": list(GUARDS), "lane": "theory226-receipt", "status": "receipt-address",
                "semantic_executable": False, "executor": None,
                "residual": "receipt is not itself a proof", "evidence": expected(work), "work": work,
            })
        rows.append({
            "name": "Theory226Phase" + name.title().replace("_", ""), "arity": 1,
            "input_sorts": ["TypedClaimFamily"], "output_sort": "ValidatedPhasePacket",
            "guards": list(GUARDS), "lane": "theory226-phase", "status": "panel-backed",
            "semantic_executable": False, "executor": None,
            "residual": "authority remains claim-local", "evidence": expected(last), "work": last,
        })
    for name, arity, output, module, status in SCHEMAS:
        rows.append({
            "name": "T226" + name, "arity": arity,
            "input_sorts": ["TypedPacket"] * arity, "output_sort": output,
            "guards": list(GUARDS), "lane": "theory226-construction-schema", "status": status,
            "semantic_executable": True, "executor": f"apoly/theory226_{module}.py",
            "residual": "manual theorem promotion required", "evidence": "theory226-synthesis.json",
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
        "delta_path": "atlas-deltas/theory226/grammar.jsonl",
        "delta_sha256": hashlib.sha256(raw).hexdigest(), "delta_length": len(rows),
        "target_length": len(parent) + len(rows), "target_digest": digest_value(parent + rows),
    }
    return parent, rows, raw, manifest


def fibre(**updates):
    return {
        "carrier": "typed-complex", "coefficient": "retained", "grading": "retained",
        "orientation": "retained", "shape": "retained", "residual_family": "retained",
        "occurrence": "retained", "native_debt": "retained", "authority": "scoped",
        "registry_version": "Theory226-v1", **updates,
    }


def node(slug, name, status, rank=7, lineage="theory226-client", carrier=None):
    return {"id": "t226-" + slug, "name": name, "rank": rank, "lineage": lineage,
            "status": status, "carrier": carrier or f"theory226-{slug}.json",
            "fiber": fibre(receiver=slug, authority=status)}


def atlas_additions(lean, synthesis, ranking):
    out = {name: [] for name in COLLECTIONS}
    nodes, edges, cells, routes, residuals = (out[name] for name in COLLECTIONS)
    nodes.append(node(
        "theory", "Theory226 native obstruction, completion, metric, planar, building, and recurrent halo",
        "exact-formal-source-manual-open-separated", rank=142, lineage="theory226",
        carrier="theory226-synthesis.json"))
    edges.append({
        "id": "t226-e-parent", "source": "t225-theory", "target": "t226-theory",
        "kind": "native-obstruction-completion-building-recurrent-halo-extension", "strength": "append-only",
        "lossy": False, "open_frontier": True, "reflects": True, "guards": list(GUARDS),
        "evidence": expected(LAST_WORK),
    })
    for name, _first, last in phase_bounds():
        slug = "phase-" + name
        nodes.append(node(slug, f"Theory226 {name}", "panel-backed", rank=10,
                          lineage="theory226-phase", carrier=f"theory226-{name}-phase-panel.json"))
        edges.append({
            "id": "t226-e-" + slug, "source": "t226-" + slug, "target": "t226-theory",
            "kind": "phase-to-synthesis", "strength": "validated", "lossy": False,
            "open_frontier": False, "reflects": True, "guards": list(GUARDS), "evidence": expected(last),
        })
    clients = (
        ("harmonic-native", "Native harmonic obstruction", "bounded-exact"),
        ("harmonic-extension", "Leakage, Green, and addressed metric alternatives", "mixed-exact-conditional"),
        ("slot-mixing", "Off-diagonal metric connection", "symbolic-exact"),
        ("planar-completion", "Licensed bounded planar completion", "bounded-exact"),
        ("lie-w2", "Normalizer-equivariant W(3,2) building", "finite-exact"),
        ("named-clients", "Named Hodge and condensed controls", "bounded-source-exact"),
        ("halo-registry", "Append-only v4 benchmark registry", "protocol"),
        ("search", "Recursive construction search", "checked-proposal"),
        ("surprise", "Orthogonal surprise lane", "mixed-exact-proposal"),
        ("engine", "Incremental three-automata engine", "checked-proposal"),
        ("halo-live", "Second fresh recurrent halo", "manual-proposal"),
        ("adjudication", "Manual candidate adjudication", "manual-scoped"),
        ("review", "Independent exact and provenance review", "manual-scoped"),
        ("synthesis", "Theory226 guarded synthesis", "mixed-authority"),
    )
    for slug, name, status in clients:
        nodes.append(node("client-" + slug, name, status, carrier=f"theory226-{slug}.json"))
        edges.append({
            "id": "t226-e-client-" + slug, "source": "t226-client-" + slug, "target": "t226-theory",
            "kind": "client-in-campaign", "strength": status, "lossy": False,
            "open_frontier": True, "reflects": True, "guards": list(GUARDS),
            "evidence": f"theory226-{slug}.json",
        })
    manifest = load("benchmark-clients/manifest.json")
    for index, entry in enumerate(manifest["clients"], 1):
        spec, slug = load(entry["path"]), safe(entry["client_id"])
        nid = "t226-benchmark-" + slug
        nodes.append({
            "id": nid, "name": entry["client_id"], "rank": 5, "lineage": "theory226-benchmark",
            "status": "stable-hard-state-open", "carrier": entry["path"],
            "features": [item["id"] for item in spec["hard_obligations"]],
            "fiber": fibre(receiver="benchmark-halo", authority="standing-client-v4"),
        })
        edges.append({
            "id": f"t226-e-benchmark-{index}", "source": nid, "target": "t226-client-halo-registry",
            "kind": "stable-client-in-halo", "strength": "append-only-v4", "lossy": False,
            "open_frontier": True, "reflects": True, "guards": list(GUARDS), "evidence": entry["path"],
        })
        for obligation in spec["hard_obligations"]:
            residuals.append({
                "id": "T226-RESIDUAL-BENCHMARK-" + obligation["id"], "carrier": nid,
                "observer": "benchmark native debt", "kernel": obligation["statement"],
                "zero_means": obligation["discharge_test"], "status": "open", "guards": list(GUARDS),
                "fiber": fibre(authority="standing-hard-obligation", expected_type=obligation["expected_type"]),
            })

    coords = (
        ("LeakageProfile", [37, 14, 5], "harmonic-native", "bounded-exact"),
        ("NativeClosureDimensions", [12, 55], "harmonic-extension", "bounded-exact"),
        ("FormalCompletionDimensions", [56, 56], "harmonic-extension", "formal-exact"),
        ("RotationGreenCommutators", [[2, 2], [0, 0]], "harmonic-extension", "bounded-exact"),
        ("AddressedArrowOrbit", 24, "harmonic-extension", "bounded-exact"),
        ("AddressedMetricTargetDimension", 385, "harmonic-extension", "conditional-exact"),
        ("SlotMixingHostileRank", 2, "slot-mixing", "symbolic-exact"),
        ("PlanarCompletionProfile", [1124, 58, 50, 0, 788, 128, 302], "planar-completion", "bounded-exact"),
        ("W2FaceVector", [15, 15, 45, 90], "lie-w2", "finite-exact"),
        ("W2HomologyProfile", [16, 15], "lie-w2", "integral-exact"),
        ("W2GroupNormalizerOrders", [720, 8], "lie-w2", "finite-exact"),
        ("NamedF1ChowBettiProfile", [1, 2, 1], "named-clients", "bounded-exact"),
        ("FiniteFreeTensorProfile", [2, 3, 6], "named-clients", "bounded-exact"),
        ("SearchPortfolioProfile", [82, 16, 18], "search", "checked-proposal"),
        ("HaloStateProfile", [15, 0, 2], "halo-live", "manual-scoped"),
        ("LeanExportProfile", [59, 21], "formal", "kernel-checked"),
    )
    for name, values, client, authority in coords:
        evidence = f"theory226-{client}.json" if client != "formal" else "theory226-lean-build-receipt.json"
        slug = "coordinate-" + safe(name)
        nodes.append({
            "id": "t226-" + slug, "name": name, "rank": 1, "lineage": "theory226-coordinate",
            "status": authority, "carrier": evidence, "features": [values],
            "fiber": fibre(receiver="typed-coordinate", authority=authority, values=values),
        })
        edges.append({
            "id": "t226-e-" + slug, "source": "t226-" + slug, "target": "t226-theory",
            "kind": "coordinate-in-registry", "strength": "typed-addressed", "lossy": False,
            "open_frontier": False, "reflects": True, "guards": list(GUARDS), "evidence": evidence,
        })
    for relative in MODULE_PATHS:
        slug, module = Path(relative).stem.lower(), "EnvLean." + Path(relative).stem
        nid = "t226-formal-" + slug
        count = sum(row["module"] == module for row in load("theory226-lean-declarations.json")["declarations"])
        nodes.append({
            "id": nid, "name": module, "rank": 2, "lineage": "theory226-formal",
            "status": "kernel-checked", "carrier": relative, "features": [f"{count} exported declarations"],
            "fiber": fibre(receiver="Lean-kernel", authority="kernel-checked", source_sha256=file_digest(relative)),
        })
        edges.append({
            "id": "t226-e-formal-" + slug, "source": nid, "target": "t226-theory",
            "kind": "formal-module-of-campaign", "strength": "kernel-checked-build", "lossy": False,
            "open_frontier": False, "reflects": True, "guards": list(GUARDS),
            "evidence": "theory226-lean-build-receipt.json",
        })
    cell_rows = (
        ("native-no-go", "native harmonic retraction obstruction", ["t226-client-harmonic-native"]),
        ("leakage-completion", "minimal factor and formal acyclic completion", ["t226-client-harmonic-extension"]),
        ("green", "rotation-saturated Green transgression", ["t226-cell-leakage-completion"]),
        ("metric", "slot-mixing and addressed metric transport", ["t226-client-slot-mixing", "t226-cell-green"]),
        ("planar", "licensed Squier completion", ["t226-client-planar-completion"]),
        ("building", "D8-equivariant apartment thickening", ["t226-client-lie-w2"]),
        ("named", "named Hodge and condensed positive controls", ["t226-client-named-clients"]),
        ("registry", "v4 benchmark registry", ["t226-client-halo-registry"]),
        ("halo", "fresh blind-conditioned recurrence", ["t226-client-halo-live", "t226-cell-registry"]),
        ("engine", "recursive search and three automata", ["t226-client-engine", "t226-client-search"]),
        ("symmetry", "three-client symmetry saturation proposal", ["t226-cell-green", "t226-cell-planar", "t226-cell-building"]),
        ("unified", "Theory226 guarded synthesis", ["t226-cell-native-no-go", "t226-cell-metric", "t226-cell-planar", "t226-cell-building", "t226-cell-named", "t226-cell-halo", "t226-cell-engine"]),
    )
    for index, (slug, name, incidence) in enumerate(cell_rows):
        cells.append({
            "id": "t226-cell-" + slug, "name": name, "rank": 16 + min(index, 8),
            "status": "guarded-cross-chart", "incidence": incidence,
            "fiber": fibre(receiver=slug, authority="mixed-guarded"),
        })
    for name, _arity, output, module, status in SCHEMAS:
        routes.append({
            "id": "T226-SCHEMA-" + safe(name).upper(), "role": "construction-schema",
            "status": status, "evidence": f"apoly/theory226_{module}.py", "route": [name, output],
            "authority": status, "residual": "manual theorem promotion required",
        })
    adjudication = load("theory226-adjudication.json")
    for index, row in enumerate(adjudication["adjudications"], 1):
        routes.append({
            "id": f"T226-ADJ-{index:03d}", "role": "manual-adjudication",
            "status": row["conclusion_class"], "evidence": "theory226-adjudication.json",
            "route": [row["candidate_id"]] + [item["path"] for item in row["checker_references"]],
            "authority": row["authority_after"], "residual": row["unresolved_obligations"],
        })
    halo = load("theory226-halo-live.json")
    for client, packet in halo["sentinel_deltas"].items():
        routes.append({
            "id": "T226-HALO-" + safe(client).upper(), "role": "recurrent-benchmark-halo",
            "status": "hard-state-unchanged", "evidence": packet["path"],
            "route": [client, "blind sentinel", "conditioned sentinel", "manual adjudication"],
            "authority": "proposal/manual-scoped", "residual": "named benchmark obligations remain open",
        })
    for row in ranking["candidates"]:
        routes.append({
            "id": f"T226-SUCCESSOR-{row['rank']:02d}", "role": "ranked-manual-successor",
            "status": "open", "evidence": "theory226-successor-ranking.json", "route": [row["frontier"]],
            "authority": "manual-scoped", "residual": row["aim"],
        })
        residuals.append({
            "id": f"T226-RESIDUAL-SUCCESSOR-{row['rank']:02d}", "carrier": "t226-theory",
            "observer": "construction/native debt", "kernel": row["frontier"],
            "zero_means": row["aim"] + " is discharged", "status": "open", "guards": list(GUARDS),
            "fiber": fibre(authority="proposal-only"),
        })
    residuals.extend((
        {"id": "T226-RESIDUAL-HARMONIC-NATIVE", "carrier": "t226-theory",
         "observer": "same-carrier harmonic naturality", "kernel": "rank-37 leakage; closure (12,55)",
         "zero_means": "a source-licensed native 24-address receiver is constructed", "status": "open",
         "guards": list(GUARDS), "fiber": fibre(authority="bounded-exact")},
        {"id": "T226-RESIDUAL-GREEN-LICENSE", "carrier": "t226-theory",
         "observer": "Green transgression effectivity", "kernel": "relation-energy ideal is not a differential",
         "zero_means": "a source-licensed geometric receiver realizes the quotient", "status": "open",
         "guards": list(GUARDS), "fiber": fibre(authority="bounded-exact")},
        {"id": "T226-RESIDUAL-PLANAR-CONTEXT", "carrier": "t226-theory",
         "observer": "semantic presentation completeness", "kernel": "788 native components versus 302 semantic classes",
         "zero_means": "context closure and a complete checked presentation are established", "status": "open",
         "guards": list(GUARDS), "fiber": fibre(authority="bounded-exact")},
        {"id": "T226-RESIDUAL-BUILDING-GLOBAL", "carrier": "t226-theory",
         "observer": "building globalization", "kernel": "finite spherical W(3,2) only",
         "zero_means": "normalizer-compatible overlaps globalize to the required boundary map", "status": "open",
         "guards": list(GUARDS), "fiber": fibre(authority="finite-exact")},
        {"id": "T226-RESIDUAL-NONTATE", "carrier": "t226-theory",
         "observer": "classical Hodge algebraicity", "kernel": "named control is Tate",
         "zero_means": "a non-Tate same-object cycle packet passes all guards", "status": "open",
         "guards": list(GUARDS), "fiber": fibre(authority="bounded-source-exact")},
        {"id": "T226-RESIDUAL-DESCENT", "carrier": "t226-theory",
         "observer": "solid/perfectoid effectivity", "kernel": "one fixed finite-free ML tower",
         "zero_means": "finite-projective base change and named v-descent are constructed", "status": "open",
         "guards": list(GUARDS), "fiber": fibre(authority="bounded-source-exact")},
    ))
    return out


def atlas_bundle(lean, synthesis, ranking, pins):
    parent = fast_materialize(PARENT_ATLAS)
    new = atlas_additions(lean, synthesis, ranking)
    overlay = {key: value for key, value in parent.items() if key not in new}
    overlay.update({
        "format_version": 2,
        "identifier": "Coh_poly/Theory226-native-completion-building-second-halo-atlas/v1",
        "work": LAST_WORK, "parent": PARENT_ATLAS,
        "grammar": "atlas-deltas/theory226/grammar-manifest.json",
        "halo": "halo-deltas/theory226/manifest.json",
        "global_counts": {name: len(parent[name]) + len(new[name]) for name in COLLECTIONS},
        "new_counts": {name: len(new[name]) for name in COLLECTIONS},
        "global_frontiers": list(parent.get("global_frontiers", [])) + [row["id"] for row in new["residual_signatures"]],
        "aggregate_theorem": synthesis["aggregate_theorem"]["statement"],
        "authority": "kernel-checked, exact-computational, source-scoped, manual-scoped, proposal-only, and open remain separate",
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
        deltas[name] = {"path": f"atlas-deltas/theory226/atlas/{name}.jsonl",
                        "file_sha256": hashlib.sha256(raw).hexdigest(), "record_count": len(rows)}
    p = pins["pins"]
    manifest = {
        "format_version": 2, "parent_manifest": PARENT_ATLAS,
        "parent_manifest_sha256": p["atlas_manifest_sha256"],
        "parent_semantic_digest": p["atlas_target_digest"], "collections": collections,
        "deltas": deltas, "top_level_overlay": overlay, "target_semantic_digest": digest_value(target),
    }
    return parent, new, target, raws, manifest


def halo_manifest():
    rows = []
    for path in sorted((ROOT / "halo-runs/theory226").glob("*.json")):
        packet = load(path)
        if not valid_digest(packet):
            raise PublicationError(f"invalid halo packet digest: {path}")
        rows.append({"path": str(path.relative_to(ROOT)), "schema": packet["schema"],
                     "digest": packet["digest"], "sha256": file_digest(path)})
    if len(rows) != 28:
        raise PublicationError(f"expected 28 halo packets, found {len(rows)}")
    return seal({
        "schema": "Theory226-halo-delta-manifest-v1", "campaign": "Theory226",
        "parent_manifest": "halo-deltas/theory225/manifest.json",
        "parent_manifest_sha256": file_digest("halo-deltas/theory225/manifest.json"),
        "run_manifest": "halo-runs/theory226/run-manifest.json", "packets": rows,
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
    relation_ids = node_ids | {row["id"] for row in target["edges"]} | {row["id"] for row in target["higher_cells"]}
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
    discoveries = "\n".join(f"- {row}." for row in synthesis["discovery_summary"])
    successors = "\n".join(
        f"{row['rank']}. **{row['frontier']}** — {row['aim']}." for row in ranking["candidates"])
    counts = atlas_manifest["top_level_overlay"]["global_counts"]
    theorem = synthesis["aggregate_theorem"]
    return f"""# Theory 226: Native Obstructions, Exact Alternatives, and a Second Recurrent Halo

Theory226 is the second full campaign under the recurrent benchmark-halo protocol. It makes a
decisive exact attack on harmonic naturality, develops typed alternatives, completes a bounded
planar critical-pair system, constructs a native thick-building client, and keeps theorem,
computation, source, review, and proposal authority separate. The governing rule is **freeze
evidence, not ontology**.

## Aggregate theorem

{theorem['statement']}

Scope: {', '.join(theorem['scope'])}. The formal export is deliberately selective: {theorem['formal_scope']}

## Main discoveries

{discoveries}

## Recurrent benchmark halo

Four genuinely fresh blind/conditioned roles produced digest-parented deltas. The exact Kähler
obstruction and native finite-building stage triggered the two allowed bounded deep attacks.
All {synthesis['benchmark_state']['hard_obligations']} standing hard obligations remain open and
there were no automatic promotions.

## Global atlas

The append-only atlas now contains {counts['nodes']} nodes, {counts['edges']} edges,
{counts['higher_cells']} higher cells, {counts['proof_routes']} proof routes, and
{counts['residual_signatures']} residual signatures. It stores native no-go results beside
quotient, completion, modified-arrow, and dilation alternatives without identifying them.

## Successor frontier

{successors}

## Closure

Publication panel: `{panel['digest']}`. The 640-work ledger, 20 phase panels, 28 halo packets,
42 deterministic replay checks, 59-declaration/21-theorem selective Lean export, two independent
reviews, grammar reconstruction, and atlas reconstruction pass. Lean checks reusable algebraic
kernels, not the matrix enumerations, source theorems, or role chronology. No hard benchmark
obligation, complete planar presentation, measurable rigidity theorem, general Hodge theorem,
or general solid/perfectoid descent theorem is claimed.
"""


def build(write=False):
    synthesis = load("theory226-synthesis.json")
    pins, complete = parent_pins(), completeness()
    assurance_packet, lean = assurance()
    ranking, halo = ranking_packet(synthesis), halo_manifest()
    _parent_grammar, grammar_rows, grammar_raw, grammar_manifest = grammar_bundle(pins)
    atlas_parent, atlas_new, atlas_target, atlas_raw, atlas_manifest = atlas_bundle(
        lean, synthesis, ranking, pins)
    validate_atlas(atlas_parent, atlas_new, atlas_target)
    benchmark_count = sum(row["id"].startswith("T226-RESIDUAL-BENCHMARK-")
                          for row in atlas_new["residual_signatures"])
    checks = {
        "parent_pins_valid": valid_digest(pins),
        "parent_atlas_digest_expected": pins["pins"]["atlas_target_digest"] == "50a0029c697d5c2bfa8e12041cb0d39f3090f956d87c88eb46a96bc05d9166b3",
        "parent_grammar_digest_expected": pins["pins"]["grammar_target_digest"] == "80f521ba8ba48c2aa6ff4deda770ad86646abb9bf73235a26f034c456bd63b58",
        "campaign_complete": complete["receipt_count"] == 640 and complete["phase_count"] == 20,
        "formal_assurance": all(assurance_packet["checks"].values()),
        "twenty_five_executable_schemas": sum(row["semantic_executable"] for row in grammar_rows) == len(SCHEMAS) == 25,
        "sixteen_typed_coordinates": sum(row.get("lineage") == "theory226-coordinate" for row in atlas_new["nodes"]) == 16,
        "twelve_cross_chart_cells": len(atlas_new["higher_cells"]) == 12,
        "fifteen_benchmark_residuals": benchmark_count == 15,
        "twenty_eight_halo_packets": halo["packet_count"] == 28,
        "thirty_five_adjudications": len(load("theory226-adjudication.json")["adjudications"]) == 35,
        "atlas_referential_integrity": True,
        "native_no_go_retained": load("theory226-harmonic-native.json")["minimal_occurrence_completion"]["dimensions"] == {"codomain": 42, "cokernel": 5, "domain": 51, "image": 37, "kernel": 14},
        "planar_bounded_confluence_retained": load("theory226-planar-completion.json")["completed_system"]["unjoinable"] == 0,
        "fifteen_hard_obligations_open": synthesis["benchmark_state"]["hard_obligations"] == 15 and not synthesis["benchmark_state"]["hard_discharges"],
        "five_successors_retained": len(ranking["candidates"]) == 5,
        "historical_work_replays_zero": complete["historical_work_replays"] == 0,
        "automatic_promotions_zero": complete["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory226-publication-panel-v1", "theory": 226,
        "parent_pins_digest": pins["digest"], "completeness_digest": complete["digest"],
        "assurance_digest": assurance_packet["digest"], "ranking_digest": ranking["digest"],
        "halo_manifest_digest": halo["digest"], "grammar_target_digest": grammar_manifest["target_digest"],
        "atlas_target_digest": atlas_manifest["target_semantic_digest"],
        "historical_work_replays": 0, "historical_artifact_backtests": 0, "automatic_promotions": 0,
    }, checks)
    if panel["failures"]:
        raise PublicationError(f"publication panel failed: {checks}")
    outputs = {
        ROOT / "theory226-parent-pins.json": json_bytes(pins),
        ROOT / "theory226-campaign-completeness.json": json_bytes(complete),
        ROOT / "theory226-publication-assurance.json": json_bytes(assurance_packet),
        ROOT / "theory226-successor-ranking.json": json_bytes(ranking),
        ROOT / "theory226-closure-panel.json": json_bytes(panel),
        ROOT / "theory-226.md": synthesis_document(panel, synthesis, ranking, atlas_manifest).encode(),
        DIRECTORY / "grammar.jsonl": grammar_raw,
        DIRECTORY / "grammar-manifest.json": json_bytes(grammar_manifest),
        ATLAS_DIRECTORY / "manifest.json": json_bytes(atlas_manifest),
        HALO_DIRECTORY / "manifest.json": json_bytes(halo),
    }
    for name, raw in atlas_raw.items():
        outputs[ATLAS_DIRECTORY / f"{name}.jsonl"] = raw
    if write:
        install(outputs)
        grammar = reconstruct_grammar("atlas-deltas/theory226/grammar-manifest.json")
        atlas = fast_materialize("atlas-deltas/theory226/atlas/manifest.json")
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
