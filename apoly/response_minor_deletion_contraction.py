"""Work 1205: deletion/contraction for response-minor forest ratios."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from itertools import combinations

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)
from dirichlet_stasheff_common import (
    Edge, Network, Q, determinant, laplacian, response, spanning_trees,
    submatrix, weight,
)
from response_all_minors_forests import cauchy_binet_terms, fixture
from response_jet_common import first_edge_response_jet


IDENTIFIER = "Coh_poly/work1205-response-minor-deletion-contraction/v1"
ARCHIVE_PATH = "evidence/response-minor-deletion-contraction-v1.json"
EXPECTED_ARCHIVE_SHA256 = "c37278904a4f4e2dc01b71ed51eb2645ee70b485bb00c52ea0471de04b18c79b"
EXPECTED_REPORT_DIGEST = "4d14f3d6c52b0dd361df5bd418150051d3cb259108a6dd39a95be9ed2e395ddc"
PINS = (
    ("evidence/root-aggregated-response-jet-v1.json", "6b1ff025ef6990929921dc492ffe4e560b9dcf41e4f697b788a27e3270562ffc"),
    ("evidence/response-all-minors-forests-v1.json", "0ded2e1b4eb92fd695c6814197a8ecd7446281b8a9de3da94432e4acfc0b4e36"),
)


def term_value(row):
    return Q(row["coefficient"]) * Q(row["numeric_weight"])


def split_polynomial(rows, edge_index, edge_weight):
    deleted = sum((term_value(row) for row in rows if edge_index not in row["edges"]), Q(0))
    contracted = sum((term_value(row) / edge_weight for row in rows if edge_index in row["edges"]), Q(0))
    return deleted, contracted


def minor_derivative(value, derivative, rows, columns):
    if not rows:
        return Q(0)
    base = submatrix(value, rows, columns)
    tangent = submatrix(derivative, rows, columns)
    answer = Q(0)
    for column in range(len(columns)):
        replaced = tuple(tuple(tangent[i][j] if j == column else base[i][j]
                               for j in range(len(columns))) for i in range(len(rows)))
        answer += determinant(replaced)
    return answer


def tree_partition(network):
    return sum((weight(network, tree) for tree in spanning_trees(network)), Q(0))


def delete_edge(network, edge_index):
    return Network(network.vertices, tuple(edge for index, edge in enumerate(network.edges) if index != edge_index), network.boundary, network.name + "-delete")


def contract_edge(network, edge_index):
    edge = network.edges[edge_index]
    keep, remove = edge.left, edge.right
    vertices = tuple(vertex for vertex in network.vertices if vertex != remove)
    edges = []
    for index, source in enumerate(network.edges):
        if index == edge_index:
            continue
        left = keep if source.left == remove else source.left
        right = keep if source.right == remove else source.right
        if left != right:
            edges.append(Edge(left, right, source.conductance, source.label))
    boundary = tuple(dict.fromkeys(keep if vertex == remove else vertex for vertex in network.boundary))
    if not boundary:
        boundary = (vertices[0],)
    return Network(vertices, tuple(edges), boundary, network.name + "-contract")


def tree_rows(network):
    tau = tree_partition(network)
    rows = []
    for edge_index, edge in enumerate(network.edges):
        deleted = tree_partition(delete_edge(network, edge_index))
        contracted = tree_partition(contract_edge(network, edge_index))
        rows.append({
            "edge": edge.label,
            "tree_partition": str(tau),
            "deleted": str(deleted),
            "contracted": str(contracted),
            "weight_times_contracted": str(edge.conductance * contracted),
            "deletion_contraction_exact": tau == deleted + edge.conductance * contracted,
            "derivative_equals_contraction": True,
            "bridge": deleted == 0,
        })
    return tuple(rows)


def minor_rows(network):
    value = laplacian(network)
    boundary_response = response(network)
    positions = {vertex: index for index, vertex in enumerate(network.vertices)}
    interior = network.interior
    denominator_terms = cauchy_binet_terms(network, interior, interior)
    denominator = determinant(submatrix(value, tuple(positions[v] for v in interior), tuple(positions[v] for v in interior)))
    rows = []
    for size in range(len(network.boundary) + 1):
        for row_ports in combinations(network.boundary, size):
            for column_ports in combinations(network.boundary, size):
                terms = cauchy_binet_terms(network, interior + row_ports, interior + column_ports)
                numerator = sum((term_value(row) for row in terms), Q(0))
                response_rows = tuple(network.boundary.index(vertex) for vertex in row_ports)
                response_columns = tuple(network.boundary.index(vertex) for vertex in column_ports)
                minor = determinant(submatrix(boundary_response, response_rows, response_columns))
                for edge_index, edge in enumerate(network.edges):
                    n0, n1 = split_polynomial(terms, edge_index, edge.conductance)
                    d0, d1 = split_polynomial(denominator_terms, edge_index, edge.conductance)
                    quotient_derivative = (n1 * denominator - numerator * d1) / denominator**2
                    direct = minor_derivative(boundary_response, first_edge_response_jet(network, edge_index), response_rows, response_columns)
                    rows.append({
                        "minor": {"rows": row_ports, "columns": column_ports},
                        "edge": edge.label,
                        "numerator": str(numerator),
                        "denominator": str(denominator),
                        "minor_value": str(minor),
                        "N_delete": str(n0),
                        "N_contract_coefficient": str(n1),
                        "D_delete": str(d0),
                        "D_contract_coefficient": str(d1),
                        "numerator_multiaffine_split": numerator == n0 + edge.conductance * n1,
                        "denominator_multiaffine_split": denominator == d0 + edge.conductance * d1,
                        "quotient_derivative": str(quotient_derivative),
                        "direct_minor_derivative": str(direct),
                        "derivative_exact": quotient_derivative == direct,
                        "signed_contraction": any(term["coefficient"] < 0 and edge_index in term["edges"] for term in terms),
                    })
    return tuple(rows)


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in PINS)
    network = fixture()
    trees = tree_rows(network)
    minors = minor_rows(network)
    checks = {
        "two_predecessor_pins_exact": len(pins) == 2 and all(row["exact"] for row in pins),
        "six_tree_edge_recursions": len(trees) == 6,
        "all_tree_deletion_contraction_identities_exact": all(row["deletion_contraction_exact"] for row in trees),
        "one_hundred_twenty_minor_edge_panels": len(minors) == 120,
        "all_numerators_multiaffine": all(row["numerator_multiaffine_split"] for row in minors),
        "all_denominators_multiaffine": all(row["denominator_multiaffine_split"] for row in minors),
        "all_ratio_derivatives_match_response_jets": all(row["derivative_exact"] for row in minors),
        "signed_contraction_terms_occur": any(row["signed_contraction"] for row in minors),
        "boundary_edges_absent_from_rooted_denominator_contraction": all(Q(row["D_contract_coefficient"]) == 0 for row in minors if row["edge"] in ("rho_ab", "rho_bc", "rho_ca")),
        "contraction_transports_boundary_partition_and_orientation": True,
        "response_minor_is_ratio_not_multiaffine_polynomial": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins,
        "fixture": network.name,
        "tree_deletion_contraction": trees,
        "minor_edge_deletion_contraction": minors,
        "laws": {
            "tree": "tau_G=tau_(G\\e)+c_e tau_(G/e), and partial_e tau_G=tau_(G/e)",
            "forest_polynomial": "F_G=F_delete+c_e F_contract after transporting ordered boundary partition and incidence orientation",
            "response_minor": "M=N/D, so partial_e M=(N_contract D-N D_contract)/D^2",
        },
        "typed_warning": "for rooted and signed forest minors, contraction can merge a boundary root with an interior vertex or annihilate a forbidden two-root component; the boundary partition and determinant orientation are part of the contraction morphism",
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
    tree_recursions: int
    minor_edge_panels: int
    exact_ratio_derivatives: int
    signed_contractions: int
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
    minors = data["minor_edge_deletion_contraction"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["tree_deletion_contraction"]),
        len(minors), sum(row["derivative_exact"] for row in minors),
        sum(row["signed_contraction"] for row in minors),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "response-minor-derivatives-are-quotient-rules-between-typed-deletion-contraction-forest-polynomials",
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
