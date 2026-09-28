import unittest
from theory301_probe import fixtures,hostiles
from theory301_interfaces import active_inverse_service,active_probe_service,octic_blocks_service,engine

class LiteralInterfaces(unittest.TestCase):
    def test_positive_receivers(self):
        for f,fun in zip(fixtures(),(active_inverse_service,active_probe_service,octic_blocks_service)):
            self.assertEqual(fun(f[4])['automatic_promotions'],0)
    def test_all_hostiles(self):
        for name,fun,v in hostiles():
            with self.subTest(name=name),self.assertRaises(ValueError):fun(v)
    def test_counts(self):
        e=engine([]);self.assertEqual((len(e._rules),len(e._interfaces)),(137,143))
    def test_recipe_not_effective_periods(self):
        self.assertFalse(octic_blocks_service(fixtures()[2][4])['numerical_period_basis_constructed'])

if __name__=='__main__':unittest.main()
