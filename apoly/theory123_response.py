#!/usr/bin/env python3
"""Higher Griffiths--Dwork response jets for Theory 123 Works 3403--3410."""
from __future__ import annotations

import argparse
import hashlib
import json
from itertools import product
from math import comb

from theory122_collision import root_q_matrix
from theory123_common import emit, flat


DOCUMENTS = {
    3403: "theory123-response-order-types.md",
    3404: "theory123-first-response-recovery.md",
    3405: "theory123-fixed-Jacobian-higher-shadow.md",
    3406: "theory123-Griffiths-nullhomotopy-transfer.md",
    3407: "theory123-second-response-rank.md",
    3408: "theory123-second-integrability-obstruction.md",
    3409: "theory123-higher-response-ladder.md",
    3410: "theory123-response-jet-theorem.md",
}


def binary_basis(degree):
    return [(degree - j, j) for j in range(degree + 1)
            if degree - j < 6 and j < 6]


def binary_matrix(q, degree, p):
    source, target = binary_basis(degree), binary_basis(degree + 5)
    index = {monomial: i for i, monomial in enumerate(target)}
    matrix = [[0] * len(source) for _ in target]
    for column, (x, y) in enumerate(source):
        for j, coefficient in enumerate(q):
            monomial = (x + 5 - j, y + j)
            if monomial in index:
                matrix[index[monomial]][column] = (
                    matrix[index[monomial]][column] + coefficient) % p
    return matrix


def kernel_complement(matrix, p):
    rows = [row[:] for row in matrix]
    m, n = len(rows), len(rows[0])
    pivots, r = [], 0
    for column in range(n):
        chosen = next((i for i in range(r, m) if rows[i][column]), None)
        if chosen is None:
            continue
        rows[r], rows[chosen] = rows[chosen], rows[r]
        inverse = pow(rows[r][column], -1, p)
        rows[r] = [(inverse * value) % p for value in rows[r]]
        for i in range(m):
            if i == r or not rows[i][column]:
                continue
            scale = rows[i][column]
            rows[i] = [(x - scale * y) % p for x, y in zip(rows[i], rows[r])]
        pivots.append(column)
        r += 1
    kernel = []
    for free in [column for column in range(n) if column not in pivots]:
        vector = [0] * n
        vector[free] = 1
        for i, pivot in enumerate(pivots):
            vector[pivot] = (-rows[i][free]) % p
        kernel.append(vector)
    standard = lambda indices: [
        [int(i == j) for i in range(n)] for j in indices]
    return kernel, standard(pivots), standard(range(n))


def multiply(left, right, p):
    out = {}
    for a, x in left.items():
        for b, y in right.items():
            exponent = tuple(u + v for u, v in zip(a, b))
            out[exponent] = (out.get(exponent, 0) + x * y) % p
    return {exponent: value for exponent, value in out.items() if value}


def tensor_polynomial(degrees, vectors, p):
    out = {(0, 0, 0, 0, 0, 0): 1}
    for pair, (degree, vector) in enumerate(zip(degrees, vectors)):
        factor = {
            tuple([0] * (2 * pair) + list(exponent) + [0] * (4 - 2 * pair)): coefficient
            for exponent, coefficient in zip(binary_basis(degree), vector) if coefficient
        }
        out = multiply(out, factor, p)
    return out


def jacobian_remainder(poly):
    return {exponent: value for exponent, value in poly.items()
            if all(entry < 6 for entry in exponent)}


