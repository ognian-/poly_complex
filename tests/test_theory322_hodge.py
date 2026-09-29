"""Independent literal geometry, class normalization and divisor hostiles."""
from copy import deepcopy
from fractions import Fraction as F
from pathlib import Path
import sys
import unittest
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "apoly"))
import theory322_hodge as r


class Hodge322Tests(unittest.TestCase):
    def test_actual_planes_and_primitive_class(self):
        o = r.receive_packet(r.fixture())
        self.assertEqual(o["middle_intersection_matrix"], [[1, 0], [0, 1]])
        self.assertEqual(o["primitive_eta_coefficient"], "1")
        self.assertEqual(o["primitive_square"], "2")
        self.assertTrue(o["outside_divisor_products"])
        self.assertFalse(o["native_octic_map_supplied"])

    def test_actual_family_endpoints_and_rank(self):
        for parameter in (["1", "0"], ["0", "1"], ["2", "-3"], ["1/2", "2/3"]):
            o = r.receive_packet({**r.fixture(), "family_parameter": parameter})
            f = r.matrix(o["family_matrix"], 6, 3)
            self.assertEqual(r.rank(f), 3)
            self.assertEqual(r.multiply(r.multiply(r.transpose(f), r.POLAR), f), r.zeros(3, 3))
        start = r.receive_packet({**r.fixture(), "family_parameter": ["1", "0"]})
        self.assertEqual(start["family_matrix"], r.encode(r.PLANE_A))
        end = r.matrix(r.receive_packet({**r.fixture(), "family_parameter": ["0", "1"]})["family_matrix"], 6, 3)
        self.assertEqual(r.rank([x+y for x, y in zip(end, r.columns((0, 4, 5)))]), 3)

    def test_rational_normalization_and_divisor_control(self):
        a = r.receive_packet({**r.fixture(), "cycle_coefficients": ["1", "0"]})
        self.assertEqual(a["primitive_projection_in_AB"], ["1/2", "-1/2"])
        self.assertEqual(a["integral_h2_eta_sublattice_index"], 2)
        h2 = r.receive_packet({**r.fixture(), "cycle_coefficients": ["1", "1"]})
        self.assertFalse(h2["outside_divisor_products"])
        self.assertEqual(h2["primitive_square"], "0")
        self.assertEqual(h2["cycle_square"], "2")

    def test_projector_and_normal_chern_class_independently(self):
        p = [[F(1,2), F(-1,2)], [F(-1,2), F(1,2)]]
        self.assertEqual(r.multiply(p, [[1], [1]]), [[0], [0]])
        self.assertEqual(r.multiply(p, [[1], [-1]]), [[1], [-1]])
        # (1+2H)*(1+H+H^2)=(1+H)^3 modulo H^3.
        self.assertEqual(r.polynomial_multiply([1, 2], [1, 1, 1])[:3], [1, 3, 3])

    def test_quadric_receiver_hostiles(self):
        bad = [("coefficient", "Z"), ("field", "finite field"),
               ("quadric", "sum x_i^2"), ("divisor_span", "selected coordinate divisors"),
               ("normalization", "eta square 1"), ("family_parameter", ["0", "0"]),
               ("cycle_coefficients", ["1.0", "-1"]),
               ("polar_matrix", r.encode(r.zeros(6, 6))),
               ("plane_B", r.encode(r.PLANE_A))]
        for key, value in bad:
            p = r.fixture(); p[key] = value
            with self.assertRaises(ValueError, msg=(key, value)): r.receive_packet(p)

    def test_closed_higher_cycle_and_exact_nodes(self):
        o = r.receive_packet(r.fixture("higher"))
        self.assertEqual(o["normalization_polynomial_defect"], ["0"])
        self.assertEqual(o["nodal_component_divisor"], [1, -1])
        self.assertEqual(o["exceptional_component_divisor"], [-1, 1])
        self.assertEqual(o["total_boundary"], [0, 0])
        self.assertEqual(o["node_identifications"][0], {"node":"P_plus", "u":"i", "v":"-1"})
        self.assertEqual(o["elliptic_j_invariant"], "21952/9")
        self.assertTrue(o["rational_noninteger_j_excludes_CM"])
        self.assertFalse(o["regulator_nonzero_at_supplied_parameter_certified"])
        self.assertFalse(o["regulator_indec_at_supplied_parameter_certified"])

    def test_normalization_identity_on_independent_rational_points(self):
        for a in (F(3), F(-3,2), F(2), F(7,3)):
            r.receive_packet({**r.fixture("higher"), "parameter":str(a)})
            for u in (F(0), F(1), F(2), F(-3)):
                if u*u == a: continue
                x, z = (a*u*u-1)/(u*u-a), u*(a*a-1)/(u*u-a)
                y = (x-1)*z
                self.assertEqual(z*z, (x-a)*(a*x-1))
                self.assertEqual(y*y, (x-1)**2*(x-a)*(a*x-1))
                if x != a: self.assertEqual(z/(x-a), u)

    def test_tangent_conic_and_orientation(self):
        for a in (F(3), F(-3,2), F(2)):
            b2 = -(a-1)**2
            for v in (F(-1), F(1), F(0), F(2)):
                # Y=b*v; the square is represented exactly without a float i.
                self.assertEqual(b2*v*v, b2*(1-(1-v*v)))
            for m in (-3, 0, 2):
                o = r.receive_packet({**r.fixture("higher"), "parameter":str(a),
                                      "component_multiplicities":[m,m]})
                self.assertEqual(o["loop_valuation_with_fixed_orientation"], m)
                self.assertEqual(o["total_boundary"], [0,0])

    def test_CM_point_closure_does_not_certify_regulator(self):
        o = r.receive_packet({**r.fixture("higher"), "parameter":"2"})
        self.assertEqual(o["elliptic_j_invariant"], "1728")
        self.assertFalse(o["rational_noninteger_j_excludes_CM"])
        self.assertTrue(o["closed_higher_cycle"])
        self.assertFalse(o["regulator_indec_at_supplied_parameter_certified"])

    def test_higher_hostiles(self):
        bad = [("parameter", "0"), ("parameter", "1"), ("parameter", "-1"),
               ("parameter", True), ("parameter", "6/2"),
               ("component_multiplicities", [1,0]), ("component_multiplicities", [1,-1]),
               ("component_multiplicities", [True,True]),
               ("exceptional_function", "(v+1)/(v-1)"),
               ("resolution", "singular affine model only"),
               ("requested_claim", "regulator nonzero at numeric parameter"),
               ("field", "Q"), ("nodal_function", "constant")]
        for key, value in bad:
            p=r.fixture("higher"); p[key]=value
            with self.assertRaises(ValueError, msg=(key,value)):r.receive_packet(p)

    def test_injected_claim_and_aliasing(self):
        for mode in ("quadric", "higher"):
            p=r.fixture(mode);p["benchmark_discharged"]=True
            with self.assertRaises(ValueError):r.receive_packet(p)
            p=r.fixture(mode);saved=deepcopy(p);o=r.receive_packet(p)
            o["input"]["coefficient"]="Z"
            self.assertEqual(p,saved)


if __name__ == "__main__": unittest.main()
