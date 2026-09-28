import unittest
from theory305_family import checks
from theory305_discrepancy import moments,receipt


class GeometryTests(unittest.TestCase):
    def test_actual_wall_equations(self):
        value=checks()
        self.assertEqual(value['factorization_residual'],'0')
        self.assertEqual(value['row_change_determinant'],'-2*I')

    def test_component_degree_and_guard(self):
        value=checks()
        self.assertEqual(value['component_count']*value['component_degree'],value['total_degree'])
        self.assertFalse(value['new_integral_lattice_rank_claimed'])
        self.assertTrue(value['old_rational_interface_unchanged'])

    def test_same_carrier_volume_collision(self):
        left,right=receipt()['same_carrier_pair']
        self.assertEqual(left['volume'],right['volume'])
        self.assertNotEqual(left['relative_canonical'],right['relative_canonical'])

    def test_moment_identity_equal_case(self):
        value=moments(['1/5']*3)
        self.assertEqual(value['cauchy_residual'],'0')
        self.assertEqual(value['effective_support'],'3')

    def test_ample_scope_guards(self):
        for value in ([],[0],[-1],['1/2','1/2'],[0.2],[True]):
            with self.assertRaises(ValueError):moments(value)


if __name__=='__main__':unittest.main()