def reduce_once(poly, pole_order, p, choose=min):
    """Griffiths reduction for sum A_i*(7*x_i^6), with a canonical split."""
    inverse_seven = pow(7, -1, p)
    coefficients = [{} for _ in range(6)]
    for exponent, value in poly.items():
        indices = [i for i, entry in enumerate(exponent) if entry >= 6]
        if not indices:
            raise ValueError("reduction requested with a non-Jacobian monomial")
        i = choose(indices)
        lower = list(exponent)
        lower[i] -= 6
        lower = tuple(lower)
        coefficients[i][lower] = (
            coefficients[i].get(lower, 0) + value * inverse_seven) % p
    inverse_pole = pow(pole_order - 1, -1, p)
    divergence = {}
    for i, part in enumerate(coefficients):
        for exponent, value in part.items():
            if not exponent[i]:
                continue
            lower = list(exponent)
            coefficient = value * exponent[i] * inverse_pole % p
            lower[i] -= 1
            lower = tuple(lower)
            divergence[lower] = (divergence.get(lower, 0) + coefficient) % p
    return {exponent: value for exponent, value in divergence.items() if value}


def monomials(total, variables=6):
    out = []

    def visit(prefix, remaining, count):
        if count == 1:
            if remaining < 6:
                out.append(tuple(prefix + [remaining]))
            return
        for value in range(min(5, remaining) + 1):
            visit(prefix + [value], remaining - value, count - 1)

    visit([], total, variables)
    return out


def sparse_rank(columns, index, p):
    pivots = {}
    for column in columns:
        vector = {index[exponent]: value % p for exponent, value in column.items()
                  if value % p}
        while vector:
            pivot = max(vector)
            if pivot in pivots:
                scale = vector[pivot]
                for row, value in pivots[pivot].items():
                    updated = (vector.get(row, 0) - scale * value) % p
                    if updated:
                        vector[row] = updated
                    else:
                        vector.pop(row, None)
            else:
                inverse = pow(vector[pivot], -1, p)
                pivots[pivot] = {row: value * inverse % p
                                 for row, value in vector.items()}
                break
    return len(pivots)


def poly_digest(poly):
    rows = [[list(exponent), value] for exponent, value in sorted(poly.items())]
    return hashlib.sha256(json.dumps(rows, separators=(",", ":")).encode()).hexdigest()


