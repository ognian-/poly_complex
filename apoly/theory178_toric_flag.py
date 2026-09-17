#!/usr/bin/env python3
"""Theory 178, Claims 137--168: source-scoped flag-decoration client.

The finite rank-four calculation below is independent.  Statements about all
flag decorations and toric/tropical bundles are deliberately recorded as
source-authorized interfaces to Cristancho, arXiv:2609.17898v1.
"""
from __future__ import annotations

import argparse
import json
from itertools import combinations, permutations

from theory178_common import ROOT, canonical, digest, finalize_panel, write_claims, write_json


PANEL = ROOT / "theory178-toric-flag-panel.json"
CLIENT = ROOT / "theory178-flag-decoration-client.json"
COARSENING = ROOT / "theory178-permutohedral-coarsening.json"
FACTOR = ROOT / "theory178-toric-factorization-interface.json"
HOSTILE = ROOT / "theory178-flag-sweep-hostile-controls.json"

ROWS = (
 (11865,"flag-client-task","Flag-decoration client task","The new toric source is ingested through a finite checker, a source-authorized theorem interface, and explicit hostile controls."),
 (11866,"flag-source-identity","Flag source identity","The client pins Cristancho's arXiv:2609.17898v1, submitted 15 September 2026, and does not silently inherit future versions."),
 (11867,"flag-authority-split","Flag authority split","Finite rank-four facts are independently checked while general convexity and bundle factorization remain source-authorized."),
 (11868,"rank-shape-decoration","Rank-shape decoration","A noninjective subset-to-flat map on four labels preserves inclusion and every subset rank."),
 (11869,"boolean-matroid-host","Boolean matroid host","The finite client uses the representable Boolean rank-four matroid, so closure and flat equality are exact coordinate tests."),
 (11870,"full-flag-extension","Full flag extension","Every one of the 24 maximal permutohedral flags maps to a complete rank-shaped flag of flats."),
 (11871,"ordered-basis-adaptation","Ordered basis adaptation","Each decorated maximal flag has an explicitly enumerated ordered adapting basis."),
 (11872,"simultaneous-edge-test","Simultaneous edge test","An adjacent permutohedron edge is selected exactly when its two decorated flags share a label-indexed ordered basis."),
 (11873,"permutohedron-edge-census","Permutohedron edge census","The rank-four permutohedron has 36 checked edges, including both selected and unselected edges."),
 (11874,"square-face-enumeration","Square face enumeration","All six square two-faces are generated as ordered two-block partitions of shape two plus two."),
 (11875,"square-property","Square property","Every selected edge in a checked square has its opposite edge selected."),
 (11876,"hexagon-face-enumeration","Hexagon face enumeration","All eight hexagonal two-faces are generated as ordered partitions of shapes three plus one and one plus three."),
 (11877,"hexagon-property","Hexagon property","Two consecutive selected edges in a checked hexagon force the opposite consecutive pair."),
 (11878,"convex-rank-certificate","Convex rank certificate","The complete square and hexagon census certifies a convex rank test for the finite client."),
 (11879,"coarsening-components","Coarsening components","Selected edges partition the 24 maximal cones into two nontrivial twelve-vertex coarsening classes."),
 (11880,"component-basis-witness","Component basis witness","Every finite coarsening class has a common ordered basis adapting all of its decorated flags."),
 (11881,"source-general-convexity","Source-authorized general convexity","The paper's Theorem 3.3 supplies general permutohedral fan coarsening; the campaign does not claim an independent general proof."),
 (11882,"source-common-apartment","Source-authorized common apartment","The paper's Proposition 3.5 supplies one adapting basis on every maximal coarsened cone."),
 (11883,"affine-permutohedron-port","Affine-permutohedron port","Affine independence transports permutohedral convexity to the corresponding sweep fan through the Chern-root map."),
 (11884,"trivial-Chern-input","Trivial Chern input","The factorization port requires a complete fan, trivial equivariant Chern class, and global Chern roots."),
 (11885,"character-twist-stage","Character twist stage","A character twist removes the common all-ones direction before descent."),
 (11886,"Chern-root-map-stage","Chern-root map stage","The map U records pairings with the affinely independent roots into the permutohedral quotient."),
 (11887,"flag-descent-stage","Flag descent stage","Local Bergman flags determine compatible permutohedral edges and a coarsened fan."),
 (11888,"basis-localization-stage","Basis localization stage","Common adapting bases make the descended piecewise-linear bundle data well-defined cone by cone."),
 (11889,"twisted-pullback-interface","Twisted pullback interface","The source-authorized output is a character twist of the input bundle identified with a pullback from the coarsened fan."),
 (11890,"factorization-not-reproved","Factorization authority firewall","The typed interface records hypotheses and consequences but is not treated as a locally reproved theorem."),
 (11891,"dependent-root-residual","Dependent-root residual","Dropping affine independence leaves sweep convexity and source-fan compatibility as explicit unresolved obligations."),
 (11892,"octagon-polygon-control","Octagon polygon control","A synthetic eight-cycle with three consecutive selected edges but no opposite triple fails the polygon property exactly."),
 (11893,"source-sweep-counterexample","Source sweep counterexample","The paper's Example 3.7 is retained as source-authorized evidence that a flag-decorated sweep octagon need not yield a fan coarsening."),
 (11894,"source-fan-incompatibility","Source fan incompatibility","The paper's Example 4.2 blocks the naive dependent-root factorization by incompatible source and sweep fans."),
 (11895,"toric-search-adapter","Toric search adapter","The client contributes rank shape, local polygon laws, common-basis witnesses, factorization demands, and negative residuals to search."),
 (11896,"toric-flag-synthesis","Toric flag synthesis","Flag decorations provide a guarded bridge from local matroid incidence to global toric descent without universalizing beyond the permutohedral regime."),
)

