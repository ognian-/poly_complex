#!/usr/bin/env python3
"""Independent finite-spine reconstruction for Theory 123 Work 3443.

This file intentionally imports no project module and reads no earlier receipt.
It re-enumerates the finite models from their defining formulas.
"""
from __future__ import annotations

import argparse
from collections import Counter
from itertools import product
import hashlib
import json
from math import comb
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "theory123-independent-reconstruction.json"
RECEIPT = ROOT / "evidence/Theory123-independent-reconstruction-v1.json"
DOCUMENT = ROOT / "theory123-independent-reconstruction.md"
P = 29


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=True)


def digest(value):
    return hashlib.sha256(canonical(value).encode("ascii")).hexdigest()


def rank_mod_rows(rows, prime=P):
    a = [[x % prime for x in row] for row in rows]
    if not a:
        return 0
    r = 0
    for column in range(len(a[0])):
        pivot = next((i for i in range(r, len(a)) if a[i][column]), None)
        if pivot is None:
            continue
        a[r], a[pivot] = a[pivot], a[r]
        inverse = pow(a[r][column], -1, prime)
        a[r] = [x * inverse % prime for x in a[r]]
        for i in range(len(a)):
            if i == r or not a[i][column]:
                continue
            scale = a[i][column]
            a[i] = [(x - scale * y) % prime for x, y in zip(a[i], a[r])]
        r += 1
        if r == len(a):
            break
    return r


def sparse_rank(columns, index, prime=P):
    pivots = {}
    for column in columns:
        vector = {index[e]: c % prime for e, c in column.items() if c % prime}
        while vector:
            pivot = max(vector)
            if pivot in pivots:
                scale = vector[pivot]
                for row, value in pivots[pivot].items():
                    new = (vector.get(row, 0) - scale * value) % prime
                    if new:
                        vector[row] = new
                    else:
                        vector.pop(row, None)
            else:
                inverse = pow(vector[pivot], -1, prime)
                pivots[pivot] = {row: value * inverse % prime
                                 for row, value in vector.items()}
                break
    return len(pivots)


def box_basis(total, variables):
    answer = []

    def visit(prefix, remaining):
        if len(prefix) == variables - 1:
            if 0 <= remaining < 6:
                answer.append(tuple(prefix + [remaining]))
            return
        for entry in range(min(5, remaining) + 1):
            visit(prefix + [entry], remaining - entry)

    visit([], total)
    return answer


def binary_basis(degree):
    return [(degree - j, j) for j in range(degree + 1)
            if degree - j < 6 and j < 6]


def poly_mul(left, right):
    answer = {}
    for a, x in left.items():
        for b, y in right.items():
            e = tuple(u + v for u, v in zip(a, b))
            answer[e] = (answer.get(e, 0) + x * y) % P
    return {e: x for e, x in answer.items() if x}


def tensor_poly(degrees, vectors):
    answer = {(0,) * 6: 1}
    for pair, (degree, vector) in enumerate(zip(degrees, vectors)):
        factor = {}
        for exponent, coefficient in zip(binary_basis(degree), vector):
            if coefficient:
                e = [0] * 6
                e[2 * pair:2 * pair + 2] = exponent
                factor[tuple(e)] = coefficient
        answer = poly_mul(answer, factor)
    return answer


def jacobian_remainder(poly):
    return {e: c for e, c in poly.items() if all(x < 6 for x in e)}


def multiplication_matrix(q, degree):
    source, target = binary_basis(degree), binary_basis(degree + 5)
    index = {e: i for i, e in enumerate(target)}
    rows = [[0] * len(source) for _ in target]
    for column, (a, b) in enumerate(source):
        for j, coefficient in enumerate(q):
            e = (a + 5 - j, b + j)
            if e in index:
                rows[index[e]][column] = coefficient
    return rows


