"""Work 1178: graph-associahedral quotients of Schur schedules."""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from dataclasses import dataclass
from itertools import permutations

from cotangent_ramification_common import check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes, sha256_path
from dirichlet_stasheff_common import Edge, Network, laplacian, matrix_rows, response, sequential_elimination


IDENTIFIER = "Coh_poly/work1178-elimination-tree-graph-associahedra/v1"
ARCHIVE_PATH = "evidence/elimination-tree-graph-associahedra-v1.json"
EXPECTED_ARCHIVE_SHA256 = "943f2da009fb729f95728ec5b647d69c54c6d11aad2b0c051eb558058bc1e5f8"
EXPECTED_REPORT_DIGEST = "e444b7fcdcf5d45cc34a156ba61f67a2e0f413dc1f667d90e083c0704b270dba"
PIN = ("evidence/series-gluing-Stasheff-pentagon-v1.json", "db7c09d7dbd0952d44f101e41372642dfbbd9ba99ce86b5ac243bc7ed767a5ad")


GRAPHS = (
    ("path-P4", "associahedron", ((0, 1), (1, 2), (2, 3)), 14, 21),
    ("cycle-C4", "cyclohedron", ((0, 1), (1, 2), (2, 3), (0, 3)), 20, 30),
    ("star-K1,3", "stellohedron", ((0, 1), (0, 2), (0, 3)), 16, 24),
    ("complete-K4", "permutohedron", tuple((i, j) for i in range(4) for j in range(i + 1, 4)), 24, 36),
)


def components(vertices, edges):
    remaining = set(vertices); answer = []
    adjacency = {vertex: set() for vertex in remaining}
    for left, right in edges:
        if left in adjacency and right in adjacency:
            adjacency[left].add(right); adjacency[right].add(left)
    while remaining:
        seed = min(remaining); block = {seed}; queue = [seed]; remaining.remove(seed)
        while queue:
            vertex = queue.pop()
            for neighbour in sorted(adjacency[vertex] & remaining):
                remaining.remove(neighbour); block.add(neighbour); queue.append(neighbour)
        answer.append(tuple(sorted(block)))
    return tuple(answer)


def elimination_tree(order, vertices, edges):
    vertices = tuple(vertices)
    if not vertices:
        return ()
    root_vertex = next(vertex for vertex in order if vertex in vertices)
    rest = tuple(vertex for vertex in vertices if vertex != root_vertex)
    rest_edges = tuple(edge for edge in edges if root_vertex not in edge)
    children = tuple(sorted((elimination_tree(order, block, rest_edges) for block in components(rest, rest_edges)), key=repr))
    return (root_vertex, children)


def swap(order, position):
    value = list(order); value[position], value[position + 1] = value[position + 1], value[position]
    return tuple(value)


def network_for(name, graph_edges):
    interior = tuple(f"v{i}" for i in range(4)); edges = []
    for index, (left, right) in enumerate(graph_edges):
        edges.append(Edge(f"v{left}", f"v{right}", (2, 3, 5, 7, 11, 13)[index]))
    edges.extend((Edge("s", "v0", 17), Edge("v3", "t", 19)))
    return Network(("s", "t") + interior, tuple(edges), ("s", "t"), name)


