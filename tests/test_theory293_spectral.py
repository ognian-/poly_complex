import unittest
import sympy as s
from theory293_spectral import construct
from theory292_spectral import recover_noisy
class SpectralTests(unittest.TestCase):
    def test_native(self):
        cb,P,d,r=construct((1,2),s.Integer(1),1,s.eye(2),{})
        self.assertEqual(recover_noisy(cb,2,7,s.Integer(1),P,d)['word'],[1,2])
    def test_large_noise(self):
        with self.assertRaises(ValueError):construct((1,2),1,1,s.eye(2),{(1,):s.eye(2)})
    def test_float(self):
        with self.assertRaises(ValueError):construct((1,2),1,1,s.eye(2),{(1,):s.Matrix([[0.1,0],[0,0]])})
    def test_word(self):
        with self.assertRaises(ValueError):construct((1,-1),1,1,s.eye(2),{})
    def test_frame(self):
        with self.assertRaises(ValueError):construct((1,2),1,1,2*s.eye(2),{})
if __name__=='__main__':unittest.main()
