import unittest
from copy import deepcopy
from theory329_work2 import *

class NativeChains(unittest.TestCase):
    def test_trace(self):
        c=receive_packet(fixture());self.assertTrue(c['native_geometric_chain_constructed'])
        self.assertFalse(c['finite_singular_triangulation_emitted'])
        self.assertEqual([x['multiplicity'] for x in c['central_components']],[1,1,1])
    def test_cube_boundaries(self):
        for d in range(1,5):self.assertFalse(boundary(boundary(cube(d))))
        self.assertFalse(torus_push(boundary(cube(4)),GRAPH))
    def test_cap(self):
        c=receive_packet(fixture('marked'));self.assertEqual(c['pluecker_class'][-1][1],'-3')
        self.assertEqual(c['boundary_cap_push'],0);self.assertEqual(c['cap_push_degree'],2)
    def test_subdivision(self):
        for d in range(1,4):
            c=cube(d);self.assertEqual(boundary(subdivide(c)),subdivide(boundary(c)))
            self.assertFalse(add(boundary(homotopy(c)),homotopy(boundary(c)),scale(subdivide(c),-1),c))
    def test_orientation_hostile(self):
        p=fixture('marked');p['fibre_cocycle']='dr1 wedge dr2'
        with self.assertRaises(ValueError):receive_packet(p)
    def test_fake_finite_trace(self):
        p=fixture();p['representation']='triangulated'
        with self.assertRaises(ValueError):receive_packet(p)
    def test_immutable(self):
        p=fixture('marked');q=deepcopy(p);receive_packet(p);self.assertEqual(p,q)
    def test_matrix_and_degenerate_faces(self):
        p=fixture('marked');p['graph_matrix'][0][0]=True
        with self.assertRaises(ValueError):receive_packet(p)
        s=((F(0),),(F(0),),(F(1),))
        self.assertEqual(boundary({s:1}),{((F(0),),(F(0),)):1})
        self.assertFalse(boundary(boundary({s:1})))

if __name__=='__main__':unittest.main()
