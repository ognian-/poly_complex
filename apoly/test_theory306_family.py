import unittest
from fractions import Fraction
from theory306_family import checks, chern_ratio, determinant, gram


class NativeComponentIntersectionTests(unittest.TestCase):
    def test_chern_self_and_excess(self):
        self.assertEqual(chern_ratio((2, 2, 4, 1), (8,), 3), [1, 1, 20, -124])
        self.assertEqual(chern_ratio((2, 2, 4), (8,), 2), [1, 0, 20])
        self.assertEqual(checks()['family_self_intersection'], -4096)

    def test_actual_four_are_distinguished(self):
        packet = checks()
        self.assertEqual(packet['component_minus_quarter_family_square'], '-1728')
        self.assertNotEqual(determinant(gram(4, True)), 0)
        self.assertFalse(packet['component_in_Q_span_of_h3_and_family'])

    def test_eight_component_relation_and_index(self):
        self.assertEqual(determinant(gram(8, True)), 0)
        self.assertEqual(abs(determinant(gram(8))) / abs(determinant(gram(7, True))), 16 ** 2)
        # The only dependence in the nine-generator packet is (-16,1,...,1).
        relation = [-16] + [1] * 8
        self.assertEqual([sum(x*y for x, y in zip(row, relation)) for row in gram(8, True)], [0] * 9)
        packet = checks()
        self.assertEqual(8 * abs(determinant(packet['primitive_basis_gram'])), abs(determinant(gram(7, True))))

    def test_excess_is_not_proper_intersection(self):
        # Omitting the Cartier normal O(1) gives c2=20 accidentally, but
        # assigning degree16 to the intersection discards its rank2 excess.
        self.assertNotEqual(checks()['distinct_intersection'], 16)
        self.assertFalse(checks()['hostile_controls']['proper_intersection_assumed'])

    def test_literal_guards_and_no_saturation(self):
        for count in (True, 0, 9, '4'):
            with self.assertRaises(ValueError):
                gram(count)
        with self.assertRaises(ValueError):
            chern_ratio((0,), (8,), 2)
        self.assertFalse(checks()['ambient_integral_saturation_proved'])


if __name__ == '__main__':
    unittest.main()
