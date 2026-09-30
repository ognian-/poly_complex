import unittest
from theory328_marked import *


class MarkedTests(unittest.TestCase):
    def test_graph(self):
        r=receive_packet(fixture())
        self.assertEqual(len(r['full_marked_H4_Pluecker_class']),70)
        self.assertEqual(len(r['tropical_H2_Pluecker_class']),6)
        self.assertEqual(r['complex_projection_degrees'],[1,9])
        self.assertEqual(r['ordinary_degree_preserving_H4_pushforward'],0)
    def test_fibre_orientation(self):
        p=fixture();p['fibre_orientation']='erased'
        with self.assertRaises(ValueError):receive_packet(p)
    def test_degree_guard(self):
        p=fixture();p['operator']='degree-preserving chain map'
        with self.assertRaises(ValueError):receive_packet(p)
    def test_parameter(self):
        p=fixture();p['parameter']='-2'
        with self.assertRaises(ValueError):receive_packet(p)


if __name__=='__main__':unittest.main()
