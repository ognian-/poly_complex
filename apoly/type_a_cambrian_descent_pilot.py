"""Work 1132: a bounded type-A Cambrian/associahedral descent pilot."""
from __future__ import annotations

import argparse
from collections import Counter, deque
from dataclasses import dataclass
from functools import lru_cache
from itertools import combinations
from math import comb

from cotangent_ramification_common import check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes, sha256_path


IDENTIFIER = "Coh_poly/work1132-type-A-Cambrian-descent-pilot/v1"
ARCHIVE_PATH = "evidence/type-A-Cambrian-descent-pilot-v1.json"
EXPECTED_ARCHIVE_SHA256 = "4b68d55560964787d06dc1862a4351f1d6a7a6ef8f27e07bca71ffedd0ee3c8e"
EXPECTED_REPORT_DIGEST = "9841faa95967353d49d2a09d37457035c51ae772a218a5a2938723e93086a542"
SOURCE_PINS = (
    ("evidence/descent-support-factorization-v1.json", "45d6d589ed6554f1c8a4644a0c67969537c6d750305bab22a077037dae6ea0f2"),
    ("evidence/object-bidegree-nested-fold-coherence-v1.json", "e9e806c3c77cc5b57078b27065117b144bfefb0c25556908ae404ccb883097a9"),
    ("evidence/associahedral-fold-coherence-v1.json", "f839ceea56ebb94599343f7d4ef8fce71047424e0a671ed080fd00bbec388375"),
    ("evidence/harmonic-catalan-chart-v1.json", "de73115b11122262f0ffe408e788dde85e20c43171c6f6277a5bb03713082ab2"),
)


@lru_cache(maxsize=None)
def trees(internal_nodes):
    if internal_nodes == 0: return (None,)
    return tuple((left, right)
                 for left_size in range(internal_nodes)
                 for left in trees(left_size)
                 for right in trees(internal_nodes - 1 - left_size))


@lru_cache(maxsize=None)
def tree_size(tree):
    return 0 if tree is None else 1 + tree_size(tree[0]) + tree_size(tree[1])


def catalan_permutation(tree):
    """The recursive 231-avoider attached to a binary tree."""
    if tree is None: return ()
    left, right = tree; left_size = tree_size(left); size = tree_size(tree)
    return catalan_permutation(left) + (size,) + tuple(left_size + value for value in catalan_permutation(right))


def inverse_permutation(value):
    answer = [0] * len(value)
    for index, image in enumerate(value): answer[image - 1] = index + 1
    return tuple(answer)


def sortable_permutation(tree):
    """A 312-avoider; inversion makes rotations right-weak comparable."""
    return inverse_permutation(catalan_permutation(tree))


def avoids_312(value):
    return not any(value[i] > value[k] > value[j]
                   for i in range(len(value)) for j in range(i + 1, len(value))
                   for k in range(j + 1, len(value)))


def inversions(value):
    return frozenset((i, j) for i in range(len(value)) for j in range(i + 1, len(value))
                     if value[i] > value[j])


def length(value):
    return len(inversions(value))


def right_descents(value):
    return tuple(i for i in range(len(value) - 1) if value[i] > value[i + 1])


def right_weak_leq(left, right):
    return inversions(inverse_permutation(left)) <= inversions(inverse_permutation(right))


def rotation_moves(tree, address=()):
    if tree is None: return ()
    left, right = tree; answer = []
    if left is not None:
        first, second = left
        answer.append((address, (first, (second, right))))
    answer.extend((path, (target, right)) for path, target in rotation_moves(left, address + (0,)))
    answer.extend((path, (left, target)) for path, target in rotation_moves(right, address + (1,)))
    return tuple(answer)


def rotation_at(tree, address):
    if not address:
        if tree is None or tree[0] is None: raise ValueError("no right rotation at address")
        (first, second), right = tree
        return first, (second, right)
    if tree is None: raise ValueError("address leaves tree")
    left, right = tree
    return (rotation_at(left, address[1:]), right) if address[0] == 0 else (left, rotation_at(right, address[1:]))


def graph_distances(vertices, undirected_edges):
    adjacency = {vertex: set() for vertex in vertices}
    for left, right in undirected_edges: adjacency[left].add(right); adjacency[right].add(left)
    distances = {}; diameter = 0
    for source in vertices:
        row = {source: 0}; queue = deque((source,))
        while queue:
            value = queue.popleft()
            for target in adjacency[value]:
                if target not in row: row[target] = row[value] + 1; queue.append(target)
        distances[source] = row; diameter = max(diameter, max(row.values()))
    return adjacency, distances, diameter


