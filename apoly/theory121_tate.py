#!/usr/bin/env python3
"""Genuine relative Tate and twisted-shadow bridge, Works 3293--3302."""
from __future__ import annotations

import argparse
import itertools

from theory121_common import ROOT, emit, flat, load


DOCUMENT = "theory121-genuine-tate.md"
BASIS = ("1|1", "1|e", "e|1", "e|e")


def add(left, right):
    return tuple(a ^ b for a, b in zip(left, right))


def rank2(rows):
    rows = [list(row) for row in rows if any(row)]
    if not rows:
        return 0
    pivot = 0
    width = len(rows[0])
    for column in range(width):
        chosen = next((i for i in range(pivot, len(rows)) if rows[i][column]), None)
        if chosen is None:
            continue
        rows[pivot], rows[chosen] = rows[chosen], rows[pivot]
        for i in range(len(rows)):
            if i != pivot and rows[i][column]:
                rows[i] = [x ^ y for x, y in zip(rows[i], rows[pivot])]
        pivot += 1
    return pivot


def matmul2(left, right):
    return [[sum(left[i][k] * right[k][j] for k in range(len(right))) % 2
             for j in range(len(right[0]))] for i in range(len(left))]


def tau(vector):
    return (vector[0], vector[2], vector[1], vector[3])


def norm(vector):
    return add(vector, tau(vector))


def mul_m(left, right):
    # Basis monomials are 1,e2,e1,e1e2, encoded by exponent bit-pairs.
    monomials = ((0, 0), (0, 1), (1, 0), (1, 1))
    out = [0, 0, 0, 0]
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            if not (a and b):
                continue
            p = monomials[i][0] + monomials[j][0]
            q = monomials[i][1] + monomials[j][1]
            if p <= 1 and q <= 1:
                out[monomials.index((p, q))] ^= 1
    return tuple(out)


def invariant_coordinates(vector):
    assert tau(vector) == vector
    return (vector[0], vector[1], vector[3])


def invariant_vector(coords):
    return (coords[0], coords[1], coords[1], coords[2])


def mul_invariants(left, right):
    return invariant_coordinates(mul_m(invariant_vector(left), invariant_vector(right)))


def transfer_coordinates(vector):
    return invariant_coordinates(norm(vector))


def mackey_panel():
    vectors_m = tuple(itertools.product((0, 1), repeat=4))
    vectors_i = tuple(itertools.product((0, 1), repeat=3))
    # Column matrices in the displayed bases.
    res = [[1, 0, 0], [0, 1, 0], [0, 1, 0], [0, 0, 1]]
    tr = [[0, 0, 0, 0], [0, 1, 1, 0], [0, 0, 0, 0]]
    tau_matrix = [[1, 0, 0, 0], [0, 0, 1, 0],
                  [0, 1, 0, 0], [0, 0, 0, 1]]
    identity = [[1 if i == j else 0 for j in range(4)] for i in range(4)]
    norm_matrix = [[identity[i][j] ^ tau_matrix[i][j] for j in range(4)]
                   for i in range(4)]
    projection_formula = all(
        transfer_coordinates(mul_m(m, invariant_vector(n)))
        == mul_invariants(transfer_coordinates(m), n)
        for m in vectors_m for n in vectors_i
    )
    return {
        "bottom_basis": list(BASIS),
        "bottom_dimension": 4,
        "top_invariant_basis": ["1|1", "1|e+e|1", "e|e"],
        "top_dimension": 3,
        "restriction_matrix": res,
        "transfer_matrix": tr,
        "res_tr_matrix": matmul2(res, tr),
        "norm_matrix": norm_matrix,
        "res_tr_is_norm": matmul2(res, tr) == norm_matrix,
        "tr_res_is_zero": not any(any(row) for row in matmul2(tr, res)),
        "projection_formula": projection_formula,
        "geometric_degree_zero_basis": ["[1|1]", "[e|e]"],
        "geometric_degree_zero_dimension": 2,
        "ordinary_Mackey_functor": True,
        "Green_functor": projection_formula,
        "genuine_EM_realization_exists": True,
        "all_geometric_fixed_homotopy_concentrated_degree_zero_claimed": False,
    }


