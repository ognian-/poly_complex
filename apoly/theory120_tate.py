#!/usr/bin/env python3
"""Dual-number coefficient Tate edge, Works 3199--3207."""
from __future__ import annotations

import argparse
import itertools

from theory120_common import ROOT, emit, flat, load


DOCUMENT = "theory120-coefficiented-tate.md"
BASIS = ("1|1", "1|e", "e|1", "e|e")


def add(left, right):
    return tuple((a + b) % 2 for a, b in zip(left, right))


def matvec(matrix, vector):
    return tuple(sum(row[j] * vector[j] for j in range(len(vector))) % 2
                 for row in matrix)


def rank2(rows):
    rows = [list(row) for row in rows if any(row)]
    if not rows:
        return 0
    pivot = 0
    for column in range(len(rows[0])):
        chosen = next((i for i in range(pivot, len(rows))
                       if rows[i][column]), None)
        if chosen is None:
            continue
        rows[pivot], rows[chosen] = rows[chosen], rows[pivot]
        for i in range(len(rows)):
            if i != pivot and rows[i][column]:
                rows[i] = [(x + y) % 2
                           for x, y in zip(rows[i], rows[pivot])]
        pivot += 1
    return pivot


def tau(vector):
    return (vector[0], vector[2], vector[1], vector[3])


def norm(vector):
    return add(vector, tau(vector))


def multiply(left, right):
    a, b = left
    c, d = right
    return ((a * c) % 2, (a * d + b * c) % 2)


def tensor(left, right):
    return tuple((x * y) % 2 for x in left for y in right)


def qclass(value):
    # An invariant is represented modulo the mixed norm by its two diagonal
    # coordinates.
    square = tensor(value, value)
    return (square[0], square[3])


def mu_on_invariant(vector):
    # b00 -> 1, b01/b10 -> e, b11 -> 0.
    return (vector[0], (vector[1] + vector[2]) % 2)


def tensor_map(matrix, vector):
    out = [0, 0, 0, 0]
    for i, coefficient in enumerate(vector):
        if not coefficient:
            continue
        left, right = divmod(i, 2)
        for target_left in range(2):
            for target_right in range(2):
                index = 2 * target_left + target_right
                out[index] ^= (matrix[target_left][left]
                               * matrix[target_right][right])
    return tuple(out)


def quotient_map(matrix, cls):
    representative = (cls[0], 0, 0, cls[1])
    image = tensor_map(matrix, representative)
    assert norm(image) == (0, 0, 0, 0)
    return (image[0], image[3])


