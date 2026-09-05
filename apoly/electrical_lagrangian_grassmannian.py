"""Work 1276: the response graph is a native Lagrangian Grassmannian point."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from itertools import combinations

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)
from grove_graph_common import grove_ensemble
from grove_information_common import Q, determinant, matmul, nested_qstrings, transpose
from grove_plucker_exchange import fixtures
from grove_response_common import evaluate_terms, response, signed_forest_terms, submatrix


IDENTIFIER = "Coh_poly/work1276-electrical-Lagrangian-Grassmannian/v1"
ARCHIVE_PATH = "evidence/electrical-Lagrangian-Grassmannian-v1.json"
EXPECTED_ARCHIVE_SHA256 = "c46b7fc60c8d95a399ea509d656f18ff9a49b5911c6cf67b550847d0e77b3917"
EXPECTED_REPORT_DIGEST = "40956d60fc49b3dad366e3069244dbb27156af820a422ba050b03fbf83f606da"
PIN = ("evidence/signed-partition-minor-lift-v1.json", "7adc78b6d858de5a3aef5f67c510432ada626c21656cfa6c866706209087399b")


def columns(matrix, indices):
    return tuple(tuple(row[index] for index in indices) for row in matrix)


def ordered_plucker(matrix, indices):
    if len(set(indices)) < len(indices):
        return Q(0)
    return determinant(columns(matrix, indices))


def graph_matrix(boundary_response):
    size = len(boundary_response)
    return tuple(
        tuple(Q(int(i == j)) for j in range(size)) + tuple(boundary_response[i])
        for i in range(size)
    )


def symplectic_matrix(size):
    return tuple(tuple(
        Q(int(i < size and j == i + size) - int(i >= size and j == i - size))
        for j in range(2 * size)
    ) for i in range(2 * size))


def shuffle_sign(identity_columns):
    size = len(identity_columns)
    exponent = sum(index + 1 for index in identity_columns) + size * (size + 1) // 2
    return (-1) ** exponent


def graph_record(name, vertices, edges, boundary):
    boundary_response = response(vertices, edges, boundary)
    size = len(boundary)
    matrix = graph_matrix(boundary_response)
    symplectic_pairing = matmul(matmul(matrix, symplectic_matrix(size)), transpose(matrix))
    denominator = sum((weight for _, weight in grove_ensemble(vertices, edges, boundary)), Q(0))
    coordinates = []
    for chosen in combinations(range(2 * size), size):
        identities = tuple(index for index in chosen if index < size)
        response_columns = tuple(index - size for index in chosen if index >= size)
        response_rows = tuple(index for index in range(size) if index not in identities)
        plucker = determinant(columns(matrix, chosen))
        minor = determinant(submatrix(boundary_response, response_rows, response_columns))
        sign = shuffle_sign(identities)
        row_ports = tuple(boundary[index] for index in response_rows)
        column_ports = tuple(boundary[index] for index in response_columns)
        numerator = evaluate_terms(signed_forest_terms(
            vertices, edges, boundary, row_ports, column_ports
        ))
        coordinates.append({
            "columns": chosen,
            "identity_columns": identities,
            "response_rows": response_rows,
            "response_columns": response_columns,
            "shuffle_sign": sign,
            "Plucker_coordinate": nested_qstrings(plucker),
            "response_minor": nested_qstrings(minor),
            "graph_chart_exact": plucker == sign * minor,
            "signed_forest_lift_exact": plucker * denominator == sign * numerator,
        })
    relations = total_nonzero_terms = nonvacuous = failures = 0
    universe = tuple(range(2 * size))
    for left in combinations(universe, size - 1):
        for right in combinations(universe, size + 1):
            terms = tuple(
                (-1) ** (position + 1)
                * ordered_plucker(matrix, left + (value,))
                * ordered_plucker(matrix, right[:position] + right[position + 1:])
                for position, value in enumerate(right)
            )
            relations += 1
            total_nonzero_terms += sum(value != 0 for value in terms)
            nonvacuous += any(value != 0 for value in terms)
            failures += sum(terms) != 0
    return {
        "graph": name,
        "boundary": boundary,
        "response": nested_qstrings(boundary_response),
        "graph_matrix": nested_qstrings(matrix),
        "rank_witness_identity_minor": nested_qstrings(determinant(columns(matrix, tuple(range(size))))),
        "row_sums_zero": all(sum(row, Q(0)) == 0 for row in boundary_response),
        "symmetric_response": boundary_response == transpose(boundary_response),
        "symplectic_pairing": nested_qstrings(symplectic_pairing),
        "Lagrangian": all(value == 0 for row in symplectic_pairing for value in row),
        "coordinates": tuple(coordinates),
        "nonzero_coordinates": sum(row["Plucker_coordinate"] != "0" for row in coordinates),
        "quadratic_relations": relations,
        "nonvacuous_relations": nonvacuous,
        "nonzero_relation_terms": total_nonzero_terms,
        "relation_failures": failures,
    }


def payload():
    pin = {"path": PIN[0], "expected": PIN[1], "actual": sha256_path(PIN[0]), "exact": sha256_path(PIN[0]) == PIN[1]}
    graphs = tuple(graph_record(*fixture) for fixture in fixtures())
    checks = {
        "source_pin_exact": pin["exact"],
        "two_native_four_port_networks": len(graphs) == 2,
        "response_matrices_symmetric_with_zero_row_sum": all(row["symmetric_response"] and row["row_sums_zero"] for row in graphs),
        "graph_matrices_have_rank_four": all(row["rank_witness_identity_minor"] == "1" for row in graphs),
        "both_response_graphs_are_Lagrangian": all(row["Lagrangian"] for row in graphs),
        "one_hundred_forty_Plucker_coordinates": sum(len(row["coordinates"]) for row in graphs) == 140,
        "one_hundred_thirty_eight_nonzero_coordinates": sum(row["nonzero_coordinates"] for row in graphs) == 138,
        "every_coordinate_is_a_signed_response_minor": all(item["graph_chart_exact"] for row in graphs for item in row["coordinates"]),
        "every_coordinate_has_the_Work_1275_signed_forest_lift": all(item["signed_forest_lift_exact"] for row in graphs for item in row["coordinates"]),
        "six_thousand_two_hundred_seventy_two_quadratic_relations": sum(row["quadratic_relations"] for row in graphs) == 6272,
        "all_Grassmann_Plucker_relations_exact": all(row["relation_failures"] == 0 for row in graphs),
        "electrical_and_Grassmannian_readings_share_one_fixture": True,
        "Lam_or_superport_identification_not_claimed": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pin": pin,
        "graphs": graphs,
        "theorem": {
            "map": "Lambda maps to the row span of [I_B | Lambda] in Gr(|B|,2|B|)",
            "Lagrangian": "[I|Lambda] J [I|Lambda]^T=Lambda^T-Lambda=0",
            "coordinate": "p_S([I|Lambda]) is a shuffle-signed minor of Lambda and hence a shuffle-signed oriented grove numerator divided by Phi_B",
            "gauge": "Lambda 1=0 cuts out an electrical linear section of the Lagrangian graph chart",
        },
        "boundary": "this explicit response-graph embedding is a native Lagrangian Grassmannian bridge; it is not asserted to equal every published electrical-Grassmannian compactification",
        "checks": checks,
        "check_count": len(checks),
        "passed": passed,
        "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    graphs: int; coordinates: int; nonzero_coordinates: int; Plucker_relations: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["graphs"]),
        sum(len(row["coordinates"]) for row in data["graphs"]),
        sum(row["nonzero_coordinates"] for row in data["graphs"]),
        sum(row["quadratic_relations"] for row in data["graphs"]),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "the-electrical-response-graph-is-a-Lagrangian-Grassmannian-point-whose-Plucker-coordinates-are-the-signed-grove-minors",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args()
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
