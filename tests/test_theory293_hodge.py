"""Exact positives, first-contact obstructions and hostile chart controls."""
from pathlib import Path
import sys
import unittest
import sympy as s

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from apoly import theory293_hodge as h


class FermatChart(unittest.TestCase):
    def test_genuine_monomial_basis(self):
        self.assertEqual(len(set(h.CHARACTERS)), 24)
        self.assertEqual([sum(sum(a) == 8*k for a in h.CHARACTERS) for k in (2, 3, 4)], [6, 12, 6])
        self.assertTrue(all(1 <= n <= 7 for a in h.CHARACTERS for n in a))

    def test_regular_chart_and_direct_reconstruction(self):
        change, matrix = h.regular_chart()
        self.assertEqual(s.factor(change.det()), 2**18/h.T**18)
        self.assertTrue(all(s.denom(v).subs(h.T, 0) != 0 for v in matrix))
        self.assertEqual(matrix.subs(h.T, 0), h.independent_fermat_connection())

    def test_old_chart_cannot_be_substituted(self):
        self.assertTrue(any(s.denom(v).subs(h.T, 0) == 0 for v in h.connection()))
        self.assertFalse(any(s.denom(v).subs(h.T, 0) == 0 for v in h.regular_chart()[1]))


class RationalCharacters(unittest.TestCase):
    def test_complete_galois_orbit_test(self):
        orbits = h.character_orbits()
        self.assertEqual(len(orbits), 6)
        self.assertTrue(all(len(q["orbit"]) == 4 for q in orbits))
        accepted = [q for q in orbits if q["rational_H22"]]
        self.assertEqual(len(accepted), 1)
        self.assertEqual(accepted[0]["representative"], (1, 1, 6, 5, 5, 6))
        self.assertEqual(accepted[0]["pole_orders"], [3]*4)

    def test_complex_F2_and_inverse_pairing_do_not_imply_rationality(self):
        self.assertEqual(sum(sum(alpha) <= 24 for alpha in h.CHARACTERS), 18)
        inverse_H22 = [a for a in h.CHARACTERS if sum(a) == 24 and sum((-n)%8 for n in a) == 24]
        self.assertEqual(len(inverse_H22), 12)
        rational = sum(len(q["orbit"]) for q in h.character_orbits() if q["rational_H22"])
        self.assertEqual(rational, 4)
        self.assertNotEqual(len(inverse_H22), rational)


class ActualSpecialCycles(unittest.TestCase):
    def test_literal_containment_and_intersection(self):
        data = h.special_cycles()
        self.assertEqual(data["Gram_A_B_C_D"], 32*s.eye(4))
        self.assertEqual(data["initial_residue_columns"].rank(), 4)

    def test_Fermat_automorphism_is_not_generic(self):
        x, T, z = h.x, h.T, h.ZETA
        F = x[0]**8+x[1]**8+x[3]**8+x[4]**8-x[2]**8-x[5]**8+T*(x[0]**4*x[1]**4-x[3]**4*x[4]**4)
        error = h.coefficient_reduce(F.subs(x[0], z*x[0])-F)
        self.assertEqual(error, -2*T*x[0]**4*x[1]**4)

    def test_volume_character_is_mandatory(self):
        P = h.special_cycles()["projected_determinants_A_B_C_D"][0]
        wrong = h.coefficient_reduce(P.subs(h.x[0], h.ZETA*h.x[0]))
        self.assertNotEqual(wrong, h.diagonal_pullback(P, 0))

    def test_paired_plane_negative_control_survives(self):
        self.assertEqual(h.linear_plane_obstruction()["nonzero_linear_plane_e_supports"], 0)


class HodgeContact(unittest.TestCase):
    def test_callable_order_guards(self):
        for invalid in (0, -1, True, s.Rational(1, 2), 1.0):
            with self.assertRaises(ValueError):
                h.response_jets(invalid)
        for invalid in (-1, True, s.Rational(1, 2), 1.0):
            with self.assertRaises(ValueError):
                h.contact_filtration(invalid)
        self.assertEqual(h.contact_filtration(0)["stages"][0]["rank"], 6)

    def test_full_differential_annihilator(self):
        data = h.contact_filtration()
        self.assertEqual([q["rank"] for q in data["stages"]], [6, 12, 14, 14, 14])
        self.assertEqual([q["complex_H22_kernel_dimension"] for q in data["stages"]], [12, 6, 6, 6, 6])
        self.assertTrue(all(q["nonzero_minor"] != 0 for q in data["stages"]))

    def test_response_jets(self):
        data = h.response_jets()
        self.assertEqual(data["first_nonzero_F2_response_orders_A_B_C_D"], [None, None, 1, 1])
        for n in (0, 2, 4):
            self.assertEqual(data["F2_quotient_Taylor_coefficients"][n], s.zeros(6, 4))
        self.assertEqual(data["complement_first_response_minor"], 75497472*h.ZETA**2)

    def test_tangent_kernel_on_actual_Hodge_space_is_old_plane(self):
        first = h.response_jets()["F2_quotient_Taylor_coefficients"][1]
        self.assertEqual(first.rank(), 2)
        self.assertEqual(s.Matrix.hstack(*first.nullspace()), s.eye(4)[:, :2])


if __name__ == "__main__":
    unittest.main(verbosity=2)
