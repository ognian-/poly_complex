import unittest
from itertools import product
import sympy as sp
import theory347_specialization as native


class FiniteSpecialization(unittest.TestCase):
    def test_retained_point_thickness(self):
        for p, r in product((2, 3, 5, 7), range(1, 5)):
            packet = native.fixture('point')
            packet.update(p=p, r=r)
            result = native.analyze(packet)
            self.assertEqual(result['degrees'][0]['horizontal_lengths'], [r, r])
            self.assertEqual(result['degrees'][0]['vertical_length'], 2*r)

    def test_collision_torsion_by_independent_smith(self):
        from sympy.matrices.normalforms import smith_normal_form
        for r, a, b in product((1, 2, 3), (1, 2, 3), (1, 2, 3)):
            packet = native.fixture()
            packet.update(r=r, a=a, b=b)
            result = native.analyze(packet)
            p = packet['p']
            matrix = sp.Matrix([[p**(2*r), 0], [0, -p**b], [0, p**a]])
            smith = smith_normal_form(matrix, domain=sp.ZZ)
            independent = sum(native.vertical_order(smith[i, i], p) for i in range(2))
            self.assertEqual(independent, result['degrees'][0]['vertical_length'])
            self.assertEqual(result['degrees'][0]['horizontal_lengths'], [r, r])
            self.assertEqual(result['degrees'][1]['horizontal_lengths'], [0, 0])
            self.assertEqual(result['degrees'][1]['vertical_length'], min(a, b))

    def test_coefficient_and_finite_guards(self):
        for key, value in [('p', True), ('p', 4), ('r', 0), ('a', 7),
                           ('coefficient', 'A_inf'), ('automatic_promotions', True),
                           ('specialization', 'xi1=xi2=p')]:
            packet = native.fixture()
            packet[key] = value
            with self.assertRaises(ValueError):
                native.receive_packet(packet)


if __name__ == '__main__':
    unittest.main()
