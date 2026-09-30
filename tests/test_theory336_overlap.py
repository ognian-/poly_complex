"""Independent native period gauges, path integrals and three-map coherence."""
from copy import deepcopy
from itertools import product
import json
import unittest

import theory334_overlap as torus
import theory335_overlap as native
import theory336_overlap as h


def independent_d(model, degree, values):
    cells = torus.cells(model)
    index = {cell: k for k, cell in enumerate(cells[degree])}
    return [sum((-1)**j*values[index[cell[:j]+cell[j+1:]]]
                for j in range(degree+2)) for cell in cells[degree+1]]


def independent_periods(model, size, values):
    index = {tuple(edge["vertices"]): k for k, edge in enumerate(model["edges"])}
    out = []
    for vertices in (list(range(size))+[0], [j*size for j in range(size)]+[0]):
        out.append(sum((1 if u < v else -1)*values[index[tuple(sorted((u, v)))]]
                       for u, v in zip(vertices, vertices[1:])))
    return out


def independent_lift_potential(model, size, a, point):
    """Integrate native a on an axis path from (0,0), without period reduction."""
    index = {tuple(edge["vertices"]): k for k, edge in enumerate(model["edges"])}
    current, value = [0, 0], 0
    for coordinate in range(2):
        while current[coordinate] != point[coordinate]:
            previous = list(current)
            current[coordinate] += 1 if current[coordinate] < point[coordinate] else -1
            u, v = ((r[1] % size)*size+r[0] % size for r in (previous, current))
            value += (1 if u < v else -1)*a[index[tuple(sorted((u, v)))]]
    return value


def independent_product_integral(model, size, path, a, b):
    index = {tuple(edge["vertices"]): k for k, edge in enumerate(model["edges"])}
    value = 0
    for p, q in zip(path, path[1:]):
        u, v = ((r[1] % size)*size+r[0] % size for r in (p, q))
        edge = index[tuple(sorted((u, v)))]
        sign = 1 if u < v else -1
        value += sign*independent_lift_potential(model, size, a, p if sign == 1 else q)*b[edge]
    return value