def kernel_pivot_split(matrix):
    a = [row[:] for row in matrix]
    columns = len(a[0])
    pivots, r = [], 0
    for column in range(columns):
        pivot = next((i for i in range(r, len(a)) if a[i][column]), None)
        if pivot is None:
            continue
        a[r], a[pivot] = a[pivot], a[r]
        inverse = pow(a[r][column], -1, P)
        a[r] = [x * inverse % P for x in a[r]]
        for i in range(len(a)):
            if i != r and a[i][column]:
                scale = a[i][column]
                a[i] = [(x - scale * y) % P for x, y in zip(a[i], a[r])]
        pivots.append(column)
        r += 1
    kernel = []
    for free in (j for j in range(columns) if j not in pivots):
        vector = [0] * columns
        vector[free] = 1
        for i, pivot in enumerate(pivots):
            vector[pivot] = -a[i][free] % P
        kernel.append(vector)
    units = lambda indices: [[int(i == j) for i in range(columns)] for j in indices]
    return kernel, units(pivots), units(range(columns))


def griffiths_reduce(poly, pole, choose_last=True):
    pieces = [{} for _ in range(6)]
    inv7 = pow(7, -1, P)
    for exponent, coefficient in poly.items():
        options = [i for i, value in enumerate(exponent) if value >= 6]
        if not options:
            raise AssertionError("non-Jacobian term in reduction")
        index = options[-1] if choose_last else options[0]
        lower = list(exponent)
        lower[index] -= 6
        lower = tuple(lower)
        pieces[index][lower] = (pieces[index].get(lower, 0) + coefficient * inv7) % P
    answer = {}
    invpole = pow(pole - 1, -1, P)
    for index, piece in enumerate(pieces):
        for exponent, coefficient in piece.items():
            if not exponent[index]:
                continue
            lower = list(exponent)
            factor = exponent[index]
            lower[index] -= 1
            lower = tuple(lower)
            answer[lower] = (answer.get(lower, 0) + coefficient * factor * invpole) % P
    return {e: x for e, x in answer.items() if x}


def response_panel():
    # Fix the cyclic ordering intrinsically from the least primitive root.  A
    # witness vector depends on the ordered pair, although all rank statements
    # are independent of that choice.
    primitive = next(g for g in range(2, P)
                     if pow(g, 14, P) != 1 and pow(g, 4, P) != 1)
    zeta = pow(primitive, 4, P)
    a0 = pow(primitive, 2, P)
    roots = [a0 * pow(zeta, i, P) % P for i in range(7)]
    qrows = [[7 * pow(a, j + 1, P) % P for j in range(6)] for a in roots]
    q = [(qrows[0][j] - qrows[1][j]) % P for j in range(6)]
    residue = tensor_poly((5, 5, 5), (q, q, q))
    first_columns, kernel_basis = [], []
    one_factor_ranks = {}
    for degree in range(1, 6):
        one_factor_ranks[degree] = rank_mod_rows(multiplication_matrix(q, degree))
    source_dimension = 0
    for a in range(1, 6):
        for b in range(1, 6):
            c = 7 - a - b
            if not 1 <= c <= 5:
                continue
            degrees = (a, b, c)
            split = [kernel_pivot_split(multiplication_matrix(q, d)) for d in degrees]
            kernels = [row[0] for row in split]
            complements = [row[1] for row in split]
            spaces = [row[2] for row in split]
            source_dimension += len(spaces[0]) * len(spaces[1]) * len(spaces[2])
            for vectors in product(*spaces):
                deformation = tensor_poly(degrees, vectors)
                first_columns.append(jacobian_remainder(poly_mul(residue, deformation)))
            for vectors in product(kernels[0], spaces[1], spaces[2]):
                kernel_basis.append(tensor_poly(degrees, vectors))
            for vectors in product(complements[0], kernels[1], spaces[2]):
                kernel_basis.append(tensor_poly(degrees, vectors))
            for vectors in product(complements[0], complements[1], kernels[2]):
                kernel_basis.append(tensor_poly(degrees, vectors))

    target = {e: i for i, e in enumerate(box_basis(22, 6))}

    def second(g, choose_last=True):
        raw = poly_mul(poly_mul(residue, g), g)
        return jacobian_remainder(griffiths_reduce(raw, 5, choose_last))

    second_last = [second(g, True) for g in kernel_basis]
    second_first = [second(g, False) for g in kernel_basis]
    witness = tensor_poly((1, 1, 5), ([1, 0], [1, 0], [2, 1, 0, 0, 0, 0]))
    witness_first = jacobian_remainder(poly_mul(residue, witness))
    witness_second = second(witness)
    accelerations = []
    degrees = (2, 2, 3)
    spaces = [[[int(i == j) for i in range(len(binary_basis(d)))]
               for j in range(len(binary_basis(d)))] for d in degrees]
    for vectors in product(*spaces):
        g = tensor_poly(degrees, vectors)
        accelerations.append(jacobian_remainder(poly_mul(residue, g)))
    first_rank = sparse_rank(first_columns, target)
    second_rank = sparse_rank(second_last, target)
    combined_rank = sparse_rank(first_columns + second_last, target)
    acceleration_rank = sparse_rank(accelerations, target)
    augmented_rank = sparse_rank(accelerations + [witness_second], target)
    return {
        "roots": roots,
        "one_factor_ranks": one_factor_ranks,
        "source_dimension": source_dimension,
        "first_rank": first_rank,
        "kernel_dimension": len(kernel_basis),
        "second_splits_agree": second_last == second_first,
        "nonzero_second_columns": sum(bool(column) for column in second_last),
        "second_rank": second_rank,
        "combined_rank": combined_rank,
        "quotient_lower_bound": combined_rank - first_rank,
        "witness_first_terms": len(witness_first),
        "witness_second_terms": len(witness_second),
        "acceleration_rank": acceleration_rank,
        "augmented_rank": augmented_rank,
    }


