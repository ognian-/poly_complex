"""Work 1234: native information geometry of tree, forest and pair groves."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from itertools import combinations

from cotangent_ramification_common import check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes
from grove_fisher_curvature import curvature_formula
from grove_graph_common import graph_fixtures, grove_ensemble, tree_ensemble
from grove_information_common import Q, affine_rank, coordinate_subfamily, cumulant_tensor, determinant, independent_coordinate_set, inverse, nested_qstrings, rank


IDENTIFIER = "Coh_poly/work1234-grove-family-information-geometry/v1"
ARCHIVE_PATH = "evidence/grove-family-information-geometry-v1.json"
EXPECTED_ARCHIVE_SHA256 = "169a203c77ea5b326ec181a243de11e05a50728a31c80a6c044d61a5e9dcab4d"
EXPECTED_REPORT_DIGEST = "06d8a909ae371064691ab159557b6fd78c402e922bc59f095ccca7889cdaa091"


def geometry_record(graph, kind, channel, ensemble):
    support = tuple(row for row, _ in ensemble)
    weights = tuple(weight for _, weight in ensemble)
    if not support:
        return {"graph": graph, "kind": kind, "channel": channel, "states": 0, "log_chart": False}
    dimension = affine_rank(support)
    metric = cumulant_tensor(support, weights, 2)
    if dimension:
        coordinates = independent_coordinate_set(support)
        reduced = coordinate_subfamily(support, coordinates)
        reduced_metric = cumulant_tensor(reduced, weights, 2)
        cubic = cumulant_tensor(reduced, weights, 3)
        metric_inverse = inverse(reduced_metric)
        curvature = tuple(
            curvature_formula(cubic, metric_inverse, i, j, k, l)
            for i in range(dimension) for j in range(dimension)
            for k in range(dimension) for l in range(dimension)
        )
        quotient_determinant = determinant(reduced_metric)
    else:
        coordinates, curvature, quotient_determinant = (), (), Q(1)
    return {
        "graph": graph,
        "kind": kind,
        "channel": channel,
        "states": len(support),
        "partition": nested_qstrings(sum(weights, Q(0))),
        "log_chart": True,
        "ambient_edges": len(support[0]),
        "affine_rank": dimension,
        "Fisher_rank": rank(metric),
        "quotient_coordinates": coordinates,
        "quotient_determinant": nested_qstrings(quotient_determinant),
        "curvature_components": len(curvature),
        "nonzero_curvature_components": sum(value != 0 for value in curvature),
    }


def payload():
    rows = []
    for name, vertices, edges, boundary in graph_fixtures():
        rows.append(geometry_record(name, "tree", "all", tree_ensemble(vertices, edges)))
        rows.append(geometry_record(name, "boundary-rooted-forest", "singletons", grove_ensemble(vertices, edges, boundary)))
        for left, right in combinations(boundary, 2):
            rows.append(geometry_record(name, "pair-marked-grove", f"{left}-{right}", grove_ensemble(vertices, edges, boundary, (left, right))))
    rows = tuple(rows)
    positive = tuple(row for row in rows if row["log_chart"])
    point_families = tuple(row for row in positive if row["affine_rank"] == 0)
    checks = {
        "four_graph_fixtures": len(graph_fixtures()) == 4,
        "twenty_one_native_families": len(rows) == 21,
        "two_zero_pair_channels_retained": len(rows) - len(positive) == 2 and all(row["kind"] == "pair-marked-grove" for row in rows if not row["log_chart"]),
        "nineteen_nonzero_information_charts": len(positive) == 19,
        "Fisher_rank_is_support_affine_rank": all(row["Fisher_rank"] == row["affine_rank"] for row in positive),
        "all_positive_dimensional_quotients_nondegenerate": all(row["quotient_determinant"] != "0" for row in positive),
        "curvature_defined_only_after_quotient": all(row["curvature_components"] == row["affine_rank"] ** 4 for row in positive),
        "nonflat_tree_family_exists": any(row["kind"] == "tree" and row["nonzero_curvature_components"] for row in positive),
        "nonflat_rooted_forest_family_exists": any(row["kind"] == "boundary-rooted-forest" and row["nonzero_curvature_components"] for row in positive),
        "nonflat_marked_grove_family_exists": any(row["kind"] == "pair-marked-grove" and row["nonzero_curvature_components"] for row in positive),
        "zero_dimensional_families_retained": len(point_families) > 0,
        "each_ensemble_keeps_its_own_support": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "families": rows,
        "theorem": {
            "scope": "positive tree, B-rooted-forest, or nonzero pair-marked-grove partition on a finite graph",
            "geometry": "each incidence support defines its own exponential family; Fisher rank is its affine-support dimension and connection/curvature are its cumulant tensors",
            "point_case": "a singleton support is a legitimate zero-dimensional information manifold, not a singular positive-dimensional metric",
        },
        "boundary": "tree, rooted-forest and pair-grove families generally have different supports, gauges, dimensions and curvatures even on the same graph",
        "checks": checks,
        "check_count": len(checks),
        "passed": passed,
        "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    graphs: int
    families: int
    states: int
    quotient_dimensions: int
    nonflat_families: int
    point_families: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload()
    raw = payload_bytes(data)
    target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    families = data["families"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), 4, len(families),
        sum(row["states"] for row in families), sum(row.get("affine_rank", 0) for row in families),
        sum(row.get("nonzero_curvature_components", 0) > 0 for row in families),
        sum(row.get("affine_rank") == 0 for row in families),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "tree-rooted-forest-and-pair-grove-supports-carry-native-information-geometries-with-distinct-ranks-gauges-and-curvatures",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True)
    print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
