#!/usr/bin/env python3
"""Append-only v4 standing benchmark registry for Theory226."""
from __future__ import annotations

import argparse
import copy
import json

from theory226_common import (ROOT, file_digest, finalize_panel, load, seal,
                              valid_digest, write_json)


CLIENTS = ("classical-hodge", "categorical-kahler", "discrete-lie",
           "condensed-perfectoid")
PRE_FRONTIER_COMMIT = "063d3953c"
FROZEN_V3_DIGEST = "96b2d2759998f7767c197416a378f5ef90e7c77d4829a896539ad29584699bd4"


def frozen_manifest(write):
    path = ROOT / "benchmark-clients/manifest-v3.json"
    if path.exists():
        prior = load(path)
    else:
        prior = load("benchmark-clients/manifest.json")
        if write:
            write_json(path, prior)
    if (prior.get("schema") != "BenchmarkClientManifest-v3"
            or prior.get("registry_version") != 3
            or prior.get("digest") != FROZEN_V3_DIGEST
            or not valid_digest(prior)):
        raise RuntimeError("benchmark manifest-v3 is not the frozen Theory225 predecessor")
    return prior


def certificate(path, result, scope, output_types):
    return {"path": path, "digest": result["digest"], "scope": scope,
            "output_types": list(output_types), "bounded": True,
            "standing_hard_discharge": False}


