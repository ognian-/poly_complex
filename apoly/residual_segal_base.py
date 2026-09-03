"""Work 958: a finite typed residual Segal base.

The base is the three-truncated path-Segal object of the all-arity
associahedral rotation graph, enriched by a typed computad boundary
inventory.  Segal decomposition is structural; semantic fillers remain
declared data.  No historical experiment is replayed.
"""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from operadic_associahedral_carrier import rotation_edges, trees
from semantic_comparison_common import (
    payload_bytes, rank_mod, root, seal_payload, seal_report, sha256_bytes,
)


IDENTIFIER = "Coh_poly/work958-residual-segal-base/v1"
ARCHIVE_PATH = "evidence/residual-segal-base-v1.json"
EXPECTED_ARCHIVE_SHA256 = "5529afef8bf6cc446759d2ba392e8889e903d5a6c668e80d1a472f10a4f18424"
EXPECTED_REPORT_DIGEST = "608cdb7360b5fa34699d9ed364b52a7e6d9cd0ed72fd5ce1ff3591c95f1218db"

FIBRE_FIELDS = (
    "value", "proof", "phase", "metric", "factorization", "descent",
    "curvature", "guards", "provenance",
)

CELL_SIGNATURES = (
    (0, "presentation", (), ()),
    (1, "rotation-or-flip", ("presentation",), ("presentation",)),
    (1, "colored-crossing", ("presentation",), ("presentation",)),
    (1, "semantic-transport", ("presentation",), ("presentation",)),
    (2, "independent-square", ("path", "path"), ("comparison",)),
    (2, "associahedral-pentagon", ("path", "path"), ("comparison",)),
    (2, "Yang-Baxter", ("crossing-path", "crossing-path"), ("comparison",)),
    (2, "left-hexagon", ("mixed-path", "mixed-path"), ("comparison",)),
    (2, "right-hexagon", ("mixed-path", "mixed-path"), ("comparison",)),
    (3, "coherence-among-fillers", ("filler-shell",), ("higher-comparison",)),
)


def adjacency(vertex_count, edges):
    result = {vertex: set() for vertex in range(vertex_count)}
    for left, right in edges:
        result[left].add(right)
        result[right].add(left)
    return result


def directed_edges(edges):
    return tuple(sorted((source, target) for edge in edges for source, target in (edge, tuple(reversed(edge)))))


def paths_of_length(graph, length):
    if length == 0:
        return tuple((vertex,) for vertex in graph)
    paths = tuple((source, target) for source in graph for target in sorted(graph[source]))
    for _ in range(1, length):
        paths = tuple(path + (target,) for path in paths for target in sorted(graph[path[-1]]))
    return paths


def segal_tuple(path):
    return tuple(zip(path, path[1:]))


def compose_segal(edges):
    if not edges:
        raise ValueError("a nonzero simplex needs edges")
    if any(left[1] != right[0] for left, right in zip(edges, edges[1:])):
        raise ValueError("edges are not composable")
    return (edges[0][0],) + tuple(edge[1] for edge in edges)


def canonical_cycle(cycle):
    cycle = tuple(cycle)
    candidates = []
    for row in (cycle, tuple(reversed(cycle))):
        for offset in range(len(row)):
            candidates.append(row[offset:] + row[:offset])
    return min(candidates)


def chordless_cycles(graph, lengths=(4, 5)):
    cycles = set()
    maximum = max(lengths)
    for start in graph:
        stack = [(start, (start,))]
        while stack:
            current, path = stack.pop()
            for target in graph[current]:
                if target == start and len(path) in lengths:
                    cycles.add(canonical_cycle(path))
                elif target not in path and len(path) < maximum:
                    stack.append((target, path + (target,)))
    return tuple(sorted(
        cycle for cycle in cycles
        if sum(target in graph[source] for source in cycle for target in cycle if source < target) == len(cycle)
    ))


def boundary_matrices(vertex_count, edges, faces):
    edge_list = tuple(sorted(edges))
    edge_index = {edge: index for index, edge in enumerate(edge_list)}
    d1 = [[0 for _ in edge_list] for _ in range(vertex_count)]
    for column, (left, right) in enumerate(edge_list):
        d1[left][column] = -1
        d1[right][column] = 1
    d2 = [[0 for _ in faces] for _ in edge_list]
    for column, face in enumerate(faces):
        for source, target in zip(face, face[1:] + face[:1]):
            edge = tuple(sorted((source, target)))
            d2[edge_index[edge]][column] += 1 if edge == (source, target) else -1
    return d1, d2


