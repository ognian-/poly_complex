import unittest
from theory310_interfaces import SPECS
from theory310_probe import fixtures
class Interfaces(unittest.TestCase):
    def test_four_literal_services(self):
        for row,spec in zip(fixtures(),SPECS):
            result=spec[3](row[4]);self.assertEqual(result.get('automatic_promotions'),0)
    def test_receiver_guards(self):
        for row,spec in zip(fixtures(),SPECS):
            for key,value in [('receiver','historical-record'),('coefficient','R')]:
                with self.assertRaises(ValueError):spec[3]({**row[4],key:value})
    def test_recipe_not_cycle_equations(self):
        r=SPECS[0][3](fixtures()[0][4]);self.assertEqual(r['output_kind'],'guarded-correspondence-recipe')
        self.assertFalse(r['is_expanded_native_cycle_equation'])
    def test_matrix_not_chow(self):
        r=SPECS[3][3](fixtures()[3][4]);self.assertIn('no supplied Chow factor',r['scope'])
    def test_warm_proof_helper_change(self):
        from unittest.mock import patch
        import theory310_runtime as runtime
        actual=runtime.file_sha
        def changed(path):
            return 'changed' if path.name=='theory307_integral.py' else actual(path)
        for row,spec in list(zip(fixtures(),SPECS))[1:3]:
            spec[3](row[4])
            with patch.object(runtime,'file_sha',side_effect=changed):
                with self.assertRaises(ValueError):spec[3](row[4])
