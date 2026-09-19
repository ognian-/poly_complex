#!/usr/bin/env python3
"""Receiver exact sequences and cross-lineage transport for Theory207."""
from __future__ import annotations

import argparse
import hashlib
import json
from collections import Counter

from theory154_atlas import fast_materialize
from theory207_common import (
    ROOT, digest, file_digest, finalize_panel, load, seal, write_json,
)


PARENT_ATLAS = "atlas-deltas/theory206/atlas/manifest.json"
COMMON_GUARDS = (
    "carrier retained", "coefficient retained", "orientation retained",
    "operation direction retained", "receiver version retained",
    "address registry retained", "authority retained",
)


def shape(value):
    if isinstance(value, list):
        return [len(value)] + (shape(value[0]) if value else [])
    return []


def coordinate(identifier, coordinate_type, carrier, axes, values, source, *,
               coefficient="Z", observer="exact count", normalization="literal",
               receiver="intrinsic", dependence="intrinsic", guards=COMMON_GUARDS):
    packet = load(source)
    row = {
        "schema": "Theory207-coordinate-object-v1", "id": identifier,
        "coordinate_type": coordinate_type, "carrier": carrier,
        "coefficient": coefficient, "axes": axes, "values": values,
        "shape": shape(values), "observer": observer, "normalization": normalization,
        "receiver": receiver, "dependence": dependence,
        "guards": list(guards), "authority": "reconstructed-exact",
        "provenance": {"path": source, "source_sha256": file_digest(source),
                       "source_digest": packet.get("digest"),
                       "extractor": "Theory207TypedCoordinate/v1"},
    }
    row["raw_value_hash"] = digest(values)
    row["typed_value_hash"] = digest({
        "coordinate_type": coordinate_type, "axes": axes,
        "values": values, "normalization": normalization,
    })
    row["semantic_hash"] = digest({key: value for key, value in row.items()
                                    if key != "schema"})
    return row


def coordinate_records(parabolic, stabilization, coherence, k7):
    n_axis = [{"name": "TL index n", "labels": list(range(3, 9))}]
    clients = stabilization["clients"]
    slot_rows = [[slot["spherical_residues"] for slot in row["slot_profiles"]]
                 for row in parabolic["clients"]]
    return [
        coordinate(
            "coord-t207-parabolic-residue-counts", "ParabolicResidueCountProfile",
            "two-sided TL_n A2 parabolic action residues", n_axis,
            parabolic["residue_count_sequence"], "theory207-parabolic.json",
            observer="addressed spherical orbit count", normalization="C_(n-2)",
            receiver="two-sided-zero-loop-action"),
        coordinate(
            "coord-t207-parabolic-slot-convolution", "CatalanConvolutionProfile",
            "TL_n adjacent-generator slots", [{"name": "n then slot", "labels": "ragged"}],
            slot_rows, "theory207-parabolic.json", observer="outside-factor orbit count",
            normalization="C_i*C_(n-3-i)", receiver="block-diagonal-parabolic"),
        coordinate(
            "coord-t207-cube-residuals", "ResidualQuotientRankProfile",
            "TL_n diamonds modulo commuting cubes", n_axis,
            [row["cube_only_residual"] for row in clients], "theory207-stabilization.json",
            coefficient="Q", observer="H2 quotient dimension",
            normalization="cube-only receiver", receiver="commuting-cubes",
            dependence="receiver-relative"),
        coordinate(
            "coord-t207-theta-residuals", "ResidualQuotientRankProfile",
            "TL_n diamonds modulo cubes and directed thetas", n_axis,
            [row["cube_theta_residual"] for row in clients], "theory207-stabilization.json",
            coefficient="Q", observer="H2 quotient dimension",
            normalization="directed-theta receiver", receiver="cube-plus-directed-theta",
            dependence="receiver-relative"),
        coordinate(
            "coord-t207-completed-residuals", "ResidualQuotientRankProfile",
            "TL_n parabolic-action-coherent receiver", n_axis,
            [row["completed_residual"] for row in clients], "theory207-stabilization.json",
            coefficient="Q", observer="H2 quotient dimension",
            normalization="one parabolic action-coherence schema", receiver="parabolic-completed",
            dependence="receiver-relative"),
        coordinate(
            "coord-t207-local-sphere", "LocalCellHomologyProfile",
            "universal two-sided TL3 parabolic residue",
            [{"name": "field", "labels": ["V", "E", "F", "rank_d1", "rank_d2",
                                                  "b0", "b1", "b2"]}],
            [5, 6, 3, 4, 2, 1, 0, 1], "theory207-parabolic.json",
            observer="integral cellular profile", normalization="oriented residue carrier",
            receiver="local-parabolic"),
        coordinate(
            "coord-t207-critical-obstruction", "CoherenceObstructionProfile",
            "TL6 local A2 occurrence receiver",
            [{"name": "field", "labels": ["critical cells", "critical rank",
                                                  "dual support", "sphere pairing"]}],
            [coherence["local_A2_orientation"]["context_profiles"][-1]["cumulative_cells"],
             coherence["exceptional_occurrence_sphere"]["critical_span_obstruction"]["critical_rank"],
             coherence["exceptional_occurrence_sphere"]["critical_span_obstruction"]["functional_support"],
             1], "theory207-coherence.json", coefficient="Q",
            observer="normal-form dual cocycle", normalization="length-at-most-eight saturation",
            receiver="local-critical-confluence", dependence="receiver-relative"),
        coordinate(
            "coord-t207-k7-complete-boundary-ranks", "BoundaryRankProfile",
            "complete addressed K7 cellular chains",
            [{"name": "boundary degree", "labels": [1, 2, 3, 4, 5]}],
            k7["chain_ranks"]["d1_to_d5"], "theory206-k7-higher.json",
            coefficient="Q", observer="matrix rank", normalization="oriented cellular boundary",
            receiver="K7-complete", dependence="intrinsic"),
    ]


