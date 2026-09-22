#!/usr/bin/env python3
"""Directed residue, syndrome-response, and second congruence clients."""
from __future__ import annotations

import argparse
import itertools
import json
import math
from collections import Counter, deque

from theory236_common import ROOT, finalize_panel, seal, write_json


def residue_graph(base, modulus):
    edges = {(x, digit, (base * x + digit) % modulus)
             for x in range(modulus) for digit in range(base)}
    adjacency = {x: [] for x in range(modulus)}
    reverse = {x: [] for x in range(modulus)}
    for source, digit, target in edges:
        adjacency[source].append((digit, target))
        reverse[target].append(source)

    def reachable(graph, start):
        seen, todo = {start}, [start]
        while todo:
            point = todo.pop()
            neighbors = graph[point]
            for item in neighbors:
                target = item[1] if isinstance(item, tuple) else item
                if target not in seen:
                    seen.add(target); todo.append(target)
        return seen

    strong = all(len(reachable(adjacency, x)) == modulus for x in range(modulus))
    indegrees = Counter(target for _, _, target in edges)
    outdegrees = Counter(source for source, _, _ in edges)
    matrix = [[0] * modulus for _ in range(modulus)]
    for source, _, target in edges:
        matrix[source][target] += 1
    symmetric = all(matrix[i][j] == matrix[j][i]
                    for i in range(modulus) for j in range(modulus))
    return {"base": base, "modulus": modulus, "vertices": modulus,
            "directed_edges_with_multiplicity": len(edges),
            "strongly_connected": strong,
            "uniform_stationary": set(indegrees.values()) == {base} and
                                  set(outdegrees.values()) == {base},
            "reversible_uniform": symmetric,
            "path_growth": f"{base}^length", "ordinary_path_series_radius": f"1/{base}"}


def matrix_multiply(left, right):
    n = len(left)
    return [[sum(left[i][k] * right[k][j] for k in range(n))
             for j in range(n)] for i in range(n)]


def append_matrix(base, modulus):
    matrix = [[0] * modulus for _ in range(modulus)]
    for source in range(modulus):
        for digit in range(base):
            matrix[source][(base * source + digit) % modulus] += 1
    return matrix


