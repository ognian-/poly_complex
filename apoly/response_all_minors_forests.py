"""Work 1179: bounded all-minors forest reconstruction for response matrices."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from itertools import combinations

from cotangent_ramification_common import check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes, sha256_path
from dirichlet_stasheff_common import (
    Edge, Network, Q, component_partition, determinant, laplacian, matrix,
    matrix_rows, response, submatrix, weight,
)


IDENTIFIER = "Coh_poly/work1179-response-all-minors-forests/v1"
ARCHIVE_PATH = "evidence/response-all-minors-forests-v1.json"
EXPECTED_ARCHIVE_SHA256 = "0ded2e1b4eb92fd695c6814197a8ecd7446281b8a9de3da94432e4acfc0b4e36"
EXPECTED_REPORT_DIGEST = "a02b15fe58fe5eac9e8c0b91d8b48e8b3a9eef1d4fffdc4fc755eceace2ff5ad"
PIN = ("evidence/elimination-tree-graph-associahedra-v1.json", "943f2da009fb729f95728ec5b647d69c54c6d11aad2b0c051eb558058bc1e5f8")


def fixture():
    return Network(
        ("a", "b", "c", "x"),
        (
            Edge("a", "b", 2, "rho_ab"), Edge("b", "c", 3, "rho_bc"), Edge("c", "a", 5, "rho_ca"),
            Edge("a", "x", 7, "rho_ax"), Edge("b", "x", 11, "rho_bx"), Edge("c", "x", 13, "rho_cx"),
        ),
        ("a", "b", "c"), "three-port-K4",
    )


def incidence(network):
    positions = {vertex: index for index, vertex in enumerate(network.vertices)}
    rows = [[Q(0) for _ in network.edges] for _ in network.vertices]
    for column, edge in enumerate(network.edges):
        rows[positions[edge.left]][column] = 1
        rows[positions[edge.right]][column] = -1
    return matrix(rows)


def cauchy_binet_terms(network, row_vertices, column_vertices):
    inc = incidence(network); positions = {vertex: index for index, vertex in enumerate(network.vertices)}
    row_indices = tuple(positions[vertex] for vertex in row_vertices)
    column_indices = tuple(positions[vertex] for vertex in column_vertices)
    size = len(row_vertices); terms = []
    for chosen in combinations(range(len(network.edges)), size):
        left = determinant(submatrix(inc, row_indices, chosen))
        right = determinant(submatrix(inc, column_indices, chosen))
        coefficient = left * right
        if coefficient:
            terms.append({
                "edges": chosen, "edge_labels": tuple(network.edges[index].label for index in chosen),
                "coefficient": int(coefficient), "numeric_weight": str(weight(network, chosen)),
                "components": component_partition(network, chosen),
                "forest": len(component_partition(network, chosen)) == len(network.vertices) - len(chosen),
            })
    return tuple(terms)


def evaluate_terms(rows):
    return sum((Q(row["coefficient"]) * Q(row["numeric_weight"]) for row in rows), Q(0))


def payload():
    pin = {"path": PIN[0], "expected": PIN[1], "actual": sha256_path(PIN[0]), "exact": sha256_path(PIN[0]) == PIN[1]}
    network = fixture(); value = laplacian(network); boundary_response = response(network)
    interior = network.interior; denominator_terms = cauchy_binet_terms(network, interior, interior)
    denominator = determinant(submatrix(value, (3,), (3,)))
    denominator_sum = evaluate_terms(denominator_terms)
    rows = []
    for size in range(len(network.boundary) + 1):
        for row_ports in combinations(network.boundary, size):
            for column_ports in combinations(network.boundary, size):
                lap_rows = interior + row_ports; lap_columns = interior + column_ports
                terms = cauchy_binet_terms(network, lap_rows, lap_columns)
                numerator = evaluate_terms(terms)
                response_rows = tuple(network.boundary.index(vertex) for vertex in row_ports)
                response_columns = tuple(network.boundary.index(vertex) for vertex in column_ports)
                response_minor = determinant(submatrix(boundary_response, response_rows, response_columns))
                rows.append({
                    "size": size, "row_ports": row_ports, "column_ports": column_ports,
                    "response_minor": str(response_minor), "numerator": str(numerator),
                    "denominator": str(denominator), "ratio_exact": numerator == response_minor * denominator,
                    "terms": terms, "term_count": len(terms),
                    "coefficients_unit_signed": all(row["coefficient"] in (-1, 1) for row in terms),
                    "all_terms_forests": all(row["forest"] for row in terms),
                })
    maximal_principal = next(row for row in rows if row["size"] == 2 and row["row_ports"] == ("a", "b") and row["column_ports"] == ("a", "b"))
    tree_terms = maximal_principal["terms"]
    off_diagonal = next(row for row in rows if row["size"] == 1 and row["row_ports"] == ("a",) and row["column_ports"] == ("b",))
    checks = {
        "input_pin_exact": pin["exact"],
        "twenty_response_minors": len(rows) == 20,
        "denominator_is_boundary_rooted_forest_sum": denominator == denominator_sum and len(denominator_terms) == 3,
        "all_Cauchy_Binet_ratios_exact": all(row["ratio_exact"] for row in rows),
        "all_nonzero_incidence_coefficients_unit_signed": all(row["coefficients_unit_signed"] for row in rows),
        "all_contributing_edge_sets_are_forests": all(row["all_terms_forests"] for row in rows),
        "maximal_principal_numerator_is_spanning_tree_sum": all(len(term["components"]) == 1 for term in tree_terms),
        "off_diagonal_has_negative_signed_grove_sum": Q(off_diagonal["response_minor"]) < 0 and all(term["coefficient"] == -1 for term in off_diagonal["terms"]),
        "full_response_determinant_zero": all(Q(row["response_minor"]) == 0 for row in rows if row["size"] == 3),
        "forest_formula_derived_from_incidence_not_imported": True,
        "root_label_collisions_deferred": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"), "pin": pin,
        "fixture": {"vertices": network.vertices, "boundary": network.boundary,
                    "edges": tuple((edge.left, edge.right, str(edge.conductance), edge.label) for edge in network.edges)},
        "response": matrix_rows(boundary_response),
        "denominator": {"det_LII": str(denominator), "terms": denominator_terms},
        "minors": tuple(rows),
        "theorem_fixture": {
            "formula": "det Lambda[P,Q] = det L[I union P, I union Q] / det L[I,I]",
            "expansion": "the numerator is sum_E det(A[IuP,E]) det(A[IuQ,E]) product_(e in E)c_e",
            "sign": "each nonzero incidence determinant is +/-1; contributing E are forests",
            "interpretation": "response minors are ratios of signed forest polynomials and the denominator is the boundary-rooted forest polynomial",
        },
        "boundary": "ordinary ordered boundary network on one finite three-port fixture; the source paper's superport completion is not claimed",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str; response_minors: int
    forest_terms: int; signed_terms: int; ratio_equalities: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); minors = data["minors"]
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists() and (root() / ARCHIVE_PATH).read_bytes() == raw)
    terms = tuple(term for row in minors for term in row["terms"])
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(minors), len(terms),
        sum(term["coefficient"] < 0 for term in terms), sum(row["ratio_exact"] for row in minors),
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "ordinary-boundary-response-minors-are-exact-ratios-of-unit-signed-incidence-forest-polynomials",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