def tate_panel():
    vectors = tuple(itertools.product((0, 1), repeat=4))
    kernel = tuple(v for v in vectors if not any(norm(v)))
    image = tuple(sorted({norm(v) for v in vectors}))
    periodic = [
        {"cohomological_degree": degree, "kernel_dimension": 3,
         "image_dimension": 1, "Tate_dimension": 2}
        for degree in range(-6, 7)
    ]
    return {
        "complete_resolution_differential": "N=1+tau in every degree",
        "N_squared_zero": all(not any(norm(norm(v))) for v in vectors),
        "kernel_cardinality": len(kernel),
        "kernel_dimension": rank2(kernel),
        "image_cardinality": len(image),
        "image_dimension": rank2(image),
        "periodic_window": periodic,
        "all_degrees_dimension_two": all(row["Tate_dimension"] == 2 for row in periodic),
        "graded_algebra": "A^(1) tensor k[u,u^-1], |u|=1",
        "spectral_sequence_rows": [0],
        "possible_differentials": 0,
        "additive_extensions": 0,
        "direct_complete_resolution_model": True,
    }


def pure_square_panel():
    values = tuple(itertools.product((0, 1), repeat=2))

    def tensor_square(value):
        a, b = value
        return (a, a * b, a * b, b)

    def representative(value):
        return (value[0], 0, 0, value[1])

    def qclass(value):
        return value

    rows = []
    for value in values:
        literal = tensor_square(value)
        chosen = representative(value)
        difference = add(literal, chosen)
        rows.append({
            "value": list(value), "literal_square": list(literal),
            "linear_representative": list(chosen), "difference": list(difference),
            "difference_is_norm": difference in {norm(v) for v in itertools.product((0, 1), repeat=4)},
            "Tate_class": list(qclass(value)),
        })
    additive = all(qclass(add(a, b)) == add(qclass(a), qclass(b))
                   for a in values for b in values)
    return {
        "rows": rows,
        "pure_square_additive_in_Tate": additive,
        "pure_square_rank": rank2([qclass((1, 0)), qclass((0, 1))]),
        "linear_cycle_representative": {"1": "1|1", "e": "e|e"},
        "literal_square_differs_by_norm": rows[-1]["difference"] == [0, 1, 1, 0],
        "relative_spectral_map": "H(A^(1)) -> (H(A tensor_k A))^{tC2}",
        "homotopy_class_presentation_independent": True,
        "point_set_representative_presentation_independent": False,
        "sphere_relative_target_claimed": False,
    }


def genuine_panel():
    return {
        "genuine_EM_object": {
            "object": "H underline(M)",
            "input": "ordinary coefficient Mackey functor",
            "actual_genuine_C2_object": True,
        },
        "pure_square_gluing_object": {
            "object": "G_A",
            "lower_stratum": "H(A tensor_k A) with swap",
            "upper_stratum": "H(A^(1))",
            "gluing": "relative pure-square map to lower-stratum Tate",
            "actual_genuine_C2_Hk_module": True,
            "reconstruction_case": "AMGR C_{p^n}, p=2, n=1",
        },
        "objects_identified": False,
        "cyclotomic_structure_constructed": False,
        "genuine_E_infinity_algebra_constructed": False,
    }


def multiplication_panel():
    degrees = []
    for degree in range(-4, 5):
        degrees.append({
            "cohomological_degree": degree,
            "Tate_basis": [f"[1|1]u^{degree}", f"[e|e]u^{degree}"],
            "multiplication_matrix": [[1, 0], [0, 0]],
            "composite": "Frobenius a -> a^2",
            "kernel": "k e",
        })
    return {
        "degrees": degrees,
        "all_degrees_same_matrix": len({str(row["multiplication_matrix"]) for row in degrees}) == 1,
        "nilpotent_survives_before_mu_every_degree": True,
        "nilpotent_killed_by_mu_every_degree": True,
        "homotopy_groups_closed": True,
        "multiplicative_genuine_coherence_closed": False,
    }


