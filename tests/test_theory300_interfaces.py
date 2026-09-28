import unittest
from theory300_probe import fixtures,hostiles
from theory300_interfaces import singular_service,response_service,fermat_route_service

class Interfaces(unittest.TestCase):
    def test_native_singular(self):
        self.assertEqual(singular_service(fixtures()[0][4])['result']['real_lift_count'],2)
    def test_response_fibre_retained(self):
        self.assertFalse(response_service(fixtures()[1][4])['all_individual_geometry_recovered'])
    def test_recipe_not_numerical_cycle(self):
        r=fermat_route_service(fixtures()[2][4])
        self.assertEqual(r['orbit_rank'],4)
        self.assertFalse(r['numerical_cycle_basis_constructed'])
    def test_hostiles(self):
        for name,fn,v in hostiles():
            with self.subTest(name=name),self.assertRaises(ValueError):fn(v)

if __name__=='__main__':unittest.main()
