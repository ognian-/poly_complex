#!/usr/bin/env python3
"""Append-only v5 standing benchmark registry for Theory227."""
from __future__ import annotations

import argparse
import copy
import json

from theory227_common import ROOT, file_digest, finalize_panel, load, seal, valid_digest, write_json


CLIENTS = ("classical-hodge", "categorical-kahler", "discrete-lie",
           "condensed-perfectoid")
PRE_FRONTIER_COMMIT = "90d7725b0d815b44b8d78daa6ca9c2892f5ae7c6"


def certificate(path, result, scope, outputs):
    return {"path": path, "digest": result["digest"], "scope": scope,
            "output_types": list(outputs), "bounded": True,
            "standing_hard_discharge": False}


def build(write=False):
    # Read the immutable parent, not the conventional manifest that this
    # builder itself advances to v5.
    prior_manifest = load("benchmark-clients/manifest-v4.json")
    if prior_manifest.get("schema") != "BenchmarkClientManifest-v4" or not valid_digest(prior_manifest):
        raise RuntimeError("Theory227 must extend the frozen v4 benchmark registry")
    prior = {name: load(f"benchmark-clients/{name}-v4.json") for name in CLIENTS}
    harmonic = load("theory227-harmonic-receiver.json")
    building = load("theory227-building-overlap.json")
    named = load("theory227-named-clients.json")
    planar = load("theory227-planar-context.json")
    atlas = load("atlas-deltas/theory226/atlas/manifest.json")
    grammar = load("atlas-deltas/theory226/grammar-manifest.json")

    advances = {
        "classical-hodge": [
            "NonCMEProductDivisorPacket227",
            "non-Tate ambient Hodge profile (1,4,1)",
            "three same-object divisor classes span rational Hdg2 in codimension one",
        ],
        "categorical-kahler": [
            "Full24AddressRelationOrbit",
            "Leakage24(51->144;rank39,ker12,coker105)",
            "CurvedRelationDiracMomentSeparator",
            "SameCarrierSixIntoFourNativeObstruction",
        ],
        "discrete-lie": [
            "InducedD8SourceReplacement",
            "W33ExactApartmentOverlapNerve",
            "NonsplitNormalizerExtension(C2^2,D8)",
        ],
        "condensed-perfectoid": [
            "NonfreeFiniteProjectiveComponentPacket",
            "SplitFiniteVCoverEffectiveEqualizer",
            "DualizableTensorLimitComparison",
        ],
    }
    partial = {
        "classical-hodge": [certificate(
            "theory227-named-clients.json", named,
            "X=E x E for one named non-CM elliptic curve; rational codimension-one classes only",
            ("NonTateAmbientHodgePacket", "SameObjectDivisorCycleMap", "HodgeTypeControl"))],
        "categorical-kahler": [certificate(
            "theory227-harmonic-receiver.json", harmonic,
            "x=4 finite rational relation carrier, all 24 addresses; source license remains absent",
            ("CurvedRelationPacket", "NativeReceiverObstruction", "LeakageCompletionProfile"))],
        "discrete-lie": [certificate(
            "theory227-building-overlap.json", building,
            "finite spherical W(3,3), induced source and complete finite apartment census",
            ("EquivariantReplacementSpan", "FiniteApartmentOverlapPacket", "NormalizerExtension"))],
        "condensed-perfectoid": [certificate(
            "theory227-named-clients.json", named,
            "one disconnected perfectoid coefficient, one idempotent projective, one split finite v-cover",
            ("FiniteProjectiveComparison", "AlgebraicSplitDescentOnVCover", "IdempotentLimitComparison"))],
    }
    next_inputs = {
        "classical-hodge": "a named higher-codimension non-Tate primitive class and executable cycle producer or exact obstruction",
        "categorical-kahler": "an upstream doubled-quiver/source presentation realizing all relation generators, star, theta, positivity, and nonlinear moment",
        "discrete-lie": "a measurable boundary/action-groupoid input beyond the finite W(3,3) apartment nerve",
        "condensed-perfectoid": "a nonsplit v-cover with effective solid descent and a choice-independent perfectoid realization",
    }

    specs = []
    for name in CLIENTS:
        spec = copy.deepcopy(prior[name]); spec.pop("digest", None)
        spec["schema"] = "BenchmarkClientSpec-v5"; spec["spec_version"] = 5
        spec["previous_packet_digest"] = prior[name]["digest"]
        spec["version_pins"] = {
            "project_commit": PRE_FRONTIER_COMMIT,
            "atlas_manifest_sha256": file_digest("atlas-deltas/theory226/atlas/manifest.json"),
            "atlas_semantic_digest": atlas["target_semantic_digest"],
            "grammar_manifest_sha256": file_digest("atlas-deltas/theory226/grammar-manifest.json"),
            "grammar_digest": grammar["target_digest"],
            "source_policy": "primary/source authority remains claim-local",
        }
        spec["campaign_state"] = {
            "campaign": "Theory227", "hard_discharges": [],
            "bounded_advances": advances[name],
            "bounded_partial_witnesses": partial[name],
            "next_exact_input": next_inputs[name],
            "cross_cutting_planar_digest": planar["digest"],
            "authority": "append-only bounded campaign delta; standing identity retained",
        }
        specs.append(seal(spec))

    entries = [{"client_id": row["client_id"],
                "path": f"benchmark-clients/{row['client_id']}-v5.json",
                "digest": row["digest"], "spec_version": 5} for row in specs]
    manifest = seal({
        "schema": "BenchmarkClientManifest-v5", "registry_version": 5,
        "previous_manifest_digest": prior_manifest["digest"],
        "previous_manifest_path": "benchmark-clients/manifest-v4.json",
        "clients": entries,
        "policy": "stable identities, append-only specification versions, fresh sentinels",
        "hard_discharge_count": 0, "automatic_promotions": 0,
    })
    ids = [item["id"] for row in specs for item in row["hard_obligations"]]
    result = seal({
        "schema": "Theory227-standing-benchmark-registry-v5",
        "manifest": manifest["digest"], "client_count": len(specs),
        "hard_obligation_count": len(ids),
        "open_hard_obligation_count": sum(
            item.get("status") == "open" for row in specs for item in row["hard_obligations"]),
        "bounded_partial_witness_count": sum(len(value) for value in partial.values()),
        "hard_discharges": [], "client_ids": list(CLIENTS),
        "authority": "bounded clients do not discharge standing universal/global obligations",
        "automatic_promotions": 0,
    })
    checks = {
        "prior_v4_valid": prior_manifest["registry_version"] == 4 and valid_digest(prior_manifest),
        "four_stable_clients": {row["client_id"] for row in specs} == set(CLIENTS),
        "fifteen_unique_obligations": len(ids) == len(set(ids)) == 15,
        "all_fifteen_open": result["open_hard_obligation_count"] == 15,
        "all_v5_valid": all(valid_digest(row) for row in specs),
        "all_point_to_v4": all(row["previous_packet_digest"] == prior[row["client_id"]]["digest"] for row in specs),
        "one_partial_per_client": result["bounded_partial_witness_count"] == 4,
        "partials_never_discharge": all(not item["standing_hard_discharge"] for values in partial.values() for item in values),
        "manifest_valid": valid_digest(manifest),
        "harmonic_source_debt_retained": harmonic["source_license_verdict"]["status"] == "not supplied",
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory227-halo-registry-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        # Preserve a stable v4 path before advancing the conventional manifest.
        v4_path = ROOT / "benchmark-clients/manifest-v4.json"
        if not v4_path.exists():
            write_json(v4_path, prior_manifest)
        for row, entry in zip(specs, entries):
            write_json(ROOT / entry["path"], row)
        write_json(ROOT / "benchmark-clients/manifest.json", manifest)
        write_json(ROOT / "theory227-halo-registry.json", result)
        write_json(ROOT / "theory227-halo-registry-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "open": result["open_hard_obligation_count"],
                      "partials": result["bounded_partial_witness_count"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
