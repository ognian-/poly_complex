import copy
import json
import unittest

from theory276_search import portfolio, candidate_key
from test_theory276_search import MixedArityTests
from theory277_search import (UnaryCanonicalDriver, canonical_portfolio, occurrence_key,
                              receiver_debt, request, DESIGN)


class UnaryOccurrenceTests(unittest.TestCase):
    def fixture(self, costs=(), cap=2):
        old, rows, query = MixedArityTests().fixture(costs, cap)
        driver = object.__new__(UnaryCanonicalDriver)
        driver.__dict__.update(old.__dict__)
        driver.canonicalize_unary = True
        return driver, rows, query

    def test_unary_representations_merge_without_losing_binding(self):
        driver, rows, query = self.fixture()
        plain = driver._candidate(rows[:1], query)
        bound = copy.deepcopy(plain)
        bound['ordered_roles'] = [{'position': 0, 'role': 'alpha', 'id': 'alpha'}]
        other = driver._candidate(rows[1:2], query)
        self.assertNotEqual(candidate_key(plain), candidate_key(bound))
        self.assertEqual(occurrence_key(plain), occurrence_key(bound))
        self.assertEqual(len(portfolio([plain, bound, other], 4, True)), 3)
        result = canonical_portfolio([plain, bound, other], 4)
        self.assertEqual(len(result), 2)
        self.assertEqual(result[0]['unary_binding_alternatives'], [[], bound['ordered_roles']])

    def test_ordered_multi_bindings_not_quotiented(self):
        driver, rows, query = self.fixture()
        driver._joins([['alpha', 'beta'], ['alpha', 'beta'], []], query)
        pairs = [r for r in driver.join_trace['attempted'] if r['arity'] == 2]
        self.assertEqual({tuple(r['ids']) for r in pairs}, {('alpha','beta'), ('beta','alpha')})
        self.assertEqual(len({occurrence_key(r) for r in pairs}), 2)
        changed = copy.deepcopy(pairs[0]); changed['ordered_roles'][1]['position'] = 2
        self.assertNotEqual(occurrence_key(pairs[0]), occurrence_key(changed))

    def test_join_canonicalization_before_cap(self):
        driver, rows, query = self.fixture()
        out = driver._joins([['alpha','beta'], ['alpha','beta'], ['gamma']], query)
        keys = [occurrence_key(r) for r in out]
        self.assertEqual(len(keys), len(set(keys)))
        self.assertEqual([r['arity'] for r in out[:3]], [1,2,3])

    def test_cost_guard_preserved(self):
        driver, rows, query = self.fixture([1,1,1])
        self.assertTrue(driver._candidate(rows[:2], query)['admissible'])
        self.assertFalse(driver._candidate(rows, query)['admissible'])

    def test_denial_remains_unreviewed_not_native(self):
        driver, rows, query = self.fixture()
        denial = driver._overlay_record({'id':'denial','name':'alpha is not supplied','fiber':rows[0].axes})
        guard = driver._overlay_record({'id':'guard','name':'unrelated','guards':['alpha is not supplied'],
                                        'fiber':rows[0].axes})
        self.assertTrue(driver._candidate([denial], query)['admissible'])
        self.assertFalse(driver._candidate([guard], query)['admissible'])
        self.assertFalse(driver._candidate([denial], query)['native_execution_authority'])

    def test_receiver_unknown_never_becomes_compatibility(self):
        question = json.loads(DESIGN.read_text())['questions'][0]
        debt = receiver_debt(question,[{'id':'unknown','axes':{}}])
        self.assertIn('unverified', debt['receiver_match'])
        self.assertFalse(debt['execution_authority'])
        self.assertIsNone(debt['source_receivers'][0]['receiver'])

    def test_frozen_six_questions_and_equal_requests(self):
        design = json.loads(DESIGN.read_text())
        self.assertEqual(len(design['questions']), 6)
        self.assertEqual(sum(q['fresh'] for q in design['questions']), 5)
        for q in design['questions']:
            self.assertEqual(len(q['roles']), len(q['channels']))
            self.assertTrue(all(r['receiver'] and r['debt'] for r in q['roles']))
            req = request(q,design['budget'])
            self.assertEqual(req['beam_width'],4)
            self.assertEqual(req['axes'],{})
        self.assertFalse(UnaryCanonicalDriver.canonicalize_unary)

    def test_frozen_probe_same_rank_but_different_descent(self):
        from theory277_search_probe import detector_check
        from theory277_search import ROOT
        data = json.loads((ROOT/'theory277-search-probe-inputs.json').read_text())
        good,bad = data['cases'][:2]
        self.assertEqual(good['expected_homology_ranks'],bad['expected_homology_ranks'])
        self.assertTrue(detector_check(good['value'],data['detector'])['descends'])
        self.assertFalse(detector_check(bad['value'],data['detector'])['descends'])
        with self.assertRaises(ValueError):
            detector_check(data['cases'][2]['value'],data['detector'])


if __name__ == '__main__':
    unittest.main()