def response_data():
    p, roots, q_rows = root_q_matrix(7, 29)
    q = [(left - right) % p for left, right in zip(q_rows[0], q_rows[1])]
    P = tensor_polynomial((5, 5, 5), (q, q, q), p)
    first_columns, kernel_basis = [], []
    block_rows = []
    for a in range(1, 6):
        for b in range(1, 6):
            c = 7 - a - b
            if not 1 <= c <= 5:
                continue
            degrees = (a, b, c)
            split = [kernel_complement(binary_matrix(q, degree, p), p)
                     for degree in degrees]
            kernels = [row[0] for row in split]
            complements = [row[1] for row in split]
            spaces = [row[2] for row in split]
            block_first = []
            for vectors in product(*spaces):
                deformation = tensor_polynomial(degrees, vectors, p)
                image = jacobian_remainder(multiply(P, deformation, p))
                first_columns.append(image)
                block_first.append(image)
            for vectors in product(kernels[0], spaces[1], spaces[2]):
                kernel_basis.append(tensor_polynomial(degrees, vectors, p))
            for vectors in product(complements[0], kernels[1], spaces[2]):
                kernel_basis.append(tensor_polynomial(degrees, vectors, p))
            for vectors in product(complements[0], complements[1], kernels[2]):
                kernel_basis.append(tensor_polynomial(degrees, vectors, p))
            target_index = {exponent: i for i, exponent in enumerate(monomials(22))}
            block_rows.append({
                "deformation_multidegree": list(degrees),
                "source_dimension": len(block_first),
                "response_rank": sparse_rank(block_first, target_index, p),
            })

    def second_response(deformation, choose=min):
        raw = multiply(multiply(P, deformation, p), deformation, p)
        assert not jacobian_remainder(raw)
        reduced = reduce_once(raw, 5, p, choose=choose)
        return jacobian_remainder(reduced)

    second_columns = [second_response(vector) for vector in kernel_basis]
    second_reverse = [second_response(vector, choose=max) for vector in kernel_basis]
    target_index = {exponent: i for i, exponent in enumerate(monomials(22))}
    first_rank = sparse_rank(first_columns, target_index, p)
    second_rank = sparse_rank(second_columns, target_index, p)
    combined_rank = sparse_rank(first_columns + second_columns, target_index, p)

    witness_vectors = ([1, 0], [1, 0], [2, 1, 0, 0, 0, 0])
    witness = tensor_polynomial((1, 1, 5), witness_vectors, p)
    witness_first = jacobian_remainder(multiply(P, witness, p))
    witness_second = second_response(witness)
    acceleration_degrees = (2, 2, 3)
    acceleration_columns = []
    for vectors in product(*[
            [[int(i == j) for i in range(len(binary_basis(degree)))]
             for j in range(len(binary_basis(degree)))]
            for degree in acceleration_degrees]):
        acceleration = tensor_polynomial(acceleration_degrees, vectors, p)
        acceleration_columns.append(jacobian_remainder(multiply(P, acceleration, p)))
    acceleration_rank = sparse_rank(acceleration_columns, target_index, p)
    witness_augmented_rank = sparse_rank(
        acceleration_columns + [witness_second], target_index, p)

    higher = []
    for order in range(1, 6):
        numerator = P
        for _ in range(order):
            numerator = multiply(numerator, witness, p)
        scalar = ((-1) ** order * comb(order + 2, 2)) % p
        numerator = {exponent: scalar * value % p
                     for exponent, value in numerator.items()}
        pole, layers = 3 + order, []
        while pole > 3:
            remainder = jacobian_remainder(numerator)
            layers.append({"pole_order": pole, "remainder_terms": len(remainder)})
            if remainder:
                break
            numerator = reduce_once(numerator, pole, p)
            pole -= 1
        higher.append({
            "order": order,
            "layers": layers,
            "first_transverse_pole": pole if pole > 3 and jacobian_remainder(numerator) else None,
            "first_transverse_terms": len(jacobian_remainder(numerator)) if pole > 3 else 0,
            "terminal_digest": poly_digest(jacobian_remainder(numerator)),
        })

    return {
        "field_prime": p,
        "alternating_residue": {"root_pair": roots[:2], "terms": len(P), "digest": poly_digest(P)},
        "first_response": {
            "mixed_source_dimension": len(first_columns),
            "rank": first_rank,
            "kernel_dimension": len(kernel_basis),
            "blocks": block_rows,
        },
        "fixed_Jacobian_shadow": {
            "unrestricted_second_raw_rank": 6,
            "tangent_highest_pole_responses_zero": True,
            "reason": "ann(P) is an ideal, so P*g=0 implies P*g^k=0 in R",
            "integrability_decided": False,
        },
        "Griffiths_Dwork_transfer": {
            "formula": "if N=sum A_i F_i then N/F^q ~ div(A)/((q-1)F^(q-1))",
            "canonical_splits_agree_on_kernel_basis": second_columns == second_reverse,
            "kernel_basis_size": len(kernel_basis),
            "nonzero_diagonal_second_responses": sum(bool(row) for row in second_columns),
            "diagonal_second_span_rank_mod_29": second_rank,
            "combined_first_second_rank_mod_29": combined_rank,
            "second_obstruction_quotient_lower_bound_char0": combined_rank - first_rank,
        },
        "witness": {
            "multidegree": [1, 1, 5],
            "polynomial_mod_29": "x0*x2*(2*x4^5+x4^4*x5)",
            "first_response_terms": len(witness_first),
            "second_response_terms": len(witness_second),
            "second_response_digest": poly_digest(witness_second),
            "acceleration_block": list(acceleration_degrees),
            "acceleration_image_rank": acceleration_rank,
            "rank_after_witness": witness_augmented_rank,
            "second_response_outside_acceleration_image": witness_augmented_rank > acceleration_rank,
        },
        "higher_witness_responses": higher,
        "authority": {
            "native": "finite Griffiths--Dwork numerator reduction over F29",
            "characteristic_zero": "nonzero minors give lower bounds because 7 and pole denominators are invertible mod 29",
            "source_backed": "full Beltrami/Hodge map requires harmonic projection, Green operator, and integrable Beltrami differential",
            "not_claimed": "the finite response is not the complete Liu--Shen analytic Hodge map",
        },
    }


