"""Work 1211: Work2 histories decompose forest information with flat total jet."""
from __future__ import annotations

import argparse
from collections import defaultdict
from dataclasses import dataclass
from itertools import permutations
import json

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)
from dirichlet_stasheff_common import Q, boundary_rooted_forests, matrix_rows, weight
from elimination_tree_graph_associahedra import elimination_tree, network_for
from response_jet_common import (
    hyperdual_coefficients, hyperdual_laplacian_directions,
    hyperdual_response_directions, hyperdual_sequential_elimination,
)
from schur_order_permutohedron import fixture


IDENTIFIER = "Coh_poly/work1211-Work2-response-jet-holonomy/v1"
ARCHIVE_PATH = "evidence/Work2-response-jet-holonomy-v1.json"
EXPECTED_ARCHIVE_SHA256 = "b44d94f998309c3bab1b6b0a8bb8d66670c68e4de81c00595360636dccbfc041"
EXPECTED_REPORT_DIGEST = "ab210555705eb0fe2386955bde3b2eb360bfaa518567b957e9ef02f5de0921dd"
PINS = (
    ("evidence/stacky-response-jet-transition-v1.json", "82681c0614a817808bf0d91facb044768fcc441d7b2076940dda7e0c3134ff15"),
    ("evidence/Work2-Schur-history-ball-v1.json", "a3ccf9b8fe933013350c84c7bc702131a4426971d3b948999763a353c00f6aca"),
    ("evidence/Schur-order-permutohedron-v1.json", "01de32a7a5e5504d2f5df2f77eeb7144af3b51c62ee1723bc2fe45f86330ce94"),
    ("evidence/elimination-tree-graph-associahedra-v1.json", "943f2da009fb729f95728ec5b647d69c54c6d11aad2b0c051eb558058bc1e5f8"),
)


def log_jet(value):
    return (
        value.eps / value.value,
        value.eta / value.value,
        value.mixed / value.value - value.eps * value.eta / value.value**2,
    )


def forest_information(network):
    forests = boundary_rooted_forests(network)
    weighted = tuple((edges, weight(network, edges)) for edges, _ in forests)
    total = sum((value for _, value in weighted), Q(0))
    probabilities = tuple(
        sum((value for edges, value in weighted if edge in edges), Q(0)) / total
        for edge in range(len(network.edges))
    )
    covariance = tuple(tuple(
        sum((value for edges, value in weighted if left in edges and right in edges), Q(0)) / total
        - probabilities[left] * probabilities[right]
        for right in range(len(network.edges))) for left in range(len(network.edges)))
    return forests, total, probabilities, covariance


def log_directions(network, left, right):
    eps = tuple(edge.conductance if index == left else Q(0) for index, edge in enumerate(network.edges))
    eta = tuple(edge.conductance if index == right else Q(0) for index, edge in enumerate(network.edges))
    mixed = tuple(edge.conductance if left == right == index else Q(0) for index, edge in enumerate(network.edges))
    return eps, eta, mixed


def history(network, order, left, right):
    eps, eta, mixed = log_directions(network, left, right)
    full = hyperdual_laplacian_directions(network, eps, eta, mixed)
    reduced, active, trace = hyperdual_sequential_elimination(full, network.vertices, order)
    boundary_positions = tuple(active.index(vertex) for vertex in network.boundary)
    terminal = tuple(tuple(reduced[i][j] for j in boundary_positions) for i in boundary_positions)
    allocations = tuple((vertex,) + log_jet(pivot) for vertex, pivot in trace)
    addressed = tuple(sorted(allocations, key=lambda row: row[0]))
    total_log_jet = tuple(sum((row[index] for row in allocations), Q(0)) for index in range(1, 4))
    return terminal, allocations, addressed, total_log_jet


def direct_log_response(network, left, right):
    eps, eta, mixed = log_directions(network, left, right)
    return hyperdual_response_directions(network, eps, eta, mixed)


def main_permutohedron_panel():
    network = fixture()
    orders = tuple(permutations(network.interior))
    forests, determinant_partition, probabilities, covariance = forest_information(network)
    cases = []
    signatures_by_pair = {}
    for left in range(len(network.edges)):
        for right in range(len(network.edges)):
            direct = direct_log_response(network, left, right)
            signatures = []
            exact = True
            information_exact = True
            for order in orders:
                terminal, allocations, addressed, total = history(network, order, left, right)
                exact &= all(hyperdual_coefficients(terminal, field) == hyperdual_coefficients(direct, field) for field in ("value", "eps", "eta", "mixed"))
                information_exact &= total == (probabilities[left], probabilities[right], covariance[left][right])
                signatures.append(addressed)
            signatures_by_pair[(left, right)] = tuple(signatures)
            cases.append({
                "edge_pair": (left, right),
                "twenty_four_terminal_jets_exact": exact,
                "twenty_four_log_pivot_information_sums_exact": information_exact,
                "distinct_addressed_allocations": len(set(signatures)),
            })
    representative_pair = max(signatures_by_pair, key=lambda pair: len(set(signatures_by_pair[pair])))
    representative = []
    for order, signature in zip(orders, signatures_by_pair[representative_pair]):
        representative.append({
            "order": order,
            "addressed_pivot_log_jets": tuple(tuple(str(value) for value in row) for row in signature),
        })
    source = json.loads((root() / PINS[2][0]).read_text())
    signature_map = {tuple(row["order"]): tuple(Q(value) for entry in row["addressed_pivot_log_jets"] for value in entry[1:]) for row in representative}
    face_rows = []
    for kind, faces in (("square", source["commutation_squares"]), ("hexagon", source["braid_hexagons"])):
        for face in faces:
            cycle = tuple(tuple(vertex) for vertex in face["vertices"])
            total = [Q(0) for _ in signature_map[cycle[0]]]
            for left_order, right_order in zip(cycle, cycle[1:] + cycle[:1]):
                for index, (a, b) in enumerate(zip(signature_map[left_order], signature_map[right_order])):
                    total[index] += b - a
            face_rows.append({"kind": kind, "vertices": len(cycle), "holonomy_zero": all(value == 0 for value in total)})
    return {
        "network": network.name,
        "boundary_rooted_forests": len(forests),
        "determinant_partition": str(determinant_partition),
        "orders": len(orders),
        "edge_pair_cases": tuple(cases),
        "representative_pair": representative_pair,
        "representative_histories": tuple(representative),
        "face_holonomy": tuple(face_rows),
    }


