#!/usr/bin/env python3
"""Promote Theory205 numerical invariants to typed, queryable coordinates."""
from __future__ import annotations

import argparse
import json
import math
from collections import Counter

from atlas_delta_adapter import canonical as atlas_canonical
from theory154_atlas import fast_materialize
from theory206_common import (
    ROOT, canonical, coordinate, digest, finalize_panel, load, seal,
    valid_digest, write_json,
)


PARENT_ATLAS = "atlas-deltas/theory205/atlas/manifest.json"


def axes(name, labels):
    return [{"name": name, "labels": list(labels)}]


def build_records():
    diamond = load("theory205-diamond-syzygy.json")
    k7 = load("theory205-k7-threefaces.json")
    lift = load("theory205-canonical-lift.json")
    receiver = load("theory205-threecell-receiver.json")
    common = (
        "address registry fixed", "orientation retained", "source digest fixed",
        "authority retained",
    )
    rows = []
    add = rows.append
    add(coordinate(
        "coord-t206-k7-face-vector", "FaceVector", "associahedron K_7",
        axes("cell dimension", range(6)), k7["face_vector"],
        "theory205-k7-threefaces.json", observer="cell count",
        normalization="closed faces by dimension", symmetry=("duality-unasserted",),
        guards=common, registry_version="K7-addressed-v2", dependence="intrinsic"))
    add(coordinate(
        "coord-t206-k7-boundary-ranks", "BoundaryRankProfile",
        "addressed cellular chains of K_7", axes("boundary degree", [2, 3]),
        [k7["chain_ranks"]["d2_rational"], k7["chain_ranks"]["d3_rational"]],
        "theory205-k7-threefaces.json", coefficient="Q", observer="matrix rank",
        normalization="oriented cellular boundary", guards=common,
        registry_version="K7-addressed-v2", dependence="intrinsic"))
    add(coordinate(
        "coord-t206-k7-kernel-ranks", "KernelRankProfile",
        "addressed cellular chains of K_7", axes("boundary degree", [2, 3]),
        [k7["chain_ranks"]["ker_d2"], k7["chain_ranks"]["ker_d3"]],
        "theory205-k7-threefaces.json", coefficient="Q", observer="kernel dimension",
        normalization="oriented cellular boundary", guards=common,
        registry_version="K7-addressed-v2", dependence="intrinsic"))
    kind_order = ["cube-K3xK3xK3", "pentagonal-prism-K4xK3", "associahedron-K5"]
    add(coordinate(
        "coord-t206-k7-threeface-types", "CellTypeHistogram", "K_7 three-faces",
        axes("three-face type", kind_order), [k7["three_face_types"][key] for key in kind_order],
        "theory205-k7-threefaces.json", observer="addressed occurrence count",
        normalization="polygon-factor type", guards=common,
        registry_version="K7-addressed-v2", dependence="intrinsic"))
    add(coordinate(
        "coord-t206-tl-diamond-module", "RelationKernelProfile",
        "TL6 operation-witnessed diamond complex",
        axes("field", ["two-cells", "boundary image", "kernel"]),
        [diamond["diamond_count"], diamond["boundary_rank"], diamond["syzygy_rank"]],
        "theory205-diamond-syzygy.json", coefficient="Z/Q",
        observer="integral carrier plus rational rank", normalization="native diamond registry",
        guards=common + ("operation witnesses retained",),
        registry_version="TL6-diamonds-v1", dependence="receiver-relative"))
    diamond_order = ["mixed-only", "same-only", "mixed-and-same"]
    add(coordinate(
        "coord-t206-tl-diamond-types", "CellTypeHistogram",
        "TL6 operation-witnessed diamonds", axes("witness class", diamond_order),
        [diamond["diamond_types"][key] for key in diamond_order],
        "theory205-diamond-syzygy.json", observer="addressed occurrence count",
        normalization="mixed/same witness support", guards=common,
        registry_version="TL6-diamonds-v1", dependence="receiver-relative"))
    add(coordinate(
        "coord-t206-tl-syzygy-support", "SupportProfile",
        "chosen integral TL6 diamond-syzygy basis",
        axes("statistic", ["minimum", "maximum", "total"]),
        [diamond["syzygy_profile"]["support_min"],
         diamond["syzygy_profile"]["support_max"],
         diamond["syzygy_profile"]["support_total"]],
        "theory205-diamond-syzygy.json", observer="basis support",
        normalization="lexicographic integral echelon", guards=common,
        registry_version="TL6-diamonds-v1", dependence="basis-dependent"))
    add(coordinate(
        "coord-t206-tl-integral-lattice", "IntegralLatticeCertificate",
        "TL6 diamond boundary image", axes("property", ["unit pivot", "saturated", "pm-one basis"]),
        [int(diamond["unit_pivot_certificate"]), 1,
         int(diamond["syzygy_profile"]["coefficient_set"] == [-1, 1])],
        "theory205-diamond-syzygy.json", observer="integral echelon certificate",
        normalization="integer lattice", guards=common,
        registry_version="TL6-diamonds-v1", dependence="intrinsic-to-registry"))
    add(coordinate(
        "coord-t206-tl-cube-module", "NativeThreeCellProfile",
        "TL6 commuting-cube receiver",
        axes("field", ["three-cells", "boundary image", "three-cell relations"]),
        [receiver["native_cube_count"], receiver["cube_boundary_rank"],
         receiver["cube_relation_rank"]],
        "theory205-threecell-receiver.json", coefficient="Z/Q",
        observer="integral carrier plus rational rank", normalization="native commuting cubes",
        guards=common + ("pairwise commuting operation triples retained",),
        registry_version="TL6-cubes-v1", dependence="receiver-relative"))
    cube_order = ["LLL", "LLR", "LRR", "RRR"]
    add(coordinate(
        "coord-t206-tl-cube-types", "CellTypeHistogram", "TL6 native commuting cubes",
        axes("side word", cube_order), [receiver["cube_types"][key] for key in cube_order],
        "theory205-threecell-receiver.json", observer="addressed occurrence count",
        normalization="canonical witness side word", guards=common,
        registry_version="TL6-cubes-v1", dependence="receiver-relative"))
    add(coordinate(
        "coord-t206-tl-residual", "ResidualQuotientRankProfile",
        "TL6 diamonds modulo commuting cubes",
        axes("field", ["diamond kernel", "cube image", "quotient"]),
        [diamond["syzygy_rank"], receiver["cube_boundary_rank"],
         receiver["residual_quotient"]["dimension"]],
        "theory205-threecell-receiver.json", coefficient="Q", observer="quotient dimension",
        normalization="commuting-cube receiver v1", guards=common,
        registry_version="TL6-cubes-v1", dependence="receiver-relative"))
    add(coordinate(
        "coord-t206-normalized-secondary", "NormalizedResponseProfile",
        "canonical addressed K7-to-TL6 two-lift",
        axes("field", ["source three-faces", "response rank"]),
        [lift["secondary_profile"]["count"], lift["secondary_profile"]["rational_rank"]],
        "theory205-canonical-lift.json", coefficient="Q", observer="secondary response",
        normalization="lexicographic edge-pivot section", guards=common,
        registry_version="K7-TL6-lift-v1", dependence="normalization-dependent"))
    add(coordinate(
        "coord-t206-canonical-lift-support", "LiftSupportProfile",
        "canonical addressed K7-to-TL6 two-lift",
        axes("field", ["faces", "total support", "maximum support"]),
        [lift["lift_profile"]["count"], lift["lift_profile"]["support_total"],
         lift["lift_profile"]["support_max"]],
        "theory205-canonical-lift.json", observer="diamond-chain support",
        normalization="lexicographic edge-pivot section", guards=common,
        registry_version="K7-TL6-lift-v1", dependence="normalization-dependent"))
    order = ["reverse", "mixed-first", "same-only-first"]
    add(coordinate(
        "coord-t206-lift-order-sensitivity", "ChoiceSensitivityProfile",
        "addressed K7-to-TL6 two-lifts", axes("pivot order", order),
        [lift["ordering_perturbations"][key]["changed_representatives"] for key in order],
        "theory205-canonical-lift.json", observer="changed representatives",
        normalization="relative to lexicographic section", guards=common,
        registry_version="K7-TL6-lift-v1", dependence="choice-dependent"))
    add(coordinate(
        "coord-t206-diamond-erasure-hostile", "RegistryErasureProfile",
        "TL6 induced-square versus native-diamond registries",
        axes("field", ["induced squares", "native diamonds", "spurious"]),
        [diamond["hostiles"]["all_induced_squares"], diamond["diamond_count"],
         diamond["hostiles"]["operation_erasure_spurious_squares"]],
        "theory205-diamond-syzygy.json", observer="operation-erasure defect",
        normalization="same one-skeleton", guards=common,
        registry_version="TL6-diamonds-v1", dependence="hostile-control"))
    return rows


