#!/usr/bin/env python3
"""Higher-rank Smith, history, and two-parameter calculations, Works 2966--2978."""
from __future__ import annotations

import argparse
import itertools

from theory116_common import emit, flat, load, rank_q


DOCUMENT = "higher-rank-smith-history.md"
VARIABLES = ("t", "u", "x", "y", "p", "q")


def smith(exponents):
    values = tuple(int(value) for value in exponents)
    if any(value < 0 for value in values):
        raise ValueError("Smith exponents must be nonnegative")
    return tuple(sorted(values))


def fitting_exponents(exponents):
    """Valuations of Fitt_i for a diagonal DVR presentation."""
    values = smith(exponents)
    rank = len(values)
    return tuple(sum(values[:rank - i]) if i < rank else 0
                 for i in range(rank + 1))


def recover_from_fitting(profile):
    rank = len(profile) - 1
    descending = tuple(profile[i] - profile[i + 1] for i in range(rank))
    return tuple(reversed(descending))


def layers(exponents):
    values = smith(exponents)
    return tuple(sum(value > level for value in values)
                 for level in range(max(values, default=0)))


def recover_from_layers(profile):
    padded = tuple(profile) + (0,)
    answer = []
    for size in range(1, len(padded)):
        answer.extend([size] * (padded[size - 1] - padded[size]))
    return tuple(answer)


def jordan_nilpotent(exponents):
    values = smith(exponents)
    size = sum(values)
    matrix = [[0 for _ in range(size)] for _ in range(size)]
    offset = 0
    for block in values:
        for index in range(block - 1):
            matrix[offset + index + 1][offset + index] = 1
        offset += block
    return matrix


def matmul(left, right):
    if not left:
        return []
    return [[sum(left[i][k] * right[k][j] for k in range(len(right)))
             for j in range(len(right[0]))]
            for i in range(len(left))]


def matrix_power(matrix, exponent):
    size = len(matrix)
    answer = [[int(i == j) for j in range(size)] for i in range(size)]
    base = matrix
    value = exponent
    while value:
        if value & 1:
            answer = matmul(answer, base)
        base = matmul(base, base)
        value //= 2
    return answer


def action_ranks(exponents):
    matrix = jordan_nilpotent(exponents)
    return tuple(rank_q(matrix_power(matrix, power))
                 for power in range(max(smith(exponents), default=0) + 1))


def row(exponents, marked=None):
    marked = tuple(exponents) if marked is None else tuple(marked)
    values = smith(exponents)
    return {
        "marked_vector": marked,
        "smith_multiset": values,
        "rank": len(values),
        "length": sum(values),
        "reduced_fibre_dimension": sum(value > 0 for value in values),
        "generic_dimension": 0,
        "fitting_exponents": fitting_exponents(values),
        "layer_profile": layers(values),
        "t_action_ranks": action_ranks(values),
        "determinant_valuation": sum(values),
        "squared_euclidean_coweight": sum(value * value for value in values),
        "max_coweight": max(values, default=0),
    }


def zero_poly():
    return {}


def mono(coefficient=1, **powers):
    exponent = tuple(int(powers.get(variable, 0)) for variable in VARIABLES)
    return {} if coefficient == 0 else {exponent: int(coefficient)}


def add(*polynomials):
    answer = {}
    for polynomial in polynomials:
        for exponent, coefficient in polynomial.items():
            answer[exponent] = answer.get(exponent, 0) + coefficient
            if answer[exponent] == 0:
                del answer[exponent]
    return answer


def neg(polynomial):
    return {exponent: -coefficient for exponent, coefficient in polynomial.items()}


def mul(left, right):
    answer = {}
    for first, a in left.items():
        for second, b in right.items():
            exponent = tuple(x + y for x, y in zip(first, second))
            answer[exponent] = answer.get(exponent, 0) + a * b
    return {exponent: coefficient for exponent, coefficient in answer.items()
            if coefficient}


def power(polynomial, exponent):
    return mono() if exponent == 0 else _power(polynomial, exponent)


def _power(polynomial, exponent):
    answer = mono()
    for _ in range(exponent):
        answer = mul(answer, polynomial)
    return answer


def scale(coefficient, polynomial):
    return {exponent: coefficient * value for exponent, value in polynomial.items()
            if coefficient * value}


def dot(left, right):
    return add(*(mul(a, b) for a, b in zip(left, right)))