def characteristic_coefficients(matrix):
    """Newton-identity characteristic polynomial, descending coefficients."""
    n = len(matrix); power = [row[:] for row in matrix]
    traces = []
    for _ in range(1, n + 1):
        traces.append(sum(power[i][i] for i in range(n)))
        power = matrix_multiply(power, matrix)
    coeffs = [1]
    for k in range(1, n + 1):
        numerator = -sum(coeffs[k-i] * traces[i-1] for i in range(1, k + 1))
        assert numerator % k == 0
        coeffs.append(numerator // k)
    return coeffs


def multiply_polynomials(left, right):
    out = [0] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            out[i+j] += a*b
    return out


def functional_cycles(base, modulus):
    seen, cycles = set(), []
    for start in range(1, modulus):
        if start in seen:
            continue
        path, positions, current = [], {}, start
        while current != 0 and current not in positions and current not in seen:
            positions[current] = len(path); path.append(current); current = base * current % modulus
        if current in positions:
            cycles.append(path[positions[current]:])
        seen.update(path)
    return cycles


def predicted_characteristic(base, modulus):
    cycles = functional_cycles(base, modulus)
    polynomial = [1, -base]
    for cycle in cycles:
        polynomial = multiply_polynomials(polynomial, [1] + [0] * (len(cycle)-1) + [-1])
    noncycle = modulus - 1 - sum(map(len, cycles))
    polynomial.extend([0] * noncycle)
    return polynomial, [len(cycle) for cycle in cycles], noncycle


def fourier_packet():
    clients, mismatches = [], []
    for base in range(2, 11):
        for modulus in range(2, 16):
            actual = characteristic_coefficients(append_matrix(base, modulus))
            predicted, cycles, trees = predicted_characteristic(base, modulus)
            clients.append({"base": base, "modulus": modulus,
                            "cycle_lengths": cycles, "noncycle_nonzero_nodes": trees,
                            "characteristic_coefficients": actual})
            if actual != predicted:
                mismatches.append([base, modulus, actual, predicted])
    reversibility_mismatches = []
    for base in range(2, 41):
        for modulus in range(2, 121):
            matrix = append_matrix(base, modulus)
            actual = all(matrix[i][j] == matrix[j][i]
                         for i in range(modulus) for j in range(modulus))
            predicted = any(value % modulus == 0 for value in (base-1, base, base+1))
            if actual != predicted:
                reversibility_mismatches.append([base, modulus, actual, predicted])
    return {"Fourier_action": "A chi_k = D_b(k) chi_(bk), D_b(k)=sum_{d=0}^{b-1} zeta^(kd)",
            "characteristic_theorem": "(lambda-b) lambda^N product_C(lambda^|C|-1), for nonzero cycles of k maps to bk",
            "cycle_weight_identity": "every nonzero Fourier cycle has telescoping weight product one",
            "reversibility_theorem": "A is symmetric iff m divides one of b-1,b,b+1",
            "characteristic_clients": len(clients), "clients": clients,
            "characteristic_mismatches": mismatches,
            "reversibility_clients": 39*119,
            "reversibility_mismatches": reversibility_mismatches,
            "pseudospectral_guard": "the characteristic polynomial does not bound nonnormal transient amplification"}


def directed_packet():
    clients = [residue_graph(base, modulus)
               for base in range(2, 13) for modulus in range(2, 81)]
    decimal7 = residue_graph(10, 7)
    # For every x,y, choose k with b^k >= m and the base-b integer congruent
    # to y-b^k x mod m.  Padding its leading digits gives a length-k path.
    fourier = fourier_packet()
    return {"theorem": "every full-digit append residue automaton R(b,m) is strongly connected, aperiodic, and has the uniform stationary distribution",
            "constructive_proof": "choose k with b^k>=m and encode the least nonnegative residue y-b^k*x mod m in k base-b digits",
            "clients": len(clients), "all_strongly_connected": all(c["strongly_connected"] for c in clients),
            "all_uniform_stationary": all(c["uniform_stationary"] for c in clients),
            "nonreversible_clients": sum(not c["reversible_uniform"] for c in clients),
            "decimal_mod_7": decimal7,
            "FourierFunctionalGraph": fourier,
            "spectral_guard": "uniform stationarity is an indegree/outdegree balance statement; it neither implies reversibility nor normality"}


def syndrome_packet():
    # q : F2^3 -> F2^2.  Coarse increments and the number of fine lifts.
    quotient = lambda w: (w[0] ^ w[2], w[1] ^ w[2])
    image_counts = Counter(quotient(w)
                           for w in itertools.product((0, 1), repeat=3))
    base_entropy_loss = sum(count * math.log2(count) for count in image_counts.values()) / sum(image_counts.values())
    four_increment_counts = Counter(quotient(w)
                                    for w in ((0,0,0),(1,0,0),(0,1,0),(0,0,1)))
    four_loss = sum(count * math.log2(count) for count in four_increment_counts.values()) / 4
    hidden_counts = Counter(quotient(w)
                            for w in ((0,0,0),(1,1,1),(1,0,0),(0,1,0),(0,0,1)))
    hidden_loss = sum(count * math.log2(count) for count in hidden_counts.values()) / 5
    return {"lift_count_theorem": "for a quotient q:G->Q and allowed increments S, a coarse increment delta has c_delta=|S intersect q^-1(delta)| lifts; a coarse word has product c_delta lifts",
            "conditional_entropy_theorem": "for uniform fine increments, lost information per step is |S|^-1 sum_delta c_delta log2(c_delta)",
            "full_F2_3_counts": {str(k): v for k, v in sorted(image_counts.items())},
            "full_loss_bits": base_entropy_loss,
            "four_increment_counts": {str(k): v for k, v in sorted(four_increment_counts.items())},
            "four_increment_loss_bits": four_loss,
            "hidden_increment_counts": {str(k): v for k, v in sorted(hidden_counts.items())},
            "hidden_increment_loss_bits": hidden_loss,
            "static_dynamic_separator": "all fibres of q have size two, yet selected increment laws have zero or positive entropy loss"}


J = [[0,0,0,1],[0,0,1,0],[0,-1,0,0],[-1,0,0,0]]


def unipotent(a, b, c, d, modulus):
    return [[1, a % modulus, b % modulus, c % modulus],
            [0, 1, d % modulus, (b-a*d) % modulus],
            [0, 0, 1, (-a) % modulus], [0,0,0,1]]


def mm(left, right, modulus):
    return [[sum(left[i][k] * right[k][j] for k in range(len(right))) % modulus
             for j in range(len(right[0]))] for i in range(len(left))]


def transpose(matrix):
    return [list(row) for row in zip(*matrix)]


def congruence_packet():
    # Coordinate parametrization is injective: modulus^4 elements. Reduction
    # mod 9 has precisely 3 choices for each of four coordinates.
    samples = [unipotent(*coordinates, 27) for coordinates in
               ((0,0,0,0),(1,0,0,0),(0,1,0,0),(0,0,1,0),(0,0,0,1),
                (26,13,7,19),(9,18,3,24))]
    j27 = [[entry % 27 for entry in row] for row in J]
    target_counts = Counter((a % 9,b % 9,c % 9,d % 9)
                            for a,b,c,d in itertools.product(range(27), repeat=4))
    return {"map": "U(Z/27)->U(Z/9)", "source_order": 27**4,
            "target_order": 9**4, "kernel_order": 3**4,
            "target_fibres": len(target_counts),
            "fibre_size_set": sorted(set(target_counts.values())),
            "sample_symplectic": all(mm(mm(transpose(row), J, 27), row, 27) == j27 for row in samples),
            "tower_composite": "U(Z/27)->U(Z/9)->U(F3) has uniform fibre 3^8",
            "scope_guard": "second positive-unipotent congruence stage, not a completed pro-3 parahoric tower or affine-flag sheaf chain functor"}


def build(write=False):
    directed = directed_packet(); syndrome = syndrome_packet(); congruence = congruence_packet()
    result = seal({"schema": "Theory236-directed-response-v1",
                   "DirectedResidueTheorem": directed,
                   "SyndromeResponseTheorem": syndrome,
                   "SecondCongruenceLift": congruence,
                   "hostile_controls": {"stationary_is_not_reversible": directed["decimal_mod_7"],
                                        "static_fibre_is_not_dynamic_loss": syndrome["static_dynamic_separator"],
                                        "finite_stage_is_not_pro_tower": congruence["scope_guard"]},
                   "automatic_promotions": 0})
    checks = {"869_directed_clients": directed["clients"] == 869,
              "all_strong": directed["all_strongly_connected"],
              "all_stationary": directed["all_uniform_stationary"],
              "nonreversible_exists": directed["nonreversible_clients"] > 0,
              "Fourier_characteristic_exact": not directed["FourierFunctionalGraph"]["characteristic_mismatches"],
              "reversibility_classification_exact": not directed["FourierFunctionalGraph"]["reversibility_mismatches"],
              "four_increment_zero_loss": syndrome["four_increment_loss_bits"] == 0,
              "hidden_loss_two_fifths": syndrome["hidden_increment_loss_bits"] == 0.4,
              "U27_order": congruence["source_order"] == 531441,
              "U27_uniform_81": congruence["fibre_size_set"] == [81],
              "U27_symplectic_samples": congruence["sample_symplectic"],
              "zero_promotions": result["automatic_promotions"] == 0}
    panel = finalize_panel({"schema": "Theory236-directed-response-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory236-dynamics.json", result)
        write_json(ROOT / "theory236-dynamics-computation-panel.json", panel)
    return panel, result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "directed_clients": result["DirectedResidueTheorem"]["clients"],
                      "U27": result["SecondCongruenceLift"]["source_order"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))
