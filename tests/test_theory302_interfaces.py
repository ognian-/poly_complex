import unittest
from theory302_probe import fixtures,hostiles
from theory302_interfaces import interval_service,join_service,words_service

class Interfaces(unittest.TestCase):
    def test_interval(self):
        r=interval_service(fixtures()[0][4]);self.assertFalse(r['result']['native_realization_certified'])
    def test_join(self):
        r=join_service(fixtures()[1][4]);self.assertTrue(r['result']['all_parameter_values_contained'])
        self.assertIn('a^4=2',r['result']['algebraic_constants']['relations'])
    def test_words(self):
        r=words_service(fixtures()[2][4]);self.assertEqual(len(r['result']['terms']),5)
    def test_hostiles(self):
        for name,fn,v in hostiles():
            with self.subTest(name=name),self.assertRaises(ValueError):fn(v)