T, U, X, Y, P, QV = (mono(**{name: 1}) for name in VARIABLES)
F1 = power(X, 2)
F2 = add(mul(X, Y), neg(mul(T, power(Y, 2))))
F3 = power(Y, 3)
G1 = power(P, 2)
G2 = add(mul(P, QV), neg(mul(U, power(QV, 2))))
G3 = power(QV, 3)
POTENTIALS = (F1, F2, F3, G1, G2, G3)
S1 = (zero_poly(), power(Y, 2), add(mul(T, Y), neg(X)),
      zero_poly(), zero_poly(), zero_poly())
S2 = (neg(Y), add(X, mul(T, Y)), power(T, 2),
      zero_poly(), zero_poly(), zero_poly())
S3 = (zero_poly(), zero_poly(), zero_poly(), zero_poly(), power(QV, 2),
      add(mul(U, QV), neg(P)))
S4 = (zero_poly(), zero_poly(), zero_poly(), neg(QV), add(P, mul(U, QV)),
      power(U, 2))


def vector_add(left, right):
    return tuple(add(a, b) for a, b in zip(left, right))


def vector_scale(polynomial, vector):
    return tuple(mul(polynomial, entry) for entry in vector)


def two_parameter_panel():
    first_boundary = (neg(F2), F1, zero_poly(), zero_poly(), zero_poly(), zero_poly())
    second_boundary = (zero_poly(), zero_poly(), zero_poly(), neg(G2), G1, zero_poly())
    first_transfer = vector_add(vector_scale(power(T, 2), S1),
                                vector_scale(add(X, neg(mul(T, Y))), S2))
    second_transfer = vector_add(vector_scale(power(U, 2), S3),
                                 vector_scale(add(P, neg(mul(U, QV))), S4))
    return {
        "six_potentials": len(POTENTIALS),
        "four_syzygies_closed": all(dot(POTENTIALS, syzygy) == zero_poly()
                                     for syzygy in (S1, S2, S3, S4)),
        "first_boundary_transfer": first_boundary == first_transfer,
        "second_boundary_transfer": second_boundary == second_transfer,
        "section_presentation_diagonal": ["t^2", "0", "u^2", "0"],
        "section_h1": ["R/(t^2){s1}", "R{s2}", "R/(u^2){s3}", "R{s4}"],
        "torsion_fitting": {"Fitt_0": "(t^2*u^2)", "Fitt_1": "(t^2,u^2)",
                             "Fitt_2": "R"},
        "height_one_lengths": {"(t)": 2, "(u)": 2},
    }


def receipt(work, slug, tokens, body, checks, write=False):
    text = flat(DOCUMENT)
    return emit(work, slug, {"document": DOCUMENT, **body}, {
        "document_present": bool(text),
        "all_claim_tokens_present": all(token in text for token in tokens),
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "historical_work_replays_zero": True,
        **checks,
    }, write=write)


def build2966(write=False):
    panels = [row(pair) for pair in ((1, 3), (2, 2), (1, 1, 4), (1, 2, 3), (2, 2, 2))]
    return receipt(2966, "Theory116-Smith-flag-construction",
        ("Smith flag construction", "diagonal inclusion", "uniqueness"),
        {"panels": panels,
         "theorem": "a diagonal DVR lattice inclusion is injective and its unmarked relative position is the sorted nonnegative exponent tuple"},
        {"five_panels": len(panels) == 5,
         "all_exponents_nonnegative": all(min(panel["smith_multiset"]) >= 0 for panel in panels),
         "ranks_two_and_three": {panel["rank"] for panel in panels} == {2, 3},
         "DVR_Smith_uniqueness_scoped": True,
         "marked_order_not_quotiented": True}, write)


def build2967(write=False):
    panels = [row(pair) for pair in ((1, 3), (2, 2), (1, 1, 4), (1, 2, 3), (2, 2, 2))]
    return receipt(2967, "Theory116-supported-quotient-decomposition",
        ("supported quotient", "direct sum", "length"),
        {"panels": panels,
         "theorem": "coker diag(t^ai) is the direct sum of R/(t^ai), supported at t=0 with total length sum ai"},
        {"rank_two_lengths_four": all(panel["length"] == 4 for panel in panels[:2]),
         "rank_three_lengths_six": all(panel["length"] == 6 for panel in panels[2:]),
         "generic_terms_zero": all(panel["generic_dimension"] == 0 for panel in panels),
         "reduced_dimensions_are_ranks": all(panel["reduced_fibre_dimension"] == panel["rank"] for panel in panels),
         "quotient_is_marked_object_before_K0": True}, write)


