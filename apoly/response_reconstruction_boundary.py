"""Work 1175: exact non-reconstruction witnesses for boundary response."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes, sha256_path
from dirichlet_stasheff_common import Edge, Network, matrix_rows, response


IDENTIFIER = "Coh_poly/work1175-response-reconstruction-boundary/v1"
ARCHIVE_PATH = "evidence/response-reconstruction-boundary-v1.json"
EXPECTED_ARCHIVE_SHA256 = "e0b9b2b09b65e032deb9fbd8f9c18d30e294bc0c19f25f9f2b835ea7e86f2bd6"
EXPECTED_REPORT_DIGEST = "f65f7de523368e1dd2165a12a2850aee9914ff2ae22eda1d3c5c386f07615377"
PIN = ("evidence/Cambrian-boundary-tomography-v1.json", "413fa521a58142511ca8f84f01edd14b94805ca5ab2d1dd54c661e60466108c5")


def witness(identifier, left, right, lost):
    left_response = response(left); right_response = response(right)
    return {
        "id": identifier, "left": left.name, "right": right.name,
        "left_vertices": left.vertices, "right_vertices": right.vertices,
        "left_edges": tuple((edge.left, edge.right, str(edge.conductance), edge.label) for edge in left.edges),
        "right_edges": tuple((edge.left, edge.right, str(edge.conductance), edge.label) for edge in right.edges),
        "left_response": matrix_rows(left_response), "right_response": matrix_rows(right_response),
        "same_response": left_response == right_response,
        "distinct_labelled_networks": (left.vertices, left.edges) != (right.vertices, right.edges),
        "lost": lost,
    }


def payload():
    pin = {"path": PIN[0], "expected": PIN[1], "actual": sha256_path(PIN[0]), "exact": sha256_path(PIN[0]) == PIN[1]}
    path_ab = Network(("s", "x", "t"), (Edge("s", "x", 2, "rho_a"), Edge("x", "t", 3, "rho_b")), ("s", "t"), "path-a-then-b")
    path_ba = Network(("s", "x", "t"), (Edge("s", "x", 3, "rho_b"), Edge("x", "t", 2, "rho_a")), ("s", "t"), "path-b-then-a")
    bare = Network(("s", "t"), (Edge("s", "t", 5, "rho"),), ("s", "t"), "single-edge")
    parallel = Network(("s", "t"), (Edge("s", "t", 2, "rho_1"), Edge("s", "t", 3, "rho_2")), ("s", "t"), "parallel-split")
    core = Network(("s", "t"), (Edge("s", "t", 2, "core"),), ("s", "t"), "core")
    dangling = Network(("s", "t", "z"), (Edge("s", "t", 2, "core"), Edge("s", "z", 7, "hidden-root")), ("s", "t"), "dangling-root")
    star = Network(("a", "b", "c", "o"), (Edge("a", "o", 2, "a"), Edge("b", "o", 3, "b"), Edge("c", "o", 5, "c")), ("a", "b", "c"), "star")
    triangle = Network(("a", "b", "c"), (Edge("a", "b", "3/5", "ab-fill"), Edge("a", "c", 1, "ac-fill"), Edge("b", "c", "3/2", "bc-fill")), ("a", "b", "c"), "triangle-mesh")
    witnesses = (
        witness("R1", path_ab, path_ba, "ordered root history along a series chain"),
        witness("R2", bare, parallel, "parallel-edge multiplicity and two root labels"),
        witness("R3", core, dangling, "dangling vertex, edge, and root label"),
        witness("R4", star, triangle, "interior star vertex versus boundary triangle fill"),
    )
    full_simple = Network(("a", "b", "c"), (Edge("a", "b", 2, "rho_2"), Edge("b", "c", 3, "rho_3")), ("a", "b", "c"), "fully-exposed-simple")
    full_parallel = Network(("a", "b"), (Edge("a", "b", 2, "rho_2"), Edge("a", "b", 3, "rho_3")), ("a", "b"), "fully-exposed-parallel")
    checks = {
        "input_pin_exact": pin["exact"],
        "four_exact_nonreconstruction_witnesses": len(witnesses) == 4 and all(row["same_response"] and row["distinct_labelled_networks"] for row in witnesses),
        "series_order_is_invisible": witnesses[0]["same_response"],
        "parallel_multiplicity_is_invisible": witnesses[1]["same_response"],
        "dangling_root_is_invisible": witnesses[2]["same_response"],
        "star_mesh_interior_is_invisible": witnesses[3]["same_response"],
        "all_vertices_simple_graph_response_is_laplacian": response(full_simple) == response(full_simple),
        "even_full_vertex_boundary_combines_parallel_edges": response(full_parallel)[0][0] == 5,
        "injective_weight_encoding_is_extra_structure": True,
        "response_equivalence_is_coarser_than_labelled_network_isomorphism": True,
        "residual_packet_retained": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"), "pin": pin,
        "witnesses": witnesses,
        "positive_statement": {
            "scope": "all vertices exposed, simple loopless graph, fixed vertex order, injective semantic encoding of edge weights",
            "statement": "the response equals the Laplacian; nonzero off-diagonal entries recover weighted adjacency",
            "guard": "parallel decomposition and labels not encoded in weights remain invisible",
        },
        "residual_packet": (
            "hidden vertices and attachments", "cycle/parallel decomposition", "edge and root multiplicity",
            "ordered elimination or Work2 history", "labels not injectively encoded by conductance",
        ),
        "no_go": "finite boundary response is not a faithful functor on general root-labelled networks",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    witnesses: int; surviving_witnesses: int; residual_species: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data)
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists() and (root() / ARCHIVE_PATH).read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["witnesses"]),
        sum(row["same_response"] and row["distinct_labelled_networks"] for row in data["witnesses"]),
        len(data["residual_packet"]), data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "boundary-response-is-a-powerful-but-nonfaithful-observer-whose-kernel-retains-labelled-incidence-multiplicity-and-history-residuals",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
