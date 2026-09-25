import unittest
import sympy as S
from theory270_mellin import collision

class MellinTests(unittest.TestCase):
    def test_regular_jet(self):
        s,L,g,p,q=S.symbols('s L gamma psi psi1')
        A=(1-g*s+(g*g/2+S.pi**2/12)*s*s)**3
        B=1-p*s+(p*p+q)*s*s/2
        e=S.expand(A*B*(1-L*s+L*L*s*s/2)).coeff(s,2)
        self.assertEqual(S.expand(e-((L+3*g+p)**2+q+S.pi**2/2)/2),0)
    def test_native(self):self.assertEqual(collision('3/2','2')['required_regular_jet_order'],2)
    def test_bad_chamber(self):
        for a in ('0','1','2','-1'):
            with self.assertRaises(ValueError):collision(a,'1')
    def test_erasure(self):
        for kw in ({'order':1},{'left':'0'},{'branch':'sheet1'},{'right':'-1/2'}):
            with self.assertRaises(ValueError):collision('3/2','1',**kw)
    def test_bad_z(self):
        with self.assertRaises(ValueError):collision('3/2','0')
if __name__=='__main__':unittest.main()