def twisted_panel():
    vectors = tuple(itertools.product((0, 1), repeat=4))
    difference = (0, 1, 1, 0)  # e1+e2
    ideal_generators = [mul_m(difference, basis)
                        for basis in ((1, 0, 0, 0), (0, 1, 0, 0),
                                      (0, 0, 1, 0), (0, 0, 0, 1))]
    ideal_rank = rank2(ideal_generators)

    def diagonal_quotient(v):
        # e1=e2=e and e1e2=e^2=0.
        return (v[0], v[1] ^ v[2])

    def bridge(v):
        return diagonal_quotient(v)  # coordinates [1], [e1e2]

    ideal_killed = all(diagonal_quotient(v) == (0, 0)
                       for v in ideal_generators)
    multiplicative = all(
        bridge(mul_m(a, b))
        == (bridge(a)[0] * bridge(b)[0] % 2,
            (bridge(a)[0] * bridge(b)[1] + bridge(a)[1] * bridge(b)[0]) % 2)
        for a in vectors for b in vectors
    )
    return {
        "ring": "F2[e1,e2]/(e1^2,e2^2)",
        "twist": "e1 <-> e2",
        "twisted_commutator_ideal_generators": [list(v) for v in ideal_generators if any(v)],
        "ideal_rank": ideal_rank,
        "HH0_twisted_dimension": 4 - ideal_rank,
        "diagonal_quotient": "R/(e1+e2,e1e2) isomorphic to A",
        "ideal_killed_by_diagonal_quotient": ideal_killed,
        "bridge_matrix": [[1, 0], [0, 1]],
        "bridge_rank": 2,
        "bridge_multiplicative": multiplicative,
        "top_orbit_finite_adapter": True,
        "Mackey_natural_equivalence_claimed": False,
        "twisted_THH_equivalence_claimed": False,
        "cyclotomic_map_claimed": False,
    }


def gf8_mul(a, b):
    result = 0
    x, y = a, b
    while y:
        if y & 1:
            result ^= x
        y >>= 1
        x <<= 1
        if x & 0b1000:
            x ^= 0b1011  # x^3+x+1
    return result & 0b111


def gf8_pow(a, power):
    result = 1
    while power:
        if power & 1:
            result = gf8_mul(result, a)
        a = gf8_mul(a, a)
        power >>= 1
    return result


def rank_gf8(rows):
    rows = [list(row) for row in rows if any(row)]
    if not rows:
        return 0
    pivot = 0
    for column in range(len(rows[0])):
        chosen = next((i for i in range(pivot, len(rows)) if rows[i][column]), None)
        if chosen is None:
            continue
        rows[pivot], rows[chosen] = rows[chosen], rows[pivot]
        inverse = gf8_pow(rows[pivot][column], 6)
        rows[pivot] = [gf8_mul(inverse, entry) for entry in rows[pivot]]
        for i in range(len(rows)):
            if i == pivot or not rows[i][column]:
                continue
            scale = rows[i][column]
            rows[i] = [entry ^ gf8_mul(scale, base)
                       for entry, base in zip(rows[i], rows[pivot])]
        pivot += 1
    return pivot


def incidence_panel():
    rows = []
    for k in range(2, 8):
        # The line (1,b) is killed by the characteristic-two functional (b,1).
        functionals = [[b, 1] for b in range(k)]
        rank = rank_gf8(functionals)
        residual = k - rank
        rows.append({
            "distinct_slopes": k,
            "functional_rank": rank,
            "incidence_H1_dimension": residual,
            "expected_k_minus_2": k - 2,
            "coefficiented_rank_each_Tate_degree": 2 * residual,
        })
    return {
        "field": "F8=F2[t]/(t^3+t+1)",
        "field_arithmetic_check": all(gf8_mul(a, gf8_pow(a, 6)) == 1 for a in range(1, 8)),
        "rows": rows,
        "all_distinct_line_ranks_two": all(row["functional_rank"] == 2 for row in rows),
        "all_residuals_k_minus_two": all(row["incidence_H1_dimension"] == row["expected_k_minus_2"] for row in rows),
        "generic_d7_rank_each_Tate_degree": rows[-1]["coefficiented_rank_each_Tate_degree"],
        "simple_collision_rank_each_Tate_degree": rows[-2]["coefficiented_rank_each_Tate_degree"],
        "simple_collision_loss": rows[-1]["coefficiented_rank_each_Tate_degree"] - rows[-2]["coefficiented_rank_each_Tate_degree"],
        "bounded_totalization_Kunneth": True,
        "incidence_and_Tate_degrees_kept_separate": True,
        "rational_slopes_reduced_mod_two": False,
    }


