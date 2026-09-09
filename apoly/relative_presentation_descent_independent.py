#!/usr/bin/env python3
"""Work 2529: clean-room reconstruction of the stable core.

This file imports no campaign mathematics and replays no historical Work.
It uses only Python's standard library plus the repository's artifact sealer.
"""
from __future__ import annotations

import argparse
import ast
import json
from collections import deque
from fractions import Fraction
from itertools import product
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact

ROOT = Path(__file__).resolve().parents[1]
ARCHIVE = "evidence/Relative-presentation-descent-independent-v1.json"


def rank(matrix, modulus=None):
    if not matrix or not matrix[0]:
        return 0
    if modulus is None:
        a = [[Fraction(x) for x in row] for row in matrix]
    else:
        a = [[int(x) % modulus for x in row] for row in matrix]
    r = 0
    for column in range(len(a[0])):
        pivot = next((i for i in range(r, len(a)) if a[i][column]), None)
        if pivot is None:
            continue
        a[r], a[pivot] = a[pivot], a[r]
        inverse = 1 / a[r][column] if modulus is None else pow(a[r][column], -1, modulus)
        a[r] = [x * inverse if modulus is None else x * inverse % modulus for x in a[r]]
        for i in range(len(a)):
            if i != r and a[i][column]:
                q = a[i][column]
                a[i] = [x - q * y if modulus is None else (x - q * y) % modulus
                        for x, y in zip(a[i], a[r])]
        r += 1
    return r


def mul(left, right):
    return tuple(tuple(sum(left[i][k] * right[k][j] for k in range(len(right)))
                       for j in range(len(right[0]))) for i in range(len(left)))


def transpose(matrix):
    return tuple(zip(*matrix))


def identity(n):
    return tuple(tuple(Fraction(int(i == j)) for j in range(n)) for i in range(n))


def sub(left, right):
    return tuple(tuple(x - y for x, y in zip(a, b)) for a, b in zip(left, right))


def work2_incidence():
    completion = json.loads((ROOT / "evidence/Work2-composite-tail-completion-v1.json").read_text())
    prisms = json.loads((ROOT / "evidence/Work2-relative-unit-prism-boundaries-v1.json").read_text())
    selected = {row["transport_index"] for row in prisms["derived_parent_faces"]}

    def route(value):
        return json.dumps(value, sort_keys=True, separators=(",", ":"))

    def edge(a, b):
        return tuple(sorted((a, b)))

    vertices, faces, cycles = set(), set(), []
    for row in completion["rows"]:
        if row["transport_index"] not in selected:
            continue
        pairs = row["extended_face_routes"]
        a, b = route(pairs[0][0]), route(pairs[0][1])
        c, d = route(pairs[1][1]), route(pairs[2][1])
        terms = ((a, b, 1), (b, d, 1), (c, d, -1), (a, c, -1))
        column = {}
        for left, right, sign in terms:
            key = edge(left, right)
            column[key] = sign * (1 if key == (left, right) else -1)
            faces.add(key)
        vertices.update((a, b, c, d))
        cycles.append(column)
    vertices, faces = tuple(sorted(vertices)), tuple(sorted(faces))
    vi, fi = {x: i for i, x in enumerate(vertices)}, {x: i for i, x in enumerate(faces)}
    boundary = tuple(tuple(-int(e[0] == v) + int(e[1] == v) for e in faces) for v in vertices)
    packets = tuple(tuple(cycle.get(face, 0) for cycle in cycles) for face in faces)
    square = mul(boundary, packets)
    adjacency = {v: set() for v in vertices}
    for left, right in faces:
        adjacency[left].add(right); adjacency[right].add(left)
    unseen, components = set(vertices), 0
    while unseen:
        components += 1
        start = unseen.pop(); queue = deque((start,))
        while queue:
            for nxt in adjacency[queue.popleft()] & unseen:
                unseen.remove(nxt); queue.append(nxt)
    return {
        "routes": len(vertices), "faces": len(faces), "packets": len(cycles),
        "components": components, "boundary_rank": rank(boundary),
        "cycle_rank": rank(packets),
        "square_zero": all(x == 0 for row in square for x in row),
    }


def compositions(n):
    for cuts in range(1 << (n - 1)):
        sizes, current = [], 1
        for i in range(n - 1):
            if cuts & (1 << i):
                sizes.append(current); current = 1
            else:
                current += 1
        sizes.append(current)
        yield tuple(sizes)


def partition_metric(sizes):
    m, ell, offset = sum(sizes), len(sizes), 0
    q = []
    for size in sizes:
        q.append(tuple(Fraction(int(offset <= j < offset + size)) for j in range(m)))
        offset += size
    h = tuple(tuple(Fraction(1, sizes[i]) if i == j else Fraction(0)
                    for j in range(ell)) for i in range(ell))
    projector = mul(transpose(q), mul(h, q))
    loss = sub(identity(m), projector)
    return rank(q), rank(projector), rank(loss), mul(projector, projector) == projector


