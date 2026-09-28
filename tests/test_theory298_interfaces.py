import unittest
from copy import deepcopy
from theory298_interfaces import RULES, engine, nested_service, relative_service, overlap_service
from theory298_probe import fixtures, hostile_cases
from theory298_sketch import charts


class InterfaceTests(unittest.TestCase):
    def test_masked_curvature_is_not_quasi_isomorphism(self):
        result = nested_service(fixtures()[0][4])
        self.assertFalse(result['intermediate_curvature_zero'])
        self.assertTrue(result['final_curvature_zero'])
        self.assertEqual(result['result']['intermediate_curvature'], [['1'], ['0']])
        self.assertEqual(result['result']['source_betti'], [1, 1, 0])
        self.assertEqual(result['result']['final_betti'], [1, 0, 0])
        self.assertTrue(result['result']['combined_is_chain_map'])
        self.assertFalse(result['quasi_isomorphism_inferred'])
        self.assertFalse(result['kernel_acyclicity_verified'])

    def test_relative_not_full_moment(self):
        result = relative_service(fixtures()[1][4])
        self.assertFalse(result['result']['full_moment_preserved'])
        self.assertEqual(result['result']['relative_moment_residual'], [['0', '0'], ['0', '0']])
        self.assertEqual(result['result']['full_moment_residual'], [['-9/25', '0'], ['0', '9/25']])
        self.assertEqual(result['result']['relative_gauge_complex_commutant_dimension'], 1)
        self.assertFalse(result['full_unitary_gauge_equivalence_inferred'])

    def test_noncentral_full_moment_is_nonzero(self):
        value = {'a': [[0, 0, 1, 0], [0, 0, 0, 1], [0, 0, 0, 0], [0, 0, 0, 0]],
                 'blocks': [[[0, '3/5', 0, 0], ['3/5', 0, 0, 0], [0, 0, 0, '3/5'], [0, 0, '3/5', 0]],
                            [['4/5', 0, 0, 0], [0, '-4/5', 0, 0], [0, 0, '-4/5', 0], [0, 0, 0, '4/5']]],
                 'coefficient': 'Q', 'receiver': 'finite-rational-relative-gauge'}
        result = relative_service(value)['result']
        self.assertTrue(result['bistochastic'])
        self.assertTrue(result['full_moment_preserved'])
        self.assertEqual(result['moment_before'], [['1', '0', '0', '0'], ['0', '1', '0', '0'],
                                                   ['0', '0', '-1', '0'], ['0', '0', '0', '-1']])

    def test_relative_service_needs_K_but_not_unital(self):
        value = {'a': [[0, 1], [0, 0]], 'blocks': [[[1, 0], [0, 0]], [[0, 1], [0, 0]]],
                 'coefficient': 'Q', 'receiver': 'finite-rational-relative-gauge'}
        result = relative_service(value)['result']
        self.assertFalse(result['bistochastic'])
        self.assertEqual(result['relative_moment_residual'], [['0', '0'], ['0', '0']])

    def test_fixed_addressed_response(self):
        value = fixtures()[2][4]
        result = overlap_service(value)
        swapped = overlap_service({**value, 'weights': [3, 2]})
        self.assertEqual(result['result']['determinant'], '1536')
        self.assertEqual(result['result']['face_order'], [[0, 1, 2], [1, 2, 3]])
        self.assertEqual(result['result']['characteristic_polynomial'], swapped['result']['characteristic_polynomial'])
        self.assertNotEqual(result['result']['response'], swapped['result']['response'])
        self.assertEqual(result['result']['response_pole_polynomial'], 'z**2 - 11*z + 27')
        self.assertTrue(result['result']['sequential_equals_joint'])
        self.assertFalse(result['arbitrary_native_filler_inferred'])

    def test_positive_fractional_response(self):
        value = {**fixtures()[2][4], 'weights': ['1/2', '3/4']}
        self.assertEqual(overlap_service(value)['result']['determinant'], '96')

    def test_eighteen_hostile_guards(self):
        self.assertGreaterEqual(len(hostile_cases()), 18)
        for label, function, value in hostile_cases():
            with self.subTest(label=label), self.assertRaises(ValueError):
                function(value)

    def test_bounded_matrix_parser_reused(self):
        for matrix in ([], [[1]] * 9, [[1, 0], [0]], [[False]], [['1/0']], [['1e0']]):
            value = deepcopy(fixtures()[1][4])
            value['a'] = matrix
            with self.subTest(matrix=matrix), self.assertRaises(ValueError):
                relative_service(value)

    def test_exact_declared_services_and_inheritance(self):
        self.assertEqual([r.name for r in RULES], [row[1] for row in fixtures()])
        e = engine([])
        self.assertEqual(len(e._rules), 128)
        self.assertEqual(len(e._interfaces), 134)
        for name in ('projection-incidence-exact', 'chain-coisometry-leakage-exact', 'octic-integral-scheme-assembly-exact'):
            self.assertIn(name, e._rules)
        self.assertEqual(len(engine([], include_new=False)._rules), 125)

    def test_constructed_certificate_can_contain_failed_condition(self):
        for tag, name, ins, out, value in fixtures()[:2]:
            with self.subTest(tag=tag):
                e = engine([{'id': 'literal', 'type': ins, 'value': value}])
                goal = e.translate({'interface': name, 'inputs': ['literal']})['goal']
                result = e.execute(e.plan(goal), goal=goal, reviewer='unit test',
                                   evidence='literal rational computation; no promotion', checker_budget=1)
                self.assertEqual(result['status'], 'constructed')

    def test_multi_input_guarded_charts(self):
        rows = charts()
        self.assertEqual(len(rows), 8)
        self.assertEqual(sum(row['complete_typed_plan'] for row in rows.values()), 3)
        self.assertFalse(rows['final_zero_without_kernel_acyclicity']['complete_typed_plan'])


if __name__ == '__main__':
    unittest.main()