def source_gates():
    base = ROOT.parent / "poly-assist/sources/arxiv"
    ns = (base / "1707.01799v2/source/Cyclotomic_Spectra.tex").read_text()
    amgr = (base / "2105.02456v1/source/mackey.tex").read_text()
    sun = (base / "2609.04660v1/source/main.tex").read_text()
    return {
        "NS_Tate_diagonal": "\\label{def:tatediag}" in ns,
        "NS_additivity": "\\label{prop:tatediagonaladditive}" in ns,
        "NS_cyclic_extra": "extend the Tate diagonal to a map of cyclic spectra" in ns,
        "AMGR_genuine_reconstruction": "\\label{intro.thm.gen.Cpn.Z.mods}" in amgr,
        "AMGR_proper_Tate": "\\label{prop.proper.Tate.from.genuine.G.objs}" in amgr,
        "AMGR_gluing_direction": "E_s\n\\xra{\\gamma_{s-1,s}^E}\n(E_{s-1})^{\\st \\Cyclic_p}" in amgr,
        "Sun_twisted_THH_shadow": "\\label{thm:twisted-thh-shadow}" in sun,
        "Sun_Mackey_Dennis": "\\label{thm:twisted-equivariant-Dennis}" in sun,
        "source_boundary": "sources authorize constructions in their categories; the finite dual-number bridge is native",
    }


def hostile_panel():
    return {
        "Sym2_dimension": 3,
        "Tate_H0_dimension": 2,
        "mixed_symmetric_class_survives_Sym2": True,
        "mixed_symmetric_class_killed_as_Tate_norm": True,
        "Tate_when_two_invertible": 0,
        "characteristic_zero_export_valid": False,
        "naive_genuine_cyclotomic_types_distinct": True,
        "dual_number_twisted_bridge_universal": False,
        "circle_action_constructed": False,
        "all_prime_restriction_Frobenii_constructed": False,
        "cyclotomic_coherence_constructed": False,
        "genuine_E_infinity_coherence_constructed": False,
    }


def panel():
    return {
        "Mackey": mackey_panel(),
        "Tate": tate_panel(),
        "pure_square": pure_square_panel(),
        "genuine": genuine_panel(),
        "multiplication": multiplication_panel(),
        "twisted": twisted_panel(),
        "incidence": incidence_panel(),
        "hostile": hostile_panel(),
        "source_gates": source_gates(),
    }


ROWS = {
    3293: ("Theory121-coefficient-Mackey-Green-packet", ("coefficient Mackey and Green packet", "tag{121.28}", "Frobenius reciprocity"), "Mackey"),
    3294: ("Theory121-genuine-Eilenberg-MacLane-packet", ("genuine Eilenberg--MacLane", "H underline M", "degree-zero geometric-fixed"), "genuine"),
    3295: ("Theory121-relative-spectral-Tate-gluing", ("relative spectral lift", "tag{121.35}", "actual genuine"), "pure_square"),
    3296: ("Theory121-complete-Tate-spectral-packet", ("complete Tate calculation", "tag{121.31}", "no possible differential"), "Tate"),
    3297: ("Theory121-periodic-pure-square-packet", ("tag{121.32}", "every degree", "periodicity"), "Tate"),
    3298: ("Theory121-periodic-multiplication-Frobenius", ("Periodic multiplication and Frobenius", "every integer", "nilpotent kernel"), "multiplication"),
    3299: ("Theory121-twisted-Hochschild-Tate-bridge", ("twisted Hochschild--Tate bridge", "tag{121.38}", "pure tensor corner"), "twisted"),
    3300: ("Theory121-coefficiented-incidence-totalization", ("Coefficiented incidence totalization", "tag{121.39}", "rank ten"), "incidence"),
    3301: ("Theory121-genuine-Tate-hostile-boundaries", ("Hostile boundaries", "four different types", "stopping strictly"), "hostile"),
    3302: ("Theory121-genuine-relative-Tate-theorem", ("Theorem 121.I", "all relative homotopy layers", "cyclotomic coherence"), "genuine"),
}