def build(write=False):
    prior_manifest = frozen_manifest(write)
    prior = {name: load(f"benchmark-clients/{name}-v3.json") for name in CLIENTS}
    native = load("theory226-harmonic-native.json")
    extension = load("theory226-harmonic-extension.json")
    building = load("theory226-lie-w2.json")
    named = load("theory226-named-clients.json")
    atlas = load("atlas-deltas/theory225/atlas/manifest.json")
    grammar = load("atlas-deltas/theory225/grammar-manifest.json")

    advances = {
        "classical-hodge": [
            "F1SameObjectCyclePeriod226",
            "F1 rational cycle span in codimensions 0,1,2",
            "Tate-normalized same-object filtered comparison",
        ],
        "categorical-kahler": [
            "SameCarrierNativeProjectionNoGo",
            "MinimalLeakageCompletion(rank=37)",
            "RotationSaturatedGreenTransgression",
            "SevenCopyAddressedMetricLift",
        ],
        "discrete-lie": [
            "W(3,2) native D8-equivariant apartment inclusion",
            "RelativeBuildingHomology(rank=15)",
            "NormalizerCharacter(2Reg-epsilon)",
        ],
        "condensed-perfectoid": [
            "PerfectoidFiniteFreeTensorLimit226",
            "A-linear finite-free tensor rank 2x3=6",
            "Mittag-Leffler tensor/cofiltered-limit exchange",
        ],
    }
    partial = {
        "classical-hodge": [certificate(
            "theory226-named-clients.json", named,
            "X=F1_Q only, p=0,1,2; universal smooth-projective quantifier excluded",
            ["CycleClassMap", "AlgebraicCycleFamily", "FilteredPeriodComparison"])],
        "categorical-kahler": [certificate(
            "theory226-harmonic-extension.json", extension,
            "finite x=4 relation-Hodge carrier plus parameter-sampled addressed metric lift",
            ["HarmonicNaturalityObstruction", "GreenTransgression", "AddressedMetricLift"])],
        "discrete-lie": [certificate(
            "theory226-lie-w2.json", building,
            "finite spherical W(3,2), apartment normalizer D8; no measurable boundary/global rigidity",
            ["EquivariantChainMap", "RelativeBuildingPacket"])],
        "condensed-perfectoid": [certificate(
            "theory226-named-clients.json", named,
            "fixed integral-perfectoid A, M=A^2, N=A^3, quotient tower A/2^m",
            ["FiniteFreeCondensedComparison", "TensorLimitExchange", "SolidBaseChangeShadow"])],
    }
    next_inputs = {
        "classical-hodge": "non-Tate named smooth-projective primitive class with executable cycle producer",
        "categorical-kahler": "native geometric realization of the leakage/Green auxiliary carrier and nonlinear response",
        "discrete-lie": "D8-equivariant noncrossing source or replacement span, then measurable apartment gluing",
        "condensed-perfectoid": "executed v-cover descent datum and effective global section beyond finite-free coordinates",
    }

    specs = []
    for name in CLIENTS:
        spec = copy.deepcopy(prior[name]); spec.pop("digest", None)
        spec["schema"] = "BenchmarkClientSpec-v4"; spec["spec_version"] = 4
        spec["previous_packet_digest"] = prior[name]["digest"]
        spec["version_pins"] = {
            "project_commit": PRE_FRONTIER_COMMIT,
            "atlas_manifest_sha256": file_digest("atlas-deltas/theory225/atlas/manifest.json"),
            "atlas_semantic_digest": atlas["target_semantic_digest"],
            "grammar_manifest_sha256": file_digest("atlas-deltas/theory225/grammar-manifest.json"),
            "grammar_digest": grammar["target_digest"],
            "source_policy": "primary-source versions pinned by each evidence packet",
        }
        spec["campaign_state"] = {
            "campaign": "Theory226", "hard_discharges": [],
            "bounded_advances": advances[name],
            "bounded_partial_witnesses": partial[name],
            "next_exact_input": next_inputs[name],
            "authority": "append-only bounded campaign delta; standing identity retained",
        }
        specs.append(seal(spec))

    entries = [{"client_id": row["client_id"],
                "path": f"benchmark-clients/{row['client_id']}-v4.json",
                "digest": row["digest"], "spec_version": 4} for row in specs]
    manifest = seal({
        "schema": "BenchmarkClientManifest-v4", "registry_version": 4,
        "previous_manifest_digest": prior_manifest["digest"],
        "previous_manifest_path": "benchmark-clients/manifest-v3.json",
        "clients": entries,
        "policy": "stable identities, append-only specification versions, fresh sentinels",
        "hard_discharge_count": 0, "automatic_promotions": 0,
    })
    result = seal({
        "schema": "Theory226-standing-benchmark-registry-v4",
        "manifest": manifest["digest"], "client_count": len(specs),
        "hard_obligation_count": sum(len(row["hard_obligations"]) for row in specs),
        "open_hard_obligation_count": sum(
            item.get("status") == "open" for row in specs for item in row["hard_obligations"]),
        "bounded_partial_witness_count": sum(len(partial[name]) for name in CLIENTS),
        "hard_discharges": [], "client_ids": list(CLIENTS),
        "authority": "append-only registry; bounded instances do not discharge standing universal/global obligations",
        "automatic_promotions": 0,
    })
    ids = [item["id"] for row in specs for item in row["hard_obligations"]]
    checks = {
        "frozen_v3_manifest_retained": prior_manifest["digest"] == FROZEN_V3_DIGEST,
        "four_stable_clients": len(specs) == 4 and {row["client_id"] for row in specs} == set(CLIENTS),
        "fifteen_stable_unique_obligations": len(ids) == len(set(ids)) == 15,
        "all_fifteen_stay_open": result["open_hard_obligation_count"] == 15,
        "all_v4_digests_valid": all(valid_digest(row) for row in specs),
        "all_point_to_v3": all(row["previous_packet_digest"] == prior[row["client_id"]]["digest"]
                                 for row in specs),
        "one_partial_packet_per_client": result["bounded_partial_witness_count"] == 4,
        "every_partial_is_bounded_not_discharge": all(
            item["bounded"] and not item["standing_hard_discharge"]
            for name in CLIENTS for item in partial[name]),
        "manifest_valid": valid_digest(manifest),
        "native_no_go_pinned": native["same_carrier_no_go"]["slot_leakage_ranks"] == [6] * 7,
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory226-halo-registry-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        for row, entry in zip(specs, entries):
            write_json(ROOT / entry["path"], row)
        write_json(ROOT / "benchmark-clients/manifest.json", manifest)
        write_json(ROOT / "theory226-halo-registry.json", result)
        write_json(ROOT / "theory226-halo-registry-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "open": result["open_hard_obligation_count"],
                      "partials": result["bounded_partial_witness_count"],
                      "hard_discharges": result["hard_discharges"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