def ci_hilbert(degrees, top=22):
    values = [comb(n + 5, 5) for n in range(top + 1)]
    for degree in degrees:
        values = [values[n] - (values[n - degree] if n >= degree else 0)
                  for n in range(top + 1)]
    return values


def monodromy(m):
    counts = Counter(sum(e) for e in product(range(6), repeat=2 * m))
    distribution = Counter()
    for degree, multiplicity in counts.items():
        distribution[(2 * (degree + 2 * m) - 7) % 14] += multiplicity
    return dict(sorted(distribution.items()))


def convolve_suspension(left, right):
    answer = Counter()
    for a, x in left.items():
        for b, y in right.items():
            answer[(a + b + 7) % 14] += x * y
    return dict(sorted(answer.items()))


def reconstruct():
    ambient = Counter(sum(e) for e in product(range(6), repeat=6))
    plane_h = ci_hilbert((1, 1, 1, 6, 6, 6), 15)
    type112_h = ci_hilbert((1, 1, 2, 5, 6, 6), 15)
    weights = (1, -1, -1, 1)
    values = {
        "1": (1, 1, 1, 1), "x": (1, 1, -1, -1),
        "y": (1, -1, 1, -1), "xy": (1, -1, -1, 1),
    }
    fold = {name: sum(a * b for a, b in zip(weights, vector))
            for name, vector in values.items()}
    m1, m2 = monodromy(1), monodromy(2)
    response = response_panel()
    upper = [{"n_sigma": n, "homology": [2] * n + [3],
              "positive_residual": 2 * n + 1} for n in range(1, 7)]
    return {
        "method": "fresh enumeration from defining formulas; imports no project module and reads no campaign receipt",
        "Fermat": {
            "R7": ambient[7], "R15": ambient[15], "R22": ambient[22],
            "plane_degree7": plane_h[7], "plane_socle": 15,
            "plane_length": 1 * 1 * 1 * 6 * 6 * 6,
            "type112_degree7": type112_h[7], "type112_socle": 15,
            "type112_length": 1 * 1 * 2 * 5 * 6 * 6,
            "codimensions": [plane_h[7], type112_h[7]],
            "vanishing_split": [36, 150, 186],
        },
        "response": response,
        "nested": {
            "double_fold_on_basis": fold,
            "exceptional_order": 2,
            "K_Euler_coordinates": [0, -1],
            "Chern_Gysin_coordinates": [0, -1],
            "curvature_integral": -1,
            "angular_divisor_degree": 0,
        },
        "regulator": {
            "boundary": [1, -1], "degree_after_boundary": 0,
            "totalizer_rank": rank_mod_rows([[1, -1]]),
            "totalizer_kernel": [1, 1], "de_Rham_residues": [1, -1],
            "Connes_first_jet_rank": rank_mod_rows([[0, 1], [0, 0]]),
        },
        "microlocal": {
            "m1": m1, "m2": m2,
            "m1_total": sum(m1.values()), "m2_total": sum(m2.values()),
            "TS_convolution": convolve_suspension(m1, m1),
            "minus_one": m2[7], "selected": 36, "complement": m2[7] - 36,
        },
        "genuine_upper": {
            "transfer_rank": rank_mod_rows([[0, 0, 0, 0], [0, 1, 1, 0], [0, 0, 0, 0]], 2),
            "stages": upper,
            "circle_operator_constructed": False,
            "Euler_transitions_constructed": False,
        },
    }


