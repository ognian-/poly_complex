"""Independent exact witnesses, finite Cech signs and strict native guards."""
from copy import deepcopy
from fractions import Fraction as Q
from itertools import combinations
import unittest

import theory331_hodge as h


def add(*rows):
    result = {}
    for row in rows:
        for face, c in row.items():
            result[face] = result.get(face, Q(0))+c
    return {f: c for f, c in result.items() if c}


def scale(row, c):
    return {f: c*v for f, v in row.items() if c*v}


def delta(row, degree, n):
    if not 0 <= degree < n:
        return {}
    result = {}
    for face in combinations(range(n+1), degree+2):
        c = sum((-1)**j*row.get(face[:j]+face[j+1:], Q(0)) for j in range(len(face)))
        if c:
            result[face] = c
    return result


def boundary(operation, degree, alpha, beta):
    sign = -1 if degree % 2 else 1
    return add(delta(operation(alpha, beta), alpha.degree+beta.degree+degree, alpha.dimension),
               scale(operation(h.parent.prior.de_rham(alpha), beta), -sign),
               scale(operation(alpha, h.parent.prior.de_rham(beta)), -sign*(-1)**alpha.degree))


class NativeTubeTests(unittest.TestCase):
    def test_actual_chart_nonzero_jacobian_and_sheet_product(self):
        for a in (h.Gaussian(Q(-1), Q(1, 16)), h.Gaussian(Q(-31, 32), Q(1, 32)),
                  h.Gaussian(Q(-65, 64), Q(1, 64))):
            x0 = 1/a
            f0 = x0*(x0-1)*(x0-a)
            k2 = a*(a-1)*(1-a*a)
            product = h.I*(a-1)**2*(a+1)/a
            self.assertNotEqual(f0, h.Gaussian())
            self.assertNotEqual(k2, h.Gaussian())
            self.assertEqual(product**2, f0*k2)
            receipt = h.tubular_analysis(a, h.Gaussian(), h.Gaussian())
            self.assertFalse(receipt["native_chart"]["effective_radius_computed"])

    def test_normal_laurent_identity_independent_product_reconstruction(self):
        a = h.Gaussian(Q(-1), Q(1, 16))
        r = a*(1-a)
        for s in (Q(-2, 3), Q(-1, 7), Q(1, 17), Q(3, 5)):
            x = (a*s*s+1)/(s*s+a)
            x2 = 1/x
            z = -h.I*s*(a*a-1)/(s*s+a)
            y = (x-1)*z
            multiplier = -(2*a-1)/r+Q(3, 2)*(1/(x-a)+1/(x2-a))
            f2 = x2*(x2-1)/(2*(x2-a))
            literal = -r*multiplier*f2*x/y
            polynomial = -(a+s*s)**2*(3*a+(2*a*a-2*a+2)*s*s+3*a*s**4)
            closed = h.I*polynomial/(4*s**5*(a-1)**2*(a+1)**3)
            expansion = h.I*sum(c*h.parent.signed_power(s, p) for p, c in h.normal_coefficients(a).items())
            self.assertEqual(literal, closed)
            self.assertEqual(closed, expansion)

    def test_nonzero_normal_residue_and_exterior_curvature_separator(self):
        a = h.Gaussian(Q(-1), Q(1, 16))
        normal = h.normal_coefficients(a)
        derivative = {p-1: p*h.I*c for p, c in normal.items()}
        leading = 15*h.I*a**3/(4*(a-1)**2*(a+1)**3)
        self.assertEqual(derivative[-6], leading)
        self.assertNotEqual(leading, h.Gaussian())
        residue = -h.I*a*(7*a*a-4*a+7)/(4*(a-1)**2*(a+1)**3)
        self.assertEqual(h.I*normal[-1], residue)
        self.assertNotEqual(residue, h.Gaussian())
        result = h.receive_packet(h.fixture())["analysis"]["result"]
        self.assertFalse(result["ambient_separator"]["any_scalar_exact_correction_can_make_beta_smooth"])
        self.assertFalse(result["ambient_separator"]["arbitrary_nonexact_correction_or_regulator_impossible"])

    def test_cut_core_jet_current_nonuniqueness_and_matched_constants(self):
        packet = h.fixture()
        packet["side_constants"] = [["3/7", "-2/5"], ["3/7", "-2/5"]]
        packet["normal_extension_drift"] = ["2/3", "1/5"]
        result = h.receive_packet(packet)["analysis"]["result"]
        self.assertEqual(result["prescribed_cut_finite_part"], ["64", "2048"])
        self.assertEqual(result["extension_nonuniqueness"]["exterior_derivative_du_wedge_ds_at_zero"], ["2/3", "1/5"])
        a = h.gaussian(packet["parameter"])
        c = h.parent.cut_coefficients(a)
        self.assertEqual(result["smooth_cut_extension"]["core_coefficient_ds"]["0"], h.parent.gaussian_json(h.I*c[0]))
        self.assertTrue(result["smooth_cut_extension"]["smooth_order_zero_current_on_actual_tube"])
        self.assertFalse(result["smooth_cut_extension"]["ambient_beta_regularized"])
        packet["side_constants"][1][0] = "0"
        with self.assertRaises(ValueError):
            h.receive_packet(packet)


