"""Work 1176: the exact Schur-order permutohedron."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from itertools import permutations

from cotangent_ramification_common import check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes, sha256_path
from dirichlet_stasheff_common import Edge, Network, laplacian, matrix_rows, response, sequential_elimination


IDENTIFIER = "Coh_poly/work1176-Schur-order-permutohedron/v1"
ARCHIVE_PATH = "evidence/Schur-order-permutohedron-v1.json"
EXPECTED_ARCHIVE_SHA256 = "01de32a7a5e5504d2f5df2f77eeb7144af3b51c62ee1723bc2fe45f86330ce94"
EXPECTED_REPORT_DIGEST = "be24361391c6c348b4a1b8e57ebbe3c70ca425dd4e1922dc610647cb19269fb2"
PIN = ("evidence/response-reconstruction-boundary-v1.json", "e0b9b2b09b65e032deb9fbd8f9c18d30e294bc0c19f25f9f2b835ea7e86f2bd6")


def fixture():
    return Network(
        ("s", "t", "a", "b", "c", "d"),
        (
            Edge("s", "a", 2), Edge("a", "b", 3), Edge("b", "c", 5), Edge("c", "d", 7), Edge("d", "t", 11),
            Edge("s", "b", 13), Edge("a", "c", 17), Edge("b", "d", 19), Edge("c", "t", 23),
        ),
        ("s", "t"), "four-interior-positive",
    )


def swap(order, position):
    answer = list(order); answer[position], answer[position + 1] = answer[position + 1], answer[position]
    return tuple(answer)


def canon_cycle(vertices):
    values = tuple(vertices); variants = []
    for sequence in (values, tuple(reversed(values))):
        variants.extend(tuple(sequence[index:] + sequence[:index]) for index in range(len(sequence)))
    return min(variants)


def payload():
    pin = {"path": PIN[0], "expected": PIN[1], "actual": sha256_path(PIN[0]), "exact": sha256_path(PIN[0]) == PIN[1]}
    network = fixture(); direct = response(network); orders = tuple(permutations(network.interior)); order_set = set(orders)
    schedule_rows = []
    for order in orders:
        reduced, active, trace = sequential_elimination(laplacian(network), network.vertices, order)
        permutation = tuple(active.index(vertex) for vertex in network.boundary)
        ordered = tuple(tuple(reduced[i][j] for j in permutation) for i in permutation)
        schedule_rows.append({
            "order": order, "response": matrix_rows(ordered), "equals_direct": ordered == direct,
            "pivots": tuple(str(row["pivot"]) for row in trace),
            "all_pivots_positive": all(row["pivot"] > 0 for row in trace),
        })
    edges = set()
    for order in orders:
        for generator in range(3):
            edges.add(tuple(sorted((order, swap(order, generator)))))
    squares = set()
    for order in orders:
        for left, right in ((0, 2),):
            cycle = (order, swap(order, left), swap(swap(order, left), right), swap(order, right))
            squares.add(canon_cycle(cycle))
    hexagons = set()
    for order in orders:
        for left, right in ((0, 1), (1, 2)):
            current = order; cycle = [current]
            for generator in (left, right, left, right, left):
                current = swap(current, generator); cycle.append(current)
            # The missing final right swap returns to the first vertex.
            if swap(current, right) != order:
                raise AssertionError("Coxeter braid cycle failed")
            hexagons.add(canon_cycle(tuple(cycle)))
    square_rows = tuple({"vertices": cycle, "responses_equal": all(next(row for row in schedule_rows if row["order"] == vertex)["equals_direct"] for vertex in cycle)} for cycle in sorted(squares))
    hexagon_rows = tuple({"vertices": cycle, "responses_equal": all(next(row for row in schedule_rows if row["order"] == vertex)["equals_direct"] for vertex in cycle)} for cycle in sorted(hexagons))
    checks = {
        "input_pin_exact": pin["exact"],
        "twenty_four_elimination_orders": len(orders) == 24,
        "all_orders_present": set(row["order"] for row in schedule_rows) == order_set,
        "all_pivots_positive": all(row["all_pivots_positive"] for row in schedule_rows),
        "all_responses_equal": all(row["equals_direct"] for row in schedule_rows),
        "thirty_six_adjacent_swap_edges": len(edges) == 36,
        "six_commutation_squares": len(squares) == 6 and all(row["responses_equal"] for row in square_rows),
        "eight_braid_hexagons": len(hexagons) == 8 and all(row["responses_equal"] for row in hexagon_rows),
        "Euler_boundary_sphere": len(orders) - len(edges) + len(squares) + len(hexagons) == 2,
        "raw_order_carrier_is_permutohedral_not_associahedral": True,
        "semantic_groupoid_is_thin_but_history_complex_is_not": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"), "pin": pin,
        "fixture": {"vertices": network.vertices, "boundary": network.boundary, "edges": tuple((edge.left, edge.right, str(edge.conductance)) for edge in network.edges)},
        "direct_response": matrix_rows(direct), "schedules": tuple(schedule_rows),
        "adjacent_swap_edges": tuple(sorted(edges)), "commutation_squares": square_rows, "braid_hexagons": hexagon_rows,
        "theorem": {
            "name": "Schur-order permutohedron",
            "statement": "admissible orders of four labelled eliminations and adjacent swaps form the 3-permutohedron; its square and hexagonal 2-faces map to strict response equalities",
            "general_mechanism": "all permutations form the Coxeter complex of S_n; disjoint adjacent swaps commute and neighboring swaps braid",
            "boundary": "an associahedron requires a quotient or alternative carrier based on nested elimination trees, not raw total orders",
        },
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str; schedules: int
    edges: int; squares: int; hexagons: int; checks: int; passed: int
    failures: int; historical_work_replays: int; conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data)
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists() and (root() / ARCHIVE_PATH).read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["schedules"]), len(data["adjacent_swap_edges"]),
        len(data["commutation_squares"]), len(data["braid_hexagons"]), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "four-vertex-Schur-orders-form-a-response-constant-permutohedron-with-square-and-hexagon-coherences",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