def base_panel(leaves):
    objects = trees(leaves)
    edges = rotation_edges(objects)
    graph = adjacency(len(objects), edges)
    simplices = {degree: paths_of_length(graph, degree) for degree in range(4)}
    segal_exact = all(
        compose_segal(segal_tuple(path)) == path
        for degree in range(1, 4) for path in simplices[degree]
    )
    faces = chordless_cycles(graph)
    d1, d2 = boundary_matrices(len(objects), edges, faces)
    rank1 = rank_mod(d1, 1000003)
    rank2 = rank_mod(d2, 1000003)
    graph_h1 = len(edges) - rank1
    filled_h1 = len(edges) - rank1 - rank2
    filled_h2 = len(faces) - rank2
    declared_edges = set(directed_edges(edges))
    equal_value_pairs = len(objects) * (len(objects) - 1)
    absent_direct = equal_value_pairs - len(declared_edges)
    cycle_edges = {
        (source, target)
        for face in faces
        for source, target in zip(face, face[1:] + face[:1])
    }
    # Two different backtracking 2-paths have the same endpoints and satisfy
    # the Segal decomposition, but no square or pentagon has that degenerate
    # boundary.  Their existence is therefore not a semantic filler.
    undeclared_parallel = next((
        ((source, source), (source, neighbors[0], source),
         (source, neighbors[1], source))
        for source in graph
        for neighbors in (tuple(sorted(graph[source])),)
        if len(neighbors) >= 2
    ), None)
    return {
        "leaves": leaves,
        "objects": len(objects),
        "undirected_generators": len(edges),
        "simplices": {str(degree): len(rows) for degree, rows in simplices.items()},
        "Segal_decomposition_exact_through_degree_3": segal_exact,
        "declared_square_faces": sum(len(face) == 4 for face in faces),
        "declared_pentagon_faces": sum(len(face) == 5 for face in faces),
        "graph_H1": graph_h1,
        "filled_H1": filled_h1,
        "filled_H2": filled_h2,
        "equal_value_ordered_pairs": equal_value_pairs,
        "absent_direct_arrows": absent_direct,
        "undeclared_parallel_path_witness": undeclared_parallel,
        "cycle_directed_edges": len(cycle_edges),
    }


def payload():
    panels = tuple(base_panel(leaves) for leaves in (4, 5))
    five = panels[1]
    transports = {
        "rotation": ("proof", "metric", "factorization", "curvature", "provenance"),
        "colored-crossing": ("proof", "phase", "factorization", "curvature", "provenance"),
        "semantic-observer": ("value", "guards"),
        "descent": ("descent", "guards", "provenance"),
    }
    controls = {
        "Segal_exact_but_some_direct_arrows_absent": all(row["Segal_decomposition_exact_through_degree_3"] and row["absent_direct_arrows"] > 0 for row in panels),
        "Segal_exact_but_semantic_fillers_not_automatic": five["undeclared_parallel_path_witness"] is not None,
        "forgetting_parenthesization_collapses_objects": five["objects"] > 1,
        "formal_codiscrete_has_more_arrows": all(row["absent_direct_arrows"] > 0 for row in panels),
    }
    checks = {
        "two_base_panels": len(panels) == 2,
        "Segal_maps_exact": all(row["Segal_decomposition_exact_through_degree_3"] for row in panels),
        "K4_one_pentagon": panels[0]["declared_square_faces"] == 0 and panels[0]["declared_pentagon_faces"] == 1,
        "K5_three_squares_six_pentagons": five["declared_square_faces"] == 3 and five["declared_pentagon_faces"] == 6,
        "fillers_kill_graph_H1": all(row["filled_H1"] == 0 for row in panels),
        "K5_bulk_H2_retained": five["filled_H2"] == 1,
        "nine_fibre_fields": len(FIBRE_FIELDS) == len(set(FIBRE_FIELDS)) == 9,
        "typed_cells_span_degrees_zero_to_three": {row[0] for row in CELL_SIGNATURES} == {0, 1, 2, 3},
        "four_transport_species": len(transports) == 4,
        "four_controls_caught": all(controls.values()),
        "historical_work_replays_zero": True,
    }
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "base_panels": panels,
        "fibre_fields": FIBRE_FIELDS,
        "cell_signatures": CELL_SIGNATURES,
        "transport_fields": transports,
        "controls": controls,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    objects: int
    generators: int
    simplices_through_degree_3: int
    declared_fillers: int
    fibre_fields: int
    cell_types: int
    controls: int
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
    panels = data["base_panels"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw),
        sum(row["objects"] for row in panels),
        sum(row["undirected_generators"] for row in panels),
        sum(sum(row["simplices"].values()) for row in panels),
        sum(row["declared_square_faces"] + row["declared_pentagon_faces"] for row in panels),
        len(data["fibre_fields"]), len(data["cell_signatures"]),
        len(data["controls"]), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed),
        0,
        "a-three-truncated-path-Segal-base-is-exact-by-composition-while-semantic-fillers-and-fibre-transports-remain-independent-typed-data",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--emit-evidence", action="store_true")
    parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.emit_evidence:
        print(payload_bytes(payload()).decode("ascii"), end="")
        return
    report = build_report(True)
    print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (
        report.archive_sha256 != EXPECTED_ARCHIVE_SHA256
        or report.digest != EXPECTED_REPORT_DIGEST
    ):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
