#!/usr/bin/env python3
"""Append-only v3 standing-client registry for the Theory225 halo.

The discrete-Lie client gains an explicitly coefficient-scoped bounded
Reynolds witness.  It does not discharge the standing globalization-level
chain-map obligation because it is neither a native map nor a thick-building
comparison.
"""
from __future__ import annotations

import argparse
import copy
import json

from theory225_common import (ROOT, file_digest, finalize_panel, load, seal,
                              valid_digest, write_json)


CLIENTS = ("classical-hodge", "categorical-kahler", "discrete-lie",
           "condensed-perfectoid")
PRE_FRONTIER_COMMIT = "6b5cfc840"
FROZEN_V2_MANIFEST_DIGEST = "55cee5737b3ace9a63b86493d5f5ffdee01cb906683b1d16f62bd73dd815491f"


def reseal(value):
    value = copy.deepcopy(value)
    value.pop("digest", None)
    return seal(value)


def build(write=False):
    # The predecessor is immutable. Never derive it from the current manifest:
    # doing so makes a deterministic v3 replay overwrite its own v2 parent.
    prior_manifest = load("benchmark-clients/manifest-v2.json")
    if (prior_manifest.get("schema") != "BenchmarkClientManifest-v2"
            or prior_manifest.get("registry_version") != 2
            or prior_manifest.get("digest") != FROZEN_V2_MANIFEST_DIGEST
            or not valid_digest(prior_manifest)):
        raise RuntimeError("benchmark manifest-v2 is not the frozen Theory224 predecessor")
    prior = {name: load(f"benchmark-clients/{name}-v2.json") for name in CLIENTS}
    coxeter = load("theory225-coxeter.json")
    atlas_manifest = load("atlas-deltas/theory224/atlas/manifest.json")
    grammar_manifest = load("atlas-deltas/theory224/grammar-manifest.json")
    specs = []
    for name in CLIENTS:
        spec = copy.deepcopy(prior[name])
        spec.pop("digest", None)
        spec["schema"] = "BenchmarkClientSpec-v3"
        spec["spec_version"] = 3
        spec["previous_packet_digest"] = prior[name]["digest"]
        spec["version_pins"] = {
            "project_commit": PRE_FRONTIER_COMMIT,
            "atlas_manifest_sha256": file_digest("atlas-deltas/theory224/atlas/manifest.json"),
            "atlas_semantic_digest": atlas_manifest["target_semantic_digest"],
            "grammar_manifest_sha256": file_digest("atlas-deltas/theory224/grammar-manifest.json"),
            "grammar_digest": grammar_manifest["target_digest"],
            "source_policy": "primary-source versions pinned by each evidence packet",
        }
        spec["campaign_state"] = {
            "campaign": "Theory225",
            "hard_discharges": [],
            "bounded_advances": [],
            "authority": "append-only campaign delta; standing identity retained",
        }
        if name == "categorical-kahler":
            spec["campaign_state"]["bounded_advances"] = [
                "RelationHarmonicCompression",
                "ReverseLeakageCone(14,5)",
                "SourceMomentResidualAsRelationEnergy",
            ]
        if name == "discrete-lie":
            certificate = {
                "path": "theory225-coxeter.json",
                "digest": coxeter["digest"],
                "coefficient_ring": "Z[1/2]",
                "construction": "Phi=F/4",
                "scope": "B2/C4 source and rotating apartment target",
                "native_realization": False,
            }
            spec["campaign_state"]["bounded_partial_witnesses"] = [
                {"id": "LIE-EQUIVARIANT-CHAIN-MAP", "certificate": certificate,
                 "qualifier": "coefficient-scoped thin-apartment chain correspondence only"}
            ]
            spec["campaign_state"]["bounded_advances"] = [
                "IsotropyDenominator(Z/4)", "ApartmentOrientation(Z)",
                "BuildingThickness(q^4-1)", "FixedPointNativeMapObstruction",
            ]
        specs.append(seal(spec))

    entries = [{"client_id": row["client_id"],
                "path": f"benchmark-clients/{row['client_id']}-v3.json",
                "digest": row["digest"], "spec_version": 3} for row in specs]
    manifest = seal({
        "schema": "BenchmarkClientManifest-v3", "registry_version": 3,
        "previous_manifest_digest": prior_manifest["digest"],
        "previous_manifest_path": "benchmark-clients/manifest-v2.json",
        "clients": entries,
        "policy": "stable identities, append-only specification versions, fresh agents",
        "hard_discharge_count": 0,
        "automatic_promotions": 0,
    })
    result = seal({
        "schema": "Theory225-standing-benchmark-registry-v3",
        "manifest": manifest["digest"], "client_count": len(specs),
        "hard_obligation_count": sum(len(row["hard_obligations"]) for row in specs),
        "open_hard_obligation_count": sum(
            item.get("status") == "open" for row in specs for item in row["hard_obligations"]),
        "hard_discharges": [],
        "bounded_partial_witnesses": ["LIE-EQUIVARIANT-CHAIN-MAP@B2/C4,Z[1/2]"],
        "client_ids": [row["client_id"] for row in specs],
        "authority": "append-only standing-client update backed by exact coefficient-scoped certificate",
        "automatic_promotions": 0,
    })
    ids = [item["id"] for row in specs for item in row["hard_obligations"]]
    lie = next(row for row in specs if row["client_id"] == "discrete-lie")
    checks = {
        "four_standing_clients": len(specs) == 4,
        "stable_unique_client_ids": len(set(result["client_ids"])) == 4,
        "fifteen_stable_obligation_ids": len(ids) == len(set(ids)) == 15,
        "fifteen_open_after_bounded_partial_witness": result["open_hard_obligation_count"] == 15,
        "all_spec_digests_valid": all(valid_digest(row) for row in specs),
        "all_specs_point_to_v2": all(row["previous_packet_digest"] == prior[row["client_id"]]["digest"]
                                      for row in specs),
        "one_named_coefficient_scoped_partial_witness": lie["campaign_state"]
            ["bounded_partial_witnesses"][0]
            ["id"] == "LIE-EQUIVARIANT-CHAIN-MAP",
        "native_realization_not_inferred": not lie["campaign_state"]
            ["bounded_partial_witnesses"][0]
            ["certificate"]["native_realization"],
        "manifest_digest_valid": valid_digest(manifest),
        "frozen_v2_manifest_retained": prior_manifest["digest"] == FROZEN_V2_MANIFEST_DIGEST,
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory225-halo-registry-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        for row, entry in zip(specs, entries):
            write_json(ROOT / entry["path"], row)
        write_json(ROOT / "benchmark-clients/manifest.json", manifest)
        write_json(ROOT / "theory225-halo-registry.json", result)
        write_json(ROOT / "theory225-halo-registry-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "hard_discharges": result["hard_discharges"],
                      "partial_witnesses": result["bounded_partial_witnesses"],
                      "open": result["open_hard_obligation_count"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
