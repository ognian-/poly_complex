#!/usr/bin/env python3
"""Operational latent-object and Pareto construction synthesis."""
from __future__ import annotations

import argparse
import json

from theory219_common import ROOT, finalize_panel, load, seal, write_json


AXES = ("type_defect", "guard_debt", "boundary_defect", "observer_residual",
        "native_debt", "authority_debt", "complexity")


def candidate(identifier, client, shape, expression, latent, *,
              type_defect=0, guards=(), boundary_defect=0,
              observer_residual=0, native_debt=0, authority_debt=0,
              complexity=1, status="candidate"):
    return {
        "id": identifier, "client": client, "shape": shape,
        "expression": expression, "latent_objects": list(latent),
        "guard_debt_items": list(guards), "type_defect": type_defect,
        "guard_debt": len(guards), "boundary_defect": boundary_defect,
        "observer_residual": observer_residual, "native_debt": native_debt,
        "authority_debt": authority_debt, "complexity": complexity,
        "status": status,
    }


def dominates(left, right):
    weak = all(left[key] <= right[key] for key in AXES)
    strict = any(left[key] < right[key] for key in AXES)
    return weak and strict


def pareto(rows):
    return [row for row in rows if not any(
        other["id"] != row["id"] and dominates(other, row) for other in rows)]


def client_candidates():
    return {
        "folded-EML-branch-descent": [
            candidate("eml-global-sheet", "folded-EML-branch-descent", "map",
                      "FoldEMLTreeToDAG ; ChooseGlobalSheet", (),
                      guards=("fibre-constancy", "sharing-invariance"),
                      observer_residual=2, native_debt=1, complexity=2),
            candidate("eml-occurrence-routing", "folded-EML-branch-descent", "higher-diagram",
                      "OccurrenceRegistry x BranchAssignment -> SharedEMLDAG", ("OccurrenceRegistry",),
                      guards=("descent-on-shared-occurrences",), complexity=5),
            candidate("eml-sheet-span", "folded-EML-branch-descent", "span",
                      "EMLDAG <- SheetLocalSystem -> BranchResolvedDAG", ("SheetLocalSystem",),
                      guards=(), native_debt=1, authority_debt=1, complexity=7),
            candidate("eml-descent-cone", "folded-EML-branch-descent", "cone",
                      "Cone(branch disagreement on kernel-pair)", ("KernelPair",),
                      boundary_defect=1, observer_residual=1, complexity=6),
            candidate("eml-unindexed-detour", "folded-EML-branch-descent", "map",
                      "duplicate terms ; choose sheets ; refold", (),
                      guards=("fibre-constancy", "sharing-invariance", "refold-coherence"),
                      observer_residual=2, native_debt=2, authority_debt=1,
                      complexity=5, status="dominated-control"),
        ],
        "trace-spectrum-to-Fox": [
            candidate("spectral-atomic-direct", "trace-spectrum-to-Fox", "map",
                      "AtomicSpectrumToFoxSectors", (), type_defect=1, complexity=2,
                      status="exact-only-on-atomic-subspace"),
            candidate("spectral-measure-cospan", "trace-spectrum-to-Fox", "cospan",
                      "TraceMeasure -> MellinPacket <- DirectIntegralFoxFamily",
                      ("MellinPacket",), guards=("Fubini-Tonelli", "zero-mode-subtraction"),
                      complexity=5),
            candidate("spectral-direct-integral", "trace-spectrum-to-Fox", "higher-diagram",
                      "Integral(lambda |-> ExponentialFoxSector(lambda), dmu)",
                      ("MeasurableFoxField",), guards=("measurability", "integrability",
                      "named-log-branch"), complexity=4),
            candidate("spectral-moment-shadow", "trace-spectrum-to-Fox", "map",
                      "TraceMeasure -> finite Mellin moments", (),
                      observer_residual=3, authority_debt=1, complexity=1,
                      status="observer-shadow-only"),
        ],
        "deep-cycle-completion": [
            candidate("deep-residual-map", "deep-cycle-completion", "residual-map",
                      "DeepCycle -> NativeFiller + residual", (),
                      observer_residual=1, native_debt=1, complexity=2),
            candidate("deep-boundary-cone", "deep-cycle-completion", "cone",
                      "Cone(d5: DeepC5 -> DeepZ4)", (),
                      boundary_defect=0, complexity=5),
            candidate("deep-registry-fibre", "deep-cycle-completion", "fibre",
                      "Fibre(target in span(d5 | Registry_t))", ("RegistryFiltration",),
                      guards=("nested-registry",), complexity=4),
            candidate("deep-formal-adjunction", "deep-cycle-completion", "map",
                      "freely adjoin one filler", (), native_debt=4, complexity=1,
                      status="free-not-native"),
        ],
        "planar-to-tube": [
            candidate("planar-alternating-native", "planar-to-tube", "map",
                      "AlternatingPairingPlanarAction", (), type_defect=1,
                      complexity=3, status="exact-adjacent-receiver"),
            candidate("planar-Fuss-transfer-span", "planar-to-tube", "span",
                      "FussTrees <- ReceiverComparison -> AlternatingPairings",
                      ("FussTernaryToAlternatingPairing",),
                      guards=("colour", "cap-cup-intertwining"), native_debt=1,
                      authority_debt=1, complexity=7),
            candidate("planar-standard-invariant-cospan", "planar-to-tube", "cospan",
                      "PlanarAction -> StandardInvariant <- TubeCategory",
                      ("StandardInvariant", "VonNeumannCompletion"),
                      guards=("positive-Markov-trace",), native_debt=2, complexity=6),
            candidate("planar-loop-trace-shadow", "planar-to-tube", "trace",
                      "pairing union loop count", (), observer_residual=2,
                      complexity=1, status="observer-shadow-only"),
        ],
    }


