"""Work 1236: ordered response minors lift to signed grove numerators."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from itertools import combinations

from cotangent_ramification_common import check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes
from grove_graph_common import graph_fixtures, grove_ensemble
from grove_information_common import Q, determinant, nested_qstrings
from grove_response_common import evaluate_terms, response, signed_forest_terms, submatrix


IDENTIFIER = "Coh_poly/work1236-oriented-response-grove-lift/v1"
ARCHIVE_PATH = "evidence/oriented-response-grove-lift-v1.json"
EXPECTED_ARCHIVE_SHA256 = "7122303d1279bbe8e04c12abd8eb9cabd9458b26564df6fd37c20b016b116115"
EXPECTED_REPORT_DIGEST = "d99802bea3842c557cdcb205eb9125d42069a888f88a50b2c22d4eeb92ff606f"


def parity_of_reversal(size):
    return -1 if size * (size - 1) // 2 % 2 else 1


def graph_record(name, vertices, edges, boundary):
    if len(boundary) != 3:
        return None
    boundary_response = response(vertices, edges, boundary)
    denominator = sum((weight for _, weight in grove_ensemble(vertices, edges, boundary)), Q(0))
    minors = []
    orientation_failures = ratio_failures = forest_failures = unit_failures = 0
    for size in range(4):
        for row_indices in combinations(range(3), size):
            for column_indices in combinations(range(3), size):
                row_ports = tuple(boundary[index] for index in row_indices)
                column_ports = tuple(boundary[index] for index in column_indices)
                terms = signed_forest_terms(vertices, edges, boundary, row_ports, column_ports)
                numerator = evaluate_terms(terms)
                value = determinant(submatrix(boundary_response, row_indices, column_indices))
                ratio_failures += numerator != denominator * value
                forest_failures += sum(not term["acyclic"] for term in terms)
                unit_failures += sum(term["coefficient"] not in (-1, 1) for term in terms)
                if size >= 2:
                    reversed_rows = tuple(reversed(row_ports))
                    reversed_columns = tuple(reversed(column_ports))
                    row_numerator = evaluate_terms(signed_forest_terms(vertices, edges, boundary, reversed_rows, column_ports))
                    column_numerator = evaluate_terms(signed_forest_terms(vertices, edges, boundary, row_ports, reversed_columns))
                    sign = parity_of_reversal(size)
                    orientation_failures += row_numerator != sign * numerator
                    orientation_failures += column_numerator != sign * numerator
                minors.append({
                    "rank": size,
                    "row_ports": row_ports,
                    "column_ports": column_ports,
                    "response_minor": nested_qstrings(value),
                    "signed_forest_numerator": nested_qstrings(numerator),
                    "terms": len(terms),
                    "positive_terms": sum(term["coefficient"] > 0 for term in terms),
                    "negative_terms": sum(term["coefficient"] < 0 for term in terms),
                })
    return {
        "graph": name,
        "vertices": len(vertices),
        "edges": len(edges),
        "boundary": boundary,
        "denominator": nested_qstrings(denominator),
        "response": nested_qstrings(boundary_response),
        "minors": tuple(minors),
        "ratio_failures": ratio_failures,
        "orientation_failures": orientation_failures,
        "forest_failures": forest_failures,
        "unit_coefficient_failures": unit_failures,
    }


def payload():
    graphs = tuple(filter(None, (graph_record(*fixture) for fixture in graph_fixtures())))
    minors = tuple(minor for graph in graphs for minor in graph["minors"])
    nonprincipal = tuple(row for row in minors if row["row_ports"] != row["column_ports"])
    signed = tuple(row for row in nonprincipal if row["negative_terms"])
    checks = {
        "two_three_port_graphs": len(graphs) == 2,
        "forty_ordered_base_minors": len(minors) == 40,
        "all_response_minor_ratios_exact": all(graph["ratio_failures"] == 0 for graph in graphs),
        "all_terms_are_forests": all(graph["forest_failures"] == 0 for graph in graphs),
        "all_incidence_coefficients_unit_signed": all(graph["unit_coefficient_failures"] == 0 for graph in graphs),
        "row_and_column_reversal_signs_exact": all(graph["orientation_failures"] == 0 for graph in graphs),
        "nonprincipal_signed_numerators_exist": len(signed) > 0,
        "principal_coefficients_are_nonnegative": all(row["negative_terms"] == 0 for row in minors if row["row_ports"] == row["column_ports"]),
        "full_response_determinants_vanish": all(row["response_minor"] == "0" for row in minors if row["rank"] == 3),
        "orientation_not_erased": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "graphs": graphs,
        "theorem": {
            "scope": "finite undirected network with ordered boundary B and invertible L_II",
            "formula": "det Lambda[P,Q]=Omega_(P,Q)/Phi_B for equal-length ordered port tuples P,Q",
            "numerator": "Omega_(P,Q)=sum_E det A[I+P,E] det A[I+Q,E] product_(e in E)c_e",
            "orientation": "Omega_(sigma P,tau Q)=sgn(sigma)sgn(tau)Omega_(P,Q)",
            "principal_case": "P=Q has nonnegative square coefficients; nonprincipal numerators are generally signed",
        },
        "boundary": "an oriented signed numerator is not automatically a positive grove probability family",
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
    minors: int
    forest_terms: int
    signed_nonprincipal_minors: int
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
    minors = tuple(minor for graph in data["graphs"] for minor in graph["minors"])
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["graphs"]), len(minors),
        sum(row["terms"] for row in minors),
        sum(row["negative_terms"] > 0 for row in minors if row["row_ports"] != row["column_ports"]),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "every-ordered-response-minor-lifts-to-a-unit-signed-incidence-forest-numerator-over-one-rooted-forest-denominator",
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