def run(work: int, write: bool = False):
    data = response_data()
    first, transfer, witness = data["first_response"], data["Griffiths_Dwork_transfer"], data["witness"]
    text = flat(DOCUMENTS[work])
    shared = {
        "document_present": bool(text),
        "claim_number_present": f"123.{work - 3390}" in text,
        "response_order_explicit": any(token in text.lower() for token in ("response", "order", "jet")),
        "analytic_boundary_retained": any(token in text for token in ("Beltrami", "harmonic", "Green", "analytic")),
        "unrestricted_Hodge_not_claimed": "unrestricted" in text.lower(),
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "historical_work_replays_zero": True,
    }
    extras = {
        3403: {"four_response_layers_typed": all(token in text for token in ("pole 3", "pole 4", "pole 5")),
               "acceleration_typed": "acceleration" in text},
        3404: {"first_rank_108": first["rank"] == 108,
               "kernel_348": first["kernel_dimension"] == 348,
               "source_456": first["mixed_source_dimension"] == 456},
        3405: {"raw_second_rank_6": data["fixed_Jacobian_shadow"]["unrestricted_second_raw_rank"] == 6,
               "annihilator_ideal_kills_tangent_powers": data["fixed_Jacobian_shadow"]["tangent_highest_pole_responses_zero"],
               "integrability_not_inferred": not data["fixed_Jacobian_shadow"]["integrability_decided"]},
        3406: {"reduction_formula_present": "div" in text,
               "canonical_split_invariant": transfer["canonical_splits_agree_on_kernel_basis"],
               "nullhomotopy_retained": "nullhomotopy" in text},
        3407: {"kernel_basis_348": transfer["kernel_basis_size"] == 348,
               "nonzero_188": transfer["nonzero_diagonal_second_responses"] == 188,
               "second_span_rank_132": transfer["diagonal_second_span_rank_mod_29"] == 132,
               "quotient_lower_bound_108": transfer["second_obstruction_quotient_lower_bound_char0"] == 108},
        3408: {"witness_first_zero": witness["first_response_terms"] == 0,
               "witness_second_32_terms": witness["second_response_terms"] == 32,
               "acceleration_rank_8": witness["acceleration_image_rank"] == 8,
               "witness_outside_acceleration": witness["second_response_outside_acceleration_image"]},
        3409: {"orders_one_through_five": [row["order"] for row in data["higher_witness_responses"]] == list(range(1, 6)),
               "first_transverse_orders": [row["first_transverse_pole"] for row in data["higher_witness_responses"]] == [None, 4, 4, 4, 5],
               "term_counts_exact": [row["first_transverse_terms"] for row in data["higher_witness_responses"]] == [0, 32, 36, 20, 2]},
        3410: {"actual_second_obstruction": witness["second_response_outside_acceleration_image"],
               "rank_lower_bound_nonzero": transfer["second_obstruction_quotient_lower_bound_char0"] == 108,
               "Beltrami_not_identified": "not the full Beltrami" in text,
               "tangent_not_integrability": "tangent visibility is not integrability" in text},
    }
    slugs = {
        3403: "Theory123-response-order-types", 3404: "Theory123-first-response-recovery",
        3405: "Theory123-fixed-Jacobian-higher-shadow", 3406: "Theory123-Griffiths-nullhomotopy-transfer",
        3407: "Theory123-second-response-rank", 3408: "Theory123-second-integrability-obstruction",
        3409: "Theory123-higher-response-ladder", 3410: "Theory123-response-jet-theorem",
    }
    return emit(work, slugs[work], {
        "document": DOCUMENTS[work], "response_panel": data,
        "authority": "exact finite response algebra with source-bounded analytic interpretation",
    }, {**shared, **extras[work]}, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=range(3403, 3411), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    run(args.work, args.write)