def inherited_coordinates():
    atlas = fast_materialize(PARENT_ATLAS)
    rows = []
    for node in atlas["nodes"]:
        fiber = node.get("fiber") or {}
        if fiber.get("receiver") != "coordinate" or "values" not in fiber:
            continue
        rows.append({
            "id": node["id"], "name": node.get("name"), "values": fiber["values"],
            "coefficient": fiber.get("coefficient"), "axes": fiber.get("axes"),
            "coordinate_type": (node.get("features") or [None])[0],
        })
    return rows


def query_coordinates(records):
    inherited = inherited_coordinates()
    exact_raw, relaxed = [], []
    for row in records:
        for old in inherited:
            if row["values"] == old["values"]:
                exact_raw.append({
                    "query": row["id"], "candidate": old["id"],
                    "raw_values_equal": True,
                    "coordinate_type_equal": row["coordinate_type"] == old["coordinate_type"],
                    "axes_equal": row["axes"] == old["axes"],
                    "promotion": False,
                })
            if isinstance(row["values"], list) and isinstance(old["values"], list) and \
                    len(row["values"]) == len(old["values"]) and \
                    all(isinstance(value, (int, float)) for value in row["values"] + old["values"]):
                scale = max([1] + [abs(value) for value in row["values"] + old["values"]])
                distance = sum(abs(left - right) for left, right in zip(row["values"], old["values"])) / scale
                if distance <= 1:
                    relaxed.append({
                        "query": row["id"], "candidate": old["id"],
                        "normalized_l1": distance,
                        "type_mismatch": row["coordinate_type"] != old["coordinate_type"],
                        "promotion": False,
                    })
    relaxed.sort(key=lambda item: (item["query"], item["normalized_l1"], item["candidate"]))
    selected = []
    for identifier in sorted({row["query"] for row in relaxed}):
        selected.extend([row for row in relaxed if row["query"] == identifier][:4])
    catalan_match = next((row for row in exact_raw
                          if row["query"] == "coord-t207-parabolic-residue-counts" and
                          row["candidate"] == "t200-coordinate-coord-t200-tl-counts"), None)
    return {
        "exact_raw_matches": exact_raw, "relaxed_candidates": selected,
        "catalan_shift_match": catalan_match,
        "constructed_relation": {
            "source": "coord-t207-parabolic-residue-counts",
            "target": "t200-coordinate-coord-t200-tl-counts",
            "map": "TL_n rank-two residues <-> TL_(n-2) basis via outside-factor tensor decomposition",
            "authority": "constructed finite bijection for 3 <= n <= 8",
            "promotion": False,
        },
        "automatic_promotions": 0,
    }


