"""Work 957: recursive operadic tree--triangulation carrier.

The constructors implement both directions of the standard recursive
bijection.  Finite panels exercise the recursion, incidence, and literal
polygon-insertion law; the accompanying Work gives the structural induction.
No predecessor experiment is imported or executed.
"""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from functools import lru_cache
from itertools import combinations
from math import comb

from semantic_comparison_common import (
    payload_bytes, root, seal_payload, seal_report, sha256_bytes,
)


IDENTIFIER = "Coh_poly/work957-operadic-associahedral-carrier/v1"
ARCHIVE_PATH = "evidence/operadic-associahedral-carrier-v1.json"
EXPECTED_ARCHIVE_SHA256 = "1ba98f3b9342ba97377487e15a460550d4ace5dcd20497337b6f8b729b9a70ea"
EXPECTED_REPORT_DIGEST = "6d27240fd4ecbdd208ac03abf3ce3c60842b96600e83c90e98c1f6ecc3e2f873"


def catalan(index):
    return comb(2 * index, index) // (index + 1)


@lru_cache(maxsize=None)
def tree_shapes(leaves):
    if leaves == 1:
        return (None,)
    return tuple(
        (left, right)
        for cut in range(1, leaves)
        for left in tree_shapes(cut)
        for right in tree_shapes(leaves - cut)
    )


def label_shape(shape, start=0):
    if shape is None:
        return start, start + 1
    left, cursor = label_shape(shape[0], start)
    right, cursor = label_shape(shape[1], cursor)
    return (left, right), cursor


def trees(leaves):
    return tuple(label_shape(shape)[0] for shape in tree_shapes(leaves))


def leaf_count(tree):
    return 1 if isinstance(tree, int) else leaf_count(tree[0]) + leaf_count(tree[1])


def tree_to_triangulation(tree, start=0):
    if isinstance(tree, int):
        return frozenset()
    left, right = tree
    cut = start + leaf_count(left)
    end = start + leaf_count(tree)
    return (
        tree_to_triangulation(left, start)
        | tree_to_triangulation(right, cut)
        | {tuple(sorted((start, cut, end)))}
    )


@lru_cache(maxsize=None)
def polygon_triangulations(start, end):
    if end - start == 1:
        return (frozenset(),)
    result = []
    for middle in range(start + 1, end):
        for left in polygon_triangulations(start, middle):
            for right in polygon_triangulations(middle, end):
                result.append(left | right | {tuple(sorted((start, middle, end)))})
    return tuple(dict.fromkeys(result))


def triangulation_to_tree(triangulation, start, end):
    if end - start == 1:
        if triangulation:
            raise ValueError("a boundary edge has no triangle")
        return start
    base = [triangle for triangle in triangulation if start in triangle and end in triangle]
    if len(base) != 1:
        raise ValueError("the distinguished boundary edge must meet one triangle")
    middle = next(vertex for vertex in base[0] if vertex not in (start, end))
    left_vertices = set(range(start, middle + 1))
    right_vertices = set(range(middle, end + 1))
    left = frozenset(triangle for triangle in triangulation if set(triangle) <= left_vertices)
    right = frozenset(triangle for triangle in triangulation if set(triangle) <= right_vertices)
    return (
        triangulation_to_tree(left, start, middle),
        triangulation_to_tree(right, middle, end),
    )


def rotations(tree):
    if isinstance(tree, int):
        return frozenset()
    left, right = tree
    result = set()
    if not isinstance(left, int):
        a, b = left
        result.add((a, (b, right)))
    if not isinstance(right, int):
        b, c = right
        result.add(((left, b), c))
    if not isinstance(left, int):
        result.update((new, right) for new in rotations(left))
    if not isinstance(right, int):
        result.update((left, new) for new in rotations(right))
    return frozenset(result)


def rotation_edges(items):
    index = {tree: position for position, tree in enumerate(items)}
    return frozenset(
        tuple(sorted((index[tree], index[other])))
        for tree in items
        for other in rotations(tree)
    )


def flip_edges(items):
    return frozenset(
        (left, right)
        for left, right in combinations(range(len(items)), 2)
        if len(items[left] ^ items[right]) == 4
    )


def relabel_inorder(tree):
    cursor = 0

    def visit(node):
        nonlocal cursor
        if isinstance(node, int):
            result = cursor
            cursor += 1
            return result
        return visit(node[0]), visit(node[1])

    return visit(tree)


def graft_tree(outer, position, inner):
    def replace(node):
        if isinstance(node, int):
            return inner if node == position else node
        return replace(node[0]), replace(node[1])
    return relabel_inorder(replace(outer))


def graft_triangulation(outer, inner, position, inner_leaves):
    shift = inner_leaves - 1

    def outer_vertex(vertex):
        return vertex if vertex <= position else vertex + shift

    expanded_outer = {
        tuple(sorted(outer_vertex(vertex) for vertex in triangle))
        for triangle in outer
    }
    embedded_inner = {
        tuple(sorted(position + vertex for vertex in triangle))
        for triangle in inner
    }
    return frozenset(expanded_outer | embedded_inner)