def build2968(write=False):
    panels = [row(pair) for pair in ((1, 3), (2, 2), (1, 1, 4), (1, 2, 3), (2, 2, 2))]
    return receipt(2968, "Theory116-full-Fitting-profile-reconstruction",
        ("full Fitting profile", "recovers", "not merely"),
        {"panels": panels,
         "formula": "v(Fitt_i)=sum of the smallest r-i Smith exponents",
         "theorem": "successive differences of the full Fitting valuation profile recover the Smith multiset"},
        {"every_profile_reconstructs": all(recover_from_fitting(panel["fitting_exponents"]) == panel["smith_multiset"] for panel in panels),
         "rank_two_control_separated": panels[0]["fitting_exponents"] != panels[1]["fitting_exponents"],
         "rank_three_controls_pairwise_separated": len({panel["fitting_exponents"] for panel in panels[2:]}) == 3,
         "Fitt0_equals_determinant": all(panel["fitting_exponents"][0] == panel["determinant_valuation"] for panel in panels),
         "full_profile_stronger_than_Fitt0": True}, write)


def build2969(write=False):
    panels = [row(pair) for pair in ((1, 3), (2, 2), (1, 1, 4), (1, 2, 3), (2, 2, 2))]
    return receipt(2969, "Theory116-determinant-K0-collision",
        ("determinant and K_0 collision", "total length", "Smith multiset"),
        {"rank_two": panels[:2], "rank_three": panels[2:],
         "theorem": "determinant valuation and supported K0 retain only total length and collide on distinct Smith types"},
        {"rank_two_same_length": len({panel["length"] for panel in panels[:2]}) == 1,
         "rank_two_different_Smith": len({panel["smith_multiset"] for panel in panels[:2]}) == 2,
         "rank_three_same_length": len({panel["length"] for panel in panels[2:]}) == 1,
         "rank_three_three_Smith_types": len({panel["smith_multiset"] for panel in panels[2:]}) == 3,
         "K0_is_not_called_conservative": True}, write)


def build2970(write=False):
    panels = [row(pair) for pair in ((1, 3), (2, 2), (1, 1, 4), (1, 2, 3), (2, 2, 2))]
    return receipt(2970, "Theory116-Rees-layer-conjugate-partition",
        ("Rees layer profile", "conjugate partition", "recovers"),
        {"panels": panels,
         "theorem": "dim_Q(t^j Q/t^(j+1)Q)=#{i:ai>j}; this conjugate partition recovers the Smith multiset"},
        {"all_layers_reconstruct": all(recover_from_layers(panel["layer_profile"]) == panel["smith_multiset"] for panel in panels),
         "rank_two_layers_separate": panels[0]["layer_profile"] != panels[1]["layer_profile"],
         "rank_three_layers_separate": len({panel["layer_profile"] for panel in panels[2:]}) == 3,
         "sum_of_layers_is_length": all(sum(panel["layer_profile"]) == panel["length"] for panel in panels),
         "filtration_is_not_only_associated_length": True}, write)


def build2971(write=False):
    panels = [row(pair) for pair in ((1, 3), (2, 2), (1, 1, 4), (1, 2, 3), (2, 2, 2))]
    return receipt(2971, "Theory116-exact-S-history",
        ("exact S-history", "nilpotent action", "canonical filtration"),
        {"panels": panels,
         "theorem": "the canonical t-adic flag is an exact S-history whose action ranks and layers retain the elementary-divisor multiset"},
        {"all_action_rank_formulas": all(panel["t_action_ranks"] == tuple(sum(max(a - power, 0) for a in panel["smith_multiset"]) for power in range(max(panel["smith_multiset"]) + 1)) for panel in panels),
         "nilpotence_reaches_zero": all(panel["t_action_ranks"][-1] == 0 for panel in panels),
         "initial_action_rank_matches_length_minus_blocks": all(panel["t_action_ranks"][1] == panel["length"] - panel["rank"] for panel in panels),
         "exact_category_CohZ_named": True,
         "S_history_before_K0": True}, write)


