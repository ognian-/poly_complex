import unittest
from theory294_work2 import audit,boundary

class Work2Products(unittest.TestCase):
    def test_native_product_signs(self):
        self.assertFalse(audit()['exact_order_of_W_proved'])
    def test_all_product_d_squared(self):
        for a in ('Z','F'):
            for b in ('eta','C'):
                self.assertEqual(boundary(boundary({(a,b):1})),{})
    def test_sign_is_not_optional(self):
        self.assertEqual(boundary({('Z','C'):1}),{('Z','eta'):2})
        self.assertEqual(boundary({('F','C'):1}),{('Z','C'):2,('F','eta'):-2})

if __name__=='__main__':unittest.main()