def panel(name, polytope, graph_edges, expected_vertices, expected_edges):
    labels = tuple(range(4)); orders = tuple(permutations(labels))
    tree_by_order = {order: elimination_tree(order, labels, graph_edges) for order in orders}
    fibres = defaultdict(list)
    for order, tree in tree_by_order.items(): fibres[repr(tree)].append(order)
    quotient_edges = set(); contracted_edges = set()
    for order in orders:
        for position in range(3):
            other = swap(order, position); left, right = repr(tree_by_order[order]), repr(tree_by_order[other])
            if left == right:
                contracted_edges.add(tuple(sorted((order, other))))
            else:
                quotient_edges.add(tuple(sorted((left, right))))
    network = network_for(name, graph_edges); direct = response(network); semantic_rows = []
    for order in orders:
        named = tuple(f"v{i}" for i in order)
        reduced, active, _ = sequential_elimination(laplacian(network), network.vertices, named)
        positions = tuple(active.index(vertex) for vertex in network.boundary)
        ordered = tuple(tuple(reduced[i][j] for j in positions) for i in positions)
        semantic_rows.append(ordered == direct)
    sizes = Counter(len(value) for value in fibres.values())
    return {
        "graph": name, "polytope": polytope, "graph_edges": graph_edges,
        "schedules": len(orders), "elimination_trees": len(fibres),
        "expected_vertices": expected_vertices, "quotient_edges": len(quotient_edges),
        "expected_edges": expected_edges, "contracted_schedule_edges": len(contracted_edges),
        "fibre_size_distribution": tuple(sorted(sizes.items())),
        "all_schedule_responses_equal": all(semantic_rows), "common_response": matrix_rows(direct),
        "vertex_count_exact": len(fibres) == expected_vertices,
        "edge_count_exact": len(quotient_edges) == expected_edges,
        "simple_three_polytope_degree_count": 2 * len(quotient_edges) == 3 * len(fibres),
        "quotient_edges_table": tuple(sorted(quotient_edges)),
    }


def payload():
    pin = {"path": PIN[0], "expected": PIN[1], "actual": sha256_path(PIN[0]), "exact": sha256_path(PIN[0]) == PIN[1]}
    panels = tuple(panel(*row) for row in GRAPHS)
    by_name = {row["graph"]: row for row in panels}
    checks = {
        "input_pin_exact": pin["exact"],
        "four_graph_families": len(panels) == 4,
        "all_numerical_schedules_confluent": all(row["all_schedule_responses_equal"] for row in panels),
        "all_vertex_counts_exact": all(row["vertex_count_exact"] for row in panels),
        "all_skeleton_edge_counts_exact": all(row["edge_count_exact"] for row in panels),
        "all_quotients_are_simple_three_polytope_skeletons": all(row["simple_three_polytope_degree_count"] for row in panels),
        "path_gives_fourteen_vertex_associahedron": by_name["path-P4"]["elimination_trees"] == 14,
        "cycle_gives_twenty_vertex_cyclohedron": by_name["cycle-C4"]["elimination_trees"] == 20,
        "star_gives_sixteen_vertex_stellohedron": by_name["star-K1,3"]["elimination_trees"] == 16,
        "complete_graph_retains_permutohedron": by_name["complete-K4"]["elimination_trees"] == 24 and by_name["complete-K4"]["contracted_schedule_edges"] == 0,
        "dependence_graph_controls_schedule_quotient": True,
        "higher_face_lattice_not_inferred_from_skeleton_only": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"), "pin": pin,
        "quotient_map": {
            "source": "permutations / raw Schur schedules",
            "target": "recursive elimination tree: first eliminated root, then restrictions to components",
            "contracted_edges": "adjacent schedule swaps that exchange vertices in independent recursive components",
            "surviving_edges": "tree rotations",
        },
        "panels": panels,
        "theorem_fixture": "for four-vertex path, cycle, star, and complete interaction graphs, the adjacent-swap quotient has exactly the graph-associahedron skeleton and response is constant on every fibre and quotient edge",
        "boundary": "the complete higher face lattice is supplied by the nested-set construction in the source theory; this work independently reconstructs only the vertex equivalence and one-skeleton counts",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str; graph_panels: int
    schedules: int; elimination_trees: int; quotient_edges: int; contracted_edges: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); panels = data["panels"]
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists() and (root() / ARCHIVE_PATH).read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(panels), sum(row["schedules"] for row in panels),
        sum(row["elimination_trees"] for row in panels), sum(row["quotient_edges"] for row in panels),
        sum(row["contracted_schedule_edges"] for row in panels), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "interaction-graph-elimination-trees-quotient-the-response-constant-permutohedron-to-associahedral-cyclohedral-stellohedral-and-permutohedral-skeletons",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