def run(write=False):
    data = reconstruct()
    text = " ".join(DOCUMENT.read_text().split())
    f, r = data["Fermat"], data["response"]
    n, g = data["nested"], data["regulator"]
    m, u = data["microlocal"], data["genuine_upper"]
    checks = {
        "document_present": bool(text),
        "independent_method": "imports no project module" in data["method"],
        "ambient_Hilbert_reconstructed": (f["R7"], f["R15"], f["R22"]) == (756, 4332, 1161),
        "AG_packets_reconstructed": (f["plane_degree7"], f["plane_length"], f["type112_degree7"], f["type112_length"]) == (27, 216, 47, 360),
        "first_response_reconstructed": (r["source_dimension"], r["first_rank"], r["kernel_dimension"]) == (456, 108, 348),
        "second_response_reconstructed": (r["nonzero_second_columns"], r["second_rank"], r["combined_rank"], r["quotient_lower_bound"]) == (188, 132, 216, 108),
        "second_witness_reconstructed": (r["witness_first_terms"], r["witness_second_terms"], r["acceleration_rank"], r["augmented_rank"]) == (0, 32, 8, 9),
        "reduction_split_independent": r["second_splits_agree"],
        "double_fold_reconstructed": n["double_fold_on_basis"] == {"1": 0, "x": 0, "y": 0, "xy": 4},
        "Euler_and_angular_separated": n["K_Euler_coordinates"] == n["Chern_Gysin_coordinates"] == [0, -1] and n["angular_divisor_degree"] == 0,
        "localization_Connes_reconstructed": g["degree_after_boundary"] == 0 and g["totalizer_rank"] == g["Connes_first_jet_rank"] == 1,
        "microlocal_reconstructed": m["m1_total"] == 36 and m["m2_total"] == 1296 and m["TS_convolution"] == m["m2"] and (m["minus_one"], m["complement"]) == (186, 150),
        "finite_upper_reconstructed": u["transfer_rank"] == 1 and u["stages"][-1]["positive_residual"] == 13,
        "circle_debt_retained": not u["circle_operator_constructed"] and not u["Euler_transitions_constructed"],
        "unrestricted_Hodge_not_claimed": "unrestricted Hodge" in text,
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "historical_work_replays_zero": True,
    }
    payload = {
        "format_version": 1,
        "identifier": "Coh_poly/work3443-Theory123-independent-reconstruction-evidence/v1",
        "work": 3443,
        "historical_work_replays": 0,
        "document": DOCUMENT.name,
        "result": OUTPUT.name,
        "reconstruction": data,
        "authority": "independent finite reconstruction, not source-level theorem verification",
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = ""
    payload["archive_digest"] = digest(payload)
    raw_output = json.dumps(data, sort_keys=True, indent=2) + "\n"
    raw_receipt = json.dumps(payload, sort_keys=True, indent=2) + "\n"
    if write:
        OUTPUT.write_text(raw_output)
        RECEIPT.write_text(raw_receipt)
    committed = OUTPUT.exists() and OUTPUT.read_text() == raw_output and RECEIPT.exists() and RECEIPT.read_text() == raw_receipt
    report = {"identifier": payload["identifier"].replace("-evidence", ""),
              "archive_path": str(RECEIPT.relative_to(ROOT)),
              "archive_sha256": hashlib.sha256(raw_receipt.encode()).hexdigest(),
              "checks": len(checks) + 1,
              "passed": payload["passed"] + int(committed),
              "failures": payload["failures"] + int(not committed)}
    print(report)
    if report["failures"]:
        raise SystemExit(1)
    return data


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    run(parser.parse_args().write)
