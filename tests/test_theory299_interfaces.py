import unittest
from theory299_probe import fixtures,hostiles
from theory299_interfaces import engine,stop_service,triangle_service,gauge_service

class InterfaceTests(unittest.TestCase):
    def test_guards(self):
        for name,fn,v in hostiles():
            with self.subTest(name=name),self.assertRaises(ValueError):fn(v)
    def test_gauge_separation(self):
        r=gauge_service(fixtures()[2][4]);self.assertTrue(r['full_conjugation_image_invariant'])
        self.assertFalse(r['original_conjugation_equivariant'])
    def test_triangle(self):
        r=triangle_service(fixtures()[1][4]);self.assertEqual(r['interface_energy'],[['5/8','-5/8'],['-5/8','5/8']])
    def test_counts(self):
        e=engine([]);self.assertEqual((len(e._rules),len(e._interfaces)),(131,137))
    def test_stop(self):self.assertEqual(stop_service(fixtures()[0][4])['automatic_promotions'],0)

if __name__=='__main__':unittest.main()