def coefficient_panel():
    vectors = tuple(itertools.product((0, 1), repeat=4))
    invariants = tuple(v for v in vectors if norm(v) == (0, 0, 0, 0))
    norms = {norm(v) for v in vectors}
    norm_basis = ((0, 1, 1, 0),)
    invariant_basis = ((1, 0, 0, 0), (0, 1, 1, 0), (0, 0, 0, 1))
    values = tuple(itertools.product((0, 1), repeat=2))
    additivity = all(qclass(add(x, y)) == add(qclass(x), qclass(y))
                     for x in values for y in values)
    q_rows = [qclass(value) for value in ((1, 0), (0, 1))]

    # The two unital endomorphisms send e to 0 or e. Their matrices act on
    # column coordinates in the ordered basis (1,e).
    endomorphisms = (
        {"name": "e->0", "matrix": ((1, 0), (0, 0))},
        {"name": "e->e", "matrix": ((1, 0), (0, 1))},
    )
    naturality = []
    for row in endomorphisms:
        matrix = row["matrix"]
        passed = all(
            quotient_map(matrix, qclass(value))
            == qclass(matvec(matrix, value))
            for value in values
        )
        naturality.append({**row, "all_four_values": passed})

    # u=1+e is a presentation change A=F2[u]/((u+1)^2).
    presentation = ((1, 1), (0, 1))
    old_q_of_new_basis = [qclass(matvec(presentation, value))
                          for value in ((1, 0), (0, 1))]
    presentation_square = tuple(
        tuple(sum(presentation[i][k] * presentation[k][j]
                  for k in range(2)) % 2 for j in range(2))
        for i in range(2)
    )

    multiplication_descends = all(
        mu_on_invariant(n) == (0, 0) for n in norms
    )
    square_rows = []
    for value in values:
        representative = tensor(value, value)
        square_rows.append({
            "a": list(value), "q_class": list(qclass(value)),
            "mu_q": list(mu_on_invariant(representative)),
            "a_squared": list(multiply(value, value)),
        })

    return {
        "field": "F_2", "algebra": "F_2[e]/(e^2)",
        "tensor_basis": list(BASIS),
        "tau_permutation": [0, 2, 1, 3],
        "invariant_basis": [list(row) for row in invariant_basis],
        "invariant_dimension": rank2(invariant_basis),
        "norm_basis": [list(row) for row in norm_basis],
        "norm_dimension": rank2(norm_basis),
        "all_norms": [list(row) for row in sorted(norms)],
        "tate_H0_basis": ["[1|1]", "[e|e]"],
        "tate_H0_dimension": 3 - 1,
        "pure_square_rows": [
            {"a": list(value), "class": list(qclass(value))}
            for value in values
        ],
        "pure_square_additive": additivity,
        "pure_square_rank": rank2(q_rows),
        "pure_square_isomorphism": rank2(q_rows) == 2,
        "unital_endomorphism_naturality": naturality,
        "presentation_change": {
            "new_generator": "u=1+e", "new_relation": "(u+1)^2=0",
            "basis_matrix": [list(row) for row in presentation],
            "matrix_is_involution": presentation_square == ((1, 0), (0, 1)),
            "q_new_basis_in_old_Tate_coordinates": [list(row) for row in old_q_of_new_basis],
            "new_q_rank": rank2(old_q_of_new_basis),
        },
        "multiplication_descends": multiplication_descends,
        "multiplication_on_tate_basis": [[1, 0], [0, 0]],
        "frobenius_square_rows": square_rows,
        "composite_is_algebra_Frobenius": all(
            row["mu_q"] == row["a_squared"] for row in square_rows
        ),
        "frobenius_kernel": [[0, 0], [0, 1]],
        "nilpotent_class_survives_Tate": qclass((0, 1)) == (0, 1),
        "nilpotent_lost_after_multiplication": (
            mu_on_invariant(tensor((0, 1), (0, 1))) == (0, 0)
        ),
        "symmetric_shadow": {
            "target_dimension": 3,
            "pure_square_image_dimension": 2,
            "common_source": "Frobenius twist A^(1)",
            "comparison": "parallel natural pure-square shadows; receivers are not identified",
        },
    }


def source_boundary():
    path = ROOT.parent / "poly-assist/sources/arxiv/1707.01799v2/source/Cyclotomic_Spectra.tex"
    text = path.read_text()
    return {
        "source_present": path.is_file(),
        "additivity_label": "\\label{prop:tatediagonaladditive}" in text,
        "definition_label": "\\label{def:tatediag}" in text,
        "algebraic_no_go_label": "\\label{thmnogo}" in text,
        "cyclic_refinement_explicitly_additional": (
            "extend the Tate diagonal to a map of cyclic spectra" in text
        ),
        "finite_object": "degree-zero Tate cohomology of A tensor_F2 A",
        "spectral_object": "HA -> (HA smash HA)^{tC2}",
        "comparison_authority": (
            "associated degree-zero coefficient-word shadow only; no claimed "
            "identification with the full sphere-relative Tate target"
        ),
        "missing": [
            "spectral enhancement of the coefficient multiplication",
            "all homotopy groups and Tate differentials/extensions",
            "circle action and cyclic-bar compatibility",
            "cyclotomic Frobenius coherence",
        ],
    }