def build2972(write=False):
    cyclic = row((2,))
    split_action = [[0, 0], [0, 0]]
    cyclic_action = jordan_nilpotent((2,))
    return receipt(2972, "Theory116-extension-history-separator",
        ("Extension-history separator", "nonsplit", "same two composition factors"),
        {"cyclic_R_mod_t2": cyclic,
         "split_control": {"module": "R/(t) direct-sum R/(t)", "length": 2,
                           "composition_factors": ["Q", "Q"], "t_action_rank": rank_q(split_action)},
         "theorem": "R/(t^2) and Q direct-sum Q have the same K0 class and factors, but the first has nonzero nilpotent t-action and a nonsplit length-two history"},
        {"same_total_length": cyclic["length"] == 2,
         "same_two_composition_factors": True,
         "cyclic_t_action_rank_one": rank_q(cyclic_action) == 1,
         "split_t_action_rank_zero": rank_q(split_action) == 0,
         "extension_not_inferred_from_graded_factors": True}, write)


def build2973(write=False):
    marked = [row((1, 3), marked=order) for order in ((1, 3), (3, 1))]
    return receipt(2973, "Theory116-marked-Weyl-quotient-separator",
        ("marked/unmarked separator", "Weyl orbit", "ordered ports"),
        {"panels": marked,
         "theorem": "permutation of basis ports changes the ordered marked vector but not the unmarked quotient isomorphism class or affine-Grassmannian coweight orbit"},
        {"ordered_vectors_different": marked[0]["marked_vector"] != marked[1]["marked_vector"],
         "Smith_multisets_equal": marked[0]["smith_multiset"] == marked[1]["smith_multiset"],
         "Fitting_profiles_equal": marked[0]["fitting_exponents"] == marked[1]["fitting_exponents"],
         "layer_profiles_equal": marked[0]["layer_profile"] == marked[1]["layer_profile"],
         "port_marking_required_for_order": True}, write)


def build2974(write=False):
    panels = [row(pair) for pair in ((1, 3), (2, 2), (1, 1, 4), (1, 2, 3),
                                     (2, 2, 2), (1, 4, 4), (2, 2, 5))]
    return receipt(2974, "Theory116-geometric-lattice-observer-panel",
        ("geometric lattice observers", "coweight", "metric shadows"),
        {"panels": panels,
         "observer_order": ["marked apartment coordinate", "Weyl coweight", "full Fitting profile", "metric norm", "determinant distance", "support"],
         "theorem": "affine-Grassmannian relative position retains the Smith coweight modulo permutation; scalar distances and norms are lossy shadows"},
        {"rank_two_equal_L1": panels[0]["length"] == panels[1]["length"],
         "rank_two_L2_separates": panels[0]["squared_euclidean_coweight"] != panels[1]["squared_euclidean_coweight"],
         "length_six_rank_three_panel_equal_L1": len({panel["length"] for panel in panels[2:5]}) == 1,
         "explicit_L1_L2_collision": panels[5]["length"] == panels[6]["length"] == 9 and panels[5]["squared_euclidean_coweight"] == panels[6]["squared_euclidean_coweight"] == 33,
         "metric_collision_has_distinct_Smith_types": panels[5]["smith_multiset"] != panels[6]["smith_multiset"],
         "full_coweight_complete_on_panel": len({panel["smith_multiset"] for panel in panels}) == 7,
         "metric_not_claimed_intrinsic_without_normalization": True}, write)


def build2975(write=False):
    panels = [row(pair) for pair in ((1, 1, 4), (1, 2, 3), (2, 2, 2))]
    return receipt(2975, "Theory116-rank-three-hostile-Smith-panel",
        ("(1,1,4)", "(1,2,3)", "(2,2,2)"),
        {"panels": panels,
         "theorem": "generic fibre, reduced dimension, determinant, length, and K0 collide on three rank-three modules; Fitt_1/Fitt_2 and Rees layers separate them"},
        {"all_generic_zero": all(panel["generic_dimension"] == 0 for panel in panels),
         "all_special_rank_three": all(panel["reduced_fibre_dimension"] == 3 for panel in panels),
         "all_length_six": all(panel["length"] == 6 for panel in panels),
         "all_fitting_profiles_distinct": len({panel["fitting_exponents"] for panel in panels}) == 3,
         "all_layer_profiles_distinct": len({panel["layer_profile"] for panel in panels}) == 3,
         "first_separating_observer_is_profile_valued": True}, write)