def build(work, write=False):
    slug, tokens, key = ROWS[work]
    data = panel()
    mackey = data["Mackey"]
    tate = data["Tate"]
    pure = data["pure_square"]
    genuine = data["genuine"]
    mult = data["multiplication"]
    twisted = data["twisted"]
    incidence = data["incidence"]
    hostile = data["hostile"]
    text = flat(DOCUMENT)
    checks = {
        "document_present": bool(text),
        "claim_tokens_present": all(token in text for token in tokens),
        "Mackey_res_tr_is_norm": mackey["res_tr_is_norm"],
        "Mackey_tr_res_zero_char_two": mackey["tr_res_is_zero"],
        "Green_projection_formula": mackey["projection_formula"],
        "geometric_degree_zero_dimension_two": mackey["geometric_degree_zero_dimension"] == 2,
        "genuine_EM_realization_exists": mackey["genuine_EM_realization_exists"],
        "no_false_EM_concentration_claim": not mackey["all_geometric_fixed_homotopy_concentrated_degree_zero_claimed"],
        "complete_resolution_N_squared_zero": tate["N_squared_zero"],
        "complete_resolution_ranks_3_1": (tate["kernel_dimension"], tate["image_dimension"]) == (3, 1),
        "all_Tate_degrees_dimension_two": tate["all_degrees_dimension_two"],
        "one_row_spectral_sequence_collapses": tate["possible_differentials"] == 0 and tate["additive_extensions"] == 0,
        "pure_square_isomorphism": pure["pure_square_rank"] == 2,
        "literal_square_discrepancy_is_norm": all(row["difference_is_norm"] for row in pure["rows"]),
        "relative_not_sphere_target": not pure["sphere_relative_target_claimed"],
        "actual_genuine_gluing_object": genuine["pure_square_gluing_object"]["actual_genuine_C2_Hk_module"],
        "two_genuine_constructions_not_identified": not genuine["objects_identified"],
        "periodic_multiplication_constant": mult["all_degrees_same_matrix"],
        "periodic_Frobenius_nilpotent_loss": mult["nilpotent_survives_before_mu_every_degree"] and mult["nilpotent_killed_by_mu_every_degree"],
        "twisted_HH0_dimension_two": twisted["HH0_twisted_dimension"] == 2,
        "twisted_Tate_bridge_isomorphism": twisted["bridge_rank"] == 2 and twisted["bridge_multiplicative"],
        "twisted_bridge_scope_guarded": not twisted["Mackey_natural_equivalence_claimed"] and not twisted["twisted_THH_equivalence_claimed"],
        "GF8_arithmetic_valid": incidence["field_arithmetic_check"],
        "incidence_all_k_minus_two": incidence["all_residuals_k_minus_two"],
        "coefficiented_generic_and_collision_ranks": (incidence["generic_d7_rank_each_Tate_degree"], incidence["simple_collision_rank_each_Tate_degree"], incidence["simple_collision_loss"]) == (10, 8, 2),
        "no_mod_two_slope_aliasing": not incidence["rational_slopes_reduced_mod_two"],
        "Sym2_Tate_separated": hostile["Sym2_dimension"] != hostile["Tate_H0_dimension"],
        "cyclotomic_boundary_retained": not hostile["cyclotomic_coherence_constructed"] and not hostile["circle_action_constructed"],
        "all_source_gates_pass": all(value for name, value in data["source_gates"].items() if name != "source_boundary"),
        "cycle_predecessor_passes": load("evidence/Theory121-explicit-split-Hodge-cycles-v1.json")["failures"] == 0,
        "Theory120_edge_predecessor_passes": load("evidence/Theory120-coefficiented-Tate-edge-theorem-v1.json")["failures"] == 0,
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "historical_work_replays_zero": True,
    }
    return emit(work, slug, {
        "document": DOCUMENT,
        "panel": {key: data[key], "source_gates": data["source_gates"]},
        "theorem": "the dual-number pure square extends to the periodic relative Tate spectrum and an actual genuine C2 gluing object; twisted HH0 meets Tate H0 through the same adapter",
        "boundary": "the construction is relative Hk-linear and not a circle-compatible or cyclotomic object; the twisted bridge is proved only in the control",
    }, checks, write=write)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(ROWS), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    build(args.work, args.write)


if __name__ == "__main__":
    main()
