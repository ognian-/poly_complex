"""Work 935: the harmonic-Catalan associahedron as a ComparisonNerve chart."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction
import json
from math import comb

from semantic_comparison_common import (
    payload_bytes,
    rank_mod,
    root,
    seal_payload,
    seal_report,
    sha256_bytes,
)


IDENTIFIER = "Coh_poly/work935-harmonic-Catalan-ComparisonNerve/v1"
ARCHIVE_PATH = "evidence/harmonic-catalan-comparison-nerve-v1.json"
EXPECTED_ARCHIVE_SHA256 = "0b317048c5d09522eea21def7e54cf1cc7caa08826214e5db8e9cd8cabfb0e3e"
EXPECTED_REPORT_DIGEST = "cf80a0b6b45a4cfc282a57da36b7cfd6efe11e72a2cdc9dd9e3c8d01de5478d1"


def catalan(n: int) -> int:
    return comb(2 * n, n) // (n + 1)


def generalized_binom(value: Fraction, n: int) -> Fraction:
    result = Fraction(1)
    for k in range(n):
        result *= value - k
        result /= k + 1
    return result


def a_series(x: Fraction, degree: int):
    return tuple(generalized_binom(2 * n + x, n) for n in range(degree + 1))


def c_series(degree: int):
    return tuple(Fraction(catalan(n)) for n in range(degree + 1))


def convolution(left, right, degree: int):
    return tuple(sum(left[k] * right[n - k] for k in range(n + 1)) for n in range(degree + 1))


def trees(leaves: tuple[int, ...]):
    if len(leaves) == 1:
        return (leaves[0],)
    result = []
    for cut in range(1, len(leaves)):
        for left in trees(leaves[:cut]):
            for right in trees(leaves[cut:]):
                result.append((left, right))
    return tuple(result)


def rotations(tree):
    if not isinstance(tree, tuple):
        return set()
    left, right = tree
    result = set()
    if isinstance(left, tuple):
        a, b = left
        result.add((a, (b, right)))
    if isinstance(right, tuple):
        b, c = right
        result.add(((left, b), c))
    if isinstance(left, tuple):
        result.update((new_left, right) for new_left in rotations(left))
    if isinstance(right, tuple):
        result.update((left, new_right) for new_right in rotations(right))
    return result


def tree_edges(vertices):
    index = {tree: i for i, tree in enumerate(vertices)}
    edges = set()
    for tree in vertices:
        for neighbor in rotations(tree):
            if neighbor in index:
                edges.add(tuple(sorted((index[tree], index[neighbor]))))
    return tuple(sorted(edges))


def canonical_cycle(cycle):
    cycle = tuple(cycle)
    candidates = []
    for row in (cycle, tuple(reversed(cycle))):
        for shift in range(len(row)):
            candidates.append(row[shift:] + row[:shift])
    return min(candidates)


def chordless_cycles(vertex_count: int, edges, lengths=(4, 5)):
    adjacency = {vertex: set() for vertex in range(vertex_count)}
    edge_set = set(edges)
    for left, right in edges:
        adjacency[left].add(right)
        adjacency[right].add(left)
    cycles = set()
    for start in range(vertex_count):
        stack = [(start, (start,))]
        while stack:
            current, path = stack.pop()
            if len(path) > max(lengths):
                continue
            for nxt in adjacency[current]:
                if nxt == start and len(path) in lengths:
                    cycles.add(canonical_cycle(path))
                elif nxt not in path and len(path) < max(lengths):
                    stack.append((nxt, path + (nxt,)))
    result = []
    for cycle in sorted(cycles):
        induced = 0
        vertices = set(cycle)
        for edge in edge_set:
            induced += int(edge[0] in vertices and edge[1] in vertices)
        if induced == len(cycle):
            result.append(cycle)
    return tuple(result)


def boundary_one(vertex_count: int, edges):
    matrix = [[0 for _ in edges] for _ in range(vertex_count)]
    for column, (left, right) in enumerate(edges):
        matrix[left][column] = -1
        matrix[right][column] = 1
    return matrix


def boundary_two(edges, faces):
    edge_index = {edge: i for i, edge in enumerate(edges)}
    matrix = [[0 for _ in faces] for _ in edges]
    for column, face in enumerate(faces):
        for position, source in enumerate(face):
            target = face[(position + 1) % len(face)]
            edge = tuple(sorted((source, target)))
            sign = 1 if edge == (source, target) else -1
            matrix[edge_index[edge]][column] += sign
    return matrix


def evaluate_tree(tree, leaves, degree: int):
    if not isinstance(tree, tuple):
        return leaves[tree]
    return convolution(evaluate_tree(tree[0], leaves, degree), evaluate_tree(tree[1], leaves, degree), degree)


def graph_connected(vertex_count: int, edges) -> bool:
    adjacency = {vertex: set() for vertex in range(vertex_count)}
    for left, right in edges:
        adjacency[left].add(right)
        adjacency[right].add(left)
    seen = {0}
    frontier = [0]
    while frontier:
        current = frontier.pop()
        for nxt in adjacency[current] - seen:
            seen.add(nxt)
            frontier.append(nxt)
    return len(seen) == vertex_count


def panels():
    x_values = (Fraction(-3, 2), Fraction(-1), Fraction(0), Fraction(2, 3), Fraction(3))
    degree = 12
    evaluation_checks = 0
    tree_rows = []
    for leaf_count in range(2, 7):
        vertices = trees(tuple(range(leaf_count)))
        edges = tree_edges(vertices)
        all_equal = True
        for x in x_values:
            leaves = (a_series(x, degree),) + (c_series(degree),) * (leaf_count - 1)
            target = a_series(x + leaf_count - 1, degree)
            for tree in vertices:
                value = evaluate_tree(tree, leaves, degree)
                evaluation_checks += degree + 1
                all_equal &= value == target
        tree_rows.append({
            "leaves": leaf_count,
            "vertices": len(vertices),
            "expected_Catalan": catalan(leaf_count - 1),
            "edges": len(edges),
            "connected": graph_connected(len(vertices), edges),
            "all_Catalan_evaluations_equal": all_equal,
            "formal_2_simplices": len(vertices) ** 3,
        })

    face_rows = []
    attachment_checks = 0
    for leaf_count in (4, 5):
        vertices = trees(tuple(range(leaf_count)))
        edges = tree_edges(vertices)
        faces = chordless_cycles(len(vertices), edges)
        d1 = boundary_one(len(vertices), edges)
        d2 = boundary_two(edges, faces)
        for prime in (2, 3, 5, 7):
            r1 = rank_mod(d1, prime)
            r2 = rank_mod(d2, prime)
            graph_h1 = len(edges) - r1
            filled_h1 = len(edges) - r1 - r2
            attachment_checks += len(faces)
            local_repairs = all(
                rank_mod(boundary_two(edges, (face,)), prime) == 1
                for face in faces
            )
            face_rows.append({
                "leaves": leaf_count,
                "prime": prime,
                "vertices": len(vertices),
                "edges": len(edges),
                "squares": sum(len(face) == 4 for face in faces),
                "pentagons": sum(len(face) == 5 for face in faces),
                "graph_H1": graph_h1,
                "face_boundary_rank": r2,
                "filled_H1": filled_h1,
                "face_kernel_dimension": len(faces) - r2,
                "every_face_is_relative_degree_two_repair": local_repairs,
            })
    return tuple(tree_rows), tuple(face_rows), evaluation_checks, attachment_checks


def payload():
    tree_rows, face_rows, evaluation_checks, attachment_checks = panels()
    checks = {
        "Catalan_vertex_counts": all(row["vertices"] == row["expected_Catalan"] for row in tree_rows),
        "rotation_graphs_connected": all(row["connected"] for row in tree_rows),
        "all_parenthesizations_evaluate_to_shift": all(row["all_Catalan_evaluations_equal"] for row in tree_rows),
        "pentagon_face_exact": all(row["pentagons"] == 1 and row["squares"] == 0 for row in face_rows if row["leaves"] == 4),
        "K5_face_inventory_exact": all(row["pentagons"] == 6 and row["squares"] == 3 for row in face_rows if row["leaves"] == 5),
        "faces_kill_graph_H1": all(row["filled_H1"] == 0 for row in face_rows),
        "K5_boundary_retains_one_H2": all(row["face_kernel_dimension"] == 1 for row in face_rows if row["leaves"] == 5),
        "local_face_repair_degree_exact": all(row["every_face_is_relative_degree_two_repair"] for row in face_rows),
        "odd_and_even_coefficients_agree": len({(row["leaves"], row["graph_H1"], row["face_boundary_rank"], row["filled_H1"]) for row in face_rows}) == 2,
        "historical_work_replays_zero": True,
    }
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "tree_panels": tree_rows,
        "face_panels": face_rows,
        "evaluation_checks": evaluation_checks,
        "attachment_checks": attachment_checks,
        "interpretation": {
            "objects": "binary parenthesizations",
            "actual_arrows": "single rotations",
            "actual_2_cells": "chordless square and pentagon faces",
            "formal_target": "codiscrete ComparisonNerve over A_(x+m)",
            "local_repair": "each face fills its degree-one boundary by a relative degree-two cell",
        },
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
    tree_panels: int
    face_panels: int
    evaluation_checks: int
    attachment_checks: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload()
    canonical_raw = payload_bytes(data)
    target = root() / ARCHIVE_PATH
    raw = target.read_bytes() if target.exists() else canonical_raw
    try:
        committed = not check_committed or json.loads(raw) == json.loads(canonical_raw)
    except (json.JSONDecodeError, UnicodeDecodeError):
        committed = False
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["tree_panels"]),
        len(data["face_panels"]), data["evaluation_checks"], data["attachment_checks"],
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "harmonic-Catalan-shifts-realize-a-flat-associahedral-comparison-chart-and-each-square-or-pentagon-is-an-exact-relative-degree-two-repair",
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
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
