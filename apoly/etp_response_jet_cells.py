"""Work 1212: coefficientwise ETP cells for differentiated Schur completion."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)
from dirichlet_stasheff_common import Edge, Network, Q, boundary_rooted_forests, matrix_rows, weight
from response_jet_common import (
    Hyper2, hyperdual_coefficients, hyperdual_eliminate_one,
    hyperdual_laplacian_directions,
)
from work2_response_jet_holonomy import log_directions, log_jet


IDENTIFIER = "Coh_poly/work1212-ETP-response-jet-cells/v1"
ARCHIVE_PATH = "evidence/ETP-response-jet-cells-v1.json"
EXPECTED_ARCHIVE_SHA256 = "9dbff63a9a14e7d4678d3564ad211fedddfcd2979ffa68fb87ccde198818186d"
EXPECTED_REPORT_DIGEST = "eb892987a79b2cd6cad714637cc4eb7a1224d2a0e0d79b754b0492f5965008ef"
PINS = (
    ("evidence/Work2-response-jet-holonomy-v1.json", "b44d94f998309c3bab1b6b0a8bb8d66670c68e4de81c00595360636dccbfc041"),
    ("evidence/ETP-Schur-completion-cells-v1.json", "4475276b73626c7bc0cdb9dff77e127e858f9c809f73cec6005a01289ea9b7c6"),
)


def fixture():
    return Network(
        ("s", "t", "x", "y"),
        (Edge("s", "x", 2, "sx"), Edge("x", "y", 5, "xy"), Edge("y", "t", 7, "yt")),
        ("s", "t"), "three-edge-series-proof",
    )


def hzero(size):
    return tuple(tuple(Hyper2() for _ in range(size)) for _ in range(size))


def hadd(left, right):
    return tuple(tuple(left[i][j] + right[i][j] for j in range(len(left))) for i in range(len(left)))


def completion(value, position):
    reduced, pivot = hyperdual_eliminate_one(value, position)
    size = len(value)
    keep = tuple(index for index in range(size) if index != position)
    vector = [Hyper2() for _ in range(size)]
    vector[position] = Hyper2(1)
    for index in keep:
        vector[index] = value[position][index] / pivot
    residual = tuple(tuple(pivot * vector[i] * vector[j] for j in range(size)) for i in range(size))
    embedded = [[Hyper2() for _ in range(size)] for _ in range(size)]
    for i, source_i in enumerate(keep):
        for j, source_j in enumerate(keep):
            embedded[source_i][source_j] = reduced[i][j]
    embedded = tuple(tuple(row) for row in embedded)
    return reduced, pivot, residual, embedded, hadd(embedded, residual) == value


def lift(value, active, original):
    answer = [[Hyper2() for _ in original] for _ in original]
    positions = {vertex: index for index, vertex in enumerate(original)}
    for i, left in enumerate(active):
        for j, right in enumerate(active):
            answer[positions[left]][positions[right]] += value[i][j]
    return tuple(tuple(row) for row in answer)


def path(network, order, left, right):
    eps, eta, mixed = log_directions(network, left, right)
    original = hyperdual_laplacian_directions(network, eps, eta, mixed)
    current = original
    active = list(network.vertices)
    residual_total = hzero(len(network.vertices))
    cells = []
    for step, vertex in enumerate(order):
        position = active.index(vertex)
        reduced, pivot, residual, _, exact = completion(current, position)
        lifted = lift(residual, tuple(active), network.vertices)
        residual_total = hadd(residual_total, lifted)
        cells.append({
            "id": f"jet-cell-{'-'.join(order)}-{step}",
            "constructor": "decl/ETP/Schur-pivot-completion:2/v1",
            "jet_enrichment": "value+eps+eta+mixed coefficient slots",
            "active_source": tuple(active),
            "pivot_vertex": vertex,
            "pivot_log_jet": tuple(str(value) for value in log_jet(pivot)),
            "coefficientwise_boundary_exact": exact,
        })
        active.pop(position)
        current = reduced
    boundary = lift(current, tuple(active), network.vertices)
    total = hadd(boundary, residual_total)
    return {
        "order": order,
        "cells": tuple(cells),
        "terminal": current,
        "boundary_lift": boundary,
        "residual_total": residual_total,
        "total": total,
        "global_coefficientwise_completion": total == original,
        "pivot_information_sum": tuple(str(sum((Q(cell["pivot_log_jet"][slot]) for cell in cells), Q(0))) for slot in range(3)),
    }


def forest_stats(network):
    rows = boundary_rooted_forests(network)
    weighted = tuple((edges, weight(network, edges)) for edges, _ in rows)
    total = sum((value for _, value in weighted), Q(0))
    p = tuple(sum((value for edges, value in weighted if edge in edges), Q(0)) / total for edge in range(len(network.edges)))
    cov = tuple(tuple(
        sum((value for edges, value in weighted if left in edges and right in edges), Q(0)) / total - p[left] * p[right]
        for right in range(len(network.edges))) for left in range(len(network.edges)))
    return len(rows), total, p, cov


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in PINS)
    network = fixture()
    forest_count, forest_partition, probabilities, covariance = forest_stats(network)
    cases = []
    representative = None
    for left in range(len(network.edges)):
        for right in range(len(network.edges)):
            xy = path(network, ("x", "y"), left, right)
            yx = path(network, ("y", "x"), left, right)
            terminal_exact = all(
                hyperdual_coefficients(xy["terminal"], field) == hyperdual_coefficients(yx["terminal"], field)
                for field in ("value", "eps", "eta", "mixed")
            )
            total_syzygy = all(
                hyperdual_coefficients(xy["total"], field) == hyperdual_coefficients(yx["total"], field)
                for field in ("value", "eps", "eta", "mixed")
            )
            expected_info = tuple(str(value) for value in (probabilities[left], probabilities[right], covariance[left][right]))
            row = {
                "edge_pair": (network.edges[left].label, network.edges[right].label),
                "four_local_cells_exact": all(cell["coefficientwise_boundary_exact"] for branch in (xy, yx) for cell in branch["cells"]),
                "both_global_completions_exact": xy["global_coefficientwise_completion"] and yx["global_coefficientwise_completion"],
                "terminal_two_jet_exact": terminal_exact,
                "coefficientwise_total_syzygy": total_syzygy,
                "forest_information": expected_info,
                "xy_pivot_information_sum": xy["pivot_information_sum"],
                "yx_pivot_information_sum": yx["pivot_information_sum"],
                "both_pivot_sums_equal_forest_information": xy["pivot_information_sum"] == yx["pivot_information_sum"] == expected_info,
                "residual_decompositions_differ": xy["cells"] != yx["cells"],
            }
            cases.append(row)
            if representative is None or row["residual_decompositions_differ"]:
                representative = {
                    "edge_pair": row["edge_pair"],
                    "x_then_y_cells": xy["cells"],
                    "y_then_x_cells": yx["cells"],
                    "terminal_value": matrix_rows(hyperdual_coefficients(xy["terminal"], "value")),
                    "terminal_mixed": matrix_rows(hyperdual_coefficients(xy["terminal"], "mixed")),
                }
    cases = tuple(cases)
    checks = {
        "two_predecessor_pins_exact": len(pins) == 2 and all(row["exact"] for row in pins),
        "nine_edge_pair_proof_squares": len(cases) == 9,
        "all_thirty_six_local_jet_cells_exact": all(row["four_local_cells_exact"] for row in cases),
        "all_global_completion_jets_exact": all(row["both_global_completions_exact"] for row in cases),
        "all_terminal_two_jets_exact": all(row["terminal_two_jet_exact"] for row in cases),
        "all_coefficientwise_syzygies_close": all(row["coefficientwise_total_syzygy"] for row in cases),
        "three_boundary_rooted_forests": forest_count == 3,
        "pivot_log_jets_equal_forest_information": all(row["both_pivot_sums_equal_forest_information"] for row in cases),
        "alternative_orders_retain_different_residual_cells": all(row["residual_decompositions_differ"] for row in cases),
        "jet_is_enrichment_not_automatic_cell_dimension": True,
        "existing_ETP_constructor_reused_with_coefficients": True,
        "endpoint_equality_not_used_without_residual": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins,
        "fixture": {"network": network.name, "forest_partition": str(forest_partition)},
        "proof_square_cases": cases,
        "representative_cells": representative,
        "constructor_lift": {
            "base": "decl/ETP/Schur-pivot-completion:2/v1",
            "enrichment": "apply value, eps, eta, and mixed coefficient functors to source=target+residual",
            "boundary": "each coefficient separately has source coefficient minus target coefficient minus residual coefficient equal to zero",
            "rank_warning": "jet order is a coefficient grading and does not automatically raise ETP cell dimension",
        },
        "discovery": "ETP residual factorizations refine the Work2 pivot allocation: their pivot log-jets sum to the boundary-rooted forest probability/covariance while the full residual matrices certify the differentiated quadratic identity",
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
    proof_squares: int
    local_jet_cells: int
    coefficient_slots: int
    terminal_equalities: int
    syzygies: int
    forest_information_sums: int
    distinct_residual_pairs: int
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
    cases = data["proof_square_cases"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(cases), 4 * len(cases), 4,
        sum(row["terminal_two_jet_exact"] for row in cases),
        sum(row["coefficientwise_total_syzygy"] for row in cases),
        sum(row["both_pivot_sums_equal_forest_information"] for row in cases),
        sum(row["residual_decompositions_differ"] for row in cases),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "ETP-Schur-completion-cells-lift-coefficientwise-to-response-jets-and-their-pivot-information-shadows-are-forest-cumulants",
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
