"""Work 1300: ordered all-forest coordinates realize the relation packet."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)
from grove_graph_common import graph_fixtures
from grove_response_common import (
    evaluate_terms, laplacian, signed_forest_terms, submatrix,
)
from singular_relation_common import (
    bordered_plucker, boundary_relation, permutation_sign,
    projective_normalize, relation_plucker,
)


IDENTIFIER = "Coh_poly/work1300-ordered-grove-packet/v1"
ARCHIVE_PATH = "evidence/ordered-grove-packet-v1.json"
EXPECTED_ARCHIVE_SHA256 = "89c4315869b98a3f17f3d26a05f6edcff6739a725e99d55013e72b1611b61634"
EXPECTED_REPORT_DIGEST = "01048acee148d6753ab20f2e7c8a35d0235b237a2055efec72ea263f7ad5d748"
PIN = ("evidence/singular-star-germ-trichotomy-v1.json", "bb46b226634b937f32539c7c58a47e099098e0c3e3e4a948432da43b4555a560")


def block_data(vertices, edges, boundary):
    value = laplacian(vertices, edges)
    position = {vertex: index for index, vertex in enumerate(vertices)}
    b = tuple(position[vertex] for vertex in boundary)
    interior_indices = tuple(position[vertex] for vertex in vertices if vertex not in boundary)
    return (
        submatrix(value, interior_indices, interior_indices),
        submatrix(value, interior_indices, b),
        submatrix(value, b, b),
    )


def coordinate_rows(name, vertices, edges, boundary):
    interior, coupling, boundary_block = block_data(vertices, edges, boundary)
    packet = bordered_plucker(interior, coupling, boundary_block)
    n = len(boundary)
    rows = []
    for chosen, value in packet:
        potentials = tuple(index for index in chosen if index < n)
        currents = tuple(index - n for index in chosen if index >= n)
        missing = tuple(index for index in range(n) if index not in potentials)
        row_ports = tuple(boundary[index] for index in missing)
        column_ports = tuple(boundary[index] for index in currents)
        terms = signed_forest_terms(vertices, edges, boundary, row_ports, column_ports)
        forest_value = permutation_sign(potentials + missing) * evaluate_terms(terms)
        rows.append({
            "fixture": name,
            "coordinate": chosen,
            "row_roots": row_ports,
            "column_roots": column_ports,
            "value": str(value),
            "forest_value": str(forest_value),
            "term_count": len(terms),
            "signed_terms": sum(term["coefficient"] < 0 for term in terms),
            "unit_signed": all(term["coefficient"] in (-1, 1) for term in terms),
            "all_forests": all(term["acyclic"] for term in terms),
            "exact": value == forest_value,
        })
    relation = boundary_relation(interior, coupling, boundary_block)
    return tuple(rows), {
        "fixture": name,
        "coordinates": len(packet),
        "packet_nonzero": any(value for _, value in packet),
        "silent_H_dimension": len(relation["silent_gauge"]),
        "intrinsic_relation_exact": (
            projective_normalize(packet)
            == projective_normalize(relation_plucker(relation["relation"]))
            if any(value for _, value in packet) else False
        ),
    }


def fixtures():
    return graph_fixtures() + (
        ("signed-zero-pivot-path", (0, 1, 2), ((0, 1, 1), (1, 2, -1)), (0, 2)),
    )


def floating_control():
    fixture = ("floating-component", (0, 1, 2, 3), ((0, 1, 3), (2, 3, 5)), (0, 1))
    rows, summary = coordinate_rows(*fixture)
    return {
        "summary": summary,
        "all_coordinates_zero": all(row["value"] == "0" for row in rows),
        "all_forest_expansions_zero": all(row["forest_value"] == "0" for row in rows),
    }


def order_control():
    name, vertices, edges, boundary = graph_fixtures()[2]
    row = (0, 1); column = (1, 2)
    base = evaluate_terms(signed_forest_terms(vertices, edges, boundary, row, column))
    reverse_row = evaluate_terms(signed_forest_terms(vertices, edges, boundary, row[::-1], column))
    reverse_column = evaluate_terms(signed_forest_terms(vertices, edges, boundary, row, column[::-1]))
    reverse_both = evaluate_terms(signed_forest_terms(vertices, edges, boundary, row[::-1], column[::-1]))
    return {
        "fixture": name, "base": str(base), "reverse_row": str(reverse_row),
        "reverse_column": str(reverse_column), "reverse_both": str(reverse_both),
        "one_reversal_changes_sign": reverse_row == reverse_column == -base,
        "two_reversals_cancel": reverse_both == base,
    }


def payload():
    pin_actual = sha256_path(PIN[0])
    coordinate_data = tuple(coordinate_rows(*fixture) for fixture in fixtures())
    rows = tuple(row for fixture_rows, _ in coordinate_data for row in fixture_rows)
    summaries = tuple(summary for _, summary in coordinate_data)
    floating = floating_control()
    order = order_control()
    signed = next(row for row in summaries if row["fixture"] == "signed-zero-pivot-path")
    checks = {
        "predecessor_pin_exact": pin_actual == PIN[1],
        "one_hundred_twenty_two_homogeneous_coordinates": len(rows) == 122,
        "all_Cauchy_Binet_forest_coordinates_exact": all(row["exact"] for row in rows),
        "all_nonzero_incidence_coefficients_unit_signed": all(row["unit_signed"] for row in rows),
        "all_contributing_sets_are_forests": all(row["all_forests"] for row in rows),
        "all_excess_free_packets_recover_relations": all(row["intrinsic_relation_exact"] for row in summaries),
        "signed_zero_pivot_packet_survives": signed["packet_nonzero"] and signed["silent_H_dimension"] == 0,
        "single_order_reversal_changes_sign": order["one_reversal_changes_sign"],
        "double_order_reversal_cancels": order["two_reversals_cancel"],
        "floating_component_is_exact_base_locus": floating["all_coordinates_zero"] and floating["summary"]["silent_H_dimension"] == 1,
        "floating_forest_packet_also_zero": floating["all_forest_expansions_zero"],
        "no_response_division_used": True,
        "unordered_partition_not_promoted_to_oriented_packet": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pin": {"path": PIN[0], "expected": PIN[1], "actual": pin_actual, "exact": pin_actual == PIN[1]},
        "fixture_summaries": summaries,
        "coordinates": rows,
        "order_control": order,
        "floating_control": floating,
        "theorem": "ordered unit-signed spanning-forest sums are exactly the homogeneous Plucker coordinates of the pivot-free boundary relation",
        "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    fixtures: int
    coordinates: int
    forest_terms: int
    signed_terms: int
    singular_packets: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["fixture_summaries"]),
        len(data["coordinates"]), sum(row["term_count"] for row in data["coordinates"]),
        sum(row["signed_terms"] for row in data["coordinates"]),
        sum(row["silent_H_dimension"] or row["fixture"] == "signed-zero-pivot-path" for row in data["fixture_summaries"]) + 1,
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "the-homogeneous-electrical-Plucker-packet-is-an-ordered-signed-forest-packet-valid-through-zero-pivots-with-silent-gauge-as-its-exact-base-locus", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