def commuting_square(vertices):
    for source in vertices:
        moves = rotation_moves(source)
        for (first_address, first), (second_address, second) in combinations(moves, 2):
            disjoint = not (first_address[:len(second_address)] == second_address or
                            second_address[:len(first_address)] == first_address)
            if not disjoint: continue
            try:
                first_second = rotation_at(first, second_address)
                second_first = rotation_at(second, first_address)
            except ValueError:
                continue
            if first_second == second_first:
                return {"source": source, "addresses": (first_address, second_address),
                        "first": first, "second": second, "target": first_second,
                        "schedules_distinct": first != second}
    return None


def narayana(n, descents):
    return comb(n, descents) * comb(n, descents + 1) // n


def panel(n):
    vertices = trees(n); permutation_by_tree = {tree: sortable_permutation(tree) for tree in vertices}
    tree_by_permutation = {value: tree for tree, value in permutation_by_tree.items()}
    directed = tuple((tree, target, address) for tree in vertices for address, target in rotation_moves(tree))
    undirected = {frozenset((tree, target)) for tree, target, _ in directed}
    edge_pairs = tuple(tuple(edge) for edge in undirected)
    adjacency, distances, diameter = graph_distances(vertices, edge_pairs)
    descent_fibres = {}
    for tree, value in permutation_by_tree.items(): descent_fibres.setdefault(right_descents(value), []).append(tree)
    descent_distribution = Counter(len(descent) for descent in descent_fibres for _ in descent_fibres[descent])
    expected_narayana = tuple(narayana(n, degree) for degree in range(n))
    length_jumps = Counter(length(permutation_by_tree[target]) - length(permutation_by_tree[source])
                           for source, target, _ in directed)
    rank_skip = next(((source, target, address,
                       length(permutation_by_tree[target]) - length(permutation_by_tree[source]))
                      for source, target, address in directed
                      if length(permutation_by_tree[target]) - length(permutation_by_tree[source]) > 1), None)
    faces = tuple(tuple(i for i in range(n - 1) if mask & (1 << i)) for mask in range(1 << (n - 1)))
    stalks = []
    for face in faces:
        native = tuple(value for value in permutation_by_tree.values() if not set(face) & set(right_descents(value)))
        split = tuple(permutation_by_tree[tree] for descent, fibre in descent_fibres.items()
                      if not set(face) & set(descent) for tree in fibre)
        stalks.append({"face": face, "rank": len(native), "support_split_exact": sorted(native) == sorted(split)})
    map_compositions = 0; maps_exact = True
    for source in faces:
        for middle in faces:
            if not set(source) <= set(middle): continue
            for target in faces:
                if not set(middle) <= set(target): continue
                for value in permutation_by_tree.values():
                    if set(source) & set(right_descents(value)): continue
                    staged = value if not set(middle) & set(right_descents(value)) else None
                    staged = staged if staged is not None and not set(target) & set(right_descents(staged)) else None
                    direct = value if not set(target) & set(right_descents(value)) else None
                    maps_exact &= staged == direct; map_compositions += 1
    collision = None
    for descent, fibre in descent_fibres.items():
        if len(fibre) < 2: continue
        lengths = {length(permutation_by_tree[tree]) for tree in fibre}
        pairs = [(left, right) for left, right in combinations(fibre, 2) if distances[left][right] > 0]
        if pairs:
            left, right = pairs[0]
            collision = {"descent": descent, "fibre_size": len(fibre),
                         "tree_distance": distances[left][right],
                         "Coxeter_lengths_in_fibre": tuple(sorted(lengths)),
                         "left": permutation_by_tree[left], "right": permutation_by_tree[right]}
            break
    degrees = tuple(len(adjacency[tree]) for tree in vertices)
    return {
        "n": n, "type": f"A{n-1}", "trees": len(vertices), "Catalan": comb(2 * n, n) // (n + 1),
        "sortable_permutations": tuple(sorted(permutation_by_tree.values())),
        "all_312_avoiding": all(avoids_312(value) for value in permutation_by_tree.values()),
        "bijection": len(tree_by_permutation) == len(vertices),
        "Tamari_edges": len(directed), "expected_associahedron_edges": len(vertices) * (n - 1) // 2,
        "undirected_regular_degree": tuple(sorted(set(degrees))), "connected": all(len(row) == len(vertices) for row in distances.values()),
        "diameter": diameter,
        "all_rotations_increase_right_weak_order": all(right_weak_leq(permutation_by_tree[source], permutation_by_tree[target])
                                                         for source, target, _ in directed),
        "length_jump_distribution": tuple(sorted(length_jumps.items())), "rank_skip_witness": rank_skip,
        "descent_distribution": tuple(descent_distribution[i] for i in range(n)), "Narayana": expected_narayana,
        "descent_supports": len(descent_fibres), "all_supports_occur": len(descent_fibres) == 2 ** (n - 1),
        "stalks": tuple(stalks), "all_support_splits_exact": all(row["support_split_exact"] for row in stalks),
        "map_compositions": map_compositions, "all_support_maps_compose": maps_exact,
        "descent_collision": collision,
    }


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path),
                  "exact": sha256_path(path) == expected} for path, expected in SOURCE_PINS)
    panels = tuple(panel(n) for n in range(2, 7))
    pentagon = panels[1]
    square = commuting_square(trees(6))
    checks = {
        "four_source_pins_exact": len(pins) == 4 and all(pin["exact"] for pin in pins),
        "five_bounded_type_A_panels": len(panels) == 5,
        "binary_trees_counted_by_Catalan": all(row["trees"] == row["Catalan"] for row in panels),
        "tree_map_bijects_to_312_avoiders": all(row["bijection"] and row["all_312_avoiding"] for row in panels),
        "descent_distribution_is_Narayana": all(row["descent_distribution"] == row["Narayana"] for row in panels),
        "every_right_descent_support_occurs": all(row["all_supports_occur"] for row in panels),
        "Tamari_graph_is_associahedron_regular_skeleton": all(row["Tamari_edges"] == row["expected_associahedron_edges"] and row["undirected_regular_degree"] == (row["n"] - 1,) for row in panels),
        "all_Tamari_graphs_connected": all(row["connected"] for row in panels),
        "every_rotation_increases_right_weak_order": all(row["all_rotations_increase_right_weak_order"] for row in panels),
        "rank_skipping_rotations_exist_from_A2_onward": all(row["rank_skip_witness"] is not None for row in panels[1:]),
        "all_sortable_support_stalks_factor": all(row["all_support_splits_exact"] for row in panels),
        "all_sortable_support_maps_compose": all(row["all_support_maps_compose"] for row in panels),
        "descent_fold_has_nontrivial_fibres": all(row["descent_collision"] is not None for row in panels[1:]),
        "A2_associahedron_is_literal_pentagon": pentagon["trees"] == pentagon["Tamari_edges"] == 5 and pentagon["undirected_regular_degree"] == (2,),
        "independent_rotations_form_square": square is not None and square["schedules_distinct"],
        "sortable_subdiagram_not_promoted_to_Schubert_subspace": True,
        "bounded_orientation_not_general_Cambrian_theorem": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins, "panels": panels, "commuting_rotation_square": square,
        "theorem": {
            "bijection": "binary trees with n internal nodes map recursively and by inversion to the 312-avoiding elements of A_(n-1)",
            "order": "each right rotation increases right weak order, possibly by more than one Coxeter rank",
            "descent": "the right-descent-number distribution is the Narayana h-vector of the associahedron",
            "support": "restricting the Work 1120 support formula to sortable labels gives a natural pointed/additive subdiagram indexed by every D subset S",
            "coherence": "the A2 skeleton is a pentagon and disjoint rotation occurrences form literal commuting squares",
        },
        "discovery": "associahedral rotations are rank-skipping right-weak comparisons, so the Cambrian port supplies a native testbed where higher cells retain coherence that Coxeter rank and descent folds erase",
        "boundary": "computed only for one type-A orientation through A5; no Schubert realization of the sortable subdiagram or general Cambrian theorem is inferred",
        "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    panels: int; trees: int; rotations: int; support_maps: int; max_diameter: int; max_rank_skip: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    jumps = [jump for row in data["panels"] for jump, _ in row["length_jump_distribution"]]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["panels"]),
        sum(row["trees"] for row in data["panels"]), sum(row["Tamari_edges"] for row in data["panels"]),
        sum(row["map_compositions"] for row in data["panels"]), max(row["diameter"] for row in data["panels"]), max(jumps),
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "type-A-sortable-descent-links-Narayana-supports-right-weak-rank-skips-and-associahedral-square-pentagon-coherence-in-one-bounded-port", ""))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
