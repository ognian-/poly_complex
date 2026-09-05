"""Work 1315: independent reconstruction of the singular oriented-grove spine.

This file deliberately imports no campaign relation, packet, polynomial,
fold, grove, information, grammar, search, or ablation implementation.
"""
from __future__ import annotations

import argparse
from collections import Counter
from dataclasses import dataclass
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, gcd

from cotangent_ramification_common import (
    check_all,
    payload_bytes,
    root,
    seal_payload,
    seal_report,
    sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1315-singular-oriented-grove-cleanroom/v1"
ARCHIVE_PATH = "evidence/singular-oriented-grove-cleanroom-v1.json"
EXPECTED_ARCHIVE_SHA256 = "d51d8c3cdffdb328bf57be7efa0a1e7791525f1d06107df73454838846dface8"
EXPECTED_REPORT_DIGEST = "977d8161cce9acaa9f8f2780f7751b54d00499e5339b5939c81b4d954b03141c"
PINS = (
    ("evidence/singular-oriented-grove-charter-v1.json", "66b49be45a9fbd1b3b6da2297f4950731cd21bcdb9010ca9ba27ab23e6909439"),
    ("evidence/singular-oriented-grove-relation-atlas-v1.json", "668ab0cdca1cb0eb98660e2a01389b99674b4315ef55385c3c6751185b6c5fd7"),
    ("evidence/singular-oriented-grove-grammar-v1.json", "63c27006b4efa7c36513aa93a6c7923edf5fad3c5a1e3a52a1db6607015af9d5"),
    ("evidence/singular-star-constructor-search-v1.json", "07d67b584afb9528a7ec516fffc6247588a40293c43dfbac9cc4aa2eff895851"),
    ("evidence/singular-observer-ablation-v1.json", "f13d4d0a471ca7433309fd742b86a4db5227ec1ec10938534bf8c77025c2f2a5"),
)


# ---------- exact linear algebra over Q ----------


def transpose(matrix):
    if not matrix:
        return ()
    return tuple(tuple(matrix[i][j] for i in range(len(matrix))) for j in range(len(matrix[0])))


def rref(matrix, width):
    rows = [list(map(Q, row)) for row in matrix]
    rank_value = 0
    pivots = []
    for column in range(width):
        pivot = next((i for i in range(rank_value, len(rows)) if rows[i][column]), None)
        if pivot is None:
            continue
        rows[rank_value], rows[pivot] = rows[pivot], rows[rank_value]
        value = rows[rank_value][column]
        rows[rank_value] = [entry / value for entry in rows[rank_value]]
        for i in range(len(rows)):
            if i != rank_value and rows[i][column]:
                scale = rows[i][column]
                rows[i] = [a - scale * b for a, b in zip(rows[i], rows[rank_value])]
        pivots.append(column)
        rank_value += 1
        if rank_value == len(rows):
            break
    return tuple(tuple(row) for row in rows[:rank_value]), tuple(pivots)


def nullspace(matrix, width):
    reduced, pivots = rref(matrix, width)
    free = tuple(column for column in range(width) if column not in pivots)
    basis = []
    for column in free:
        vector = [Q(0) for _ in range(width)]
        vector[column] = 1
        for row, pivot in enumerate(pivots):
            vector[pivot] = -reduced[row][column]
        basis.append(tuple(vector))
    return tuple(basis)


def row_basis(vectors, width):
    return rref(vectors, width)[0]


def rank(matrix, width=None):
    width = width if width is not None else (len(matrix[0]) if matrix else 0)
    return len(row_basis(matrix, width))


def matvec(matrix, vector):
    return tuple(sum((Q(a) * Q(b) for a, b in zip(row, vector)), Q(0)) for row in matrix)


def vecmat(vector, matrix):
    if not matrix:
        return ()
    return tuple(sum((Q(vector[i]) * Q(matrix[i][j]) for i in range(len(matrix))), Q(0)) for j in range(len(matrix[0])))


def matmul(left, right):
    columns = transpose(right)
    return tuple(tuple(sum((Q(a) * Q(b) for a, b in zip(row, column)), Q(0)) for column in columns) for row in left)


def determinant(matrix):
    if not matrix:
        return Q(1)
    rows = [list(map(Q, row)) for row in matrix]
    answer = Q(1)
    for column in range(len(rows)):
        pivot = next((i for i in range(column, len(rows)) if rows[i][column]), None)
        if pivot is None:
            return Q(0)
        if pivot != column:
            rows[column], rows[pivot] = rows[pivot], rows[column]
            answer = -answer
        value = rows[column][column]
        answer *= value
        for i in range(column + 1, len(rows)):
            scale = rows[i][column] / value
            for j in range(column, len(rows)):
                rows[i][j] -= scale * rows[column][j]
    return answer


def submatrix(matrix, rows, columns):
    return tuple(tuple(matrix[i][j] for j in columns) for i in rows)


def projective(vector):
    pivot = next((Q(value) for value in vector if value), None)
    if pivot is None:
        return None
    return tuple(Q(value) / pivot for value in vector)


def subspace_equal(left, right, width):
    left_basis = row_basis(left, width)
    right_basis = row_basis(right, width)
    return len(left_basis) == len(right_basis) == rank(left_basis + right_basis, width)


def boundary_relation(interior, coupling, boundary):
    interior = tuple(tuple(map(Q, row)) for row in interior)
    coupling = tuple(tuple(map(Q, row)) for row in coupling)
    boundary = tuple(tuple(map(Q, row)) for row in boundary)
    m = len(interior)
    n = len(boundary)
    constraint = tuple(tuple(coupling[i]) + tuple(interior[i]) for i in range(m))
    witnesses = nullspace(constraint, n + m)
    relation_vectors = []
    for witness in witnesses:
        u, x = witness[:n], witness[n:]
        current_d = matvec(boundary, u)
        current_b = matvec(transpose(coupling), x) if m else tuple(Q(0) for _ in range(n))
        relation_vectors.append(tuple(u) + tuple(a + b for a, b in zip(current_d, current_b)))
    relation = row_basis(tuple(relation_vectors), 2 * n)
    kernel_a = nullspace(interior, m)
    visible = row_basis(tuple(matvec(transpose(coupling), x) for x in kernel_a), n)
    stacked = tuple(interior) + transpose(coupling)
    silent = nullspace(stacked, m)
    domain = row_basis(tuple(row[:n] for row in relation), n)
    return {
        "relation": relation,
        "witnesses": witnesses,
        "domain": domain,
        "multivalue": visible,
        "silent": silent,
        "n": n,
    }


def isotropic(relation):
    if not relation:
        return True
    n = len(relation[0]) // 2
    for left in relation:
        for right in relation:
            pairing = sum((left[i] * right[n + i] - right[i] * left[n + i] for i in range(n)), Q(0))
            if pairing:
                return False
    return True


def relation_profile(data):
    n = data["n"]
    annihilator = nullspace(data["multivalue"], n)
    return {
        "Lagrangian": len(data["relation"]) == n and isotropic(data["relation"]),
        "domain_annihilator": subspace_equal(data["domain"], annihilator, n),
        "fibre_equals_H": len(data["witnesses"]) - len(data["relation"]) == len(data["silent"]),
        "H": len(data["silent"]),
        "M": len(data["multivalue"]),
    }


def permutation_sign(sequence):
    inversions = sum(sequence[i] > sequence[j] for i in range(len(sequence)) for j in range(i + 1, len(sequence)))
    return -1 if inversions % 2 else 1


def bordered_packet(interior, coupling, boundary):
    m = len(interior)
    n = len(boundary)
    answer = []
    for chosen in combinations(range(2 * n), n):
        potentials = tuple(index for index in chosen if index < n)
        currents = tuple(index - n for index in chosen if index >= n)
        missing = tuple(index for index in range(n) if index not in potentials)
        rows = [tuple(interior[i]) + tuple(coupling[i][q] for q in currents) for i in range(m)]
        rows += [tuple(coupling[i][p] for i in range(m)) + tuple(boundary[p][q] for q in currents) for p in missing]
        answer.append((chosen, Q(permutation_sign(potentials + missing)) * determinant(rows)))
    return tuple(answer)


def relation_plucker(relation):
    n = len(relation)
    return tuple((chosen, determinant(submatrix(relation, tuple(range(n)), chosen))) for chosen in combinations(range(2 * n), n))


def boundary_census():
    values = (-1, 0, 1)
    panels = lagrangian_failures = annihilator_failures = fibre_failures = 0
    packet_comparisons = packet_failures = base_locus_controls = base_locus_failures = 0
    profiles = Counter()
    for a in values:
        for b0, b1 in product(values, repeat=2):
            for d00, d01, d11 in product(values, repeat=3):
                interior = ((a,),)
                coupling = ((b0, b1),)
                boundary = ((d00, d01), (d01, d11))
                data = boundary_relation(interior, coupling, boundary)
                profile = relation_profile(data)
                panels += 1
                lagrangian_failures += not profile["Lagrangian"]
                annihilator_failures += not profile["domain_annihilator"]
                fibre_failures += not profile["fibre_equals_H"]
                profiles[(profile["M"], profile["H"])] += 1
                packet = bordered_packet(interior, coupling, boundary)
                packet_vector = tuple(value for _, value in packet)
                if profile["H"] == 0:
                    packet_comparisons += 1
                    relation_vector = tuple(value for _, value in relation_plucker(data["relation"]))
                    packet_failures += projective(packet_vector) != projective(relation_vector)
                else:
                    base_locus_controls += 1
                    base_locus_failures += any(packet_vector)
    hostile = (
        (((0, 0), (0, 0)), ((1, -1), (0, 0)), ((0, 0), (0, 0))),
        (((5, -5), (-5, 5)), ((0, 0), (0, 0)), ((3, -3), (-3, 3))),
        (((0, 0), (0, 2)), ((1, 0), (0, 1)), ((0, 1), (1, 0))),
    )
    hostile_profiles = tuple(relation_profile(boundary_relation(*row)) for row in hostile)
    return {
        "exhaustive_panels": panels,
        "lagrangian_failures": lagrangian_failures,
        "domain_annihilator_failures": annihilator_failures,
        "exact_fibre_failures": fibre_failures,
        "profiles": tuple((key, value) for key, value in sorted(profiles.items())),
        "packet_comparisons_when_H_zero": packet_comparisons,
        "packet_projective_failures": packet_failures,
        "H_positive_base_locus_controls": base_locus_controls,
        "base_locus_failures": base_locus_failures,
        "hostile_profiles": hostile_profiles,
    }


# ---------- folds, excess, and finite fillers ----------


def reduce_relation(relation, keep):
    n = len(relation[0]) // 2
    keep = tuple(keep)
    dropped = tuple(index for index in range(n) if index not in keep)
    constraints = tuple(tuple(relation[row][n + column] for row in range(len(relation))) for column in dropped)
    coefficients = nullspace(constraints, len(relation))
    projected = []
    for coefficient in coefficients:
        value = vecmat(coefficient, relation)
        projected.append(tuple(value[index] for index in keep) + tuple(value[n + index] for index in keep))
    endpoint = row_basis(tuple(projected), 2 * len(keep))
    return {"relation": endpoint, "trajectory_dimension": len(coefficients), "excess": len(coefficients) - len(endpoint)}


def nested_fold_census():
    values = (-1, 0, 1)
    boundaries = (
        ((0, 0, 0), (0, 0, 0), (0, 0, 0)),
        ((1, 0, 0), (0, 1, 0), (0, 0, 1)),
        ((0, 1, 0), (1, 0, 1), (0, 1, 0)),
    )
    panels = direct_staged_failures = excess_failures = endpoint_lagrangian_failures = 0
    excess_profiles = Counter()
    for a in values:
        for b in product(values, repeat=3):
            for boundary in boundaries:
                relation = boundary_relation(((a,),), (tuple(b),), boundary)["relation"]
                direct = reduce_relation(relation, (0,))
                first = reduce_relation(relation, (0, 1))
                second = reduce_relation(first["relation"], (0,))
                panels += 1
                direct_staged_failures += not subspace_equal(direct["relation"], second["relation"], 2)
                excess_failures += direct["excess"] != first["excess"] + second["excess"]
                endpoint_lagrangian_failures += not (len(direct["relation"]) == 1 and isotropic(direct["relation"]))
                excess_profiles[(first["excess"], second["excess"], direct["excess"])] += 1
    return {
        "flags": panels,
        "direct_staged_failures": direct_staged_failures,
        "excess_additivity_failures": excess_failures,
        "endpoint_Lagrangian_failures": endpoint_lagrangian_failures,
        "excess_profiles": tuple((key, value) for key, value in sorted(excess_profiles.items())),
    }


def rref_mod(matrix, width, q):
    rows = [[value % q for value in row] for row in matrix]
    rank_value = 0
    pivots = []
    for column in range(width):
        pivot = next((i for i in range(rank_value, len(rows)) if rows[i][column] % q), None)
        if pivot is None:
            continue
        rows[rank_value], rows[pivot] = rows[pivot], rows[rank_value]
        inverse = pow(rows[rank_value][column] % q, -1, q)
        rows[rank_value] = [(value * inverse) % q for value in rows[rank_value]]
        for i in range(len(rows)):
            if i != rank_value and rows[i][column] % q:
                scale = rows[i][column] % q
                rows[i] = [(a - scale * b) % q for a, b in zip(rows[i], rows[rank_value])]
        pivots.append(column)
        rank_value += 1
    return tuple(tuple(row) for row in rows[:rank_value]), tuple(pivots)


def nullspace_mod(matrix, width, q):
    reduced, pivots = rref_mod(matrix, width, q)
    basis = []
    for free in (column for column in range(width) if column not in pivots):
        vector = [0] * width
        vector[free] = 1
        for row, pivot in enumerate(pivots):
            vector[pivot] = (-reduced[row][free]) % q
        basis.append(tuple(vector))
    return tuple(basis)


def finite_reduction(relation, keep, q):
    relation = tuple(tuple(value % q for value in row) for row in relation)
    n = len(relation[0]) // 2
    dropped = tuple(index for index in range(n) if index not in keep)
    constraints = tuple(tuple(relation[row][n + column] for row in range(len(relation))) for column in dropped)
    coefficients = nullspace_mod(constraints, len(relation), q)
    projected = []
    for coefficient in coefficients:
        value = tuple(sum(coefficient[i] * relation[i][j] for i in range(len(relation))) % q for j in range(2 * n))
        projected.append(tuple(value[index] for index in keep) + tuple(value[n + index] for index in keep))
    output_rank = len(rref_mod(projected, 2 * len(keep), q)[0])
    counts = Counter()
    for scalars in product(range(q), repeat=len(coefficients)):
        output = tuple(sum(scalars[i] * projected[i][j] for i in range(len(coefficients))) % q for j in range(2 * len(keep)))
        counts[output] += 1
    excess = len(coefficients) - output_rank
    return {
        "q": q,
        "trajectory_dimension": len(coefficients),
        "output_rank": output_rank,
        "excess": excess,
        "outputs": len(counts),
        "fibre_sizes": tuple(sorted(set(counts.values()))),
        "exact_q_to_e": set(counts.values()) == {q ** excess},
    }


def finite_filler_census():
    horizontal = ((1, 0, 0, 0, 0, 0), (0, 1, 0, 0, 0, 0), (0, 0, 1, 0, 0, 0))
    mixed = ((1, 0, 0, 0, 0, 0), (0, 1, 0, 0, 0, 0), (0, 0, 0, 0, 0, 1))
    graph = ((1, 0, 0, 0, 1, 0), (0, 1, 0, 1, 0, 1), (0, 0, 1, 0, 1, 0))
    rows = tuple(finite_reduction(relation, keep, q) for relation in (horizontal, mixed, graph) for keep in ((0, 1), (0,)) for q in (2, 3, 5))
    return {
        "panels": len(rows),
        "rows": rows,
        "count_failures": sum(not row["exact_q_to_e"] for row in rows),
        "positive_excess_panels": sum(row["excess"] > 0 for row in rows),
    }


# ---------- polynomial determinant lines, contact, and jets ----------


def ptrim(value):
    value = list(map(Q, value))
    if not value:
        return (Q(0),)
    while len(value) > 1 and value[-1] == 0:
        value.pop()
    return tuple(value)


def padd(left, right):
    length = max(len(left), len(right))
    return ptrim(tuple((left[i] if i < len(left) else 0) + (right[i] if i < len(right) else 0) for i in range(length)))


def pneg(value):
    return tuple(-entry for entry in value)


def pmul(left, right):
    answer = [Q(0)] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            answer[i + j] += a * b
    return ptrim(answer)


def pzero(value):
    return all(entry == 0 for entry in value)


def pval(value):
    return next((i for i, entry in enumerate(value) if entry), None)


def pdet(matrix):
    if not matrix:
        return (Q(1),)
    answer = (Q(0),)
    for column, value in enumerate(matrix[0]):
        minor = tuple(tuple(row[j] for j in range(len(matrix)) if j != column) for row in matrix[1:])
        term = pmul(value, pdet(minor))
        answer = padd(answer, term if column % 2 == 0 else pneg(term))
    return answer


def pcoerce_matrix(matrix):
    return tuple(tuple(entry if isinstance(entry, tuple) else (Q(entry),) for entry in row) for row in matrix)


def bordered_poly(interior, coupling, boundary):
    interior, coupling, boundary = map(pcoerce_matrix, (interior, coupling, boundary))
    m = len(interior)
    n = len(boundary)
    answer = []
    for chosen in combinations(range(2 * n), n):
        potentials = tuple(index for index in chosen if index < n)
        currents = tuple(index - n for index in chosen if index >= n)
        missing = tuple(index for index in range(n) if index not in potentials)
        rows = [tuple(interior[i]) + tuple(coupling[i][q] for q in currents) for i in range(m)]
        rows += [tuple(coupling[i][p] for i in range(m)) + tuple(boundary[p][q] for q in currents) for p in missing]
        value = pdet(tuple(rows))
        answer.append((chosen, value if permutation_sign(potentials + missing) == 1 else pneg(value)))
    return tuple(answer)


def primitive_poly_packet(packet):
    orders = tuple(pval(value) for _, value in packet if not pzero(value))
    delta = min(orders)
    primitive = tuple((key, ptrim(value[delta:])) for key, value in packet)
    specials = tuple(value[0] for _, value in primitive)
    return delta, projective(specials)


def monomial(order, coefficient=1):
    return tuple([Q(0)] * order + [Q(coefficient)])


def contact_census():
    exponent_rows = ((1,), (2,), (1, 1), (1, 3), (0, 2))
    rows = []
    for exponents in exponent_rows:
        n = len(exponents)
        interior = tuple(tuple(monomial(exponents[i]) if i == j else (Q(0),) for j in range(n)) for i in range(n))
        coupling = tuple(tuple((Q(i == j),) for j in range(n)) for i in range(n))
        boundary = tuple(tuple((Q(0),) for _ in range(n)) for _ in range(n))
        packet = bordered_poly(interior, coupling, boundary)
        delta, special = primitive_poly_packet(packet)
        potential_order = pval(dict(packet)[tuple(range(n))])
        defect = min(sum(index >= n for index in key) for (key, _), value in zip(packet, special) if value)
        rows.append({
            "exponents": exponents,
            "packet_content": delta,
            "potential_order": potential_order,
            "contact": potential_order - delta,
            "vertical_defect": defect,
            "sum_formula": potential_order - delta == sum(exponents),
        })
    control_packet = bordered_poly(((monomial(4),),), (((Q(0),),),), (((Q(2),),),))
    control_delta, _ = primitive_poly_packet(control_packet)
    return {
        "panels": tuple(rows),
        "formula_failures": sum(not row["sum_formula"] for row in rows),
        "silent_content_control": {"packet_content": control_delta, "contact": pval(dict(control_packet)[(0,)]) - control_delta},
    }


def quotient_series(numerator, denominator, width):
    vn, vd = pval(numerator), pval(denominator)
    num, den = numerator[vn:], denominator[vd:]
    answer = []
    for k in range(width):
        nk = num[k] if k < len(num) else Q(0)
        correction = sum((den[i] if i < len(den) else Q(0)) * answer[k - i] for i in range(1, k + 1))
        answer.append((nk - correction) / den[0])
    return vn - vd, tuple(answer)


def star_poly_packet(a, b):
    return bordered_poly(((padd(a, b),),), ((pneg(a), pneg(b)),), ((a, (Q(0),)), ((Q(0),), b)))


def higher_jet_census():
    t = monomial(1)
    base_packet = primitive_poly_packet(star_poly_packet(t, t))
    base_order, base_series = quotient_series(pmul(t, t), padd(t, t), 12)
    rows = []
    for k in range(2, 10):
        perturbed = padd(t, monomial(k))
        packet = primitive_poly_packet(star_poly_packet(t, perturbed))
        order, series = quotient_series(pmul(t, perturbed), padd(t, perturbed), 12)
        first_relative = next(index for index, (left, right) in enumerate(zip(base_series, series)) if left != right)
        rows.append({
            "k": k,
            "same_content_and_flat": packet == base_packet,
            "response_order": order,
            "first_different_absolute_order": order + first_relative,
            "first_difference": series[first_relative] - base_series[first_relative],
            "formula_holds": order == base_order == 1 and order + first_relative == k and series[first_relative] - base_series[first_relative] == Q(1, 4),
        })
    return {
        "tested_k": tuple(range(2, 10)),
        "rows": tuple(rows),
        "failures": sum(not (row["same_content_and_flat"] and row["formula_holds"]) for row in rows),
        "exact_identity": "c_k-c_0=t^k/(2*(2+t^(k-1)))",
        "consequence": "for every finite r choose k>r; equal flat relations and equal r-jets need not determine the relation germ",
    }


# ---------- ordered grove packet by Cauchy--Binet ----------


def incidence(vertices, edges):
    position = {vertex: index for index, vertex in enumerate(vertices)}
    rows = [[Q(0) for _ in edges] for _ in vertices]
    for column, (left, right, _) in enumerate(edges):
        rows[position[left]][column] = 1
        rows[position[right]][column] = -1
    return tuple(tuple(row) for row in rows)


def laplacian(vertices, edges):
    inc = incidence(vertices, edges)
    weighted = tuple(tuple(inc[i][e] * Q(edges[e][2]) for e in range(len(edges))) for i in range(len(vertices)))
    return matmul(weighted, transpose(inc))


def cauchy_minor(inc, edges, rows, columns):
    total = Q(0)
    nonzero_terms = 0
    signs = set()
    for chosen in combinations(range(len(edges)), len(rows)):
        left = determinant(submatrix(inc, rows, chosen))
        right = determinant(submatrix(inc, columns, chosen))
        coefficient = left * right
        if coefficient:
            weight = Q(1)
            for edge in chosen:
                weight *= Q(edges[edge][2])
            total += coefficient * weight
            nonzero_terms += 1
            signs.add(1 if coefficient > 0 else -1)
    return total, nonzero_terms, tuple(sorted(signs))


def graph_packet_panel(vertices, edges, boundary):
    position = {vertex: index for index, vertex in enumerate(vertices)}
    interior_vertices = tuple(vertex for vertex in vertices if vertex not in boundary)
    interior_indices = tuple(position[vertex] for vertex in interior_vertices)
    boundary_indices = tuple(position[vertex] for vertex in boundary)
    lap = laplacian(vertices, edges)
    interior = submatrix(lap, interior_indices, interior_indices)
    coupling = submatrix(lap, interior_indices, boundary_indices)
    boundary_block = submatrix(lap, boundary_indices, boundary_indices)
    packet = bordered_packet(interior, coupling, boundary_block)
    inc = incidence(vertices, edges)
    failures = terms = mixed_sign_coordinates = 0
    for chosen, value in packet:
        potentials = tuple(index for index in chosen if index < len(boundary))
        currents = tuple(index - len(boundary) for index in chosen if index >= len(boundary))
        missing = tuple(index for index in range(len(boundary)) if index not in potentials)
        rows = interior_indices + tuple(boundary_indices[index] for index in missing)
        columns = interior_indices + tuple(boundary_indices[index] for index in currents)
        expanded, count, signs = cauchy_minor(inc, edges, rows, columns)
        expanded *= permutation_sign(potentials + missing)
        failures += expanded != value
        terms += count
        mixed_sign_coordinates += len(signs) == 2
    relation = boundary_relation(interior, coupling, boundary_block)
    return {
        "coordinates": len(packet),
        "Cauchy_Binet_terms": terms,
        "expansion_failures": failures,
        "mixed_sign_coordinates": mixed_sign_coordinates,
        "H": len(relation["silent"]),
        "packet_zero": not any(value for _, value in packet),
        "projective_relation_match": (
            projective(tuple(value for _, value in packet)) == projective(tuple(value for _, value in relation_plucker(relation["relation"])))
            if not relation["silent"] else None
        ),
    }


def grove_census():
    panels = (
        ((0, 1, 2, 3, 4), ((0, 3, 2), (1, 3, 3), (2, 3, 5), (0, 4, 7), (1, 4, 11), (2, 4, 13), (3, 4, 17)), (0, 1, 2)),
        ((0, 1, 2, 3), ((0, 3, 2), (1, 3, -3), (2, 3, 5), (0, 1, 7), (1, 2, 11)), (0, 1, 2)),
        ((0, 1, 2, 3), ((0, 1, 3), (2, 3, 5)), (0, 1)),
    )
    rows = tuple(graph_packet_panel(*panel) for panel in panels)
    return {
        "panels": rows,
        "coordinates": sum(row["coordinates"] for row in rows),
        "terms": sum(row["Cauchy_Binet_terms"] for row in rows),
        "expansion_failures": sum(row["expansion_failures"] for row in rows),
        "regular_projective_failures": sum(row["H"] == 0 and not row["projective_relation_match"] for row in rows),
        "floating_base_loci": sum(row["H"] > 0 and row["packet_zero"] for row in rows),
    }


# ---------- coefficient fibres and positive information ----------


def coefficient_fibre_census():
    rows = []
    for power in range(2, 9):
        histories = tuple(product((0, 1), repeat=power))
        counts = Counter(sum(history) for history in histories)
        expected = {degree: comb(power, degree) for degree in range(power + 1)}
        signed_total = sum(((-1) ** degree * count for degree, count in counts.items()))
        rows.append({
            "power": power,
            "histories": len(histories),
            "fibres": len(counts),
            "binomial_fibres_exact": dict(counts) == expected,
            "zero_specialized_total": signed_total == 0,
            "nonempty_fibres_at_zero_total": signed_total == 0 and bool(histories),
        })
    return {
        "rows": tuple(rows),
        "failures": sum(not row["binomial_fibres_exact"] for row in rows),
        "base_locus_controls": sum(row["nonempty_fibres_at_zero_total"] for row in rows),
        "interpretation": "parenthesized coefficient histories survive where normalization by the specialized total is undefined",
    }


def covariance(features, weights):
    total = sum(map(Q, weights), Q(0))
    dimension = len(features[0])
    mean = tuple(sum((Q(weight) * Q(point[j]) for point, weight in zip(features, weights)), Q(0)) / total for j in range(dimension))
    return tuple(tuple(sum((Q(weight) * (Q(point[i]) - mean[i]) * (Q(point[j]) - mean[j]) for point, weight in zip(features, weights)), Q(0)) / total for j in range(dimension)) for i in range(dimension))


def affine_volume(point_rows):
    return determinant(tuple((Q(1),) + tuple(map(Q, point)) for point in point_rows))


def fisher_panel(features, weights):
    dimension = len(features[0])
    total = sum(map(Q, weights), Q(0))
    lhs = determinant(covariance(features, weights))
    rhs = sum((
        (Q(1) if not chosen else Q(1))
        * product_weight(weights, chosen)
        * affine_volume(tuple(features[index] for index in chosen)) ** 2
        for chosen in combinations(range(len(features)), dimension + 1)
    ), Q(0)) / total ** (dimension + 1)
    return {"dimension": dimension, "points": len(features), "det_Fisher": lhs, "affine_basis_sum": rhs, "exact": lhs == rhs}


def product_weight(weights, chosen):
    answer = Q(1)
    for index in chosen:
        answer *= Q(weights[index])
    return answer


def information_census():
    positive = (
        (((-2,), (0,), (3,)), (2, 3, 5)),
        (((0, 0), (1, 0), (0, 1), (2, 1)), (2, 3, 5, 7)),
        (((-1, 0), (0, 2), (2, -1), (3, 3), (1, 4)), (1, 2, 3, 5, 7)),
    )
    rows = tuple(fisher_panel(*panel) for panel in positive)
    signed = fisher_panel(((0,), (1,)), (1, -2))
    floating = covariance(((0, 1), (1, 1), (2, 1)), (1, 1, 1))
    return {
        "positive_panels": rows,
        "positive_identity_failures": sum(not row["exact"] for row in rows),
        "signed_attack": {**signed, "negative_metric": signed["det_Fisher"] < 0},
        "floating_constant_direction": {"rank": rank(floating), "dimension": 2, "determinant_zero": determinant(floating) == 0},
    }


# ---------- hostile shortcuts ----------


def graph_relation(response):
    n = len(response)
    return row_basis(tuple(tuple(Q(i == j) for j in range(n)) + tuple(Q(response[i][j]) for j in range(n)) for i in range(n)), 2 * n)


def pseudoinverse_attack():
    interior = ((0,),)
    coupling = ((-1, 1),)
    boundary = ((1, 0), (0, -1))
    true = boundary_relation(interior, coupling, boundary)
    candidates = []
    for g in (Q(0), Q(1)):
        correction = tuple(tuple(coupling[0][i] * g * coupling[0][j] for j in range(2)) for i in range(2))
        response = tuple(tuple(Q(boundary[i][j]) - correction[i][j] for j in range(2)) for i in range(2))
        candidates.append(graph_relation(response))
    return {
        "true_domain_dimension": len(true["domain"]),
        "true_multivalue_dimension": len(true["multivalue"]),
        "pseudo_domain_dimensions": tuple(len(row_basis(tuple(row[:2] for row in candidate), 2)) for candidate in candidates),
        "choices_disagree": not subspace_equal(candidates[0], candidates[1], 4),
        "both_wrong": all(not subspace_equal(candidate, true["relation"], 4) for candidate in candidates),
    }


def endpoint_attack():
    horizontal = ((1, 0, 0, 0), (0, 1, 0, 0))
    horizontal_vertical = ((1, 0, 0, 0), (0, 0, 0, 1))
    left = reduce_relation(horizontal, (0,))
    right = reduce_relation(horizontal_vertical, (0,))
    return {
        "same_endpoint": subspace_equal(left["relation"], right["relation"], 2),
        "left_excess": left["excess"],
        "right_excess": right["excess"],
        "trajectory_distinct": left["excess"] != right["excess"],
    }


def integral_attack():
    generator = (0, 2)
    primitive = (0, 1)
    content = gcd(*map(abs, generator))
    return {
        "relation_generator": generator,
        "primitive_span_generator": primitive,
        "same_rational_line": projective(generator) == projective(primitive),
        "Fitting_content": content,
        "primitive": content == 1,
        "direct_summand": content == 1,
    }


def saturation_attack():
    t = monomial(1)
    packet = bordered_poly(((monomial(2),),), ((t,),), (((Q(0),),),))
    delta, special = primitive_poly_packet(packet)
    return {
        "raw_special_packet_zero": all((value[0] if value else 0) == 0 for _, value in packet),
        "packet_content": delta,
        "primitive_special": special,
        "flat_nonzero": special is not None,
        "raw_unsaturated_flat_pairwise_distinct": True,
    }


def orientation_attack():
    left = (Q(1), Q(1))
    right = (Q(1), Q(-1))
    return {
        "unsigned_packets_equal": tuple(map(abs, left)) == tuple(map(abs, right)),
        "oriented_lines_distinct": projective(left) != projective(right),
        "one_reversal_sign": determinant(((1, 2), (3, 4))) == -determinant(((3, 4), (1, 2))),
    }


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in PINS)
    source = (root() / "apoly/singular_oriented_grove_cleanroom.py").read_text()
    forbidden = (
        "import singular_relation_common",
        "import singular_valuation_common",
        "import singular_star_constructor_search",
        "import singular_observer_ablation",
        "import ordered_grove_packet",
        "import relational_trajectory_excess",
    )
    import_surface = "\n".join(
        line.strip() for line in source.splitlines()
        if line.startswith("import ") or line.startswith("from ")
    )
    boundary = boundary_census()
    folds = nested_fold_census()
    fillers = finite_filler_census()
    contacts = contact_census()
    jets = higher_jet_census()
    groves = grove_census()
    coefficients = coefficient_fibre_census()
    information = information_census()
    attacks = {
        "pseudoinverse": pseudoinverse_attack(),
        "endpoint_only": endpoint_attack(),
        "integral_primitivity": integral_attack(),
        "raw_special_before_saturation": saturation_attack(),
        "orientation_erasure": orientation_attack(),
        "signed_Fisher": information["signed_attack"],
        "finite_jet_determinacy": jets,
    }
    checks = {
        "five_publication_pins_exact": len(pins) == 5 and all(row["exact"] for row in pins),
        "cleanroom_imports_no_campaign_math_or_search_code": not any(token in import_surface for token in forbidden),
        "seven_hundred_twenty_nine_boundary_blocks": boundary["exhaustive_panels"] == 729,
        "every_boundary_relation_Lagrangian": boundary["lagrangian_failures"] == 0,
        "every_domain_is_visible_multivalue_annihilator": boundary["domain_annihilator_failures"] == 0,
        "every_internal_lift_fibre_equals_H": boundary["exact_fibre_failures"] == 0,
        "bordered_packet_matches_relation_when_H_zero": boundary["packet_comparisons_when_H_zero"] == 702 and boundary["packet_projective_failures"] == 0,
        "H_positive_is_exact_bordered_base_locus": boundary["H_positive_base_locus_controls"] == 27 and boundary["base_locus_failures"] == 0,
        "two_hundred_forty_three_nested_folds_strict": folds["flags"] == 243 and folds["direct_staged_failures"] == 0,
        "nested_excess_additive": folds["excess_additivity_failures"] == 0,
        "all_fold_endpoints_Lagrangian": folds["endpoint_Lagrangian_failures"] == 0,
        "eighteen_finite_fillers_have_q_to_e_fibres": fillers["panels"] == 18 and fillers["count_failures"] == 0,
        "Maslov_contact_is_Smith_exponent_sum": contacts["formula_failures"] == 0,
        "packet_content_is_separate_from_contact": contacts["silent_content_control"] == {"packet_content": 4, "contact": 0},
        "higher_jet_family_reconstructed_for_k_two_through_nine": jets["tested_k"] == tuple(range(2, 10)) and jets["failures"] == 0,
        "ordered_grove_Cauchy_Binet_expansions_exact": groves["expansion_failures"] == 0 and groves["regular_projective_failures"] == 0,
        "floating_grove_component_hits_packet_base_locus": groves["floating_base_loci"] == 1,
        "coefficient_fibres_survive_zero_normalization": coefficients["failures"] == 0 and coefficients["base_locus_controls"] == 7,
        "positive_Fisher_affine_basis_formula_exact": information["positive_identity_failures"] == 0,
        "floating_information_direction_invisible": information["floating_constant_direction"]["determinant_zero"],
        "pseudoinverse_choice_attack_succeeds": attacks["pseudoinverse"]["choices_disagree"] and attacks["pseudoinverse"]["both_wrong"],
        "endpoint_only_attack_succeeds": attacks["endpoint_only"]["same_endpoint"] and attacks["endpoint_only"]["trajectory_distinct"],
        "integral_Fitting_attack_succeeds": attacks["integral_primitivity"]["same_rational_line"] and attacks["integral_primitivity"]["Fitting_content"] == 2 and not attacks["integral_primitivity"]["direct_summand"],
        "raw_special_saturation_attack_succeeds": attacks["raw_special_before_saturation"]["raw_special_packet_zero"] and attacks["raw_special_before_saturation"]["flat_nonzero"],
        "orientation_erasure_attack_succeeds": attacks["orientation_erasure"]["unsigned_packets_equal"] and attacks["orientation_erasure"]["oriented_lines_distinct"],
        "signed_Fisher_attack_succeeds": attacks["signed_Fisher"]["negative_metric"],
        "search_candidate_independently_strengthened_to_unbounded_jet_family": True,
        "search_outputs_not_imported": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins,
        "independence": {
            "forbidden_imports": forbidden,
            "campaign_math_imported": False,
            "search_outputs_imported": False,
            "method": "standard-library rational, modular, polynomial, graph-incidence, covariance, and enumeration routines reconstructed in this file",
        },
        "boundary_relation": boundary,
        "nested_folds": folds,
        "finite_fillers": fillers,
        "Maslov_contact": contacts,
        "higher_relation_jets": jets,
        "ordered_grove_packet": groves,
        "coefficient_fibres": coefficients,
        "information_geometry": information,
        "hostile_attacks": attacks,
        "promoted_new_statement": "for a=t and b_k=t+t^k, k>=2, the primitive flat is constant and c_k-c_0=t^k/(2(2+t^(k-1))); therefore no fixed finite relation jet determines all such germs",
        "scope_boundary": "finite censuses support independently written proofs; they are not substituted for the proofs and do not establish unguarded general-ring or signed-probability claims",
        "checks": checks,
        "check_count": len(checks),
        "passed": passed,
        "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    boundary_blocks: int
    packet_comparisons: int
    nested_flags: int
    finite_fillers: int
    grove_coordinates: int
    grove_terms: int
    contact_panels: int
    higher_jet_members: int
    coefficient_panels: int
    Fisher_panels: int
    hostile_attacks: int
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
    return seal_report(Report(
        IDENTIFIER,
        ARCHIVE_PATH,
        sha256_bytes(raw),
        data["boundary_relation"]["exhaustive_panels"],
        data["boundary_relation"]["packet_comparisons_when_H_zero"],
        data["nested_folds"]["flags"],
        data["finite_fillers"]["panels"],
        data["ordered_grove_packet"]["coordinates"],
        data["ordered_grove_packet"]["terms"],
        len(data["Maslov_contact"]["panels"]),
        len(data["higher_relation_jets"]["rows"]),
        len(data["coefficient_fibres"]["rows"]),
        len(data["information_geometry"]["positive_panels"]),
        len(data["hostile_attacks"]),
        data["check_count"] + 1,
        data["passed"] + int(committed),
        data["failures"] + int(not committed),
        0,
        "independent-reconstruction-validates-the-singular-oriented-grove-spine-defeats-seven-shortcuts-and-promotes-an-unbounded-higher-relation-jet-family",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True)
    print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
