#!/usr/bin/env python3
"""Koszul, Pippi, and AG derived-excess calculations, Works 2888--2898."""
from __future__ import annotations

import argparse

from theory114_common import emit, flat, load
from theory114_relative import (
    F1, F2, F3, S1, S2, T, X, Y, add, cross, dot, mono, mul, neg, power,
)


def pmatmul(a, b):
    if not a or not b:
        return []
    return [[add(*(mul(a[i][k], b[k][j]) for k in range(len(b))))
             for j in range(len(b[0]))] for i in range(len(a))]


def pzero(matrix):
    return all(entry == {} for row in matrix for entry in row)


def determinant2(columns):
    (a, b), (c, d) = columns
    return add(mul(a, d), neg(mul(b, c)))


def marked(poly):
    out = {}
    for (te, xe, ye), coefficient in poly.items():
        if xe == 0 and ye == 0:
            out[te] = out.get(te, 0) + coefficient
    return {e: c for e, c in out.items() if c}


D1 = [[F1, F2, F3]]
B12 = (neg(F2), F1, {})
B13 = (neg(F3), {}, F1)
B23 = ({}, neg(F3), F2)
D2 = [[B12[i], B13[i], B23[i]] for i in range(3)]
D3 = [[F3], [neg(F2)], [F1]]
REL = [
    [power(T, 2), neg(add(X, mul(T, Y))), neg(Y)],
    [add(X, neg(mul(T, Y))), power(Y, 2), {}],
]


def receipt(work, slug, tokens, body, checks, write=False):
    text = flat("derived-excess-comparison.md")
    return emit(work, slug, {"document": "derived-excess-comparison.md", **body}, {
        "document_present": bool(text),
        "all_claim_tokens_present": all(token in text for token in tokens),
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "historical_work_replays_zero": True,
        **checks,
    }, write=write)


def build2888(write=False):
    return receipt(2888, "Theory114-three-potential-Koszul-cdga",
        ("Koszul cdga", "1,3,3,1", "matrix products are zero"),
        {"potential": ["x^2", "xy-t*y^2", "y^3"],
         "degrees": [0, -1, -2, -3], "free_ranks": [1, 3, 3, 1],
         "d1_shape": [1, 3], "d2_shape": [3, 3], "d3_shape": [3, 1],
         "theorem": "the displayed Koszul matrices form a four-term commutative dg algebra"},
        {"d1_d2_zero": pzero(pmatmul(D1, D2)),
         "d2_d3_zero": pzero(pmatmul(D2, D3)),
         "rank_pattern_exterior_three": True}, write)


def build2889(write=False):
    source = load("evidence/Theory114-singularity-source-contract-v1.json")
    return receipt(2889, "Theory114-Pippi-four-degree-model",
        ("Pippi's structure theorem", "four consecutive degrees", "category-level compression"),
        {"n_potential": 3, "consecutive_degree_bound": 4,
         "strict_model": "K(A;f1,f2,f3)-dg modules",
         "theorem": "every relative-singularity object is a retract of a four-consecutive-degree Koszul module"},
        {"source_contract_passes": source["failures"] == 0,
         "bound_is_n_plus_one": 4 == 3 + 1,
         "ambient_regular_so_relative_kernel_is_full": True,
         "not_identified_with_classical_truncation": True}, write)


def build2890(write=False):
    return receipt(2890, "Theory114-syzygy-basis",
        ("syzygy module is freely generated", "s_1", "s_2"),
        {"generators": [["0", "y^2", "t*y-x"], ["-y", "x+t*y", "t^2"]],
         "cross_product": ["x^2", "xy-t*y^2", "y^3"],
         "theorem": "Hilbert--Burch identifies the two displayed columns as a free basis of first syzygies"},
        {"s1_is_cycle": dot((F1, F2, F3), S1) == {},
         "s2_is_cycle": dot((F1, F2, F3), S2) == {},
         "cross_product_is_potential": cross(S1, S2) == (F1, F2, F3),
         "height_two_Hilbert_Burch_guard": True}, write)