class ActualOverlapTests(unittest.TestCase):
    def test_two_actual_boxes_nonzero_J_is_needed(self):
        packet = h.fixture("overlap")
        packet["open_boxes"], packet["basepoints"] = packet["open_boxes"][:2], packet["basepoints"][:2]
        area = h.parent.form(3, (0, 0, 0), (0, 1))
        dx = h.parent.form(3, (0, 0, 0), (0,))
        packet["alpha"], packet["beta"] = h.form_packet(area), h.form_packet(dx)
        n, boxes, points, vertices = h.cover_data(packet)
        self.assertNotEqual(boxes[0], boxes[1])
        self.assertEqual(h.J(area, dx, *points, vertices), {(1, 2): Q(1, 4)})
        difference = add(h.K(area, dx, points[1], vertices), scale(h.K(area, dx, points[0], vertices), -1))
        self.assertEqual(difference[(0, 1, 2)], Q(1, 4))
        self.assertTrue(difference)
        self.assertEqual(boundary(lambda a, b: h.J(a, b, *points, vertices), -2, area, dx), difference)
        result = h.receive_packet(packet)["analysis"]["result"]
        self.assertTrue(all(not row["cochain"] for row in result["D_F_minus_E"]))

    def test_three_cover_nonclosed_witness_requires_minus_N(self):
        packet = h.fixture("overlap")
        _, _, points, vertices = h.cover_data(packet)
        volume, z = h.parse_form(packet["alpha"], 3), h.parse_form(packet["beta"], 3)
        dz = h.parent.prior.de_rham(z)
        negative = {(0, 3): Q(-1, 12), (1, 3): Q(-1, 12), (2, 3): Q(-1, 12)}
        self.assertEqual(h.N(volume, dz, *points, vertices), negative)
        self.assertEqual(h.N(volume, z, *points, vertices), {})
        defect = h.A(volume, z, *points, vertices)
        self.assertEqual(defect, scale(negative, -1))
        self.assertEqual(boundary(lambda a, b: h.N(a, b, *points, vertices), -3, volume, z), defect)
        # With +N instead of -N, delta J+partial N is twice this actual defect.
        self.assertEqual(add(defect, boundary(lambda a, b: h.N(a, b, *points, vertices), -3, volume, z)),
                         {edge: Q(1, 6) for edge in negative})
        self.assertTrue(h.receive_packet(packet)["analysis"]["result"]["beta_nonclosed"])

    def test_all_degree_pairs_and_nonclosed_inputs_on_affine_simplex(self):
        for n, polynomial_degree in ((2, 1), (3, 0)):
            points = ((Q(0),)*n, (Q(1),)+(Q(0),)*(n-1), (Q(0), Q(1))+(Q(0),)*(n-2))
            vertices = tuple(tuple(Q(1, 5)+Q(2, 3)*x for x in p) for p in h.parent.prior.simplex_vertices(n))
            for alpha in h.parent.forms(n, polynomial_degree):
                self.assertEqual(h.integrate(h.parent.prior.de_rham(alpha), vertices),
                                 delta(h.integrate(alpha, vertices), alpha.degree, n))
                for beta in h.parent.forms(n, polynomial_degree):
                    for p in points:
                        self.assertEqual(boundary(lambda a, b: h.K(a, b, p, vertices), -1, alpha, beta),
                                         h.E(alpha, beta, vertices))
                    self.assertEqual(boundary(lambda a, b: h.J(a, b, points[0], points[1], vertices), -2, alpha, beta),
                                     add(h.K(alpha, beta, points[1], vertices), scale(h.K(alpha, beta, points[0], vertices), -1)))
                    self.assertEqual(boundary(lambda a, b: h.N(a, b, *points, vertices), -3, alpha, beta),
                                     h.A(alpha, beta, *points, vertices))

    def test_affine_volume_first_moments_and_vertex_order(self):
        vertices = ((Q(1), Q(2), Q(3)), (Q(3), Q(2), Q(3)),
                    (Q(1), Q(5), Q(3)), (Q(1), Q(2), Q(7)))
        volume = h.parent.form(3, (0, 0, 0), (0, 1, 2))
        self.assertEqual(h.integrate(volume, vertices), {(0, 1, 2, 3): Q(4)})
        xvolume = h.parent.form(3, (1, 0, 0), (0, 1, 2))
        self.assertEqual(h.integrate(xvolume, vertices), {(0, 1, 2, 3): Q(6)})
        opposite = vertices[:1]+(vertices[2], vertices[1], vertices[3])
        self.assertEqual(h.integrate(volume, opposite), {(0, 1, 2, 3): Q(-4)})

    def test_cech_total_square_zero_independent_sign_implementation(self):
        def total_d(rows, degree, count, n):
            output = {}
            for face, row in rows.items():
                p = len(face)-1
                output[face] = add(output.get(face, {}), scale(delta(row, degree-p, n), (-1)**p))
            for p in range(count-1):
                for target in combinations(range(count), p+2):
                    value = add(*(scale(rows.get(target[:j]+target[j+1:], {}), (-1)**j)
                                  for j in range(len(target))))
                    output[target] = add(output.get(target, {}), value)
            return output
        rows = {(0,): {(0, 1): Q(2), (1, 3): Q(1, 3)}, (1,): {(0, 2): Q(-3)},
                (2,): {(2, 3): Q(2, 5)}, (0, 1): {(0,): Q(7)},
                (0, 2): {(2,): Q(-4)}, (1, 2): {(1,): Q(1, 7)}}
        twice = total_d(total_d(rows, 1, 3, 3), 2, 3, 3)
        self.assertTrue(all(not value for value in twice.values()))