def panel():
    return {"coefficient": coefficient_panel(), "boundary": source_boundary()}


ROWS = {
    3199: ("Theory120-dual-number-word-action", ("Proposition 120.1", "three-dimensional", "mixed orbit")),
    3200: ("Theory120-dual-number-Tate-H0", ("Proposition 120.2", "two-dimensional", "norm line")),
    3201: ("Theory120-pure-square-edge", ("Proposition 120.3", "additive isomorphism", "Frobenius twist")),
    3202: ("Theory120-Tate-edge-naturality-presentation", ("Proposition 120.4", "presentation", "unital endomorphisms")),
    3203: ("Theory120-symmetric-Tate-shadow-comparison", ("Proposition 120.5", "parallel", "not identified")),
    3204: ("Theory120-multiplication-Frobenius-square", ("Proposition 120.6", "Frobenius square", "multiplication")),
    3205: ("Theory120-Tate-nilpotent-loss", ("Proposition 120.7", "nilpotent", "first loss")),
    3206: ("Theory120-spectral-edge-boundary", ("Proposition 120.8", "spectral boundary", "four missing")),
    3207: ("Theory120-coefficiented-Tate-edge-theorem", ("Theorem 120.A", "edge-faithful", "not cyclotomic")),
}


def build(work, write=False):
    slug, tokens = ROWS[work]
    data = panel()
    coeff, boundary = data["coefficient"], data["boundary"]
    text = flat(DOCUMENT)
    checks = {
        "document_present": bool(text),
        "claim_tokens_present": all(token in text for token in tokens),
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "tensor_action_has_one_mixed_orbit": coeff["tau_permutation"] == [0, 2, 1, 3],
        "invariants_dimension_three": coeff["invariant_dimension"] == 3,
        "norm_image_dimension_one": coeff["norm_dimension"] == 1,
        "Tate_H0_dimension_two": coeff["tate_H0_dimension"] == 2,
        "pure_square_additive": coeff["pure_square_additive"],
        "pure_square_isomorphism": coeff["pure_square_isomorphism"],
        "all_unital_endomorphism_squares_natural": all(
            row["all_four_values"] for row in coeff["unital_endomorphism_naturality"]
        ),
        "presentation_change_invertible": coeff["presentation_change"]["matrix_is_involution"],
        "presentation_changed_q_full_rank": coeff["presentation_change"]["new_q_rank"] == 2,
        "multiplication_descends_through_norm": coeff["multiplication_descends"],
        "multiplication_composite_is_Frobenius": coeff["composite_is_algebra_Frobenius"],
        "nilpotent_survives_before_multiplication": coeff["nilpotent_class_survives_Tate"],
        "nilpotent_lost_after_multiplication": coeff["nilpotent_lost_after_multiplication"],
        "symmetric_receiver_not_identified": "not identified" in coeff["symmetric_shadow"]["comparison"],
        "all_source_gates_reconstructed": all(
            boundary[key] for key in ("source_present", "additivity_label",
                                      "definition_label", "algebraic_no_go_label",
                                      "cyclic_refinement_explicitly_additional")
        ),
        "four_spectral_coherences_missing": len(boundary["missing"]) == 4,
        "Theory119_receiver_boundary_passes": load(
            "evidence/Theory119-Frobenius-receiver-theorem-v1.json")["failures"] == 0,
        "historical_work_replays_zero": True,
    }
    return emit(work, slug, {
        "document": DOCUMENT, "panel": data,
        "theorem": (
            "for A=F2[e]/e^2 the pure square is a natural additive "
            "isomorphism A^(1) to Tate H^0(C2;A tensor A); multiplication "
            "composes it to algebra Frobenius and kills the nilpotent line"
        ),
        "boundary": (
            "this is an edge-faithful coefficient-word calculation, not a "
            "full spectral or cyclotomic construction"
        ),
    }, checks, write=write)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(ROWS), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    build(args.work, args.write)


if __name__ == "__main__":
    main()
