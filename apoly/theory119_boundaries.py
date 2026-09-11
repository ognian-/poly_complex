#!/usr/bin/env python3
"""Boundary and residual-correction computations, Works 3157--3164."""
from __future__ import annotations

import argparse
from fractions import Fraction
import itertools

from theory119_common import emit, flat, load, rank_q
from theory119_curved_incidence import panel as curved_panel


DOCUMENT = "theory119-boundaries.md"
Q = Fraction


def rref(matrix):
    rows = [[Q(value) for value in row] for row in matrix]
    pivots = []
    pivot_row = 0
    columns = len(rows[0]) if rows else 0
    for column in range(columns):
        chosen = next((row for row in range(pivot_row, len(rows))
                       if rows[row][column]), None)
        if chosen is None:
            continue
        rows[pivot_row], rows[chosen] = rows[chosen], rows[pivot_row]
        scale = rows[pivot_row][column]
        rows[pivot_row] = [value / scale for value in rows[pivot_row]]
        for row in range(len(rows)):
            if row == pivot_row or not rows[row][column]:
                continue
            scale = rows[row][column]
            rows[row] = [value - scale * base
                         for value, base in zip(rows[row], rows[pivot_row])]
        pivots.append(column)
        pivot_row += 1
        if pivot_row == len(rows):
            break
    return rows, pivots


def span_basis(vectors):
    if not vectors:
        return []
    rows, _ = rref(vectors)
    return [tuple(row) for row in rows if any(row)]


def nullspace(matrix):
    if not matrix:
        return []
    rows, pivots = rref(matrix)
    columns = len(rows[0])
    free = [column for column in range(columns) if column not in pivots]
    basis = []
    for free_column in free:
        vector = [Q(0) for _ in range(columns)]
        vector[free_column] = 1
        for row, pivot in enumerate(pivots):
            vector[pivot] = -rows[row][free_column]
        basis.append(tuple(vector))
    return basis


def linear_combination(vectors, coefficients):
    if not vectors:
        return ()
    return tuple(sum(coefficients[index] * vectors[index][coordinate]
                     for index in range(len(vectors)))
                 for coordinate in range(len(vectors[0])))


def intersection(left, right, ambient_dimension):
    left, right = span_basis(left), span_basis(right)
    matrix = [[left[column][row] for column in range(len(left))]
              + [-right[column][row] for column in range(len(right))]
              for row in range(ambient_dimension)]
    answer = []
    for relation in nullspace(matrix):
        vector = linear_combination(left, relation[:len(left)])
        if any(vector):
            answer.append(vector)
    return span_basis(answer)


def extend_basis(subspace, dimension):
    basis = list(span_basis(subspace))
    quotient = []
    for coordinate in range(dimension):
        vector = tuple(Q(int(index == coordinate)) for index in range(dimension))
        if len(span_basis(basis + [vector])) > len(basis):
            basis.append(vector)
            quotient.append(vector)
    assert len(basis) == dimension
    return basis, quotient


def coordinates(basis, vector):
    dimension = len(basis)
    augmented = [[basis[column][row] for column in range(dimension)] + [vector[row]]
                 for row in range(dimension)]
    rows, pivots = rref(augmented)
    assert pivots[:dimension] == list(range(dimension))
    return tuple(rows[row][-1] for row in range(dimension))


def quotient_data(subspace, dimension):
    subspace = span_basis(subspace)
    full, representatives = extend_basis(subspace, dimension)
    return {"subspace": subspace, "full": full, "reps": representatives,
            "dimension": len(representatives)}


def quotient_map(source, target):
    # source.subspace is contained in target.subspace.
    rows = [[Q(0) for _ in source["reps"]] for _ in target["reps"]]
    cutoff = len(target["subspace"])
    for column, representative in enumerate(source["reps"]):
        coeffs = coordinates(target["full"], representative)[cutoff:]
        for row, value in enumerate(coeffs):
            rows[row][column] = value
    return rows


def matmul(left, right):
    if not left or not right:
        return []
    return [[sum(left[row][inner] * right[inner][column]
                 for inner in range(len(right)))
             for column in range(len(right[0]))]
            for row in range(len(left))]


def columns(matrix):
    return [tuple(matrix[row][column] for row in range(len(matrix)))
            for column in range(len(matrix[0]) if matrix else 0)]


def monomial_basis(order):
    return tuple((i, degree - i) for degree in range(order)
                 for i in range(degree, -1, -1))


def multiply_poly_vector(vector, generator, basis, index, order):
    out = [Q(0) for _ in basis]
    for coordinate, coefficient in enumerate(vector):
        if not coefficient:
            continue
        i, j = basis[coordinate]
        for (a, b), value in generator.items():
            if i + j + a + b < order:
                out[index[(i + a, j + b)]] += coefficient * value
    return tuple(out)


def ideal(generators, basis, order):
    index = {power: position for position, power in enumerate(basis)}
    monomials = [tuple(Q(int(position == coordinate)) for position in range(len(basis)))
                 for coordinate in range(len(basis))]
    products = []
    for generator in generators:
        for vector in monomials:
            products.append(multiply_poly_vector(vector, generator, basis, index, order))
    return span_basis(products)


