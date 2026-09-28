import copy
import unittest
import sympy as s
from theory305_metric import fixture, extract
from theory306_metric import certify_witness, from_enclosure, search, response, rational_grid


class CorrelatedMetricTests(unittest.TestCase):
    def test_two_apex_noncentral_measurements_produce_shared_witness(self):
        request, geometry = fixture(perturb=True)
        result = from_enclosure(**request)
        self.assertFalse(result['enclosure']['native_existence_certified'])
        found = result['existence_search']
        self.assertTrue(found['native_existence_certified'])
        self.assertEqual(found['checked'], 1)
        self.assertGreater(s.Rational(found['witness']['minimum_entry_slack']), 0)

    def test_one_apex_signed_position(self):
        geometry = [(s.Rational(-2, 3), s.Rational(2, 5))]
        rows = []
        for z in (-1, -3):
            R = response(s.Integer(2), [s.Integer(1)], geometry, s.Integer(z))
            R += s.Rational(1, 10**15)*s.eye(2)
            rows.append({'z': z, 'response': [[str(v) for v in R.row(i)] for i in range(2)],
                         'entry_error': '1/100000000000000'})
        result = from_enclosure(2, [1], rows)
        witness = result['existence_search']['witness']['geometry'][0]
        self.assertEqual((witness['position'], witness['height']), ('-2/3', '2/5'))

    def test_collision_exists_even_when_separated_enclosure_refuses(self):
        request, geometry = fixture(epsilon=1, perturb=True)
        with self.assertRaises(ValueError):
            extract(**request)
        witness = certify_witness(**request, geometry=[list(v) for v in geometry])
        self.assertTrue(witness['native_existence_certified'])

    def test_every_matrix_sample_must_pass(self):
        request, geometry = fixture(error='0')
        request = copy.deepcopy(request)
        for i in range(2):
            for j in range(2):
                old = s.Rational(request['samples'][-1]['response'][i][j])
                request['samples'][-1]['response'][i][j] = str(old+(1 if i == j else -1))
        with self.assertRaisesRegex(ValueError, 'sample entry'):
            certify_witness(**request, geometry=[list(v) for v in geometry])

    def test_small_denominator_failure_is_not_nonexistence(self):
        request, geometry = fixture(perturb=True)
        result = from_enclosure(**request, denominator_cap=2)
        failure = result['existence_search']
        self.assertFalse(failure['native_existence_certified'])
        self.assertFalse(failure['global_real_nonexistence_claimed'])
        self.assertEqual(failure['finite_grid_size'], 0)
        self.assertTrue(certify_witness(**request, geometry=[list(v) for v in geometry])['native_existence_certified'])

    def test_checker_budget_and_exact_grid_exhaustion(self):
        request, _ = fixture(error='0')
        boxes = [{'position': [0, 0], 'height': [1, 2]}]*2
        result = search(**request, parameter_boxes=boxes, denominator_cap=2, checker_budget=1)
        self.assertEqual(result['status'], 'checker-budget-exhausted')
        result = search(**request, parameter_boxes=boxes, denominator_cap=2, checker_budget=100)
        self.assertEqual(result['status'], 'no-witness-in-finite-grid')
        self.assertFalse(result['global_real_nonexistence_claimed'])

    def test_grid_is_complete_and_deduplicated(self):
        values = rational_grid((s.Rational(-1, 2), s.Rational(1, 2)), 3)
        self.assertEqual(set(values), {s.Rational(-1, 2), s.Rational(-1, 3), 0, s.Rational(1, 3), s.Rational(1, 2)})

    def test_guards(self):
        request, geometry = fixture()
        for bad in (True, 0.25, '1/0', str(2**513)):
            with self.assertRaises(ValueError):
                certify_witness(**dict(request, epsilon=bad), geometry=[list(v) for v in geometry])
        with self.assertRaises(ValueError):
            certify_witness(**request, geometry=[[0, 0], [0, 1]])
        with self.assertRaises(ValueError):
            certify_witness(**dict(request, codes=[1, 1]), geometry=[list(v) for v in geometry])


if __name__ == '__main__':
    unittest.main()