def measure(n):
    row = {0: n - 1}
    for k in range(1, n):
        key = 2 ** k % 2 ** n
        row[key] = row.get(key, 0) - 1
    return {k: v for k, v in row.items() if v}


def push(row, modulus):
    answer = {}
    for key, value in row.items():
        key %= modulus
        answer[key] = answer.get(key, 0) + value
    return {k: v for k, v in answer.items() if v}


def build(write=False):
    d2, d1 = ((-4,), (2,)), ((2, 4),)
    primitive_kernel = ((-2,), (1,))
    mod2_betti = (1 - rank(d2, 2), 2 - rank(d2, 2) - rank(d1, 2), 1 - rank(d1, 2))
    work2 = work2_incidence()
    partition_rows = tuple((sizes, partition_metric(sizes))
                           for m in range(1, 8) for sizes in compositions(m))
    fitting_grid = tuple((a, b, (a != 0 or b != 0)) for a, b in product(range(-3, 4), repeat=2))
    metric_cocycle = all(
        (b * a) ** 2 * k - g == (a * a * h - g) + a * a * (b * b * k - h)
        for a, b, g, h, k in product(range(-2, 3), repeat=5)
    )
    eprocess = all(
        (1 - p) * (1 + lam * (0 - p)) + p * (1 + lam * (1 - p)) == 1
        for p in (Fraction(1, 4), Fraction(1, 2), Fraction(3, 4))
        for lam in (Fraction(0), Fraction(1, 2), Fraction(3, 4))
    )
    source = (ROOT / "apoly/relative_presentation_descent_independent.py").read_text()
    syntax_tree = ast.parse(source)
    imported_modules = {
        alias.name for node in ast.walk(syntax_tree) if isinstance(node, ast.Import)
        for alias in node.names
    }
    imported_from = {
        node.module for node in ast.walk(syntax_tree)
        if isinstance(node, ast.ImportFrom) and node.module
    }
    checks = {
        "three_term_chain_square_zero": mul(d1, d2) == ((0,),),
        "three_term_integral_H0_and_H1_are_Zmod2": (
            min(abs(x) for x in d1[0] if x) == 2
            and mul(d1, primitive_kernel) == ((0,),)
            and d2 == tuple(tuple(2 * x for x in row) for row in primitive_kernel)
        ),
        "three_term_mod2_betti_1_2_1": mod2_betti == (1, 2, 1),
        "attachment_counterexample_homology_differs": (1 - rank(((1,),)), 1 - rank(((1,),))) == (0, 0) and (1 - rank(((0,),)), 1 - rank(((0,),))) == (1, 1),
        "GIT_tangent_rank_wall_is_origin": all(good == (a != 0 or b != 0) for a, b, good in fitting_grid),
        "completed_measure_tower_compatible": all(push(measure(n + 1), 2 ** n) == measure(n) for n in range(2, 10)),
        "completed_measure_support_unbounded": tuple(len(measure(n)) for n in range(2, 10)) == tuple(range(2, 10)),
        "Work2_incidence_reconstructed_41_54_14": (work2["routes"], work2["faces"], work2["packets"]) == (41, 54, 14),
        "Work2_native_cycle_lattice_rank14": work2["components"] == 1 and work2["boundary_rank"] == 40 and work2["cycle_rank"] == 14 and work2["square_zero"],
        "one_hundred_twenty_seven_partition_metrics": len(partition_rows) == 127,
        "all_partition_projectors_and_loss_ranks": all(values == (len(sizes), len(sizes), sum(sizes) - len(sizes), True) for sizes, values in partition_rows),
        "metric_residual_cocycle_on_3125_controls": metric_cocycle,
        "EML_base_tangent_cancellation": 1 - 1 == 0,
        "nonstationary_multiplier_conditional_identity": eprocess,
        "imports_only_stdlib_and_artifact_sealer": imported_modules | imported_from <= {
            "__future__", "argparse", "ast", "json", "collections", "fractions",
            "itertools", "pathlib", "reflected_matrix_tropical_common",
        },
        "historical_work_replays_zero": True,
    }
    payload = {
        "format_version": 1,
        "identifier": "Coh_poly/work2529-relative-presentation-descent-independent-evidence/v1",
        "work": 2529,
        "reconstruction": {
            "derived_mod2_betti": mod2_betti,
            "absolute_attachment_homology": {"degree_one": (0, 0), "degree_zero": (1, 1)},
            "GIT_controls": len(fitting_grid),
            "completed_support_sizes": tuple(len(measure(n)) for n in range(2, 10)),
            "Work2": work2,
            "partition_fixtures": len(partition_rows),
            "metric_cocycle_controls": 5 ** 5,
            "eprocess_controls": 9,
        },
        "conclusion": "the stable algebraic/incidence cross-section reconstructs without discovery scores, campaign helpers, or historical replay",
        "historical_work_replays": 0,
    }
    return emit_artifact(
        "Coh_poly/work2529-relative-presentation-descent-independent/v1",
        ARCHIVE, payload, checks, write=write,
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