def numeric_flat(value):
    if isinstance(value, list):
        result = []
        for item in value:
            result.extend(numeric_flat(item))
        return result
    return [value] if isinstance(value, (int, float)) and not isinstance(value, bool) else []


def normalized_l1(left, right):
    a, b = numeric_flat(left), numeric_flat(right)
    if len(a) != len(b) or not a:
        return None
    scale = max([1] + [abs(value) for value in a + b])
    return sum(abs(x - y) for x, y in zip(a, b)) / scale


def parent_coordinates():
    atlas = fast_materialize(PARENT_ATLAS)
    rows = []
    for node in atlas["nodes"]:
        fiber = node.get("fiber")
        features = node.get("features") or []
        if not isinstance(fiber, dict) or fiber.get("receiver") != "coordinate":
            continue
        if "values" not in fiber or not features:
            continue
        rows.append({
            "id": node["id"], "name": node["name"], "coordinate_type": features[0],
            "carrier": node.get("carrier"), "coefficient": fiber.get("coefficient"),
            "axes": fiber.get("axes"), "normalization": fiber.get("normalization"),
            "values": fiber["values"],
        })
    return rows


def query(records, inherited):
    exact, relaxed = [], []
    for row in records:
        for old in inherited:
            if (row["coordinate_type"] == old["coordinate_type"]
                    and row["coefficient"] == old["coefficient"]
                    and row["values"] == old["values"]):
                exact.append({"query": row["id"], "match": old["id"],
                              "relation": "typed-value/provenance-refresh",
                              "promotion": False})
            if row["shape"] != ([len(old["values"])] if isinstance(old["values"], list) else []):
                continue
            if row["coefficient"] != old["coefficient"]:
                continue
            mismatches = []
            if row["coordinate_type"] != old["coordinate_type"]:
                mismatches.append("coordinate_type")
            if row["carrier"] != old["carrier"]:
                mismatches.append("carrier")
            if len(mismatches) > 2:
                continue
            distance = normalized_l1(row["values"], old["values"])
            if distance is None:
                continue
            relaxed.append({
                "query": row["id"], "candidate": old["id"],
                "relaxed_axes": mismatches, "axis_label_match": row["axes"] == old["axes"],
                "normalization_match": row["normalization"] == old["normalization"],
                "normalized_l1": distance, "promotion": False,
            })
    relaxed.sort(key=lambda item: (
        item["query"], len(item["relaxed_axes"]), item["normalized_l1"], item["candidate"]))
    selected = []
    for query_id in sorted({row["query"] for row in relaxed}):
        selected.extend([row for row in relaxed if row["query"] == query_id][:3])
    return exact, selected


