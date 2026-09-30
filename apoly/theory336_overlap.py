"""Native coherent geometric cup gauges for integral torus homomorphisms.

The geometric primitive is a lifted AW path integral, not a fitted matrix
solution. Its binary composition identity is strict. Period normalization
retains a harmonic correction and an explicit native zero-cochain potential.
The companion proof establishes the statements beyond these execution bounds.
"""
from argparse import ArgumentParser
from copy import deepcopy
import json

import theory334_overlap as torus
import theory335_overlap as native

BASELINE = "3ce7f0e559c0edfaf59bebc8e2f060825c047b4e"
SCHEMA = "NativeCoherentTorusGaugeInput-v1"
OUTPUT_INTERFACE = "NativeCoherentTorusGauge"
MODES = ("period-normalized", "binary-composition", "triple-coherence")


def add(*vectors):
    return [sum(values) for values in zip(*vectors)]


def harmonic(model, periods):
    return [sum(p*w for p, w in zip(periods, e["winding"])) for e in model["edges"]]


def lifted_potential(model, size, reduction, point):
    """Integral potential of a closed native cochain on the entered plane lift."""
    x, y = point
    return (reduction["potential_at_vertices"][(y % size)*size+x % size]
            + reduction["periods"][0]*(x//size)
            + reduction["periods"][1]*(y//size))


def geometric_cup_primitive(model, size, geometry, a, b):
    """Compute Q^g from actual signed path integrals of V_a cup b.

    The AW initial endpoint is determined by the global quotient ordering,
    including reverse steps and seams. It is NOT always the path's start.
    """
    reduction = torus.one_reduction(model, size, size, a)
    if any(torus.differential(model, 1, b)):
        raise ValueError("closed native integral second cochain required")
    maps = geometry["matrices_F0_F1_F2"]
    pa, pb = (native.pullback(maps, 1, value) for value in (a, b))
    pulled_cup = native.pullback(maps, 2, torus.cup(model, 1, a, 1, b))
    source_cup = torus.cup(model, 1, pa, 1, pb)
    defect = native.subtract(pulled_cup, source_cup)
    values, receipts = [], []
    for receipt in geometry["edge_lifts"]:
        path = receipt["mapped_lifted_unit_path"]
        integral, steps = 0, []
        for p, q in zip(path, path[1:]):
            u, v = ((r[1] % size)*size+r[0] % size for r in (p, q))
            edge, sign = torus.oriented_edge(model, u, v)
            aw_start = p if sign == 1 else q
            potential = lifted_potential(model, size, reduction, aw_start)
            contribution = sign*potential*b[edge]
            integral += contribution
            steps.append({"lifted_step": [p, q], "target_edge": edge,
                          "orientation_sign": sign, "AW_initial_lift": aw_start,
                          "potential_a_at_AW_initial_lift": potential,
                          "signed_Va_cup_b_value": contribution})
        initial = lifted_potential(model, size, reduction, path[0])
        edge = receipt["source_edge"]
        correction = initial*pb[edge]
        values.append(integral-correction)
        receipts.append({"source_edge": edge, "signed_AW_path_terms": steps,
                         "path_integral": integral, "initial_potential": initial,
                         "initial_times_pulled_b": correction,
                         "geometric_primitive_value": integral-correction})
    if torus.differential(model, 1, values) != defect:
        raise ArithmeticError("lifted geometric cup primitive has wrong differential")
    periods = torus.periods(model, size, size, values)
    period_part = harmonic(model, periods)
    normalized = native.subtract(values, period_part)
    if (torus.differential(model, 1, normalized) != defect
            or any(torus.periods(model, size, size, normalized))):
        raise ArithmeticError("native integral zero-period normalization failed")
    return {"pullback_of_target_cup": pulled_cup, "cup_of_pullbacks": source_cup,
            "defect": defect, "geometric_primitive": values,
            "geometric_primitive_periods_kappa": periods,
            "period_harmonic_subtracted": period_part,
            "period_normalized_primitive": normalized,
            "period_normalized_primitive_periods": [0, 0],
            "lifted_potential_a_reduction": reduction,
            "edge_path_integral_receipts": receipts,
            "primitive_differential_equals_defect": True,
            "native_period_gauge": "Qg - kappa[0]*alpha - kappa[1]*beta"}


def closed_comparison(model, size, difference):
    reduction = torus.one_reduction(model, size, size, difference)
    period_part = harmonic(model, reduction["periods"])
    return {"difference": difference, "difference_periods": reduction["periods"],
            "period_harmonic": period_part,
            "zero_period_remainder": native.subtract(difference, period_part),
            "native_zero_cochain_potential": reduction["potential_at_vertices"],
            "base_vertex": 0,
            "difference_is_coboundary": not any(reduction["periods"]),
            "zero_cochain_comparison_exists_iff_zero_periods": True}


def pull_homotopy(homotopy, cochain):
    return [sum(cochain[t]*homotopy[t][e] for t in range(len(homotopy)))
            for e in range(len(homotopy[0]))]


def pair_comparison(model, size, first_geometry, second_geometry, composition, a, b):
    """Retain the strict geometric comparison and the normalized obstruction."""
    first_maps = first_geometry["matrices_F0_F1_F2"]
    second_maps = second_geometry["matrices_F0_F1_F2"]
    qa = geometric_cup_primitive(model, size, first_geometry,
                                native.pullback(second_maps, 1, a),
                                native.pullback(second_maps, 1, b))
    qb = geometric_cup_primitive(model, size, second_geometry, a, b)
    qba = geometric_cup_primitive(model, size, composition["direct_chain_map"], a, b)
    jstar = pull_homotopy(composition["homotopy_H1_C1_to_C2"], torus.cup(model, 1, a, 1, b))
    geometric_left = add(qa["geometric_primitive"], native.pullback(first_maps, 1, qb["geometric_primitive"]))
    geometric_right = add(qba["geometric_primitive"], jstar)
    if geometric_left != geometric_right:
        raise ArithmeticError("geometric binary composition is not strictly coherent")
    normalized_left = add(qa["period_normalized_primitive"],
                          native.pullback(first_maps, 1, qb["period_normalized_primitive"]))
    normalized_right = add(qba["period_normalized_primitive"], jstar)
    difference = native.subtract(normalized_left, normalized_right)
    residual = closed_comparison(model, size, difference)
    # A formula independent of the dual-tree primitive: R^0=h(k_BA-k_A)-P_A h(k_B).
    formula = native.subtract(harmonic(model, native.subtract(qba["geometric_primitive_periods_kappa"],
                                                             qa["geometric_primitive_periods_kappa"])),
                              native.pullback(first_maps, 1, qb["period_harmonic_subtracted"]))
    if formula != difference:
        raise ArithmeticError("normalized geometric gauge-change formula failed")
    kappa_transport = closed_comparison(model, size, native.subtract(
        native.pullback(first_maps, 1, qb["period_harmonic_subtracted"]),
        harmonic(model, native.transpose_apply(
            # The actual period matrix is read from the actual F1 cycle images.
            [[sum(model["edges"][e]["winding"][row]*sum(first_maps[1][e][j]*cycle[j]
                 for j in range(len(cycle))) for e in range(len(model["edges"])))
              for cycle in torus.period_chains(model, size, size)] for row in range(2)],
            qb["geometric_primitive_periods_kappa"]))))
    if (any(kappa_transport["difference_periods"])
            or residual["native_zero_cochain_potential"] != [-v for v in kappa_transport["native_zero_cochain_potential"]]):
        raise ArithmeticError("normalized binary potential is not minus native harmonic gauge transport")
    corrected_right = add(normalized_right, residual["period_harmonic"])
    if native.subtract(normalized_left, corrected_right) != torus.differential(
            model, 0, residual["native_zero_cochain_potential"]):
        raise ArithmeticError("harmonic-corrected normalized comparison has wrong native filler")
    return {"Q_first_on_second_pullbacks": qa, "Q_second": qb, "Q_product": qba,
            "chain_homotopy_cochain_Jstar_target_cup": jstar,
            "geometric_iterated_filler": geometric_left,
            "geometric_direct_corrected_filler": geometric_right,
            "geometric_difference": native.subtract(geometric_left, geometric_right),
            "strict_geometric_binary_coherence": True,
            "normalized_iterated_filler": normalized_left,
            "normalized_direct_corrected_filler": normalized_right,
            "normalized_direct_plus_harmonic_correction": corrected_right,
            "normalized_comparison": residual,
            "normalized_residual_gauge_change_formula": formula,
            "kappa_B_harmonic_pullback_native_potential": kappa_transport,
            "normalized_pair_potential_is_minus_kappa_transport_potential": True,
            "all_gauges_impossible": False}


def slim_composition(composition):
    return {key: deepcopy(composition[key]) for key in (
        "matrix_BA", "homotopy_H1_C1_to_C2", "homotopy_H0", "homotopy_H2",
        "lifted_edge_homotopy_receipts", "dH_plus_Hd_equals_difference", "strict_chain_composition")}


def fixture(mode="triple-coherence", m=4, n=4, matrix=None, second_matrix=None, third_matrix=None):
    if type(mode) is not str or mode not in MODES:
        raise ValueError("unknown literal native coherent torus-gauge mode")
    old = native.fixture("torus-map", m, n, matrix, second_matrix)
    third = native.matrix_input([[0, 1], [1, 0]] if third_matrix is None else third_matrix)
    return {"schema": SCHEMA, "baseline": BASELINE, "mode": mode,
            "receiver": OUTPUT_INTERFACE, "coefficient": "Z", "m": m, "n": n,
            "matrix": old["matrix"], "second_matrix": old["second_matrix"], "third_matrix": third,
            "source_model": old["source_model"], "target_model": old["target_model"],
            "cochain_a": old["cochain_a"], "cochain_b": old["cochain_b"],
            "orientation": old["orientation"], "ordering": old["ordering"],
            "edge_rule": old["edge_rule"], "triangle_rule": old["triangle_rule"],
            "geometric_primitive_rule": "signed-lifted-Va-cup-b-path-integral-minus-initial-Va-times-pullback-b",
            "normalization_rule": "subtract-integral-alpha-beta-period-part",
            "comparison_base_vertex": 0,
            "authority": "written lifted geometric gauge and coherence proof plus bounded exact companion",
            "automatic_promotions": 0}


def analyze(packet):
    torus.literal(packet)
    if type(packet) is not dict:
        raise ValueError("literal native coherent torus-gauge packet required")
    expected = fixture(packet.get("mode"), packet.get("m"), packet.get("n"), packet.get("matrix"),
                       packet.get("second_matrix"), packet.get("third_matrix"))
    variable = {"cochain_a", "cochain_b"}
    if set(packet) != set(expected) or any(packet[key] != value for key, value in expected.items() if key not in variable):
        raise ValueError("changed native geometry, lifts, coefficient, ordering, gauge or authority")
    packet = deepcopy(packet)
    model, size = packet["source_model"], packet["m"]
    for key in variable:
        if type(packet[key]) is not list or len(packet[key]) != len(model["edges"]):
            raise ValueError("one integral value per retained target edge required")
        for value in packet[key]:
            torus.integer(value, -64, 64)
        if any(torus.differential(model, 1, packet[key])):
            raise ValueError("entered target cochains must be closed")
    a, b = packet["cochain_a"], packet["cochain_b"]
    A, B, C = packet["matrix"], packet["second_matrix"], packet["third_matrix"]
    geometries = {key: native.chain_map(model, size, matrix) for key, matrix in (("A", A), ("B", B), ("C", C))}
    AB = native.composition_homotopy(model, size, A, B, geometries["A"], geometries["B"])
    BC = native.composition_homotopy(model, size, B, C, geometries["B"], geometries["C"])
    geometries["BA"], geometries["CB"] = AB["direct_chain_map"], BC["direct_chain_map"]
    BA_C = native.composition_homotopy(model, size, AB["matrix_BA"], C, geometries["BA"], geometries["C"])
    A_CB = native.composition_homotopy(model, size, A, BC["matrix_BA"], geometries["A"], geometries["CB"])
    geometries["CBA"] = BA_C["direct_chain_map"]
    mapsA, mapsC = (geometries[key]["matrices_F0_F1_F2"] for key in ("A", "C"))
    mul = native.matrix_product
    route_left = [[x+y for x, y in zip(row, other)] for row, other in zip(
        mul(mapsC[2], AB["homotopy_H1_C1_to_C2"]), BA_C["homotopy_H1_C1_to_C2"])]
    route_right = [[x+y for x, y in zip(row, other)] for row, other in zip(
        mul(BC["homotopy_H1_C1_to_C2"], mapsA[1]), A_CB["homotopy_H1_C1_to_C2"])]
    associator = [[x-y for x, y in zip(row, other)] for row, other in zip(route_left, route_right)]
    if any(value for row in associator for value in row):
        raise ArithmeticError("lifted native triple J coherence failed")
    binary = pair_comparison(model, size, geometries["A"], geometries["B"], AB, a, b)
    ca, cb = (native.pullback(mapsC, 1, value) for value in (a, b))
    pairs = {
        "AB_on_C_pullbacks": pair_comparison(model, size, geometries["A"], geometries["B"], AB, ca, cb),
        "BA_C": pair_comparison(model, size, geometries["BA"], geometries["C"], BA_C, a, b),
        "B_C": pair_comparison(model, size, geometries["B"], geometries["C"], BC, a, b),
        "A_CB": pair_comparison(model, size, geometries["A"], geometries["CB"], A_CB, a, b)}
    rAB, rBA_C, rBC, rA_CB = (pairs[key]["normalized_comparison"] for key in pairs)
    cocycle_left = add(rAB["difference"], rBA_C["difference"])
    cocycle_right = add(native.pullback(mapsA, 1, rBC["difference"]), rA_CB["difference"])
    if cocycle_left != cocycle_right:
        raise ArithmeticError("native normalized residual triple cocycle law failed")
    period_left = add(rAB["difference_periods"], rBA_C["difference_periods"])
    period_right = add(native.transpose_apply(A, rBC["difference_periods"]), rA_CB["difference_periods"])
    if period_left != period_right:
        raise ArithmeticError("native harmonic residual triple period law failed")
    harmonic_pullback_difference = native.subtract(native.pullback(mapsA, 1, rBC["period_harmonic"]),
                                                   harmonic(model, native.transpose_apply(A, rBC["difference_periods"])))
    harmonic_transport = closed_comparison(model, size, harmonic_pullback_difference)
    if any(harmonic_transport["difference_periods"]):
        raise ArithmeticError("harmonic pullback has nonzero claimed exact remainder")
    potential_left = add(rAB["native_zero_cochain_potential"], rBA_C["native_zero_cochain_potential"])
    potential_right = add(native.pullback(mapsA, 0, rBC["native_zero_cochain_potential"]),
                          rA_CB["native_zero_cochain_potential"], harmonic_transport["native_zero_cochain_potential"])
    if potential_left != potential_right:
        raise ArithmeticError("basepoint-normalized native zero-cochain triple coherence failed")
    target_cup = torus.cup(model, 1, a, 1, b)
    associator_cochain = pull_homotopy(associator, target_cup)
    tree = torus.two_primitive(model, binary["Q_second"]["defect"])
    tree_gauge_transition = closed_comparison(model, size,
        native.subtract(binary["Q_second"]["geometric_primitive"], tree))
    result = {"interface": OUTPUT_INTERFACE, "profile": packet["mode"],
        "native_chain_maps": geometries,
        "native_composition_homotopies": {key: slim_composition(value) for key, value in
            (("AB", AB), ("BC", BC), ("BA_C", BA_C), ("A_CB", A_CB))},
        "period_normalized_cup_primitive": geometric_cup_primitive(model, size, geometries["A"], a, b),
        "inherited_tree_to_geometric_gauge_transition_for_B": tree_gauge_transition,
        "binary_composition": binary,
        "triple_coherence": {"J_route_FC_JAB_plus_JBA_C": route_left,
            "J_route_JBC_FA_plus_JA_CB": route_right, "J_associator": associator,
            "strict_native_J_coherence": True,
            "J_associator_evaluated_on_target_cup": associator_cochain,
            "J_associator_cup_periods": torus.periods(model, size, size, associator_cochain),
            "pair_packets": pairs, "normalized_residual_cocycle_left": cocycle_left,
            "normalized_residual_cocycle_right": cocycle_right,
            "harmonic_residual_period_left": period_left, "harmonic_residual_period_right": period_right,
            "harmonic_pullback_exact_correction": harmonic_transport,
            "native_potential_coherence_left": potential_left, "native_potential_coherence_right": potential_right,
            "native_potential_coherence_residual": native.subtract(potential_left, potential_right),
            "basepoint_normalized_potential_triple_law": True},
        "geometric_profiles": {key: {"matrix": matrix, "degree": native.determinant(matrix),
            "is_covering": bool(native.determinant(matrix)),
            "sheet_count": abs(native.determinant(matrix)) if native.determinant(matrix) else 0,
            "orientation": "preserving" if native.determinant(matrix) > 0 else
                "reversing" if native.determinant(matrix) < 0 else "rank-deficient"}
            for key, matrix in (("A", A), ("B", B), ("C", C))},
        "authority": "written native lifted path-integral and planar uniqueness proof plus bounded exact companion",
        "all_arity_A_infinity_map": False, "arbitrary_triangulation_functor": False,
        "cover_transfer_or_Gysin_map": False, "generic_Cech_form_or_algebraic_cycle_adapter": False,
        "formally_verified": False, "standing_hard_gate_discharged": False, "automatic_promotions": 0}
    return {"accepted": True, "analysis": {"input": packet, "result": result},
            "standing_hard_gate_discharged": False, "automatic_promotions": 0}


receive_packet = analyze
execute = analyze


def certificate():
    modes = {mode: analyze(fixture(mode)) for mode in MODES}
    controls = []
    matrices = (
        ([[2, 1], [0, 1]], [[1, 0], [1, 1]], [[0, 1], [1, 0]]),
        ([[0, 1], [1, 0]], [[1, -1], [0, 1]], [[1, 0], [-1, 1]]),
        ([[1, 1], [0, 0]], [[0, -1], [1, 0]], [[1, 0], [0, 0]]),
        ([[0, 0], [0, 0]], [[-1, 1], [1, 1]], [[1, 1], [-1, 0]]))
    for size in range(3, 6):
        for A, B, C in matrices:
            result = analyze(fixture("triple-coherence", size, size, A, B, C))["analysis"]["result"]
            controls.append({"size": size, "matrices": [A, B, C],
                "degrees": [native.determinant(matrix) for matrix in (A, B, C)],
                "strict_geometric_binary_coherence": result["binary_composition"]["strict_geometric_binary_coherence"],
                "normalized_binary_residual_periods": result["binary_composition"]["normalized_comparison"]["difference_periods"],
                "strict_native_J_coherence": result["triple_coherence"]["strict_native_J_coherence"],
                "native_potential_triple_law": result["triple_coherence"]["basepoint_normalized_potential_triple_law"]})
    return {"schema": "Theory336NativeCoherentTorusGaugeEvidence-v1", "baseline": BASELINE,
            "modes": modes, "matrix_grid_controls": controls,
            "bounds": {"square_grid": [3, 5], "each_input_matrix_entry": [-2, 2], "target_edge_inputs": [-64, 64]},
            "proof_authority": "general written argument separate from finite execution",
            "automatic_promotions": 0}


_certificate = certificate


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--mode", choices=MODES)
    args = parser.parse_args()
    print(json.dumps(analyze(fixture(args.mode)) if args.mode else certificate(), sort_keys=True))


if __name__ == "__main__":
    main()
