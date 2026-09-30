"""Independent sheet lifting, signed incidence and local AW reconstruction."""
from copy import deepcopy
from fractions import Fraction
from itertools import permutations
import json
import unittest

import theory334_overlap as torus
import theory337_overlap as h


def independent_sign(values):
    return -1 if sum(x > y for i, x in enumerate(values) for y in values[i+1:]) % 2 else 1


def independent_boundary(model, degree, chain):
    if degree == 1:
        output = [0]*len(model["vertices_grid"])
        for value, edge in zip(chain, model["edges"]):
            u, v = edge["vertices"]
            output[u] -= value
            output[v] += value
        return output
    output = [0]*len(model["edges"])
    index = {tuple(e["vertices"]): i for i, e in enumerate(model["edges"])}
    for value, triangle in zip(chain, model["triangles"]):
        u, v, w = triangle["vertices"]
        for edge, sign in (((v, w), 1), ((u, w), -1), ((u, v), 1)):
            output[index[edge]] += sign*value
    return output


def independent_d(model, degree, values):
    levels = torus.cells(model)
    index = {cell: i for i, cell in enumerate(levels[degree])}
    return [sum((-1)**i*values[index[cell[:i]+cell[i+1:]]]
                for i in range(degree+2)) for cell in levels[degree+1]]


def independent_cup(model, a, b):
    index = {tuple(e["vertices"]): i for i, e in enumerate(model["edges"])}
    return [a[index[u, v]]*b[index[v, w]] for u, v, w in torus.cells(model)[2]]


def independent_transfer(geometry, degree):
    """Lift target simplex coordinates by actual sheets, not source inversion."""
    source, target = geometry["source"], geometry["target"]
    width, height, size = geometry["source_width"], geometry["source_height"], geometry["size"]
    index = {cell: i for i, cell in enumerate(torus.cells(source)[degree])}
    columns = []
    for cell in torus.cells(target)[degree]:
        if degree == 0:
            lifts = [target["vertices_grid"][cell[0]]]
        elif degree == 1:
            edge_index = next(i for i, e in enumerate(target["edges"]) if tuple(e["vertices"]) == cell)
            entered = target["edges"][edge_index]
            start = target["vertices_grid"][cell[0]]
            lifts = [start, [x+d for x, d in zip(start, entered["lift_displacement_grid"])]]
        else:
            triangle = next(t for t in target["triangles"] if tuple(t["vertices"]) == cell)
            lifts = triangle["ordered_lifted_grid"]
        column = []
        for sheet_y in range(geometry["sheets_y"]):
            for sheet_x in range(geometry["sheets_x"]):
                vertices = [((y+sheet_y*size) % height)*width+(x+sheet_x*size) % width for x, y in lifts]
                column.append([index[tuple(sorted(vertices))], independent_sign(vertices)])
        columns.append(sorted(column))
    return columns


def independent_apply(columns, values, count):
    output = [0]*count
    for value, column in zip(values, columns):
        for target, coefficient in column:
            output[target] += value*coefficient
    return output


