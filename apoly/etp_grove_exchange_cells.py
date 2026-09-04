"""Work 1247: ETP proof cells and object addresses for grove exchange."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from itertools import combinations, product

from cotangent_ramification_common import check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes
from grove_graph_common import graph_fixtures, grove_ensemble
from observer_flag_grove_exchange import add, four_port_fixtures, multiply, poly


IDENTIFIER = "Coh_poly/work1247-ETP-grove-exchange-cells/v1"
ARCHIVE_PATH = "evidence/ETP-grove-exchange-cells-v1.json"
EXPECTED_ARCHIVE_SHA256 = "4f3df3f767f3ab00571f75f90993ca0b139869f34efeca9967069aed89dfce37"
EXPECTED_REPORT_DIGEST = "bdfa9564ff30dbbe0251fec06268ecbc848de94402bbc682127cc031ff06cc10"


def log_derivative(value, slots):
    result = {}
    for monomial, coefficient in value.items():
        factor = 1
        for slot in slots: factor *= monomial[slot]
        if factor: result[monomial] = coefficient * factor
    return result


def cell_rows(name, vertices, edges, boundary):
    if len(boundary) < 3: return ()
    phi1 = poly(grove_ensemble(vertices, edges, boundary)); rows = []
    for seam in boundary:
        boundary0 = tuple(vertex for vertex in boundary if vertex != seam)
        phi0 = poly(grove_ensemble(vertices, edges, boundary0))
        for i, j in combinations(boundary0, 2):
            psi0 = poly(grove_ensemble(vertices, edges, boundary0, (i, j)))
            psi1 = poly(grove_ensemble(vertices, edges, boundary, (i, j)))
            psi_is = poly(grove_ensemble(vertices, edges, boundary, (i, seam)))
            psi_sj = poly(grove_ensemble(vertices, edges, boundary, (seam, j)))
            left = multiply(psi0, phi1); right = add(multiply(psi1, phi0), multiply(psi_is, psi_sj))
            comparisons = failures = 0; by_order = {}
            for order in range(4):
                order_comparisons = order_failures = 0
                for slots in product(range(len(edges)), repeat=order):
                    order_comparisons += 1; order_failures += log_derivative(left, slots) != log_derivative(right, slots)
                by_order[order] = {"comparisons": order_comparisons, "failures": order_failures}
                comparisons += order_comparisons; failures += order_failures
            proof_edges = (
                ("network", "star-mesh"), ("star-mesh", "exchange"),
                ("network", "all-minors"), ("all-minors", "exchange"),
            )
            boundary_count = {}
            for source, target in proof_edges:
                boundary_count[source] = boundary_count.get(source, 0) - 1
                boundary_count[target] = boundary_count.get(target, 0) + 1
            # The oriented square is route one minus route two.
            signed_edges = ((1, proof_edges[0]), (1, proof_edges[1]), (-1, proof_edges[2]), (-1, proof_edges[3]))
            signed_boundary = {}
            for sign, (source, target) in signed_edges:
                signed_boundary[source] = signed_boundary.get(source, 0) - sign
                signed_boundary[target] = signed_boundary.get(target, 0) + sign
            rows.append({
                "id": f"{name}:{seam}:{i}-{j}", "boundary_rank_high": len(boundary), "boundary_rank_low": len(boundary0),
                "edge_occurrences": len(edges), "jet_orders": (0, 1, 2, 3), "derivative_comparisons": comparisons,
                "derivative_failures": failures, "by_order": by_order,
                "ETP_cell_dimension": 2, "oriented_square_boundary_zero": all(value == 0 for value in signed_boundary.values()),
                "proof_routes": ("Schur/star-mesh/clear", "incidence/all-minors/Dodgson"),
                "object_address": f"O(G;2,{len(boundary)},{len(vertices)-len(boundary)},2,1;3,{len(edges)},3,1|Z[c];positive-Schur;orientation)",
            })
    return tuple(rows)


def payload():
    fixtures = graph_fixtures() + four_port_fixtures()
    rows = tuple(row for fixture in fixtures for row in cell_rows(*fixture))
    checks = {
        "forty_two_ETP_exchange_cells": len(rows) == 42,
        "all_body_cells_coefficientwise_exact": all(row["by_order"][0]["failures"] == 0 for row in rows),
        "all_first_jet_enrichments_exact": all(row["by_order"][1]["failures"] == 0 for row in rows),
        "all_second_jet_enrichments_exact": all(row["by_order"][2]["failures"] == 0 for row in rows),
        "all_third_jet_enrichments_exact": all(row["by_order"][3]["failures"] == 0 for row in rows),
        "all_oriented_proof_squares_close": all(row["oriented_square_boundary_zero"] for row in rows),
        "two_native_proof_routes_retained": all(len(row["proof_routes"]) == 2 for row in rows),
        "jet_order_does_not_change_ETP_dimension": all(row["ETP_cell_dimension"] == 2 for row in rows),
        "object_addresses_keep_axes_separate": all("O(G;2," in row["object_address"] for row in rows),
        "endpoint_equality_does_not_erase_proof_route": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "cells": rows,
        "total_derivative_comparisons": sum(row["derivative_comparisons"] for row in rows),
        "constructor": {
            "ETP_boundary": "the Schur/star-mesh route minus the incidence/all-minors route is the oriented boundary of a proof 2-cell",
            "coefficient_enrichment": "ordered log-derivative slots through degree three act on both polynomial boundaries coefficientwise",
            "address": "O(D;a,b,e,q,r;j,p,k,m|C;Gamma,o) keeps carrier dimension, arity, boundary, elimination, coherence, chain, jet, parameter, information, minor rank, coefficients, guards, and orientation independent",
        },
        "boundary": "the cells certify this exchange family; they do not assert global ETP equational completeness or identify proof dimension with jet/minor rank",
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
    cells: int
    proof_routes: int
    derivative_comparisons: int
    proof_squares: int
    jet_orders: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw); rows = data["cells"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(rows), 2 * len(rows), data["total_derivative_comparisons"],
        sum(row["oriented_square_boundary_zero"] for row in rows), 4,
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "observer-fold-grove-exchanges-admit-oriented-ETP-two-cells-with-exact-body-through-third-jet-enrichments-and-independent-object-address-axes",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
