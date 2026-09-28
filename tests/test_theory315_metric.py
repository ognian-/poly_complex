import unittest
from copy import deepcopy
from itertools import product
import sympy as sp
from theory315_metric import primitive_basis,family,receive_family,receive_minimum,energy
class PrimitiveMetric(unittest.TestCase):
    def raw(self):return {'coefficient':'Z','receiver':'positive-three-state-integral-lattice','covector':[2,3,5],'boundary':7}
    def test_saturated(self):
        for b in ((2,3,5),(0,2,3),(0,0,-1),(-7,6,10),(6,10,15)):
            U=primitive_basis(b);self.assertEqual(abs(U.det()),1);self.assertEqual(sp.Matrix([b])*U,sp.Matrix([[1,0,0]]))
    def test_no_unit_coordinate(self):
        c=receive_minimum(receive_family(self.raw()));self.assertEqual(c['boundary'],7)
        for x in c['minimizers']:self.assertEqual(sum(a*z for a,z in zip((2,3,5),x)),7)
    def test_direct_box_control(self):
        for n in (-7,0,1,7):
            c=receive_minimum(receive_family({**self.raw(),'boundary':n}))
            box=[(energy(x),x) for x in product(range(-6,7),repeat=3) if sum(a*z for a,z in zip((2,3,5),x))==n]
            self.assertEqual(c['minimum'],min(v for v,x in box))
    def test_period(self):
        f=family((2,3,5));self.assertEqual(f['residues'][0]['correction'],'0')
        self.assertTrue(all(r['correction']!='0' for r in f['residues'][1:]))
    def test_bad_inputs(self):
        for b in ([2,4,6],[True,3,5],[0,0,0],[1,2]):
            with self.assertRaises(ValueError):receive_family({**self.raw(),'covector':b})
    def test_forged_family(self):
        f=deepcopy(receive_family(self.raw()));f['family']['determinant']=2
        with self.assertRaises(ValueError):receive_minimum(f)
    def test_literal_producer_consumer_composition(self):
        for b in ([2,3,5],[0,2,3],[0,0,-1]):
            for n in (-7,0,1,7):
                raw={**self.raw(),'covector':b,'boundary':n}
                produced=receive_family(raw)
                self.assertEqual(receive_minimum(produced)['boundary'],n)
                self.assertIs(type(produced['input']['covector']),list)
        with self.assertRaises(ValueError):
            receive_family({**self.raw(),'covector':(2,3,5)})
        self.assertEqual(abs(primitive_basis((2,3,5)).det()),1)
if __name__=='__main__':unittest.main()
