"""Independent geometry, signed AW and native integer filler checks."""
from copy import deepcopy
from fractions import Fraction as Q
from itertools import product
import json
import unittest

import theory334_overlap as h


def add(a, b):
    return [x+y for x, y in zip(a, b)]


def direct_d(model, degree, cochain):
    levels = h.cells(model)
    if degree == 2:
        return []
    index = {simplex: k for k, simplex in enumerate(levels[degree])}
    return [sum((-1)**j*cochain[index[tuple(v for k, v in enumerate(simplex) if k != j)]]
                for j in range(degree+2)) for simplex in levels[degree+1]]


class GeometricIntegralTorus(unittest.TestCase):
    def test_modes_and_nine_bounded_grids(self):
        cert = h.certificate()
        self.assertEqual(set(cert["modes"]), set(h.MODES))
        self.assertEqual(len(cert["bounded_grid_checks"]), 9)
        for row in cert["bounded_grid_checks"]:
            mn = row["m"]*row["n"]
            self.assertEqual(row["chain_dimensions"], [mn, 3*mn, 2*mn])
            self.assertEqual(row["rational_boundary_ranks_supplemental_only"], [mn-1, 2*mn-1])
            self.assertEqual((row["alpha_beta"], row["a_b"]), (1, 7))
        r = cert["modes"]["integral-laws"]["analysis"]["result"]
        self.assertEqual(r["cochain_reductions"]["a"]["periods"], [2, -3])
        self.assertEqual(r["cochain_reductions"]["b"]["periods"], [1, 2])
        self.assertFalse(r["standing_hard_gate_discharged"])
        self.assertTrue(any(r["ordered_cup_cochains"]["a_square"]))

    def test_actual_lift_geometry_and_total_area(self):
        for m, n in product(range(3, 6), repeat=2):
            model = h.triangulation(m, n)
            area, occurrences = Q(0), [0]*len(model["edges"])
            for t in model["triangles"]:
                p, q, r = t["ordered_lifted_grid"]
                determinant = ((q[0]-p[0])*(r[1]-p[1])-(q[1]-p[1])*(r[0]-p[0]))
                self.assertEqual(determinant, t["orientation"])
                area += t["orientation"]*Q(determinant, 2*m*n)
                for e, sign in t["boundary"]:
                    occurrences[e] += 1
                    self.assertIn(sign, (-1, 1))
            self.assertEqual(area, 1)
            self.assertEqual(set(occurrences), {2})
            for e in model["edges"]:
                u, v = e["vertices"]
                for k, size in enumerate((m, n)):
                    base = model["vertices_grid"][v][k]-model["vertices_grid"][u][k]
                    self.assertEqual(e["lift_displacement_grid"][k], base+size*e["winding"][k])
                    self.assertLessEqual(abs(e["lift_displacement_grid"][k]), 1)

    def test_signed_boundaries_fundamental_and_period_cycles(self):
        model = h.triangulation(4, 5)
        d1, d2 = h.boundary_matrices(model)
        for row in d1:
            for t in range(len(model["triangles"])):
                self.assertEqual(sum(row[e]*d2[e][t] for e in range(len(d2))), 0)
        for row in d2:
            self.assertEqual(sum(a*b for a, b in zip(row, model["fundamental_chain"])), 0)
        for chain in h.period_chains(model, 4, 5):
            self.assertTrue(all(sum(a*b for a, b in zip(row, chain)) == 0 for row in d1))
        alpha, beta = ([e["winding"][k] for e in model["edges"]] for k in (0, 1))
        self.assertEqual(h.periods(model, 4, 5, alpha), [1, 0])
        self.assertEqual(h.periods(model, 4, 5, beta), [0, 1])

    def test_integral_period_reconstruction_not_rational_rank(self):
        model = h.triangulation(3, 4)
        alpha, beta = ([e["winding"][k] for e in model["edges"]] for k in (0, 1))
        f = [(i-j)*(i+j)+i for i, j in model["vertices_grid"]]
        df = direct_d(model, 0, f)
        for a, b in product(range(-3, 4), repeat=2):
            cochain = [a*x+b*y+z for x, y, z in zip(alpha, beta, df)]
            reduced = h.one_reduction(model, 3, 4, cochain)
            self.assertEqual(reduced["periods"], [a, b])
            self.assertEqual(reduced["potential_at_vertices"], [v-f[0] for v in f])

    def test_integer_dual_tree_fills_full_zero_sum_lattice(self):
        model = h.triangulation(3, 3)
        signs = model["fundamental_chain"]
        for t in range(1, len(signs)):
            cochain = [0]*len(signs)
            cochain[t], cochain[0] = signs[t], -signs[0]
            primitive = h.two_primitive(model, cochain)
            self.assertTrue(all(type(v) is int for v in primitive))
            self.assertEqual(direct_d(model, 1, primitive), cochain)
        nonzero = [0]*len(signs)
        nonzero[0] = signs[0]
        with self.assertRaises(ValueError):
            h.two_primitive(model, nonzero)

    def test_local_integer_primitives_including_negative_coefficients(self):
        # A single ordered triangle: a02=a01+a12, likewise b; independent d.
        for x, y, u, v in product(range(-3, 4), repeat=4):
            hs = [-x*u, -(x+y)*(u+v), -y*v]
            self.assertEqual(hs[2]-hs[1]+hs[0], x*v+u*y)
            square = [-k*(k-1)//2 for k in (x, x+y, y)]
            self.assertEqual(square[2]-square[1]+square[0], x*y)

    def test_entered_arbitrary_periods_potentials_and_native_class_comparison(self):
        packet = h.fixture("integral-laws", 3, 3)
        model = packet["model"]
        alpha, beta = ([e["winding"][k] for e in model["edges"]] for k in (0, 1))
        df = direct_d(model, 0, [i-j for i, j in model["vertices_grid"]])
        dg = direct_d(model, 0, [2*i+j for i, j in model["vertices_grid"]])
        for A, B, C, D in product(range(-1, 2), repeat=4):
            packet["cochain_a"] = [A*x+B*y+z for x, y, z in zip(alpha, beta, df)]
            packet["cochain_b"] = [C*x+D*y+z for x, y, z in zip(alpha, beta, dg)]
            result = h.analyze(packet)["analysis"]["result"]
            self.assertEqual(result["fundamental_evaluations"]["a_b"], A*D-B*C)
            for name in ("class_reduction", "class_reduction_DGA_formula"):
                self.assertEqual(direct_d(model, 1, result["integer_primitives"][name]),
                                 result["class_reduction_differential"])

    def test_actual_formula_primitives_and_class_filler(self):
        p = h.fixture("integral-laws")
        r = h.receive_packet(p)["analysis"]["result"]
        model = p["model"]
        for name in ("commutativity", "a_square", "b_square"):
            self.assertEqual(direct_d(model, 1, r["integer_primitives"][name]), r["primitive_differentials"][name])
        self.assertEqual(direct_d(model, 1, r["integer_primitives"]["class_reduction"]), r["class_reduction_differential"])
        self.assertEqual(direct_d(model, 1, r["integer_primitives"]["class_reduction_DGA_formula"]), r["class_reduction_differential"])
        self.assertEqual(r["fundamental_evaluations"]["a_b"], 7)
        self.assertEqual(r["fundamental_evaluations"]["b_a"], -7)
        comparison = r["proof_route_comparison"]
        difference = comparison["difference_tree_minus_DGA"]
        self.assertFalse(any(direct_d(model, 1, difference)))
        self.assertEqual(h.periods(model, 4, 4, difference), comparison["periods"])
        alpha, beta = ([e["winding"][k] for e in model["edges"]] for k in (0, 1))
        A, B = comparison["periods"]
        self.assertEqual([A, B], [8, -6])
        self.assertFalse(comparison["difference_is_coboundary"])
        self.assertEqual([v-A*x-B*y for v, x, y in zip(difference, alpha, beta)],
                         direct_d(model, 0, comparison["zero_period_remainder_potential"]))

    def test_AW_associativity_and_signed_Leibniz_on_nonclosed_inputs(self):
        model = h.triangulation(3, 3)
        levels = h.cells(model)
        values = [[(3*k+degree) % 7-3 for k in range(len(levels[degree]))] for degree in range(3)]
        others = [[(5*k-degree) % 11-5 for k in range(len(levels[degree]))] for degree in range(3)]
        third = [[(k+degree) % 5-2 for k in range(len(levels[degree]))] for degree in range(3)]
        for p, q, r in product(range(3), repeat=3):
            if p+q+r <= 2:
                lhs = h.cup(model, p+q, h.cup(model, p, values[p], q, others[q]), r, third[r])
                rhs = h.cup(model, p, values[p], q+r, h.cup(model, q, others[q], r, third[r]))
                self.assertEqual(lhs, rhs)
        for p, q in ((0, 0), (0, 1), (1, 0), (1, 1)):
            lhs = direct_d(model, p+q, h.cup(model, p, values[p], q, others[q]))
            left = h.cup(model, p+1, direct_d(model, p, values[p]), q, others[q])
            right = h.cup(model, p, values[p], q+1, direct_d(model, q, others[q]))
            self.assertEqual(lhs, add(left, [(-1)**p*v for v in right]))

    def test_actual_crossrank_ring_maps_and_laws(self):
        values = {0: [[-2], [1], [3]], 1: [[-2, 3], [1, 0], [0, 1]], 2: [[-3], [2], [5]]}
        for p, q in product(range(3), repeat=2):
            for a, b in product(values[p], values[q]):
                result = h.ring_product(p, a, q, b)
                reverse = h.ring_product(q, b, p, a)
                self.assertEqual(result, [(-1)**(p*q)*v for v in reverse])
                self.assertEqual(h.ring_product(0, [1], p, a), a)
        for p, q, r in product(range(3), repeat=3):
            if p+q+r <= 2:
                for a, b, c in product(values[p], values[q], values[r]):
                    self.assertEqual(h.ring_product(p+q, h.ring_product(p, a, q, b), r, c),
                                     h.ring_product(p, a, q+r, h.ring_product(q, b, r, c)))

    def test_actual_transverse_point_and_orientation(self):
        r = h.analyze(h.fixture("geometric-intersection"))["analysis"]["result"]
        g = r["geometric_intersection"]
        u, v = g["PD_alpha"]["tangent"], g["PD_beta"]["tangent"]
        self.assertEqual(u[0]*v[1]-u[1]*v[0], 1)
        self.assertEqual(list(map(Q, g["point"])), [Q(1, 12), Q(1, 6)])
        self.assertEqual(g["oriented_base_intersection"], r["fundamental_evaluations"]["alpha_beta"])

    def test_hostile_orientation_erasure_and_false_fundamental_chain(self):
        p = h.fixture()
        p["orientation"] = "unoriented"
        with self.assertRaises(ValueError):
            h.analyze(p)
        p = h.fixture()
        p["model"]["fundamental_chain"] = [1]*len(p["model"]["fundamental_chain"])
        with self.assertRaises(ValueError):
            h.analyze(p)

    def test_hostile_deleted_edge_occurrence_or_cell_filler(self):
        for mutate in (lambda p: p["model"]["edges"].pop(),
                       lambda p: p["model"]["triangles"][0]["boundary"].pop(),
                       lambda p: p["model"]["triangles"].pop(),
                       lambda p: next(e for e in p["model"]["edges"] if any(e["winding"])).update(winding=[0, 0])):
            p = h.fixture()
            mutate(p)
            with self.assertRaises(ValueError):
                h.analyze(p)

    def test_hostile_lift_nonclosed_input_and_receiver_casts(self):
        for key, value in (("coefficient", "Q"), ("m", 2), ("n", True), ("m", 4.0),
                           ("ordering", "unoriented-cup"), ("automatic_promotions", 1)):
            p = h.fixture()
            p[key] = value
            with self.assertRaises(ValueError):
                h.analyze(p)
        p = h.fixture()
        p["model"]["edges"][0]["lift_displacement_grid"][0] += 1
        with self.assertRaises(ValueError):
            h.analyze(p)
        p = h.fixture()
        p["cochain_a"][0] += 1
        with self.assertRaises(ValueError):
            h.analyze(p)
        with self.assertRaises(ValueError):
            h.ring_product(1, [True, 0], 1, [0, 1])

    def test_JSON_literal_no_mutation_no_alias_and_unknown_fields(self):
        p = h.fixture()
        frozen = deepcopy(p)
        output = h.receive_packet(json.loads(json.dumps(p)))
        self.assertEqual(p, frozen)
        output["analysis"]["input"]["model"]["edges"][0]["winding"][0] += 999
        self.assertEqual(p, frozen)
        h.literal(json.loads(json.dumps(frozen)))
        p["claimed_cup"] = 1
        with self.assertRaises(ValueError):
            h.analyze(p)


if __name__ == "__main__":
    unittest.main()
