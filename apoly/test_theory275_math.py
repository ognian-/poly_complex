import unittest
import sympy as s
from theory275_math import cyclic_laplacian, run

class TestMath(unittest.TestCase):
    def test_exact_receivers(self):
        self.assertEqual(run()['response_trace'],16)
    def test_product_not_sum(self):
        a=cyclic_laplacian(3);I=s.eye(3)
        prod=s.kronecker_product(a,a)
        direct=s.kronecker_product(a,I)+s.kronecker_product(I,a)
        self.assertEqual(9-prod.rank(),5)
        self.assertEqual(9-direct.rank(),1)
    def test_wrong_finite_determinant(self):
        self.assertEqual(cyclic_laplacian(5).det(),0)
    def test_aliasing_guard(self):
        self.assertEqual(s.trace(cyclic_laplacian(3)**3)/3,18)
        self.assertNotEqual(18,20)

if __name__=='__main__':unittest.main()