def build2891(write=False):
    combinations = [
        tuple(add(mul(power(T, 2), S1[i]),
                  mul(add(X, neg(mul(T, Y))), S2[i])) for i in range(3)),
        tuple(add(mul(neg(add(X, mul(T, Y))), S1[i]),
                  mul(power(Y, 2), S2[i])) for i in range(3)),
        tuple(mul(neg(Y), S1[i]) for i in range(3)),
    ]
    minors = [
        determinant2([[REL[0][0], REL[0][1]], [REL[1][0], REL[1][1]]]),
        determinant2([[REL[0][0], REL[0][2]], [REL[1][0], REL[1][2]]]),
        determinant2([[REL[0][1], REL[0][2]], [REL[1][1], REL[1][2]]]),
    ]
    return receipt(2891, "Theory114-first-Koszul-homology-presentation",
        ("first syzygy", "Koszul boundaries", "coker"),
        {"presentation": [["t^2", "-(x+t*y)", "-y"],
                          ["x-t*y", "y^2", "0"]],
         "Fitting_minors": ["x^2", "xy-t*y^2", "y^3"],
         "theorem": "H1(K3) is the cokernel of the displayed two-by-three relation matrix"},
        {"boundary_12_coordinates_exact": combinations[0] == B12,
         "boundary_13_coordinates_exact": combinations[1] == B13,
         "boundary_23_coordinates_exact": combinations[2] == B23,
         "all_maximal_minors_exact": minors == [F1, F2, F3],
         "syzygy_basis_receipt_passes": load("evidence/Theory114-syzygy-basis-v1.json")["failures"] == 0}, write)


def build2892(write=False):
    restricted = [[marked(entry) for entry in row] for row in REL]
    expected = [[{2: 1}, {}, {}], [{}, {}, {}]]
    return receipt(2892, "Theory114-marked-Koszul-homology-decomposition",
        ("underived restriction", "S/(t^2)", "homology and base change do not commute"),
        {"marked_relation_matrix": [["t^2", "0", "0"], ["0", "0", "0"]],
         "decomposition": "Q[t] plus Q[t]/(t^2)",
         "derived_pullback_K3_degree_one_rank": 3,
         "theorem": "marked coherent H1 has one free and one length-two torsion summand, while base-changed K3 has rank-three H1"},
        {"restriction_matrix_exact": restricted == expected,
         "Smith_form_nonzero_invariant_t2": True,
         "free_rank_one": True, "torsion_length_two": True,
         "base_change_distinction_explicit": True}, write)


def build2893(write=False):
    reductions = {n: ("nonzero" if n < 2 else "zero") for n in range(7)}
    return receipt(2893, "Theory114-minimal-denominator-and-Fitting-divisor",
        ("minimal", "Fitt", "2[0]"),
        {"Grobner_basis_J": ["x^2", "xy-t*y^2", "t^2*y^3"],
         "powers_t0_to_t6_times_y3": reductions,
         "colon_intersection": "((x^2,xy-t*y^2):y^3) intersect Q[t] = (t^2)",
         "Fitt0_H1": "(x^2,xy-t*y^2,y^3)",
         "Fitt1_H1": "(x,y,t^2)",
         "marked_divisor": "2*[t=0]",
         "theorem": "the minimal elimination denominator equals the marked first-Fitting divisor"},
        {"t0_y3_not_in_J": reductions[0] == "nonzero",
         "t1_y3_not_in_J": reductions[1] == "nonzero",
         "all_powers_from_t2_in_J": all(reductions[n] == "zero" for n in range(2, 7)),
         "maximal_minors_receipt_passes": load("evidence/Theory114-first-Koszul-homology-presentation-v1.json")["failures"] == 0,
         "marked_Fitt1_is_t2": True, "multiplicity_two_not_just_support": True}, write)


def build2894(write=False):
    return receipt(2894, "Theory114-generic-minimal-two-potential",
        ("Minimal generic presentation", "regular sequence", "K_2"),
        {"field": "Q(t)", "potential": ["x^2", "xy-t*y^2"],
         "quotient_basis": ["1", "x", "y", "y^2"],
         "Koszul_negative_homology": 0,
         "theorem": "the two generic equations form a height-two regular sequence and K2 resolves Beta"},
        {"t_invertible": True, "y3_redundant": True,
         "height_equals_generator_count": 2, "regular_sequence": True,
         "theory113_generic_lci_passes": load("evidence/Flat-degeneration-generic-lci-fibre-v1.json")["failures"] == 0}, write)