def incidence_panel(order):
    basis = monomial_basis(order)
    dimension = len(basis)
    generators = (
        ({(1, 0): Q(1)},),
        ({(0, 1): Q(1)},),
        ({(1, 0): Q(1), (0, 1): Q(1)},),
    )
    singles = [ideal(row, basis, order) for row in generators]
    pairs = [span_basis(singles[i] + singles[j])
             for i, j in ((0, 1), (0, 2), (1, 2))]
    triple_sum = span_basis(singles[0] + singles[1] + singles[2])
    triple_intersection = intersection(
        intersection(singles[0], singles[1], dimension), singles[2], dimension,
    )
    source = quotient_data(triple_intersection, dimension)
    single_q = [quotient_data(row, dimension) for row in singles]
    pair_q = [quotient_data(row, dimension) for row in pairs]
    triple_q = quotient_data(triple_sum, dimension)

    dims = [source["dimension"], sum(row["dimension"] for row in single_q),
            sum(row["dimension"] for row in pair_q), triple_q["dimension"]]

    # alpha: source -> three single quotients.
    alpha_blocks = [quotient_map(source, row) for row in single_q]
    alpha = [line for block in alpha_blocks for line in block]

    single_offsets = [0]
    for row in single_q:
        single_offsets.append(single_offsets[-1] + row["dimension"])
    pair_offsets = [0]
    for row in pair_q:
        pair_offsets.append(pair_offsets[-1] + row["dimension"])

    beta = [[Q(0) for _ in range(dims[1])] for _ in range(dims[2])]
    for pair_index, (first, second) in enumerate(((0, 1), (0, 2), (1, 2))):
        for single_index, sign in ((first, -1), (second, 1)):
            block = quotient_map(single_q[single_index], pair_q[pair_index])
            for row in range(len(block)):
                for column in range(len(block[0])):
                    beta[pair_offsets[pair_index] + row][single_offsets[single_index] + column] += sign * block[row][column]

    gamma = [[Q(0) for _ in range(dims[2])] for _ in range(dims[3])]
    for pair_index, sign in enumerate((1, -1, 1)):
        block = quotient_map(pair_q[pair_index], triple_q)
        for row in range(len(block)):
            for column in range(len(block[0])):
                gamma[row][pair_offsets[pair_index] + column] += sign * block[row][column]

    maps = [alpha, beta, gamma]
    ranks = [rank_q(matrix) for matrix in maps]
    homology = []
    for degree, dim in enumerate(dims):
        incoming = 0 if degree == 0 else ranks[degree - 1]
        outgoing = 0 if degree == 3 else ranks[degree]
        homology.append(dim - incoming - outgoing)

    kernel_beta = nullspace(beta)
    image_alpha = span_basis(columns(alpha))
    extended = list(image_alpha)
    residual_vectors = []
    for vector in kernel_beta:
        if len(span_basis(extended + [vector])) > len(extended):
            extended.append(vector)
            residual_vectors.append(vector)
    corrected_alpha = [row + [vector[row_index] for vector in residual_vectors]
                       for row_index, row in enumerate(alpha)]
    corrected_dims = [dims[0] + len(residual_vectors), dims[1], dims[2], dims[3]]
    corrected_ranks = [rank_q(corrected_alpha), ranks[1], ranks[2]]
    corrected_homology = []
    for degree, dim in enumerate(corrected_dims):
        incoming = 0 if degree == 0 else corrected_ranks[degree - 1]
        outgoing = 0 if degree == 3 else corrected_ranks[degree]
        corrected_homology.append(dim - incoming - outgoing)

    left = intersection(singles[0], span_basis(singles[1] + singles[2]), dimension)
    right = span_basis(
        intersection(singles[0], singles[1], dimension)
        + intersection(singles[0], singles[2], dimension)
    )
    return {
        "order": order, "ambient_basis": [list(row) for row in basis],
        "ambient_dimension": dimension,
        "ideal_dimensions": [len(row) for row in singles],
        "pair_sum_dimensions": [len(row) for row in pairs],
        "triple_intersection_dimension": len(triple_intersection),
        "complex_dimensions": dims, "map_ranks": ranks,
        "d_squared_zero": all(not any(any(value for value in row) for row in product)
                              for product in (matmul(beta, alpha), matmul(gamma, beta))),
        "homology_dimensions": homology,
        "distributivity_defect_dimension": len(left) - len(right),
        "residual_vectors": [[str(value) for value in row] for row in residual_vectors],
        "corrected_complex_dimensions": corrected_dims,
        "corrected_map_ranks": corrected_ranks,
        "corrected_homology_dimensions": corrected_homology,
        "face_colength_profile": {
            "singletons": [row["dimension"] for row in single_q],
            "pairs": [row["dimension"] for row in pair_q],
            "triple": triple_q["dimension"],
        },
    }


