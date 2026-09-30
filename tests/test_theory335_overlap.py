"""Independent lifted geometry, cellular degrees and integer transport checks."""
from copy import deepcopy
from fractions import Fraction as Q
from itertools import product
import json
import unittest

import theory334_overlap as old
import theory335_overlap as h


def independent_d(model, degree, cochain):
    cells = old.cells(model)
    index = {cell: k for k, cell in enumerate(cells[degree])}
    if degree == 2:
        return []
    return [sum((-1)**j*cochain[index[cell[:j]+cell[j+1:]]] for j in range(degree+2))
            for cell in cells[degree+1]]


def cross(p, q, r):
    return (q[0]-p[0])*(r[1]-p[1])-(q[1]-p[1])*(r[0]-p[0])


def fan_degree(center, paths, point):
    """Independent PL local degree via oriented fan-triangle membership."""
    degree = 0
    for path in paths:
        for p, q in zip(path, path[1:]):
            orientation = cross(center, p, q)
            if not orientation:
                continue
            signs = [cross(center, p, point), cross(p, q, point), cross(q, center, point)]
            if not all(signs):
                raise ValueError("probe lies on a fan line")
            if all(v*orientation > 0 for v in signs):
                degree += 1 if orientation > 0 else -1
    return degree


class NativeIntegralTorusMaps(unittest.TestCase):
    def test_certificate_modes_and_eighteen_matrix_grid_controls(self):
        certificate = h.certificate()
        self.assertEqual(set(certificate["modes"]), set(h.MODES))
        self.assertEqual(len(certificate["bounded_matrix_grid_controls"]), 18)
        self.assertEqual(certificate["automatic_promotions"], 0)
        for row in certificate["bounded_matrix_grid_controls"]:
            self.assertTrue(row["native_chain_map_checks"])
            self.assertEqual(row["degree"], row["matrix"][0][0]*row["matrix"][1][1]
                             -row["matrix"][0][1]*row["matrix"][1][0])

    def test_default_degree_law_and_exact_residuals(self):
        result = h.analyze(h.fixture())["analysis"]["result"]
        self.assertEqual(result["geometric_map"]["degree"], 2)
        self.assertEqual(result["geometric_map"]["covering_sheet_count"], 2)
        law = result["cohomological_law_transport"]
        self.assertEqual((law["target_a_b"], law["source_a_b"]), (7, 14))
        self.assertFalse(law["strict_native_AW_cup_naturality"])
        self.assertEqual(result["class_filler_transport"]["transported_route_difference_periods"], [16, 2])
        self.assertFalse(result["class_filler_transport"]["route_difference_is_coboundary"])
        self.assertFalse(result["native_map_composition"]["strict_chain_composition"])
        comparison = result["native_map_composition"]["binary_cup_filler_comparison"]
        self.assertEqual(comparison["difference_periods"], [3, 9])
        self.assertFalse(comparison["difference_is_coboundary"])
        self.assertFalse(result["all_arity_A_infinity_map"])

    def test_all_81_small_matrices_native_chain_identities_and_degree(self):
        model = old.triangulation(3, 3)
        d1, d2 = old.boundary_matrices(model)
        for a, b, c, d in product(range(-1, 2), repeat=4):
            matrix = [[a, b], [c, d]]
            native = h.chain_map(model, 3, matrix)
            f0, f1, f2 = native["matrices_F0_F1_F2"]
            # Evaluate every boundary column directly, without the receiver's matrix_product.
            for e in range(len(model["edges"])):
                for v in range(len(model["vertices_grid"])):
                    self.assertEqual(sum(d1[v][k]*f1[k][e] for k in range(len(d2))),
                                     sum(f0[v][k]*d1[k][e] for k in range(len(d1))))
            for t in range(len(model["triangles"])):
                for e in range(len(model["edges"])):
                    self.assertEqual(sum(d2[e][k]*f2[k][t] for k in range(len(model["triangles"]))),
                                     sum(f1[e][k]*d2[k][t] for k in range(len(d2))))
            degree = a*d-b*c
            for row, sign in zip(f2, model["fundamental_chain"]):
                self.assertEqual(sum(x*y for x, y in zip(row, model["fundamental_chain"])), degree*sign)

    def test_cellular_fans_have_native_local_relative_degrees(self):
        model = old.triangulation(3, 3)
        for matrix in ([[2, 1], [0, 1]], [[0, 1], [1, 0]], [[1, 1], [1, 1]], [[-2, 1], [1, 2]]):
            native = h.chain_map(model, 3, matrix)
            for receipt in native["triangle_lifts_and_fillings"]:
                center = list(map(Q, receipt["cellular_fan_center_grid"]))
                paths = receipt["lifted_boundary_paths_01_12_minus02"]
                square_charges = {(i, j): value for i, j, value in receipt["lifted_square_winding"]}
                all_points = [p for path in paths for p in path]
                for i in range(min(p[0] for p in all_points), max(p[0] for p in all_points)):
                    for j in range(min(p[1] for p in all_points), max(p[1] for p in all_points)):
                        for half in (0, 1):
                            for numerator in (17, 19, 23, 29):
                                x, y = Q(numerator, 101), Q(5, 103)
                                point = [i+x, j+y] if half == 0 else [i+y, j+x]
                                try:
                                    degree = fan_degree(center, paths, point)
                                except ValueError:
                                    continue
                                break
                            else:
                                self.fail("all exact independent probes hit fan lines")
                            self.assertEqual(degree, square_charges.get((i, j), 0))

    def test_exact_PL_representative_deck_equivariance_and_shared_edges(self):
        model = old.triangulation(4, 4)
        matrix = [[2, 1], [0, 1]]
        for triangle in model["triangles"]:
            lifts = triangle["ordered_lifted_grid"]
            shifted = [[p[0]+4, p[1]-4] for p in lifts]
            deck_image = h.apply_matrix(matrix, [4, -4])
            for weights in ([Q(1, 3)]*3, [Q(1, 2), Q(1, 3), Q(1, 6)], [0, Q(1, 4), Q(3, 4)]):
                value = h.cellular_triangle_value(lifts, matrix, weights)
                shifted_value = h.cellular_triangle_value(shifted, matrix, weights)
                self.assertEqual([b-a for a, b in zip(value, shifted_value)], deck_image)
            for i, j, k in ((0, 1, 2), (0, 2, 1), (1, 2, 0)):
                weights = [Q(0)]*3
                weights[i], weights[j] = Q(2, 5), Q(3, 5)
                path = h.manhattan_path(h.apply_matrix(matrix, lifts[i]), h.apply_matrix(matrix, lifts[j]))
                self.assertEqual(h.cellular_triangle_value(lifts, matrix, weights), h.path_value(path, Q(3, 5)))

    def test_lifted_fillings_before_quotient_and_integer_square_area(self):
        boundary = [h.manhattan_path([0, 0], [2, 0]), h.manhattan_path([2, 0], [2, 3]),
                    h.manhattan_path([2, 3], [0, 3]), h.manhattan_path([0, 3], [0, 0])]
        squares = h.lifted_square_filling(boundary)
        self.assertEqual(squares, [[i, j, 1] for j in range(3) for i in range(2)])
        self.assertEqual(h.lifted_square_filling([list(reversed(p)) for p in boundary]),
                         [[i, j, -1] for j in range(3) for i in range(2)])
        with self.assertRaises(ValueError):
            h.lifted_square_filling([[[0, 0], [1, 0]]])
        with self.assertRaises(ValueError):
            h.lifted_square_filling([[[0, 0], [1, 1], [0, 0]]])

    def test_native_pullback_all_degrees_and_nonclosed_inputs(self):
        packet = h.fixture()
        model = packet["target_model"]
        maps = h.chain_map(model, 4, packet["matrix"])["matrices_F0_F1_F2"]
        for degree in (0, 1):
            values = [(7*k+degree) % 13-6 for k in range(len(old.cells(model)[degree]))]
            self.assertEqual(independent_d(model, degree, h.pullback(maps, degree, values)),
                             h.pullback(maps, degree+1, independent_d(model, degree, values)))

    def test_exact_binary_cup_and_filler_comparisons(self):
        packet = h.fixture()
        model = packet["source_model"]
        result = h.analyze(packet)["analysis"]["result"]
        for row in result["cup_comparison"].values():
            self.assertEqual(independent_d(model, 1, row["native_integer_primitive"]), row["defect"])
        for row in result["law_filler_transport"].values():
            self.assertEqual(independent_d(model, 1, row["corrected_target_filler"]),
                             independent_d(model, 1, row["native_source_formula_filler"]))
            self.assertFalse(any(independent_d(model, 1, row["difference"])))
            self.assertEqual(old.periods(model, 4, 4, row["difference"]), row["difference_periods"])
        transport = result["class_filler_transport"]
        for row in transport["target_routes"].values():
            self.assertEqual(independent_d(model, 1, row["corrected_source_filler"]),
                             transport["source_class_difference"])
        residual = transport["transported_route_difference"]
        self.assertFalse(any(independent_d(model, 1, residual)))
        self.assertEqual(old.periods(model, 4, 4, residual), [16, 2])
        alpha, beta = ([e["winding"][k] for e in model["edges"]] for k in (0, 1))
        self.assertEqual([v-16*x-2*y for v, x, y in zip(residual, alpha, beta)],
                         independent_d(model, 0, transport["zero_period_remainder_potential"]))

    def test_composition_chain_homotopy_and_binary_comparison_residual(self):
        packet = h.fixture("map-composition", 3, 3, [[2, 1], [0, 1]], [[1, 0], [1, 1]])
        model = packet["source_model"]
        composition = h.analyze(packet)["analysis"]["result"]["native_map_composition"]
        d1, d2 = old.boundary_matrices(model)
        homotopy = composition["homotopy_H1_C1_to_C2"]
        differences = composition["difference_composed_minus_direct"]
        self.assertEqual(h.matrix_product(d2, homotopy), differences[1])
        self.assertEqual(h.matrix_product(homotopy, d2), differences[2])
        row = composition["binary_cup_filler_comparison"]
        self.assertEqual(independent_d(model, 1, row["iterated_filler_QA_PBa_PBb_plus_PA_QB"]),
                         independent_d(model, 1, row["direct_filler_QBA_plus_Hstar_target_cup"]))
        self.assertEqual(old.periods(model, 3, 3, row["difference_iterated_minus_direct_corrected"]),
                         row["difference_periods"])

    def test_orientation_reversing_singular_and_constant_are_not_false_covers(self):
        for matrix, degree, rank in (([[0, 1], [1, 0]], -1, 2), ([[1, 1], [0, 0]], 0, 1),
                                     ([[0, 0], [0, 0]], 0, 0)):
            result = h.analyze(h.fixture("torus-map", 3, 3, matrix))["analysis"]["result"]
            self.assertEqual(result["geometric_map"]["degree"], degree)
            self.assertEqual(result["geometric_map"]["linear_rank"], rank)
            self.assertEqual(result["geometric_map"]["is_covering"], degree != 0)
            self.assertEqual(result["cohomological_law_transport"]["source_a_b"], 7*degree)
        with self.assertRaises(ValueError):
            h.fixture("covering-map", matrix=[[1, 1], [0, 0]])
        with self.assertRaises(ValueError):
            h.fixture("singular-map", matrix=[[1, 0], [0, 1]])

    def test_arbitrary_entered_cocycles_and_output_not_reparsed_at_input_bound(self):
        packet = h.fixture("torus-map", 3, 3, [[2, 2], [-2, 2]], [[2, 2], [2, -2]])
        model = packet["target_model"]
        alpha, beta = ([e["winding"][k] for e in model["edges"]] for k in (0, 1))
        df = independent_d(model, 0, [7*i-5*j for i, j in model["vertices_grid"]])
        packet["cochain_a"] = [15*x-13*y+z for x, y, z in zip(alpha, beta, df)]
        packet["cochain_b"] = [12*x+11*y-z for x, y, z in zip(alpha, beta, df)]
        result = h.analyze(packet)["analysis"]["result"]
        self.assertEqual(result["cohomological_law_transport"]["source_a_b"], 8*(15*11+13*12))
        self.assertTrue(any(abs(v) > 64 for row in result["class_filler_transport"]["target_routes"].values()
                            for v in row["corrected_source_filler"]))

    def test_strict_literal_geometry_and_scope_guards(self):
        for key, value in (("matrix", [[True, 0], [0, 1]]), ("matrix", [[1.0, 0], [0, 1]]),
                           ("matrix", [[3, 0], [0, 1]]), ("coefficient", "Q"), ("n", 3),
                           ("orientation", "unoriented"), ("automatic_promotions", 1)):
            packet = h.fixture()
            packet[key] = value
            with self.assertRaises(ValueError):
                h.analyze(packet)
        for mutate in (lambda p: p["source_model"]["edges"].pop(),
                       lambda p: p["target_model"]["triangles"][0]["boundary"].pop(),
                       lambda p: p["target_model"]["fundamental_chain"].__setitem__(0, 0),
                       lambda p: p["cochain_a"].__setitem__(0, p["cochain_a"][0]+1)):
            packet = h.fixture()
            mutate(packet)
            with self.assertRaises(ValueError):
                h.analyze(packet)

    def test_JSON_no_mutation_no_alias_unknown_fields(self):
        packet = h.fixture()
        frozen = deepcopy(packet)
        output = h.receive_packet(json.loads(json.dumps(packet)))
        self.assertEqual(packet, frozen)
        output["analysis"]["input"]["source_model"]["edges"][0]["winding"][0] += 99
        self.assertEqual(packet, frozen)
        packet["claimed_degree"] = 99
        with self.assertRaises(ValueError):
            h.analyze(packet)


if __name__ == "__main__":
    unittest.main()