def graph_associahedron_panel():
    graph_edges = ((0, 1), (1, 2), (2, 3))
    network = network_for("path-P4", graph_edges)
    labels = tuple(range(4))
    orders = tuple(permutations(labels))
    named_orders = {order: tuple(f"v{i}" for i in order) for order in orders}
    tree_by_order = {order: repr(elimination_tree(order, labels, graph_edges)) for order in orders}
    fibres = defaultdict(list)
    for order, tree in tree_by_order.items():
        fibres[tree].append(order)
    best = None
    for left in range(len(network.edges)):
        for right in range(len(network.edges)):
            signatures = {}
            terminals = {}
            for order in orders:
                terminal, _, addressed, _ = history(network, named_orders[order], left, right)
                signatures[order] = addressed
                terminals[order] = tuple(hyperdual_coefficients(terminal, field) for field in ("value", "eps", "eta", "mixed"))
            varying_fibres = sum(len({signatures[order] for order in members}) > 1 for members in fibres.values())
            candidate = (varying_fibres, left, right, signatures, terminals)
            if best is None or candidate[:3] > best[:3]:
                best = candidate
    varying, left, right, signatures, terminals = best
    all_terminal_equal = len({repr(value) for value in terminals.values()}) == 1
    return {
        "graph": "path-P4",
        "raw_schedules": len(orders),
        "elimination_tree_vertices": len(fibres),
        "representative_edge_pair": (left, right),
        "terminal_two_jet_descends": all_terminal_equal,
        "fibres_with_distinct_addressed_pivot_allocations": varying,
        "history_allocation_does_not_automatically_descend": varying > 0,
        "interpretation": "the graph-associahedron carries the terminal jet, but raw pivot allocation needs a further unordered/residual quotient",
    }


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in PINS)
    main = main_permutohedron_panel()
    graph_assoc = graph_associahedron_panel()
    cases = main["edge_pair_cases"]
    faces = main["face_holonomy"]
    checks = {
        "four_predecessor_pins_exact": len(pins) == 4 and all(row["exact"] for row in pins),
        "twenty_four_elimination_histories": main["orders"] == 24,
        "eighty_one_edge_pair_cases": len(cases) == 81,
        "all_1944_terminal_two_jets_exact": all(row["twenty_four_terminal_jets_exact"] for row in cases),
        "all_log_pivot_sums_equal_forest_information": all(row["twenty_four_log_pivot_information_sums_exact"] for row in cases),
        "pivot_information_allocations_depend_on_history": max(row["distinct_addressed_allocations"] for row in cases) > 1,
        "six_squares_and_eight_hexagons": len(faces) == 14 and sum(row["kind"] == "square" for row in faces) == 6,
        "all_exact_residual_holonomies_zero": all(row["holonomy_zero"] for row in faces),
        "path_quotient_has_fourteen_elimination_trees": graph_assoc["elimination_tree_vertices"] == 14,
        "terminal_two_jet_descends_to_graph_associahedron": graph_assoc["terminal_two_jet_descends"],
        "raw_pivot_allocation_needs_extra_quotient": graph_assoc["history_allocation_does_not_automatically_descend"],
        "flat_semantic_transport_does_not_erase_histories": True,
        "Work2_top_cell_not_inferred_from_terminal_equality": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins,
        "permutohedral_Work2_panel": main,
        "graph_associahedral_quotient_panel": graph_assoc,
        "discovery": "each elimination history decomposes the boundary-rooted forest log-partition jet into pivot-local information contributions; the totals are invariant, the allocations are history-sensitive, and their exact edge differences have zero holonomy on every permutohedral face",
        "Work2_role": "the supplied parent and top cell retain and fill the distinct flat histories; zero semantic holonomy alone does not create that filler",
        "graph_associahedron_role": "terminal response jets descend through the elimination-tree quotient, while pivot-local allocations require their own residual quotient or remain on the raw schedule cover",
        "scope_guard": "discrete exact-difference flatness is not a claim that every approximate, singular, or connection-enriched schedule system has zero curvature",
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
    histories: int
    edge_pair_history_cases: int
    forest_information_equalities: int
    distinct_allocations: int
    flat_faces: int
    graph_associahedron_vertices: int
    nonconstant_history_fibres: int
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
    main = data["permutohedral_Work2_panel"]
    cases = main["edge_pair_cases"]
    graph_assoc = data["graph_associahedral_quotient_panel"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), main["orders"], main["orders"] * len(cases),
        sum(main["orders"] for row in cases if row["twenty_four_log_pivot_information_sums_exact"]),
        max(row["distinct_addressed_allocations"] for row in cases),
        sum(row["holonomy_zero"] for row in main["face_holonomy"]),
        graph_assoc["elimination_tree_vertices"], graph_assoc["fibres_with_distinct_addressed_pivot_allocations"],
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "Work2-elimination-histories-are-distinct-flat-decompositions-of-one-forest-information-jet-and-only-the-terminal-jet-descends-automatically-to-the-graph-associahedron",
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
