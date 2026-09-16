#!/usr/bin/env python3
import unittest

from theory165_dynamics import (
    add_energy, atlas_signed_census, compose_partial, energy_word,
    finite_arithmetic_dynamics, shift_table,
)


class Theory165DynamicsTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.signed = atlas_signed_census()
        cls.arithmetic = finite_arithmetic_dynamics()

    def test_atlas_census(self):
        self.assertEqual(sum(self.signed["counts"].values()),
                         self.signed["higher_cells_scanned"])
        self.assertEqual(self.signed["counts"]["unit-cycle"], 38)
        self.assertFalse(self.signed["chart"]["boundary_square_failures"])

    def test_energy(self):
        for m in (2, 3, 5, 6, 10):
            for n in range(1, 20):
                self.assertEqual(energy_word(m*n), add_energy(energy_word(m), energy_word(n)))

    def test_partial_semigroup(self):
        for m in (2, 3, 5):
            for k in (2, 3, 5):
                self.assertEqual(compose_partial(shift_table(80, m), shift_table(80, k)),
                                 shift_table(80, m*k))

    def test_arithmetic(self):
        self.assertTrue(self.arithmetic["multiplication_shifts"]["all_exact"])
        self.assertTrue(self.arithmetic["energy_derivation"]["all_exact"])
        self.assertTrue(self.arithmetic["cyclotomic_covariance"]["all_exact"])
        self.assertTrue(self.arithmetic["dirichlet_inverse"]["unit_exact"])
        self.assertTrue(self.arithmetic["factor_complex_heat"]["all_euler_equal"])

    def test_scope(self):
        scope = self.arithmetic["scope"]
        self.assertTrue(scope["algebraic_finite_support_gateway"])
        self.assertFalse(scope["full_Bost_Connes_Cstar_system"] or scope["KMS_classification"])
        self.assertFalse(scope["prime_asymptotics"])
        self.assertFalse(self.arithmetic["bit_complexity"]["efficient_integer_factorization_algorithm"])


if __name__ == "__main__":
    unittest.main()