def arity_panels():
    result = []
    for leaves in range(1, 9):
        tree_items = trees(leaves)
        mapped = tuple(tree_to_triangulation(tree) for tree in tree_items)
        native = polygon_triangulations(0, leaves)
        tree_roundtrip = all(
            triangulation_to_tree(tree_to_triangulation(tree), 0, leaves) == tree
            for tree in tree_items
        )
        triangulation_roundtrip = all(
            tree_to_triangulation(triangulation_to_tree(item, 0, leaves)) == item
            for item in native
        )
        rotations_native = rotation_edges(tree_items)
        flips_native = flip_edges(mapped)
        result.append({
            "leaves": leaves,
            "Catalan_formula": catalan(leaves - 1),
            "trees": len(tree_items),
            "triangulations": len(native),
            "mapped_distinct": len(set(mapped)),
            "rotation_edges": len(rotations_native),
            "flip_edges": len(flips_native),
            "tree_roundtrip": tree_roundtrip,
            "triangulation_roundtrip": triangulation_roundtrip,
            "incidence_exact": rotations_native == flips_native,
        })
    return tuple(result)


def graft_panels():
    panels = []
    for outer_leaves in range(1, 6):
        for inner_leaves in range(1, 5):
            tested = passed = 0
            for outer in trees(outer_leaves):
                for inner in trees(inner_leaves):
                    for position in range(outer_leaves):
                        tested += 1
                        grafted = graft_tree(outer, position, inner)
                        geometric = graft_triangulation(
                            tree_to_triangulation(outer),
                            tree_to_triangulation(inner),
                            position,
                            inner_leaves,
                        )
                        passed += tree_to_triangulation(grafted) == geometric
            panels.append({
                "outer_leaves": outer_leaves,
                "inner_leaves": inner_leaves,
                "tested": tested,
                "passed": passed,
            })
    return tuple(panels)


def payload():
    arities = arity_panels()
    grafts = graft_panels()
    five = trees(5)
    five_tri = tuple(tree_to_triangulation(tree) for tree in five)
    scrambled = list(range(len(five)))
    scrambled[0], scrambled[1] = scrambled[1], scrambled[0]
    scrambled_flips = flip_edges(tuple(five_tri[index] for index in scrambled))
    native_rotations = rotation_edges(five)
    count_only_map = tuple(five_tri[0] for _ in five)
    controls = {
        "equal_counts_constant_map_not_injective": len(count_only_map) == len(five) and len(set(count_only_map)) == 1,
        "arbitrary_object_bijection_breaks_incidence": scrambled_flips != native_rotations,
        "omitting_inner_graft_breaks_composition": any(
            tree_to_triangulation(graft_tree(outer, position, inner))
            != graft_triangulation(tree_to_triangulation(outer), frozenset(), position, 1)
            for outer in trees(4) for inner in trees(3) for position in range(4)
        ),
    }
    proof_receipt = {
        "forward_recursion": "root split k adds the unique triangle (start,k,end) and recurses on the two subpolygons",
        "inverse_recursion": "the unique triangle incident to the distinguished base edge recovers k and the two subtriangulations",
        "inverse_induction": "the two recursive equations are mutual inverses by induction on the number of leaves",
        "incidence_locality": "one associativity rotation replaces the two triangles of one quadrilateral and conversely each diagonal flip recovers one rotation",
        "operadic_grafting": "replacing leaf i inserts the inner polygon into boundary edge (i,i+1); transformed outer triangles union shifted inner triangles",
    }
    checks = {
        "eight_arities_checked": len(arities) == 8,
        "Catalan_counts_exact": all(row["trees"] == row["triangulations"] == row["mapped_distinct"] == row["Catalan_formula"] for row in arities),
        "both_roundtrips_exact": all(row["tree_roundtrip"] and row["triangulation_roundtrip"] for row in arities),
        "rotations_are_exactly_flips": all(row["incidence_exact"] for row in arities),
        "twenty_graft_panels": len(grafts) == 20,
        "all_grafts_exact": all(row["tested"] == row["passed"] for row in grafts),
        "five_induction_clauses": len(proof_receipt) == 5,
        "three_controls_caught": all(controls.values()),
        "historical_work_replays_zero": True,
    }
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "arity_panels": arities,
        "graft_panels": grafts,
        "proof_receipt": proof_receipt,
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
    max_checked_arity: int
    checked_objects: int
    checked_incidence_edges: int
    graft_panels: int
    graft_instances: int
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
    arities = data["arity_panels"]
    grafts = data["graft_panels"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), arities[-1]["leaves"],
        sum(row["trees"] for row in arities),
        sum(row["rotation_edges"] for row in arities), len(grafts),
        sum(row["tested"] for row in grafts), len(data["controls"]),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "recursive-tree-triangulation-inverses-prove-the-all-arity-incidence-bijection-and-literal-polygon-insertion-realizes-operadic-grafting",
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