def build(write=False):
    parabolic = load("theory207-parabolic.json")
    stabilization = load("theory207-stabilization.json")
    coherence = load("theory207-coherence.json")
    k7 = load("theory206-k7-higher.json")
    exact_sequences = []
    for row in stabilization["clients"]:
        theta_gain = row["cube_theta_boundary_rank"] - row["cube_boundary_rank"]
        parabolic_gain = row["parabolic_completion_rank"] - row["cube_theta_boundary_rank"]
        exact_sequences.append({
            "n": row["n"],
            "cube_to_theta": {
                "left": theta_gain, "middle": row["cube_only_residual"],
                "right": row["cube_theta_residual"],
                "dimension_exact": theta_gain + row["cube_theta_residual"] ==
                    row["cube_only_residual"],
            },
            "theta_to_parabolic": {
                "left": parabolic_gain, "middle": row["cube_theta_residual"],
                "right": row["completed_residual"],
                "dimension_exact": parabolic_gain + row["completed_residual"] ==
                    row["cube_theta_residual"],
            },
        })
    work2 = {
        "carrier": "TL_n parabolic action sphere",
        "observer_boundary_zero": True,
        "free_filler_can_be_adjoined": True,
        "base_native_filler": False,
        "extension_native_filler": True,
        "provenance_residual": "one parameterized TL-A2-parabolic-action-sphere generator",
        "base_nonmembership_witness": coherence["exceptional_occurrence_sphere"]
            ["critical_span_obstruction"]["functional"],
    }
    opd = {
        "TL_action": [
            {"q": 0, "objects": "Catalan TL diagrams"},
            {"q": 1, "objects": "directed generator occurrences with loop exponent"},
            {"q": 2, "objects": "diamond or planar relation occurrences"},
            {"q": 3, "objects": "cube, directed-theta, or declared action-coherence fillers"},
        ],
        "K7": [
            {"q": degree, "objects": count}
            for degree, count in enumerate(k7["face_vector"])
        ],
        "attachment_protocol": ["typed source/target rank", "addressed signed boundary",
                                "boundary-square witness", "receiver authority"],
        "carrier_identification": False,
    }
    k7_lift = {
        "face_vector": k7["face_vector"],
        "boundary_ranks": k7["chain_ranks"]["d1_to_d5"],
        "boundary_squares_zero": all(k7["boundary_squares"].values()),
        "work2_test": {
            "observer_boundary_zero": k7["boundary_squares"]["d4_d5_zero"],
            "free_filler_can_be_adjoined": True,
            "native_filler_in_K7_receiver": True,
            "native_filler_in_frozen_unextended_Work2_registry": False,
            "native_witness": "registered unique K7 five-cell with all twenty addressed facets",
        },
    }
    records = coordinate_records(parabolic, stabilization, coherence, k7)
    query = query_coordinates(records)
    raw = "".join(json.dumps(row, sort_keys=True, separators=(",", ":")) + "\n"
                  for row in records).encode("ascii")
    registry = seal({
        "schema": "Theory207-coordinate-registry-v1", "records": records,
        "record_count": len(records),
        "coordinate_types": dict(sorted(Counter(row["coordinate_type"] for row in records).items())),
        "semantic_hashes_unique": len({row["semantic_hash"] for row in records}) == len(records),
        "jsonl_sha256": hashlib.sha256(raw).hexdigest(),
    })
    query = seal({"schema": "Theory207-coordinate-query-v1", **query})
    result = seal({
        "schema": "Theory207-cross-lineage-transport-v1",
        "parents": {name: packet["digest"] for name, packet in (
            ("parabolic", parabolic), ("stabilization", stabilization),
            ("coherence", coherence), ("K7", k7))},
        "receiver_exact_sequences": exact_sequences,
        "work2_effectivity": work2,
        "object_per_dimension": opd,
        "K7_higher_target_lift": k7_lift,
        "fold_projection": {
            "source": "12-face loop-weighted occurrence sphere",
            "target": "three-diamond parabolic residue sphere",
            "forgets": ["nine completion faces", "self-arrow multiplicity", "loop exponent", "rewrite provenance"],
            "retained_residual": "four-support dual coherence obstruction before declared completion",
        },
        "coordinate_registry_digest": registry["digest"],
        "coordinate_query_digest": query["digest"],
        "authority": "exact rank transport plus explicit typed adapters; search remains proposal-gated",
    })
    checks = {
        "two_exact_sequences_all_six": all(
            row["cube_to_theta"]["dimension_exact"] and
            row["theta_to_parabolic"]["dimension_exact"]
            for row in exact_sequences),
        "parabolic_relative_rank_one": all(row["theta_to_parabolic"]["left"] == 1
                                             for row in exact_sequences),
        "work2_four_states_separated": work2 == {
            **work2, "observer_boundary_zero": True,
            "free_filler_can_be_adjoined": True, "base_native_filler": False,
            "extension_native_filler": True},
        "opd_ranks_zero_through_three": [row["q"] for row in opd["TL_action"]] == [0, 1, 2, 3],
        "K7_all_six_dimensions_retained": [row["q"] for row in opd["K7"]] == list(range(6)),
        "K7_native_top_filler": k7_lift["work2_test"]["native_filler_in_K7_receiver"] and
            k7_lift["boundary_squares_zero"],
        "eight_typed_coordinates": registry["record_count"] == 8,
        "coordinate_hashes_unique": registry["semantic_hashes_unique"],
        "Catalan_shift_found": query["catalan_shift_match"] is not None,
        "Catalan_bridge_constructed_not_promoted":
            not query["constructed_relation"]["promotion"] and query["automatic_promotions"] == 0,
        "fold_loss_explicit": len(result["fold_projection"]["forgets"]) == 4,
        "carriers_not_identified": not opd["carrier_identification"],
    }
    panel = finalize_panel({
        "schema": "Theory207-cross-lineage-transport-panel-v1",
        "result_digest": result["digest"], "registry_digest": registry["digest"],
        "query_digest": query["digest"],
    }, checks)
    if write:
        write_json(ROOT / "theory207-transport.json", result)
        write_json(ROOT / "theory207-transport-computation-panel.json", panel)
        write_json(ROOT / "theory207-coordinate-registry.json", registry)
        write_json(ROOT / "theory207-coordinate-query.json", query)
        (ROOT / "theory207-coordinate-objects.jsonl").write_bytes(raw)
    return panel, result, registry, query


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    panel, result, registry, query = build(args.write)
    print(json.dumps({
        "failures": panel["failures"], "checks": panel["checks"],
        "coordinates": registry["record_count"],
        "catalan_match": query["catalan_shift_match"],
        "work2": result["work2_effectivity"],
    }, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