class NativeCoherentTorusGauge(unittest.TestCase):
    def test_default_genuine_gauge_change_and_selected_obstruction(self):
        result = h.execute(h.fixture())["analysis"]["result"]
        self.assertEqual(result["interface"], "NativeCoherentTorusGauge")
        q = result["period_normalized_cup_primitive"]
        self.assertEqual(q["geometric_primitive_periods_kappa"], [-2, 2])
        self.assertEqual(q["period_normalized_primitive_periods"], [0, 0])
        pair = result["binary_composition"]
        self.assertTrue(pair["strict_geometric_binary_coherence"])
        self.assertFalse(any(pair["geometric_difference"]))
        self.assertEqual(pair["normalized_comparison"]["difference_periods"], [-1, -1])
        self.assertFalse(pair["normalized_comparison"]["difference_is_coboundary"])
        self.assertFalse(pair["all_gauges_impossible"])
        self.assertFalse(result["all_arity_A_infinity_map"])
        self.assertFalse(result["formally_verified"])
        self.assertEqual(result["automatic_promotions"], 0)

    def test_lifted_potential_independent_axis_integration_and_deck_shifts(self):
        packet = h.fixture("period-normalized", 3, 3)
        model, a, size = packet["source_model"], packet["cochain_a"], 3
        reduction = torus.one_reduction(model, size, size, a)
        for point in product(range(-5, 6), repeat=2):
            value = h.lifted_potential(model, size, reduction, point)
            self.assertEqual(value, independent_lift_potential(model, size, a, point))
            shifted = [point[0]+2*size, point[1]-size]
            self.assertEqual(h.lifted_potential(model, size, reduction, shifted)-value,
                             2*reduction["periods"][0]-reduction["periods"][1])

    def test_actual_path_integrals_and_reverse_AW_endpoint(self):
        packet = h.fixture("period-normalized", 3, 3, [[-1, 1], [1, 0]])
        model, a, b = packet["source_model"], packet["cochain_a"], packet["cochain_b"]
        geometry = native.chain_map(model, 3, packet["matrix"])
        q = h.geometric_cup_primitive(model, 3, geometry, a, b)
        pb = native.pullback(geometry["matrices_F0_F1_F2"], 1, b)
        saw_reverse = False
        for edge, receipt in enumerate(geometry["edge_lifts"]):
            path = receipt["mapped_lifted_unit_path"]
            value = independent_product_integral(model, 3, path, a, b)
            value -= independent_lift_potential(model, 3, a, path[0])*pb[edge]
            self.assertEqual(q["geometric_primitive"][edge], value)
            for step in q["edge_path_integral_receipts"][edge]["signed_AW_path_terms"]:
                if step["orientation_sign"] == -1:
                    saw_reverse = True
                    self.assertEqual(step["AW_initial_lift"], step["lifted_step"][1])
        self.assertTrue(saw_reverse)
        self.assertEqual(independent_d(model, 1, q["geometric_primitive"]), q["defect"])
        self.assertEqual(independent_d(model, 1, q["period_normalized_primitive"]), q["defect"])
        self.assertEqual(independent_periods(model, 3, q["period_normalized_primitive"]), [0, 0])

    def test_all_81_small_matrices_binary_primitives_native_not_rank_only(self):
        packet = h.fixture("period-normalized", 3, 3)
        model, a, b = packet["source_model"], packet["cochain_a"], packet["cochain_b"]
        for entries in product(range(-1, 2), repeat=4):
            matrix = [list(entries[:2]), list(entries[2:])]
            geometry = native.chain_map(model, 3, matrix)
            q = h.geometric_cup_primitive(model, 3, geometry, a, b)
            self.assertEqual(independent_d(model, 1, q["geometric_primitive"]), q["defect"])
            self.assertEqual(independent_periods(model, 3, q["period_normalized_primitive"]), [0, 0])

    def test_native_geometric_gauge_bilinear_for_arbitrary_closed_inputs(self):
        packet = h.fixture("period-normalized", 3, 3)
        model = packet["source_model"]
        geometry = native.chain_map(model, 3, [[-2, 1], [1, 2]])
        a, b = packet["cochain_a"], packet["cochain_b"]
        f = [2*i-3*j for i, j in model["vertices_grid"]]
        x = independent_d(model, 0, f)
        q1 = h.geometric_cup_primitive(model, 3, geometry, a, b)
        q2 = h.geometric_cup_primitive(model, 3, geometry, x, b)
        qsum = h.geometric_cup_primitive(model, 3, geometry, [2*u-3*v for u, v in zip(a, x)], b)
        for key in ("geometric_primitive", "period_normalized_primitive", "geometric_primitive_periods_kappa"):
            self.assertEqual(qsum[key], [2*u-3*v for u, v in zip(q1[key], q2[key])])
        qswap = h.geometric_cup_primitive(model, 3, geometry, a, [v+w for v, w in zip(b, x)])
        q3 = h.geometric_cup_primitive(model, 3, geometry, a, x)
        self.assertEqual(qswap["geometric_primitive"], h.add(q1["geometric_primitive"], q3["geometric_primitive"]))

    def test_zero_period_gauge_unique_modulo_native_exact_change(self):
        packet = h.fixture("period-normalized", 3, 3)
        model = packet["source_model"]
        geometry = native.chain_map(model, 3, packet["matrix"])
        q = h.geometric_cup_primitive(model, 3, geometry, packet["cochain_a"], packet["cochain_b"])
        tree = torus.two_primitive(model, q["defect"])
        tree_normalized = native.subtract(tree, h.harmonic(model, independent_periods(model, 3, tree)))
        difference = native.subtract(q["period_normalized_primitive"], tree_normalized)
        reduction = torus.one_reduction(model, 3, 3, difference)
        self.assertEqual(reduction["periods"], [0, 0])
        self.assertEqual(independent_d(model, 0, reduction["potential_at_vertices"]), difference)

    def test_binary_harmonic_correction_has_actual_integral_zero_cochain(self):
        packet = h.fixture()
        model = packet["source_model"]
        pair = h.analyze(packet)["analysis"]["result"]["binary_composition"]
        comparison = pair["normalized_comparison"]
        self.assertFalse(any(independent_d(model, 1, comparison["difference"])))
        self.assertEqual(independent_periods(model, 4, comparison["difference"]), [-1, -1])
        self.assertEqual(independent_d(model, 0, comparison["native_zero_cochain_potential"]),
                         comparison["zero_period_remainder"])
        self.assertEqual(native.subtract(pair["normalized_iterated_filler"],
                                         pair["normalized_direct_plus_harmonic_correction"]),
                         independent_d(model, 0, comparison["native_zero_cochain_potential"]))

    def test_exact_a_zero_top_class_does_not_make_normalized_comparison_exact(self):
        packet = h.fixture()
        model = packet["source_model"]
        packet["cochain_a"] = independent_d(model, 0, [7*i-5*j for i, j in model["vertices_grid"]])
        packet["cochain_b"] = [edge["winding"][1] for edge in model["edges"]]
        self.assertEqual(torus.evaluate(model, torus.cup(model, 1, packet["cochain_a"], 1, packet["cochain_b"])), 0)
        result = h.analyze(packet)["analysis"]["result"]
        self.assertEqual(result["binary_composition"]["normalized_comparison"]["difference_periods"], [-28, 15])
        self.assertTrue(result["binary_composition"]["strict_geometric_binary_coherence"])

    def test_triple_J_native_matrix_and_harmonic_potential_laws(self):
        packet = h.fixture()
        result = h.analyze(packet)["analysis"]["result"]
        triple = result["triple_coherence"]
        self.assertEqual(triple["J_route_FC_JAB_plus_JBA_C"], triple["J_route_JBC_FA_plus_JA_CB"])
        self.assertFalse(any(v for row in triple["J_associator"] for v in row))
        self.assertEqual(triple["J_associator_cup_periods"], [0, 0])
        self.assertEqual(triple["normalized_residual_cocycle_left"], triple["normalized_residual_cocycle_right"])
        self.assertEqual(triple["harmonic_residual_period_left"], [7, 4])
        self.assertEqual(triple["harmonic_residual_period_left"], triple["harmonic_residual_period_right"])
        self.assertEqual(triple["native_potential_coherence_left"], triple["native_potential_coherence_right"])
        self.assertFalse(any(triple["native_potential_coherence_residual"]))
        transport = triple["harmonic_pullback_exact_correction"]
        self.assertEqual(independent_d(packet["source_model"], 0, transport["native_zero_cochain_potential"]),
                         transport["difference"])

    def test_negative_singular_constant_grid_controls(self):
        controls = (
            ([[0, 1], [1, 0]], [[1, -1], [0, 1]], [[1, 0], [-1, 1]]),
            ([[1, 1], [0, 0]], [[0, -1], [1, 0]], [[1, 0], [0, 0]]),
            ([[0, 0], [0, 0]], [[-1, 1], [1, 1]], [[1, 1], [-1, 0]]))
        for size in range(3, 6):
            for A, B, C in controls:
                result = h.analyze(h.fixture("triple-coherence", size, size, A, B, C))["analysis"]["result"]
                for key, matrix in (("A", A), ("B", B), ("C", C)):
                    profile = result["geometric_profiles"][key]
                    self.assertEqual(profile["degree"], native.determinant(matrix))
                    self.assertEqual(profile["is_covering"], bool(native.determinant(matrix)))
                self.assertTrue(result["binary_composition"]["strict_geometric_binary_coherence"])
                self.assertTrue(result["triple_coherence"]["strict_native_J_coherence"])
                self.assertFalse(any(result["triple_coherence"]["native_potential_coherence_residual"]))

    def test_derived_matrix_and_cochains_are_not_reparsed_under_input_bounds(self):
        packet = h.fixture("triple-coherence", 3, 3, [[2, 2], [-2, 2]],
                           [[2, 2], [2, -2]], [[2, -2], [-2, -2]])
        model = packet["source_model"]
        alpha, beta = ([edge["winding"][k] for edge in model["edges"]] for k in (0, 1))
        df = independent_d(model, 0, [7*i-5*j for i, j in model["vertices_grid"]])
        packet["cochain_a"] = [15*x-13*y+z for x, y, z in zip(alpha, beta, df)]
        packet["cochain_b"] = [12*x+11*y-z for x, y, z in zip(alpha, beta, df)]
        result = h.analyze(packet)["analysis"]["result"]
        self.assertTrue(any(abs(v) > 2 for row in result["native_composition_homotopies"]["BA_C"]["matrix_BA"] for v in row))
        self.assertTrue(any(abs(v) > 64 for v in result["binary_composition"]["geometric_iterated_filler"]))
        self.assertTrue(result["triple_coherence"]["strict_native_J_coherence"])

    def test_literal_guards_reject_forged_geometry_and_authority(self):
        for key, value in (("matrix", [[True, 0], [0, 1]]), ("second_matrix", [[1.0, 0], [0, 1]]),
                           ("third_matrix", [[3, 0], [0, 1]]), ("coefficient", "Q"), ("n", 3),
                           ("ordering", "local-reordering"), ("comparison_base_vertex", 1),
                           ("normalization_rule", "divide-by-degree"), ("automatic_promotions", 1)):
            packet = h.fixture()
            packet[key] = value
            with self.assertRaises(ValueError):
                h.analyze(packet)
        for mutate in (lambda p: p["source_model"]["edges"][0]["winding"].__setitem__(0, 9),
                       lambda p: p["target_model"]["triangles"][0]["ordered_lifted_grid"][0].__setitem__(0, 9),
                       lambda p: p["cochain_a"].__setitem__(0, p["cochain_a"][0]+1),
                       lambda p: p["cochain_b"].__setitem__(0, 65)):
            packet = h.fixture()
            mutate(packet)
            with self.assertRaises(ValueError):
                h.analyze(packet)

    def test_JSON_no_alias_unknown_fields_and_all_modes(self):
        for mode in h.MODES:
            packet = h.fixture(mode, 3, 3)
            frozen = deepcopy(packet)
            output = h.receive_packet(json.loads(json.dumps(packet)))
            self.assertEqual(packet, frozen)
            output["analysis"]["input"]["source_model"]["edges"][0]["winding"][0] += 99
            output["analysis"]["result"]["native_chain_maps"]["A"]["edge_lifts"][0]["source_lift"][0][0] += 99
            self.assertEqual(packet, frozen)
        packet = h.fixture()
        packet["claimed_coherence"] = True
        with self.assertRaises(ValueError):
            h.analyze(packet)

    def test_certificate_modes_and_twelve_grid_controls(self):
        certificate = h._certificate()
        self.assertEqual(set(certificate["modes"]), set(h.MODES))
        self.assertEqual(len(certificate["matrix_grid_controls"]), 12)
        self.assertEqual(certificate["automatic_promotions"], 0)
        for row in certificate["matrix_grid_controls"]:
            self.assertTrue(row["strict_geometric_binary_coherence"])
            self.assertTrue(row["strict_native_J_coherence"])
            self.assertTrue(row["native_potential_triple_law"])


if __name__ == "__main__":
    unittest.main()