def build(write=False):
    search = load("theory219-search.json")
    clients = {}
    for name, rows in client_candidates().items():
        front = pareto(rows)
        clients[name] = {
            "candidate_count": len(rows), "pareto_count": len(front),
            "candidates": rows, "pareto_front": [row["id"] for row in front],
            "dominated": [row["id"] for row in rows if row not in front],
        }
    shape_counts = {}
    for packet in clients.values():
        for row in packet["candidates"]:
            shape_counts[row["shape"]] = shape_counts.get(row["shape"], 0) + 1
    result = seal({
        "schema": "Theory219-latent-object-Pareto-synthesis-v1",
        "parent_search": search["digest"], "axes": list(AXES),
        "clients": clients, "shape_histogram": dict(sorted(shape_counts.items())),
        "semantics": (
            "A direct map, span, cospan, residual map, cone, fibre, trace, and higher diagram "
            "remain distinct constructions; Pareto pruning removes only coordinatewise domination."),
        "interpretive_gain": (
            "A latent object or non-map shape is itself a diagnosis of the missing mathematical bridge."),
        "automatic_promotions": 0,
    })
    all_rows = [row for packet in clients.values() for row in packet["candidates"]]
    checks = {
        "four_clients": len(clients) == 4,
        "seventeen_alternatives": len(all_rows) == 17,
        "all_seven_axes_operational": set(AXES) <= all_rows[0].keys(),
        "multiple_shapes": len(shape_counts) >= 7,
        "incomparable_fronts_retained": all(packet["pareto_count"] >= 2
                                             for packet in clients.values()),
        "some_dominated_routes_pruned": any(packet["dominated"] for packet in clients.values()),
        "latent_objects_named": sum(bool(row["latent_objects"]) for row in all_rows) >= 7,
        "observer_shadows_not_identifications": all(
            row["observer_residual"] > 0 for row in all_rows
            if row["status"] == "observer-shadow-only"),
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory219-latent-object-Pareto-synthesis-panel-v1",
        "result_digest": result["digest"],
    }, checks)
    if write:
        write_json(ROOT / "theory219-pareto.json", result)
        write_json(ROOT / "theory219-pareto-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "fronts": {key: value["pareto_front"]
                                 for key, value in result["clients"].items()},
                      "shapes": result["shape_histogram"]}, indent=2))
    if panel["failures"]:
        print(json.dumps({k: v for k, v in panel["checks"].items() if not v}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