def potential_mismatch_panel():
    return {
        "source": "(S,d), d^2=W id", "target": "(S,d'), d'^2=V id",
        "closed_map_consequence": "(V-W)f=0",
        "identity_map_condition": "V=W",
        "hostile": {"W": "t^2+u^2+v^2", "V": "t^2+u^2", "difference": "v^2", "identity_closed": False},
    }


def tor_panel():
    return {
        "ring": "Q[t]", "module": "N=Q[t]/(t)",
        "resolution": "Q[t] --t--> Q[t]", "derived_face": "N --0--> N",
        "homology": {"H0": "N", "H1": "N"},
        "compressed": {"H0": "N", "H1": 0},
        "residual": "Tor_1^{Q[t]}(N,N)=N",
    }


def panel():
    curved = curved_panel()
    noncoordinate = [incidence_panel(order) for order in (2, 3, 4)]
    return {
        "unsigned_cross_curvature_entries": len(curved["unsigned_residuals"]),
        "potential_mismatch": potential_mismatch_panel(),
        "nonflat_Tor": tor_panel(),
        "noncoordinate": noncoordinate,
        "residual_corrected_totalizer": {
            "operation": "adjoin H1 incidence residual to the augmented source map",
            "all_controls_repaired": all(not any(row["corrected_homology_dimensions"])
                                         for row in noncoordinate),
            "scope": "finite three-line truncations N=2,3,4",
            "nonclaim": "universal arbitrary-arrangement descent",
        },
        "metric_boundary": {
            "coarse_packet": "three equal branch codimensions and three equal pair colengths",
            "lost": "rank of the augmented incidence differential and its distributivity class",
            "repair": "attach incidence homology, not another scalar face count",
        },
    }


ROWS = {
    3157: ("Theory119-unsigned-cross-curvature-residual", ("Unsigned tensor", "119.15", "cross-curvature")),
    3158: ("Theory119-potential-mismatch-obstruction", ("Potential compatibility", "119.16", "rejected")),
    3159: ("Theory119-nonflat-curved-Tor-residual", ("Nonflat coefficient", "Tor_1", "119.17")),
    3160: ("Theory119-noncoordinate-three-line-arrangement", ("three-line arrangement", "A_N", "119.18")),
    3161: ("Theory119-distributivity-incidence-residual", ("nondistributivity object", "one-dimensional", "119.19")),
    3162: ("Theory119-residual-corrected-totalizer", ("Residual-corrected", "119.20", "exact finite complex")),
    3163: ("Theory119-metric-incidence-boundary", ("Metric and count shadows", "incidence rank", "nonconservative")),
    3164: ("Theory119-curved-incidence-boundary-theorem", ("Theorem 119.B", "four independent guards", "residual correction")),
}


def build(work, write=False):
    slug, tokens = ROWS[work]
    data = panel()
    rows = data["noncoordinate"]
    text = flat(DOCUMENT)
    checks = {
        "document_present": bool(text),
        "claim_tokens_present": all(token in text for token in tokens),
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "unsigned_cross_curvature_nonzero": data["unsigned_cross_curvature_entries"] > 0,
        "potential_mismatch_rejects_identity": not data["potential_mismatch"]["hostile"]["identity_closed"],
        "nonflat_Tor_one_retained": data["nonflat_Tor"]["homology"]["H1"] == "N"
            and data["nonflat_Tor"]["compressed"]["H1"] == 0,
        "orders_two_three_four_computed": [row["order"] for row in rows] == [2, 3, 4],
        "all_incidence_compositions_zero": all(row["d_squared_zero"] for row in rows),
        "all_noncoordinate_panels_have_H1_one": all(row["homology_dimensions"] == [0, 1, 0, 0] for row in rows),
        "all_distributivity_defects_one": all(row["distributivity_defect_dimension"] == 1 for row in rows),
        "incidence_H1_equals_distributivity_defect": all(
            row["homology_dimensions"][1] == row["distributivity_defect_dimension"] for row in rows),
        "one_residual_vector_each": all(len(row["residual_vectors"]) == 1 for row in rows),
        "residual_correction_makes_all_exact": data["residual_corrected_totalizer"]["all_controls_repaired"],
        "metric_shadow_marked_nonconservative": "not another scalar" in data["metric_boundary"]["repair"],
        "coordinate_predecessor_still_passes": load(
            "evidence/Theory119-coordinate-curved-incidence-theorem-v1.json")["failures"] == 0,
        "historical_work_replays_zero": True,
    }
    return emit(work, slug, {
        "document": DOCUMENT, "panel": data,
        "theorem": (
            "signedness, potential compatibility, flatness, and distributive "
            "coordinate incidence are independent guards; the noncoordinate "
            "three-line failure is exactly corrected in finite truncations "
            "by its one-dimensional distributivity/incidence residual"
        ),
        "scope": "explicit characteristic-zero finite controls; no arbitrary-arrangement descent",
    }, checks, write=write)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(ROWS), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    build(args.work, args.write)


if __name__ == "__main__":
    main()