class NativeRectangularCover(unittest.TestCase):
    def test_default_actual_carrier_signs_and_nonzero_ordering_defect(self):
        result = h.receive_packet(h.fixture())["analysis"]["result"]
        self.assertEqual(result["interface"], "NativeRectangularTorusTransfer")
        self.assertEqual(result["cover"]["source_dimensions"], [6, 6])
        self.assertEqual(result["cover"]["degree"], 4)
        self.assertEqual(result["cover"]["negative_ordering_sign_counts"], [0, 18, 12])
        projection = result["integral_projection"]
        self.assertFalse(projection["strict_ordinary_AW_projection_formula"])
        self.assertEqual(projection["target_defect"][-6:], [8, 8, 8, 8, 3, 3])
        self.assertEqual(projection["defect_fundamental_period"], 0)
        self.assertEqual(result["rational_trace"]["integral_denominator_obstruction"]["normalized_trace_value"], [1, 4])
        self.assertEqual(result["rational_trace"]["closed_integral_denominator_obstruction"]["normalized_trace_period"], [1, 2])
        self.assertFalse(projection["all_degree_nonclosed_projection_homotopy"])
        self.assertFalse(result["formally_verified"])
        self.assertEqual(result["automatic_promotions"], 0)

    def test_target_mesh_agrees_as_necessary_input_without_widening_old_receiver(self):
        self.assertEqual(h.rectangular_mesh(3, 4), torus.triangulation(3, 4))
        with self.assertRaises(ValueError):
            torus.triangulation(6, 6)
        self.assertEqual(len(h.rectangular_mesh(6, 6)["vertices_grid"]), 36)

    def test_all_sheet_lifts_independently_reconstructed(self):
        for size, p, q in ((3, 2, 1), (3, 1, 2), (3, 2, 2), (4, 2, 3), (5, 3, 2)):
            geometry = h.cover(size, p, q)
            for degree in range(3):
                self.assertEqual(independent_transfer(geometry, degree), geometry["transfer_columns"][degree])
                for receipts in geometry["sheet_receipts"][degree]:
                    self.assertEqual({tuple(r["sheet"]) for r in receipts},
                                     {(i, j) for i in range(p) for j in range(q)})

    def test_projection_transfer_boundaries_and_deck_sum_on_every_native_basis_cell(self):
        geometry = h.cover(3, 2, 3)
        source, target = geometry["source"], geometry["target"]
        source_cells, target_cells = torus.cells(source), torus.cells(target)
        for degree in range(3):
            projection = geometry["projection_columns"][degree]
            transfer = independent_transfer(geometry, degree)
            for j in range(len(target_cells[degree])):
                basis = [int(i == j) for i in range(len(target_cells[degree]))]
                lifted = independent_apply(transfer, basis, len(source_cells[degree]))
                projected = independent_apply(projection, lifted, len(target_cells[degree]))
                self.assertEqual(projected, [geometry["degree"]*v for v in basis])
                if degree:
                    self.assertEqual(independent_boundary(source, degree, lifted),
                                     independent_apply(independent_transfer(geometry, degree-1),
                                         independent_boundary(target, degree, basis), len(source_cells[degree-1])))
            for j, cell in enumerate(source_cells[degree]):
                basis = [int(i == j) for i in range(len(source_cells[degree]))]
                projected = independent_apply(projection, basis, len(target_cells[degree]))
                actual = independent_apply(transfer, projected, len(source_cells[degree]))
                expected = [0]*len(source_cells[degree])
                index = {c: i for i, c in enumerate(source_cells[degree])}
                for sy in range(geometry["sheets_y"]):
                    for sx in range(geometry["sheets_x"]):
                        images = [((source["vertices_grid"][v][1]+sy*3) % geometry["source_height"])*geometry["source_width"]
                                  +(source["vertices_grid"][v][0]+sx*3) % geometry["source_width"] for v in cell]
                        expected[index[tuple(sorted(images))]] += independent_sign(images)
                self.assertEqual(actual, expected)
                if degree:
                    self.assertEqual(independent_boundary(target, degree, projected),
                                     independent_apply(geometry["projection_columns"][degree-1],
                                         independent_boundary(source, degree, basis), len(target_cells[degree-1])))

    def test_unsigned_transfer_and_missing_sheet_fail_hostile_incidence(self):
        geometry = h.cover(3, 2, 2)
        unsigned = [[[i, 1] for i, _ in column] for column in geometry["transfer_columns"][1]]
        left = h.compose_columns(h.boundary_columns(geometry["source"], 1), unsigned)
        right = h.compose_columns(geometry["transfer_columns"][0], h.boundary_columns(geometry["target"], 1))
        self.assertNotEqual(left, right)
        incomplete = deepcopy(geometry["transfer_columns"][0])
        incomplete[0].pop()
        composed = h.compose_columns(geometry["projection_columns"][0], incomplete)
        self.assertEqual(composed[0], [[0, 3]])
        self.assertNotEqual(composed[0], [[0, geometry["degree"]]])

    def test_local_change_of_order_filler_for_all_six_triangle_orders(self):
        # Independent potentials impose closedness on a single simplex.
        A, B = [0, 2, 5], [0, -3, 4]
        edges = ((0, 1), (0, 2), (1, 2))
        ordinary = (A[1]-A[0])*(B[2]-B[1])
        for order in permutations(range(3)):
            rank = {v: i for i, v in enumerate(order)}
            u, v, w = order
            induced = independent_sign(order)*(A[v]-A[u])*(B[w]-B[v])
            filler = {edge: -(A[edge[1]]-A[edge[0]])*(B[edge[1]]-B[edge[0]])
                      if rank[edge[0]] > rank[edge[1]] else 0 for edge in edges}
            self.assertEqual(ordinary-induced, filler[1, 2]-filler[0, 2]+filler[0, 1])

    def test_projection_formula_native_arrays_for_arbitrary_closed_inputs(self):
        for size, p, q in ((3, 2, 2), (4, 3, 1), (5, 1, 3)):
            geometry = h.cover(size, p, q)
            source, target = geometry["source"], geometry["target"]
            da = independent_d(target, 0, [2*i-j for i, j in target["vertices_grid"]])
            db = independent_d(source, 0, [3*i+j for i, j in source["vertices_grid"]])
            a = [4*e["winding"][0]-3*e["winding"][1]+v for e, v in zip(target["edges"], da)]
            b = [-2*e["winding"][0]+5*e["winding"][1]+v for e, v in zip(source["edges"], db)]
            result = h.projection_comparison(geometry, a, b)
            self.assertEqual(result["source_ordinary_cup"], independent_cup(source, result["pulled_a"], b))
            self.assertEqual(independent_d(source, 1, result["source_edge_local_filler"]), result["source_ordering_defect"])
            self.assertEqual(independent_d(target, 1, result["target_integral_filler"]), result["target_defect"])
            self.assertEqual(result["cup_with_transfer"], independent_cup(target, a, result["transferred_b"]))
            self.assertEqual(sum(c*t["orientation"] for c, t in zip(result["target_defect"], target["triangles"])), 0)
            doubled = h.projection_comparison(geometry, [2*v for v in a], b)
            self.assertEqual(doubled["target_integral_filler"], [2*v for v in result["target_integral_filler"]])

    def test_rational_trace_full_native_cochain_identities_and_integral_obstruction(self):
        geometry = h.cover(3, 2, 3)
        for degree, cells in enumerate(torus.cells(geometry["target"])):
            target_values = [i-5 for i in range(len(cells))]
            self.assertEqual(h.normalized_trace(geometry, degree, h.pullback_cochain(geometry, degree, target_values)), target_values)
            source_values = [i+3 for i in range(len(torus.cells(geometry["source"])[degree]))]
            actual = h.pullback_cochain(geometry, degree, h.normalized_trace(geometry, degree, source_values))
            expected = [sum(h.cochain_pullback(deck["cell_columns"][degree], source_values)[i]
                            for deck in geometry["deck_maps"])/Fraction(geometry["degree"])
                        for i in range(len(source_values))]
            self.assertEqual(actual, expected)
        source_delta = [int(i == 0) for i in range(len(geometry["source"]["vertices_grid"]))]
        self.assertEqual(h.normalized_trace(geometry, 0, source_delta)[0], Fraction(1, 6))
        source_alpha = [e["winding"][0] for e in geometry["source"]["edges"]]
        traced_alpha = h.normalized_trace(geometry, 1, source_alpha)
        self.assertEqual(torus.periods(geometry["target"], 3, 3, traced_alpha), [Fraction(1, 2), 0])
        only_y = h.analyze(h.fixture("normalized-trace", 3, 1, 3))["analysis"]["result"]
        self.assertEqual(only_y["rational_trace"]["closed_integral_denominator_obstruction"]["normalized_trace_period"], [1, 3])
        identity = h.analyze(h.fixture("normalized-trace", 3, 1, 1))["analysis"]["result"]
        self.assertTrue(identity["rational_trace"]["integral_normalized_trace_on_all_cochains"])
        self.assertIsNone(identity["rational_trace"]["integral_denominator_obstruction"])

    def test_literal_guards_and_nonclosed_inputs(self):
        for field, value in (("size", True), ("sheets_x", 0), ("sheets_y", 4),
                             ("coefficient", "Q"), ("trace_coefficient", "Z"),
                             ("orientation", "unsigned"), ("transfer_rule", "bare-quotient"),
                             ("normalization_rule", "integral-divide-by-degree"), ("automatic_promotions", 1)):
            packet = h.fixture()
            packet[field] = value
            with self.assertRaises(ValueError):
                h.analyze(packet)
        for mutate in (lambda p: p["source_model"]["edges"][0]["winding"].__setitem__(0, 3),
                       lambda p: p["source_model"]["triangles"][0].__setitem__("orientation", -1),
                       lambda p: p["cochain_a"].__setitem__(0, p["cochain_a"][0]+1),
                       lambda p: p["cochain_b"].__setitem__(0, 65)):
            packet = h.fixture()
            mutate(packet)
            with self.assertRaises(ValueError):
                h.analyze(packet)
        packet = h.fixture()
        packet["claimed_projection_formula"] = True
        with self.assertRaises(ValueError):
            h.analyze(packet)

    def test_JSON_roundtrip_no_alias_and_compact_derived_evidence(self):
        for mode in h.MODES:
            packet = h.fixture(mode)
            frozen = deepcopy(packet)
            output = h.receive_packet(json.loads(json.dumps(packet)))
            output["analysis"]["input"]["source_model"]["vertices_grid"][0][0] += 1
            output["analysis"]["result"]["integral_projection"]["target_defect"][0] += 1
            self.assertEqual(packet, frozen)
            self.assertLess(len(json.dumps(output["analysis"]["result"])), 10000)
        certificate = h.certificate()
        self.assertEqual(set(certificate["mode_summaries"]), set(h.MODES))
        self.assertEqual(len(certificate["rectangular_controls"]), 8)
        self.assertTrue(all(r["signed_chain_transfer"] and r["native_projection_filler"]
                            for r in certificate["rectangular_controls"]))
        self.assertEqual(certificate["automatic_promotions"], 0)


if __name__ == "__main__":
    unittest.main()