class StrictNativeGuards(unittest.TestCase):
    def test_changed_sheet_side_cover_types_and_global_claims_raise(self):
        hostiles = (("tube", "parameter", ["-1", "0"]),
                    ("tube", "parameter", ["-1", "-1/16"]),
                    ("tube", "sheet_orientation", "independent-w2-minus-sheet"),
                    ("tube", "coordinate", "unmarked-arbitrary-coordinate"),
                    ("tube", "output", "normalized-regulator"),
                    ("overlap", "dimension", True), ("overlap", "dimension", 4),
                    ("overlap", "ordering", "reverse-AW"),
                    ("overlap", "total_sign", "K+J+N"),
                    ("overlap", "output", "global-categorical-Kahler-arrow"))
        for mode, key, value in hostiles:
            packet = h.fixture(mode)
            packet[key] = value
            with self.assertRaises(ValueError, msg=(mode, key)):
                h.receive_packet(packet)
        packet = h.fixture("overlap")
        packet["open_boxes"][1][0] = ["1/2", "3"]  # center p0 lies outside the overlap.
        with self.assertRaises(ValueError):
            h.receive_packet(packet)
        packet = h.fixture("overlap")
        packet["open_boxes"][1] = deepcopy(packet["open_boxes"][0])
        with self.assertRaises(ValueError):
            h.receive_packet(packet)
        packet = h.fixture("overlap")
        packet["alpha"]["terms"][0]["exponent"][0] = True
        with self.assertRaises(ValueError):
            h.receive_packet(packet)
        packet = h.fixture("overlap")
        packet["beta"]["terms"].append(deepcopy(packet["beta"]["terms"][0]))
        with self.assertRaises(ValueError):
            h.receive_packet(packet)
        for mode in ("tube", "overlap"):
            for key, value in (("automatic_promotions", False), ("unknown", True)):
                packet = h.fixture(mode)
                packet[key] = value
                with self.assertRaises(ValueError):
                    h.receive_packet(packet)

    def test_fixture_input_and_result_are_not_aliased(self):
        for mode in ("tube", "overlap"):
            packet = h.fixture(mode)
            before = deepcopy(packet)
            result = h.receive_packet(packet)
            self.assertEqual(packet, before)
            result["analysis"]["input"]["mode"] = "mutated"
            self.assertEqual(packet, before)
            if mode == "overlap":
                result["analysis"]["result"]["actual_open_boxes"][0][0][0] = "changed"
            self.assertEqual(packet, before)
            self.assertEqual(h.fixture(mode), before)
            self.assertFalse(result["standing_hard_gate_discharged"])


if __name__ == "__main__":
    unittest.main()