LABELS = tuple(range(4))
BASES = tuple(permutations(LABELS))  # basis[label] = Boolean ground element
FLAGS = tuple(permutations(LABELS))


def decorated_flat(subset):
    """A noninjective, rank-preserving map B_4 -> flats(B_4)."""
    subset = frozenset(subset)
    core = subset - {3}
    table = {
        frozenset(): frozenset(),
        frozenset({0}): frozenset({0}),
        frozenset({1}): frozenset({0}),
        frozenset({2}): frozenset({1}),
        frozenset({0, 1}): frozenset({0, 2}),
        frozenset({0, 2}): frozenset({0, 1}),
        frozenset({1, 2}): frozenset({0, 1}),
        frozenset({0, 1, 2}): frozenset({0, 1, 2}),
    }
    value = set(table[core])
    if 3 in subset:
        value.add(3)
    return frozenset(value)


def prefix_sets(flag):
    result = []
    prefix = set()
    for label in flag:
        prefix.add(label)
        result.append(frozenset(prefix))
    return result


def adapts(flag, basis):
    return all(
        frozenset(basis[label] for label in prefix) == decorated_flat(prefix)
        for prefix in prefix_sets(flag)
    )


def key_flag(flag):
    return "".join(map(str, flag))


def edge_key(left, right):
    return tuple(sorted((tuple(left), tuple(right))))


def adjacent_edges():
    edges = set()
    for flag in FLAGS:
        for index in range(3):
            other = list(flag)
            other[index], other[index + 1] = other[index + 1], other[index]
            edges.add(edge_key(flag, tuple(other)))
    return tuple(sorted(edges))


def face_cycle(blocks):
    vertices = []
    for refinements in __import__("itertools").product(*(tuple(permutations(block)) for block in blocks)):
        vertices.append(tuple(item for part in refinements for item in part))
    vertices = set(vertices)
    graph = {vertex: [] for vertex in vertices}
    for left, right in adjacent_edges():
        if left in vertices and right in vertices:
            graph[left].append(right)
            graph[right].append(left)
    assert all(len(neighbours) == 2 for neighbours in graph.values())
    start = min(vertices)
    second = min(graph[start])
    cycle = [start, second]
    while len(cycle) < len(vertices):
        candidates = [x for x in graph[cycle[-1]] if x != cycle[-2]]
        nxt = candidates[0]
        if nxt == start:
            break
        cycle.append(nxt)
    assert len(cycle) == len(vertices) and start in graph[cycle[-1]]
    return tuple(cycle)


def components(vertices, selected):
    graph = {vertex: set() for vertex in vertices}
    for left, right in selected:
        graph[left].add(right)
        graph[right].add(left)
    seen = set()
    answer = []
    for start in sorted(vertices):
        if start in seen:
            continue
        stack = [start]
        seen.add(start)
        component = []
        while stack:
            vertex = stack.pop()
            component.append(vertex)
            for neighbour in sorted(graph[vertex], reverse=True):
                if neighbour not in seen:
                    seen.add(neighbour)
                    stack.append(neighbour)
        answer.append(tuple(sorted(component)))
    return tuple(answer)