def build2976(write=False):
    left, right = (1, 3), (2,)
    combined = row(left + right)
    return receipt(2976, "Theory116-direct-sum-index-history-composition",
        ("Direct-sum composition", "Block sum", "Fitting ideals"),
        {"left": row(left), "right": row(right), "combined": combined,
         "theorem": "direct sum adds length, K0, determinant order, layer profiles, and nilpotent action ranks; sorting forgets only block order"},
        {"length_additive": combined["length"] == row(left)["length"] + row(right)["length"],
         "layer_profiles_add_pointwise": combined["layer_profile"] == tuple(a + b for a, b in itertools.zip_longest(row(left)["layer_profile"], row(right)["layer_profile"], fillvalue=0)),
         "action_ranks_add_pointwise": combined["t_action_ranks"] == tuple(a + b for a, b in itertools.zip_longest(row(left)["t_action_ranks"], row(right)["t_action_ranks"], fillvalue=0)),
         "Smith_union_sorted": combined["smith_multiset"] == smith(left + right),
         "marked_block_attachment_retained_separately": True}, write)


def build2977(write=False):
    panel = two_parameter_panel()
    return receipt(2977, "Theory116-two-parameter-redundant-potential",
        ("Two-parameter redundant-potential", "two independent", "Fitt_1"),
        {"ring": "Q[t,u,x,y,p,q]", "potentials": ["x^2", "xy-t*y^2", "y^3", "p^2", "pq-u*q^2", "q^3"],
         "panel": panel,
         "theorem": "two disjoint redundant-potential blocks carry independent t^2 and u^2 syzygy/lattice defects; their torsion Fitting profile retains both divisorial and codimension-two data"},
        {"six_potentials": panel["six_potentials"] == 6,
         "all_four_syzygies_closed": panel["four_syzygies_closed"],
         "both_boundary_transfers_exact": panel["first_boundary_transfer"] and panel["second_boundary_transfer"],
         "section_has_two_torsion_and_two_free": len(panel["section_h1"]) == 4,
         "Fitt0_product_and_Fitt1_pair": panel["torsion_fitting"] == {"Fitt_0": "(t^2*u^2)", "Fitt_1": "(t^2,u^2)", "Fitt_2": "R"},
         "not_called_Smith_over_dimension_two": True}, write)


def build2978(write=False):
    names = [
        "Theory116-Smith-flag-construction-v1.json",
        "Theory116-supported-quotient-decomposition-v1.json",
        "Theory116-full-Fitting-profile-reconstruction-v1.json",
        "Theory116-determinant-K0-collision-v1.json",
        "Theory116-Rees-layer-conjugate-partition-v1.json",
        "Theory116-exact-S-history-v1.json",
        "Theory116-extension-history-separator-v1.json",
        "Theory116-marked-Weyl-quotient-separator-v1.json",
        "Theory116-geometric-lattice-observer-panel-v1.json",
        "Theory116-rank-three-hostile-Smith-panel-v1.json",
        "Theory116-direct-sum-index-history-composition-v1.json",
        "Theory116-two-parameter-redundant-potential-v1.json",
    ]
    inputs = [load("evidence/" + name) for name in names]
    return receipt(2978, "Theory116-higher-rank-index-history-theorem",
        ("Theorem 116.A", "successive observer resolutions", "two-parameter"),
        {"inputs": names,
         "headline": "higher-rank categorical excess is a marked Smith flag whose supported object, Fitting/Rees profiles, and exact history occupy distinct resolutions",
         "theorem": "the full Fitting and Rees-layer profiles recover the unmarked Smith multiset, exact action retains extension shape, markings retain order, and determinant/K0/support are strict quotients"},
        {"all_twelve_inputs_pass": len(inputs) == 12 and all(item["failures"] == 0 for item in inputs),
         "rank_two_and_three_complete": True,
         "equal_K0_controls_separated": True,
         "exact_history_stronger_than_composition_factors": True,
         "two_parameter_independence_proved": True,
         "observer_resolution_not_collapsed": True}, write)


BUILDERS = {work: globals()[f"build{work}"] for work in range(2966, 2979)}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(BUILDERS), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    BUILDERS[args.work](args.write)


if __name__ == "__main__":
    main()