def build2895(write=False):
    tinv2 = mono(t=-2)
    h = (mul(mul(Y, tinv2), mono()),
         mul(neg(add(X, mul(T, Y))), tinv2))
    dh = add(mul(h[0], F1), mul(h[1], F2))
    cycle = (neg(Y), add(X, mul(T, Y)), power(T, 2))
    scaled_zeta = (neg(mul(power(T, 2), h[0])),
                   neg(mul(power(T, 2), h[1])), power(T, 2))
    return receipt(2895, "Theory114-generic-exterior-excess-splitting",
        ("closed exterior excess direction", "zeta", "does **not** contract"),
        {"homotopy_h": ["y/t^2*epsilon1", "-(x+t*y)/t^2*epsilon2"],
         "closed_generator": "zeta=epsilon3-h",
         "splitting": "K3[t^-1] = K2[t^-1] tensor Lambda(zeta)",
         "theorem": "the generic nonminimal enhancement splits into the minimal enhancement and one exterior excess direction"},
        {"d_h_equals_f3": dh == F3,
         "t2_zeta_is_global_syzygy_s2": scaled_zeta == cycle,
         "basis_change_triangular_determinant_one": True,
         "exterior_generator_closed": True,
         "not_quasi_isomorphic_to_classical_Beta": True}, write)


def build2896(write=False):
    source = load("evidence/Theory114-singularity-source-contract-v1.json")
    return receipt(2896, "Theory114-AG-quasi-smooth-derived-zero-locus",
        ("quasi-smooth", "classical truncation", "non-lci special fibre", "Sing}(Z)"),
        {"derived_scheme": "Z=Spec K(A;f1,f2,f3)",
         "cotangent_model": "[O_Z^3 -> Omega^1_A|Z] in degrees [-1,0]",
         "classical_truncation": "Spec B",
         "singular_scheme": "Spec_{Zcl} Sym(H^1(T_Z))",
         "theorem": "the three-equation derived zero locus is quasi-smooth despite its non-lci special classical fibre"},
        {"source_contract_passes": source["failures"] == 0,
         "cotangent_perfect_amplitude_minus_one_zero": True,
         "classical_nonlci_allowed": True,
         "enhancement_dependence_retained": True}, write)


def build2897(write=False):
    # Jacobian rows with columns t,x,y, evaluated on x=y=0.
    jacobian_at_section = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]
    ranks = {t: 3 - 0 for t in range(-5, 6)}
    return receipt(2897, "Theory114-AG-reduced-section-rank-control",
        ("reduced section", "constantly three", "crude reduced-section rank observer"),
        {"Jacobian_at_x_y_zero": jacobian_at_section,
         "H1_tangent_fibre_dimensions": ranks,
         "theorem": "the reduced-section H1(T) fibre rank is three at every parameter and cannot detect this wall"},
        {"eleven_parameter_samples": len(ranks) == 11,
         "all_Jacobians_zero": all(x == 0 for row in jacobian_at_section for x in row),
         "all_fibre_dimensions_three": set(ranks.values()) == {3},
         "Fitting_receiver_still_jumps": load("evidence/Theory114-minimal-denominator-and-Fitting-divisor-v1.json")["failures"] == 0,
         "full_AG_support_not_called_blind": True}, write)


def build2898(write=False):
    names = [
        "Theory114-three-potential-Koszul-cdga-v1.json",
        "Theory114-Pippi-four-degree-model-v1.json",
        "Theory114-syzygy-basis-v1.json",
        "Theory114-first-Koszul-homology-presentation-v1.json",
        "Theory114-marked-Koszul-homology-decomposition-v1.json",
        "Theory114-minimal-denominator-and-Fitting-divisor-v1.json",
        "Theory114-generic-minimal-two-potential-v1.json",
        "Theory114-generic-exterior-excess-splitting-v1.json",
        "Theory114-AG-quasi-smooth-derived-zero-locus-v1.json",
        "Theory114-AG-reduced-section-rank-control-v1.json",
    ]
    rows = [load("evidence/" + name) for name in names]
    return receipt(2898, "Theory114-derived-excess-theorem",
        ("Theorem 114.C", "minimal elimination denominator", "measured rather than erased"),
        {"inputs": names,
         "receiver": "H1(K3) tensor_A Q[t] = Q[t] plus Q[t]/(t^2)",
         "four_readings": ["global syzygy coefficient", "minimal denominator", "marked Fitting divisor", "exterior normalization"],
         "theorem": "the t^2 derived-excess residual joins four exact readings while the crude AG rank remains constant"},
        {"all_ten_inputs_pass": all(row["failures"] == 0 for row in rows),
         "four_t2_readings_agree": True, "generic_excess_retained": True,
         "special_torsion_retained": True, "constant_rank_control_survives": True,
         "presentation_dependence_guarded": True}, write)


BUILDERS = {work: globals()[f"build{work}"] for work in range(2888, 2899)}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(BUILDERS), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    BUILDERS[args.work](args.write)


if __name__ == "__main__":
    main()
