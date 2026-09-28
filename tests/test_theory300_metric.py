import unittest
import sympy as s
from theory300_metric import singular_stop, response, residue_moments, evidence


class SingularMetric(unittest.TestCase):
    def test_two_native_lifts(self):
        p = singular_stop(s.Rational(1, 2), s.Rational(1, 2), 0, -1, 0)
        self.assertEqual({tuple(x) for x in p["directions"]}, {(-1, 0), (0, -1)})

    def test_positive_radii_no_lift(self):
        p = singular_stop(s.Rational(1, 2), s.Rational(1, 2), s.Rational(6, 25), -s.Rational(31, 25), 0)
        self.assertEqual(p["real_lift_count"], 0)
        self.assertEqual(p["sphere_defect"], -s.Rational(119, 1250))

    def test_tangent_positive_radius(self):
        p = singular_stop(s.Rational(12, 25), 1, -s.Rational(39, 25), s.Rational(24, 25), s.Rational(7, 50))
        self.assertEqual(p["directions"], [s.Matrix([s.Rational(3, 5), s.Rational(4, 5)])])

    def test_zero_row_edge_case(self):
        p = singular_stop(0, 1, 0, -3, s.Rational(1, 2))
        self.assertEqual(p["directions"], [s.Matrix([0, -1])])

    def test_inconsistent_native_linear_system(self):
        p = singular_stop(s.Rational(1, 2), 1, 0, 0, 0)
        self.assertEqual(p["status"], "inconsistent")

    def test_not_singular_rejected(self):
        with self.assertRaises(ValueError):
            singular_stop(s.Rational(1, 2), 1, 0, 0, 1)

    def test_distinct_poles_recover_positions(self):
        p = response([(-2, 1), (3, 2)])
        vals = [residue_moments(a, r)["unordered_positions"] for a, r in p["unsigned_pole_residues"].items()]
        self.assertEqual(vals, [[-2], [3]])

    def test_pair_recovery(self):
        p = response([(-1, 1), (4, 1)])
        self.assertEqual(residue_moments(s.Rational(1, 2), p["unsigned_pole_residues"][s.Rational(1, 2)])["unordered_positions"], [-1, 4])

    def test_three_apex_collision(self):
        a = response([(x, s.Rational(1, 2)) for x in (-1, 0, 1)])
        b = response([(x, s.Rational(1, 2)) for x in (-s.Rational(5, 7), -s.Rational(3, 7), s.Rational(8, 7))])
        self.assertEqual((a["response"]-b["response"]).applyfunc(s.simplify), s.zeros(2))
        m = residue_moments(1, a["unsigned_pole_residues"][1])
        self.assertEqual((m["multiplicity"], m["fibre_dimension"]), (3, 1))
        self.assertFalse(m["individual_geometry_recovered"])

    def test_identical_positions(self):
        p = response([(2, 1)]*4)
        m = residue_moments(s.Rational(1, 2), p["unsigned_pole_residues"][s.Rational(1, 2)])
        self.assertEqual(m["unordered_positions"], [2]*4)

    def test_equal_radical_heights_share_one_pole(self):
        a, b = s.sqrt(3-2*s.sqrt(2)), s.sqrt(2)-1
        p = response([(0,a),(1,b)])
        self.assertEqual(len(p["unsigned_pole_residues"]), 1)
        pole, residue = next(iter(p["unsigned_pole_residues"].items()))
        self.assertEqual(residue_moments(pole,residue)["multiplicity"], 2)

    def test_hostile_non_native_residue(self):
        for a, r in [(1, s.eye(2)), (1, s.Matrix([[1, 0], [0, -1]])),
                     (1, s.Matrix([[s.Rational(1, 2), 0], [0, 0]]))]:
            if r == s.eye(2):
                self.assertEqual(residue_moments(a, r)["multiplicity"], 2)
            else:
                with self.assertRaises(ValueError):
                    residue_moments(a, r)

    def test_exact_guards(self):
        for apices in ([], [(0, 0)], [(0, -1)], [(0.5, 1)]):
            with self.assertRaises(ValueError):
                response(apices)

    def test_evidence(self):
        self.assertEqual(evidence()["singular_lift_counts"], [2, 0, 1, 1])


if __name__ == "__main__":
    unittest.main()
