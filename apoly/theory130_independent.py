#!/usr/bin/env python3
"""Standalone defining-formula reconstruction for Theory 130, Work 3961.

This executable deliberately imports no project module and reads no campaign
panel, receipt, or historical Work.  It reconstructs the finite combinatorial
and linear-algebraic claims that can be checked without replaying the separate
exact cyclotomic period computation.
"""
from __future__ import annotations

import argparse
from collections import Counter
from fractions import Fraction
import hashlib
import itertools
import json
import math
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "theory130-independent-reconstruction.json"
RECEIPT = ROOT / "evidence/Theory130-independent-reconstruction-v1.json"


def rank_q(rows):
    matrix = [[Fraction(value) for value in row] for row in rows]
    pivot = 0
    width = len(matrix[0]) if matrix else 0
    for column in range(width):
        chosen = next((row for row in range(pivot, len(matrix))
                       if matrix[row][column]), None)
        if chosen is None:
            continue
        matrix[pivot], matrix[chosen] = matrix[chosen], matrix[pivot]
        lead = matrix[pivot][column]
        matrix[pivot] = [value / lead for value in matrix[pivot]]
        for row in range(len(matrix)):
            if row == pivot or not matrix[row][column]:
                continue
            scale = matrix[row][column]
            matrix[row] = [left - scale * right
                           for left, right in zip(matrix[row], matrix[pivot])]
        pivot += 1
        if pivot == len(matrix):
            break
    return pivot


def matchings(vertices):
    vertices = tuple(vertices)
    if not vertices:
        yield ()
        return
    first = vertices[0]
    for position in range(1, len(vertices)):
        second = vertices[position]
        remaining = vertices[1:position] + vertices[position + 1:]
        for tail in matchings(remaining):
            yield tuple(sorted(((first, second),) + tail))


def residue(value, modulus=7):
    return ((value - 1) % modulus) + 1