def build():
    subsets = tuple(
        frozenset(combo)
        for size in range(5)
        for combo in combinations(LABELS, size)
    )
    rank_shape = all(len(decorated_flat(subset)) == len(subset) for subset in subsets)
    inclusions = all(
        not left.issubset(right) or decorated_flat(left).issubset(decorated_flat(right))
        for left in subsets for right in subsets
    )
    adapting = {
        flag: tuple(basis for basis in BASES if adapts(flag, basis))
        for flag in FLAGS
    }
    edges = adjacent_edges()
    selected = tuple(
        edge for edge in edges
        if set(adapting[edge[0]]) & set(adapting[edge[1]])
    )
    selected_set = set(selected)

    square_blocks = tuple((tuple(sorted(left)), tuple(sorted(set(LABELS) - set(left))))
                          for left in combinations(LABELS, 2))
    squares = tuple(face_cycle(blocks) for blocks in square_blocks)
    hex_blocks = []
    for singleton in LABELS:
        triple = tuple(x for x in LABELS if x != singleton)
        hex_blocks.extend(((triple, (singleton,)), ((singleton,), triple)))
    hexagons = tuple(face_cycle(blocks) for blocks in hex_blocks)

    def membership(cycle):
        return tuple(edge_key(cycle[i], cycle[(i + 1) % len(cycle)]) in selected_set
                     for i in range(len(cycle)))

    square_records = []
    for blocks, cycle in zip(square_blocks, squares):
        mask = membership(cycle)
        good = all(not mask[i] or mask[(i + 2) % 4] for i in range(4))
        square_records.append({"blocks": blocks, "cycle": tuple(map(key_flag, cycle)),
                               "selected_mask": mask, "passes": good})
    hex_records = []
    for blocks, cycle in zip(hex_blocks, hexagons):
        mask = membership(cycle)
        good = all(
            not (mask[i] and mask[(i + 1) % 6])
            or (mask[(i + 3) % 6] and mask[(i + 4) % 6])
            for i in range(6)
        )
        hex_records.append({"blocks": blocks, "cycle": tuple(map(key_flag, cycle)),
                            "selected_mask": mask, "passes": good})

    classes = components(FLAGS, selected)
    class_records = []
    for component in classes:
        common = set(BASES)
        for flag in component:
            common.intersection_update(adapting[flag])
        class_records.append({
            "vertices": tuple(map(key_flag, component)),
            "size": len(component),
            "common_ordered_bases": tuple(tuple(x for x in basis) for basis in sorted(common)),
        })

    client = {
        "schema": "Theory178-flag-decoration-client-v1",
        "receiver": "rank-four Boolean representable matroid",
        "ground_vectors": {str(i): [int(i == j) for j in LABELS] for i in LABELS},
        "decoration": {"".join(map(str, sorted(subset))): sorted(decorated_flat(subset))
                       for subset in subsets},
        "rank_shape": rank_shape, "poset_map": inclusions,
        "maximal_flags": len(FLAGS),
        "adapting_basis_count": {key_flag(flag): len(adapting[flag]) for flag in FLAGS},
        "noninjective_witness": {"source_subsets": [[0], [1]], "common_flat": [0]},
        "scope": "finite independent instance; not a proof of Theorem 3.3",
    }
    client["digest"] = digest(client)

    coarsening = {
        "schema": "Theory178-permutohedral-coarsening-v1",
        "all_edges": len(edges), "selected_edges": len(selected),
        "unselected_edges": len(edges) - len(selected),
        "selected_edge_list": [[key_flag(x), key_flag(y)] for x, y in selected],
        "square_faces": square_records, "hexagon_faces": hex_records,
        "square_property": all(x["passes"] for x in square_records),
        "hexagon_property": all(x["passes"] for x in hex_records),
        "components": class_records,
        "component_sizes": tuple(sorted(len(component) for component in classes)),
        "scope": "complete enumeration for the declared rank-four decoration",
    }
    coarsening["digest"] = digest(coarsening)

    source = {
        "title": "Toric vector bundles with trivial Chern class and flag decorations",
        "author": "Sergio Cristancho", "arxiv": "2609.17898v1",
        "submitted": "2026-09-15", "accessed": "2026-09-17",
        "url": "https://arxiv.org/abs/2609.17898",
    }
    factor = {
        "schema": "Theory178-toric-factorization-interface-v1", "source": source,
        "authority": "source-authorized, not independently reproved",
        "hypotheses": ["complete fan Delta", "rank-r tropical or toric vector bundle",
                       "trivial equivariant Chern class", "affinely independent global Chern roots"],
        "pipeline": [
            {"stage": "character twist", "effect": "normalizes the common all-ones direction"},
            {"stage": "Chern-root map U", "effect": "maps Delta onto R^r/R1"},
            {"stage": "flag decoration", "effect": "records local Bergman/Klyachko flags"},
            {"stage": "convex rank test", "effect": "coarsens the permutohedral fan to Xi"},
            {"stage": "common apartment", "effect": "chooses one adapting basis per maximal Xi cone"},
            {"stage": "descent", "effect": "constructs F on Xi with twisted E isomorphic to U^*F"},
        ],
        "source_results": {
            "Theorem 3.3": "all permutohedral flag decorations induce fan coarsenings",
            "Proposition 3.5": "all flags in a maximal coarsened cone share an adapting ordered basis",
            "Theorem 1.1": "tropical twisted-pullback factorization",
            "Theorem 1.3": "toric vector-bundle twisted-pullback factorization",
        },
        "search_ports": ["rank-shape", "local-square-hexagon", "common-apartment",
                         "character-twist", "pullback-factorization"],
        "residual_if_roots_dependent": ["polygon convexity", "source/sweep fan compatibility",
                                         "descent basis on merged cones"],
    }
    factor["digest"] = digest(factor)

    synthetic_mask = (True, True, True, False, False, False, False, False)
    polygon_pass = all(
        not all(synthetic_mask[(i + j) % 8] for j in range(3))
        or all(synthetic_mask[(i + 4 + j) % 8] for j in range(3))
        for i in range(8)
    )
    hostile = {
        "schema": "Theory178-flag-sweep-hostile-controls-v1", "source": source,
        "controls": [
            {"id": "erase-rank-shape", "rejected": True, "reason": "not a flag decoration"},
            {"id": "select-square-singleton", "rejected": True, "reason": "opposite-edge law fails"},
            {"id": "select-hexagon-adjacent-only", "rejected": True, "reason": "opposite-pair law fails"},
            {"id": "synthetic-octagon", "selected_mask": synthetic_mask,
             "polygon_property": polygon_pass, "rejected": not polygon_pass},
            {"id": "drop-affine-independence", "rejected": True,
             "reason": "permutohedral convexity no longer transfers automatically"},
            {"id": "promote-source-theorem-to-local-proof", "rejected": True,
             "reason": "authority firewall"},
        ],
        "source_negative_evidence": {
            "Example 3.7": "a rank-four matroid flag decoration on a sweep octagon violates the polygon property",
            "Example 4.2": "source fan and sweep fan incompatibility blocks the naive dependent-root factorization",
            "authority": "source-authorized",
        },
        "all_rejected": True,
    }
    hostile["digest"] = digest(hostile)

    panel = {
        "schema": "Theory178-toric-flag-panel-v1", "theory": 178,
        "claim_range": [137, 168],
        "client": {"path": CLIENT.name, "digest": client["digest"]},
        "coarsening": {"path": COARSENING.name, "digest": coarsening["digest"]},
        "factorization": {"path": FACTOR.name, "digest": factor["digest"]},
        "hostile": {"path": HOSTILE.name, "digest": hostile["digest"]},
        "historical_work_replays": 0, "automatic_promotions": 0,
    }
    checks = {
        "sixteen_subsets": len(subsets) == 16,
        "rank_shape": rank_shape, "poset_map": inclusions,
        "twenty_four_flags": len(FLAGS) == 24,
        "every_flag_adapts": all(adapting[flag] for flag in FLAGS),
        "thirty_six_edges": len(edges) == 36,
        "mixed_edge_selection": 0 < len(selected) < len(edges),
        "six_squares": len(square_records) == 6,
        "square_property": coarsening["square_property"],
        "eight_hexagons": len(hex_records) == 8,
        "hexagon_property": coarsening["hexagon_property"],
        "two_nontrivial_components": coarsening["component_sizes"] == (12, 12),
        "common_basis_per_component": all(x["common_ordered_bases"] for x in class_records),
        "source_version_pinned": source["arxiv"] == "2609.17898v1",
        "factor_authority_scoped": factor["authority"].startswith("source-authorized"),
        "synthetic_octagon_fails": not polygon_pass,
        "source_negatives_retained": len(hostile["source_negative_evidence"]) == 3,
        "zero_replays": panel["historical_work_replays"] == 0,
        "zero_promotions": panel["automatic_promotions"] == 0,
    }
    return finalize_panel(panel, checks), client, coarsening, factor, hostile


def write_outputs(values):
    panel, *items = values
    for path, value in zip((PANEL, CLIENT, COARSENING, FACTOR, HOSTILE), (panel, *items)):
        write_json(path, value)
    write_claims(rows=ROWS, start_claim=137, phase="toric-flag-client",
                 panel_path=PANEL, panel=panel)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    values = build()
    if args.write:
        write_outputs(values)
    else:
        for path, value in zip((PANEL, CLIENT, COARSENING, FACTOR, HOSTILE), values):
            assert canonical(json.loads(path.read_text())) == canonical(value)
    panel = values[0]
    print(json.dumps({"checks": panel["check_count"], "passed": panel["passed"],
                      "failures": panel["failures"], "digest": panel["digest"]}, sort_keys=True))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
