import unittest
from theory258_constructors import GuardError
from theory284_native import receiver, engine
from theory284_spectral import moment12


class FramedDepthTests(unittest.TestCase):
    def test_actual_words(self):
        for m in range(9):
            for sign in (-1, 1):
                r = receiver({'m': m, 'c': 2, 'phase': sign, 'coefficient': 'Z'})
                n = r['first_order']
                self.assertEqual(r['first_response'], moment12(m, n, 2, sign)[0])
                self.assertEqual(moment12(m, n-1, 2, sign)[0], 0)
    def test_guards(self):
        base = {'m': 7, 'c': 2, 'phase': -1, 'coefficient': 'Z'}
        for change in [{'m': True}, {'m': -1}, {'m': 65}, {'c': True}, {'c': 0},
                       {'c': 5}, {'phase': True}, {'phase': 0}, {'phase': 1.0},
                       {'coefficient': 'Q'}, {'extra': 'ghost'}]:
            with self.assertRaises(GuardError):
                receiver({**base, **change})
    def test_exact_literal_fields(self):
        with self.assertRaises(GuardError):
            receiver({'m': 1, 'c': 1, 'phase': 1})
        with self.assertRaises(GuardError):
            receiver(None)
    def test_inheritance(self):
        e = engine([])
        self.assertEqual((len(e._rules), len(e._interfaces)), (87, 93))
        self.assertIn('unit-pole-separation-exact', e._rules)
        self.assertIn('free-matrix-trace-exact', e._rules)


if __name__ == '__main__':
    unittest.main()