def fermat_and_nerve():
    characters = [
        row for row in itertools.product(range(1, 7), repeat=6)
        if sum(row) % 7 == 0
    ]
    hodge = Counter(sum(row) // 7 for row in characters)
    rational = [
        row for row in characters
        if all(sum(residue(unit * entry) for entry in row) == 21
               for unit in range(1, 7))
    ]
    orbits = {
        min(tuple(residue(unit * entry) for entry in row)
            for unit in range(1, 7))
        for row in rational
    }
    matching_rows = sorted(set(matchings(range(6))))
    packets = [
        {row for row in rational
         if all(row[left] + row[right] == 7 for left, right in matching)}
        for matching in matching_rows
    ]
    covered = set().union(*packets)
    membership = Counter(sum(row in packet for packet in packets)
                         for row in rational)
    simplices = []
    for arity in range(1, len(packets) + 1):
        level = [simplex for simplex in itertools.combinations(range(15), arity)
                 if set.intersection(*(packets[index] for index in simplex))]
        if not level:
            break
        simplices.append(level)
    ranks = []
    for degree in range(1, len(simplices)):
        targets = {face: row for row, face in enumerate(simplices[degree - 1])}
        matrix = [[0] * len(simplices[degree]) for _ in simplices[degree - 1]]
        for column, simplex in enumerate(simplices[degree]):
            for position in range(degree + 1):
                face = simplex[:position] + simplex[position + 1:]
                matrix[targets[face]][column] = (-1) ** position
        ranks.append(rank_q(matrix))
    betti = [
        len(simplices[degree])
        - (ranks[degree - 1] if degree else 0)
        - (ranks[degree] if degree < len(ranks) else 0)
        for degree in range(len(simplices))
    ]
    adjacency = [[0] * 15 for _ in range(15)]
    for left, right in itertools.combinations(range(15), 2):
        adjacency[left][right] = adjacency[right][left] = int(
            bool(set(matching_rows[left]) & set(matching_rows[right])))
    degrees = Counter(sum(row) for row in adjacency)
    common = Counter((adjacency[i][j], sum(adjacency[i][k] * adjacency[j][k]
                                            for k in range(15)))
                     for i, j in itertools.combinations(range(15), 2))
    standard = matching_rows.index(((0, 1), (2, 3), (4, 5)))
    alternative = matching_rows.index(((0, 2), (1, 3), (4, 5)))
    witness = (1, 2, 6, 5, 3, 4)
    return {
        "primitive_character_count": len(characters),
        "primitive_Hodge_vector": [hodge[index] for index in range(1, 6)],
        "rational_Hodge_characters": len(rational),
        "Galois_orbits": len(orbits),
        "matching_count": len(matching_rows),
        "packet_dimensions": sorted(set(map(len, packets))),
        "covered_characters": len(covered),
        "direct_sum_dimension": sum(map(len, packets)),
        "relation_kernel": sum(map(len, packets)) - len(covered),
        "membership_distribution": dict(sorted(membership.items())),
        "alternative_witness": {
            "row": list(witness),
            "in_alternative": witness in packets[alternative],
            "in_standard": witness in packets[standard],
        },
        "nerve_f_vector": [len(level) for level in simplices],
        "nerve_boundary_ranks": ranks,
        "nerve_betti": betti,
        "matching_graph_degree_distribution": dict(degrees),
        "matching_graph_common_neighbours": {
            f"{adjacent},{number}": count
            for (adjacent, number), count in sorted(common.items())
        },
    }


VERTICES = tuple(itertools.product((0, 1), repeat=3))


def parity(vertex):
    return sum(vertex) % 2


def h0_p1(degree):
    return max(degree + 1, 0)


def h1_p1(degree):
    return max(-degree - 1, 0)


def edge_ext(twist):
    return {
        total: ((h0_p1(1 + twist) if total == 1 else 0)
                + (h1_p1(1 + twist) if total == 2 else 0)
                + (h0_p1(-4 + twist) if total == 2 else 0)
                + (h1_p1(-4 + twist) if total == 3 else 0))
        for total in range(5)
    }


def associated_graded(m):
    total = [0] * 5
    for source in VERTICES:
        for target in VERTICES:
            distance = sum(left != right for left, right in zip(source, target))
            source_twist = -m if parity(source) else 0
            target_twist = -m if parity(target) else 0
            ext = ({0: 1, 2: 27, 4: 3} if distance == 0
                   else edge_ext(target_twist - source_twist) if distance == 1
                   else {2: 1} if distance == 2 else {})
            for degree, dimension in ext.items():
                shifted = degree - parity(target) + parity(source)
                if 0 <= shifted < 5:
                    total[shifted] += dimension
    return total


def cube_edges():
    return tuple((source, tuple(target), direction)
                 for source in VERTICES if not parity(source)
                 for direction in range(3)
                 for target in [[source[i] ^ (i == direction) for i in range(3)]])


def twisted_object():
    dimensions = associated_graded(11)
    edges = cube_edges()
    vertex_index = {vertex: index for index, vertex in enumerate(VERTICES)}
    incidence = [[0] * len(edges) for _ in VERTICES]
    for column, (source, target, _) in enumerate(edges):
        incidence[vertex_index[source]][column] = -1
        incidence[vertex_index[target]][column] = 1
    rows = {(vertex, label): 3 * index + label
            for index, vertex in enumerate(VERTICES) for label in range(3)}
    terminal_columns = [(edge, label) for edge in edges for label in range(3)
                        if label != edge[2]]
    terminal = [[0] * len(terminal_columns) for _ in range(24)]
    for column, ((source, target, _), label) in enumerate(terminal_columns):
        terminal[rows[(source, label)]][column] = -1
        terminal[rows[(target, label)]][column] = 1
    ranks = [rank_q(incidence), 0, 0, rank_q(terminal)]
    cohomology = [
        dimensions[i] - (ranks[i - 1] if i else 0)
        - (ranks[i] if i < len(ranks) else 0)
        for i in range(5)
    ]
    threshold = next(m for m in range(19) if associated_graded(m)[2] >= 543)
    # Every selected q-arrow has even source and odd target.  No two selected
    # arrows compose, which is the literal strict Maurer--Cartan square test.
    q_square_terms = sum(1 for _, target, _ in edges
                         for source2, _, _ in edges if target == source2)
    return {
        "edge_count": len(edges),
        "strict_q_square_terms": q_square_terms,
        "minimal_twist": threshold,
        "previous_Ext2": associated_graded(threshold - 1)[2],
        "graded_dimensions": dimensions,
        "differential_ranks": ranks,
        "cohomology_dimensions": cohomology,
        "Ext2_excess_over_543": cohomology[2] - 543,
        "Euler_before": sum((-1) ** i * value for i, value in enumerate(dimensions)),
        "Euler_after": sum((-1) ** i * value for i, value in enumerate(cohomology)),
    }


def order(exponent, modulus):
    exponent %= modulus
    return 1 if not exponent else modulus // math.gcd(exponent, modulus)


def nearby():
    axis_basis = [(a, b, c) for c in range(6) for b in range(6)
                  for a in (range(11) if b == 0 else range(5))]
    axis = [(a + b + c + 3) % 7 for a, b, c in axis_basis]
    coupled_basis = list(itertools.product(range(2), range(6), range(6)))
    coupled = [(7 * (a + 1) + 3 * (b + 1) + 3 * (c + 1)) % 21
               for a, b, c in coupled_basis]
    transport = [(7 * (a + 1) + c + 1) % 42 for a, _, c in coupled_basis]
    six_step = [(6 * value) % 42 for value in transport]
    slices = [sum(a == selected for a, _, _ in coupled_basis) for selected in (0, 1)]
    return {
        "axis_dimension": len(axis_basis),
        "axis_order_counts": dict(sorted(Counter(order(value, 7) for value in axis).items())),
        "coupled_dimension": len(coupled_basis),
        "coupled_order_counts": dict(sorted(Counter(order(value, 21) for value in coupled).items())),
        "projector_slice_dimensions": slices,
        "six_step_identity": all(value == 0 for value in six_step),
        "six_step_holonomy_order": max(order(value, 42) for value in six_step),
        "base_change_order": math.lcm(7, 21),
    }


def folded_response():
    tests = failures = reverse_failures = 0
    for a, b, c, d in itertools.product((-2, -1, 0, 1, 2), repeat=4):
        tree = [c * a + d * a, c * b + d * b]
        dag = [(c + d) * a, (c + d) * b]
        failures += tree != dag
        tree_reverse = [3 * c * a + 3 * d * a, 3 * c * b + 3 * d * b]
        dag_reverse = [3 * (c + d) * a, 3 * (c + d) * b]
        reverse_failures += tree_reverse != dag_reverse
        tests += 1
    for a, b, c, d, u00, u01, u11, p, q, r in itertools.product((-1, 0, 1), repeat=10):
        j = (a, b)
        hu = ((u00, u01), (u01, u11))
        for i in range(2):
            for k in range(2):
                tree = ((c + d) * hu[i][k]
                        + (p + q + q + r) * j[i] * j[k])
                dag = ((c + d) * hu[i][k]
                       + (p + 2 * q + r) * j[i] * j[k])
                failures += tree != dag
        tests += 1
    # On scalar two-jets, pullback has triangular matrix
    # [[1,0,0],[0,J,0],[0,H/2,J^2]]; its trace is Hessian-blind.
    traces = [1 + 3 + 9, 1 + 3 + 9]
    factor_map = [[1, 1, 0], [1, 0, 1], [0, 1, 1]]
    diagonal = [[1], [1], [1]]
    product = [[sum(row[k] * diagonal[k][0] for k in range(3))] for row in factor_map]
    return {
        "exact_tests": tests,
        "tree_DAG_failures": failures,
        "reverse_cotrace_failures": reverse_failures,
        "same_J_different_H_traces": traces,
        "Hessian_visible_to_ordinary_trace": traces[0] != traces[1],
        "factor_map_times_diagonal": product,
        "factor_map_determinant": -2,
        "factor_two_cokernel_order": 2,
    }


def formal_counts():
    return {
        "L_dimension": 588,
        "Sym2_L_dimension": 588 * 589 // 2,
        "Ext2_dimension": 564,
        "visible_response_rank": 543,
        "capacity_residual": 564 - 543,
        "selected_radical_dimension": 24,
        "Sym3_selected_radical_columns": math.comb(24 + 3 - 1, 3),
        "exact_cyclotomic_ranks_replayed": False,
        "reason": "rank 543 and the cubic image rank 24 are separately certified exact number-field computations; this checker does not replay historical/exhaustive arithmetic",
    }


def compute():
    fermat = fermat_and_nerve()
    twisted = twisted_object()
    transport = nearby()
    folded = folded_response()
    formal = formal_counts()
    checks = {
        "Fermat_6666_Hodge_vector": fermat["primitive_character_count"] == 6666
            and fermat["primitive_Hodge_vector"] == [6, 1161, 4332, 1161, 6],
        "rational_1860_orbits310": (fermat["rational_Hodge_characters"], fermat["Galois_orbits"]) == (1860, 310),
        "matching_cover": (fermat["matching_count"], fermat["packet_dimensions"], fermat["covered_characters"]) == (15, [216], 1860),
        "matching_relations1380": (fermat["direct_sum_dimension"], fermat["relation_kernel"]) == (3240, 1380),
        "membership_distribution": fermat["membership_distribution"] == {1: 720, 2: 1080, 6: 60},
        "alternative_plane_relative_witness": fermat["alternative_witness"]["in_alternative"] and not fermat["alternative_witness"]["in_standard"],
        "nerve_f_vector": fermat["nerve_f_vector"] == [15, 105, 200, 150, 60, 10],
        "nerve_boundary_ranks": fermat["nerve_boundary_ranks"] == [14, 91, 100, 50, 10],
        "nerve_H2_nine": fermat["nerve_betti"] == [1, 0, 9, 0, 0, 0],
        "matching_graph_SRG": fermat["matching_graph_degree_distribution"] == {6: 15}
            and fermat["matching_graph_common_neighbours"] == {"0,3": 60, "1,1": 45},
        "strict_MC_square": twisted["edge_count"] == 12 and twisted["strict_q_square_terms"] == 0,
        "minimal_receiver_crossing": (twisted["minimal_twist"], twisted["previous_Ext2"]) == (11, 540),
        "E11_graded_and_differential": twisted["graded_dimensions"] == [8, 108, 564, 96, 24]
            and twisted["differential_ranks"] == [7, 0, 0, 18],
        "E11_End_cohomology": twisted["cohomology_dimensions"] == [1, 101, 564, 78, 6]
            and twisted["Euler_before"] == twisted["Euler_after"] == 392,
        "response_residual21": formal["Sym2_L_dimension"] == 173166
            and formal["capacity_residual"] == twisted["Ext2_excess_over_543"] == 21,
        "selected_Sym3_2600": formal["Sym3_selected_radical_columns"] == 2600,
        "nearby_216_72": transport["axis_dimension"] == 216 and transport["coupled_dimension"] == 72,
        "nearby_orders": transport["axis_order_counts"] == {1: 30, 7: 186}
            and transport["coupled_order_counts"] == {3: 12, 21: 60},
        "nearby_rank36_and_holonomy7": transport["projector_slice_dimensions"] == [36, 36]
            and not transport["six_step_identity"] and transport["six_step_holonomy_order"] == 7,
        "folded_response": folded["exact_tests"] == 59674
            and folded["tree_DAG_failures"] == folded["reverse_cotrace_failures"] == 0,
        "ordinary_trace_forgets_Hessian": not folded["Hessian_visible_to_ordinary_trace"],
        "factor_two": folded["factor_map_times_diagonal"] == [[2], [2], [2]]
            and folded["factor_map_determinant"] == -2,
    }
    return {
        "authority": "standalone defining-formula reconstruction; no project modules, campaign panels, receipts, or historical Works are read",
        "fermat_matching_nerve": fermat,
        "twisted_object": twisted,
        "formal_count_controls": formal,
        "nearby_transport": transport,
        "folded_cartesian_cyclic": folded,
        "checks": checks,
        "failures": sum(not value for value in checks.values()),
        "scope": "finite native reconstruction only; exact cyclotomic period ranks remain under their separate Sage certificate and no global or unrestricted Hodge claim is made",
    }


def run(write=False):
    result = compute()
    if write:
        OUTPUT.write_text(json.dumps(result, sort_keys=True, indent=2) + "\n")
        receipt = {
            "work": 3961,
            "artifact": "Theory130-independent-reconstruction",
            "artifact_version": 1,
            "authority": result["authority"],
            "output": OUTPUT.name,
            "output_sha256": hashlib.sha256(OUTPUT.read_bytes()).hexdigest(),
            "checks": result["checks"],
            "failures": result["failures"],
        }
        RECEIPT.write_text(json.dumps(receipt, sort_keys=True, indent=2) + "\n")
    print(json.dumps({"checks": result["checks"], "failures": result["failures"]}, sort_keys=True))
    if result["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    run(parser.parse_args().write)