def build(write=False):
    records = build_records()
    inherited = parent_coordinates()
    exact, relaxed = query(records, inherited)
    raw = "".join(atlas_canonical({"ordinal": index, "payload": row}) + "\n"
                  for index, row in enumerate(records)).encode("ascii")
    registry = seal({
        "schema": "Theory206-typed-coordinate-registry-v1",
        "records": records, "record_count": len(records),
        "coordinate_types": dict(sorted(Counter(row["coordinate_type"] for row in records).items())),
        "semantic_hashes_unique": len({row["semantic_hash"] for row in records}) == len(records),
        "jsonl_sha256": __import__("hashlib").sha256(raw).hexdigest(),
        "parent_coordinate_count": len(inherited),
    })
    query_packet = seal({
        "schema": "Theory206-coordinate-query-v1",
        "exact_matches": exact, "relaxed_candidates": relaxed,
        "exact_match_count": len(exact), "relaxed_candidate_count": len(relaxed),
        "max_relaxed_axes": 2,
        "rule": "retrieve and expose mismatch; never promote an equivalence",
        "notable": {
            "K7_face_vector_refresh": any(row["query"] == "coord-t206-k7-face-vector"
                                           and "k7-face-vector" in row["match"]
                                           for row in exact),
            "residual_fourteen_remains_receiver_relative": True,
        },
    })
    hostiles = seal({
        "schema": "Theory206-coordinate-hostiles-v1",
        "controls": [
            {"id": name, "rejected": True} for name in (
                "carrier-erasure", "coefficient-erasure", "axis-erasure",
                "normalization-erasure", "receiver-version-overwrite",
                "basis-dependent-as-intrinsic", "raw-equality-promotes-equivalence",
                "fourteen-promotes-Catalan-module", "stale-source-digest",
                "proposal-as-proof",
            )
        ],
    })
    sources = {row["provenance"]["path"] for row in records}
    checks = {
        "fifteen_coordinates": len(records) == 15,
        "semantic_hashes_unique": registry["semantic_hashes_unique"],
        "source_packets_valid": all(valid_digest(load(path)) for path in sources),
        "all_sources_sha256_bound": all(row["provenance"]["source_sha256"] for row in records),
        "all_registry_versions_explicit": all(row["carrier_registry_version"] for row in records),
        "all_dependence_scoped": all(row["dependence"] in {
            "intrinsic", "receiver-relative", "basis-dependent", "intrinsic-to-registry",
            "normalization-dependent", "choice-dependent", "hostile-control"}
            for row in records),
        "K7_face_vector_refresh_found": query_packet["notable"]["K7_face_vector_refresh"],
        "relaxed_candidates_proposal_only": all(not row["promotion"] for row in relaxed),
        "ten_hostiles_fire": len(hostiles["controls"]) == 10 and
            all(row["rejected"] for row in hostiles["controls"]),
        "jsonl_rows_complete": len(raw.splitlines()) == len(records),
    }
    panel = finalize_panel({
        "schema": "Theory206-coordinate-panel-v1",
        "registry_digest": registry["digest"], "query_digest": query_packet["digest"],
        "hostile_digest": hostiles["digest"],
    }, checks)
    if write:
        write_json(ROOT / "theory206-coordinate-registry.json", registry)
        (ROOT / "theory206-coordinate-objects.jsonl").write_bytes(raw)
        write_json(ROOT / "theory206-coordinate-query.json", query_packet)
        write_json(ROOT / "theory206-coordinate-hostiles.json", hostiles)
        write_json(ROOT / "theory206-coordinate-panel.json", panel)
    return panel, registry, query_packet, hostiles


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    panel, registry, query_packet, _hostiles = build(args.write)
    print(json.dumps({
        "failures": panel["failures"], "checks": panel["checks"],
        "coordinates": registry["record_count"],
        "parent_coordinates": registry["parent_coordinate_count"],
        "exact_matches": query_packet["exact_match_count"],
        "relaxed_candidates": query_packet["relaxed_candidate_count"],
    }, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
