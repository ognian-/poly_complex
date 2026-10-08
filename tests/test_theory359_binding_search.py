"""Visibility and authority boundary tests; no native constructor replay."""
from copy import deepcopy
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import unittest

import theory358_adjudication as old
import theory359_binding_search as search

ROOT = Path(__file__).resolve().parents[1]
FREEZE = ROOT / 'campaign-code/theory359/search/query-freeze.json'


class BindingVisibilityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows, cls.manifest = old.records()
        cls.frozen = json.loads(FREEZE.read_text())

    def test_frozen_question_identity_and_pins(self):
        declared = json.loads((ROOT / 'planning/after-theory358/scope-v3.json').read_text())['questions']
        self.assertEqual([(x['case_id'], x['question']) for x in self.frozen['literal_questions']],
                         [(x['commitment_id'], x['question']) for x in declared])
        self.assertEqual(len(declared), 63)
        self.assertEqual(sha256(FREEZE.read_bytes()).hexdigest(),
                         (FREEZE.with_suffix('.sha256')).read_text().split()[0])
        for pin in self.frozen['pins']:
            actual = sha256((ROOT / pin['path']).read_bytes()).hexdigest()
            if actual != pin['sha256'] and pin['path'] in ('search-current.json', 'search-manual.md'):
                historical = subprocess.run(['git', 'show', self.frozen['baseline_commit'] + ':' + pin['path']],
                                            cwd=ROOT, check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE).stdout
                actual = sha256(historical).hexdigest()
            self.assertEqual(actual, pin['sha256'])

    def test_native_sort_acronym_and_digit_boundaries(self):
        self.assertEqual(search.tokens('ActualSNCTripleTorusInput358'),
                         frozenset(['actual', 'snc', 'triple', 'torus', 'input', '358']))
        self.assertEqual(search.tokens('Theory358SparseAncillaConstruction'),
                         frozenset(['theory', '358', 'sparse', 'ancilla', 'construction']))

    def test_registry_rows_and_sibling_references_are_lossless(self):
        result = search.query('actual', limit=16)
        self.assertEqual(result['registry_record_count'], 46)
        retained = [r for f in result['retained_family_profiles'] for r in f['profiles']]
        self.assertEqual({r['id'] for r in retained}, {r['id'] for r in self.rows})
        self.assertEqual(len(retained), 46)
        original = {r['id']: r for r in self.rows}
        for match in result['matches']:
            for key, value in original[match['id']].items():
                self.assertEqual(match[key], value)
        first_round = result['matches'][:result['candidate_family_count']]
        self.assertEqual(len({search._family(r) for r in first_round}), len(first_round))

    def test_fixed_budget_orderings_are_prefixes(self):
        for case in self.frozen['known_port_contexts']:
            maximum = search.query(case['question'], limit=16)['matches']
            for limit in [1, 4]:
                self.assertEqual(search.query(case['question'], limit=limit)['matches'], maximum[:limit])

    def test_known_contexts_filter_exact_ports_without_inference(self):
        for case in self.frozen['known_port_contexts']:
            with self.subTest(case=case['case_id']):
                result = search.query(case['question'], limit=4)
                ids = {r['id'] for r in result['matches']}
                self.assertIn(case['expected_binding_id'], ids)
                self.assertFalse(result['native_input_inferred_from_question'])
                for match in result['matches']:
                    for key, value in result['declared_intent'].items():
                        self.assertEqual(match['native_binding'][key], value)
        sparse = search.query('', input_sort='Theory358SparseAncillaInput', limit=1)
        self.assertEqual(len(sparse['matches']), 1)
        self.assertEqual(len(sparse['retained_family_profiles'][0]['profiles']), 3)

    def test_all_frozen_controls(self):
        for case in self.frozen['controls']:
            with self.subTest(case=case['case_id']):
                args = dict(limit=case.get('limit', 4), **case.get('declared_intent', {}))
                if case['expected'] == 'ValueError':
                    with self.assertRaises(ValueError):
                        search.query(case['question'], **args)
                else:
                    result = search.query(case['question'], **args)
                    self.assertEqual(result['status'], case['expected'])
                    self.assertEqual(result['matches'], [])

    def test_explicit_intent_is_case_sensitive_and_conflicts_abstain(self):
        self.assertEqual(search.query('sparse', input_sort='theory358sparseancillainput')['status'],
                         'declared-intent-not-visible')
        result = search.query('input Theory358SparseAncillaInput',
                              input_sort='Theory358ThorinQuadratureInput')
        self.assertEqual(result['status'], 'conflicting-declared-intent')
        self.assertEqual(result['matches'], [])
        for question in ['sparse; input theory358sparseancillainput',
                         'sparse; input_sort=theory358sparseancillainput',
                         'sparse; interface:unknowninterface']:
            self.assertEqual(search.query(question)['status'], 'declared-intent-not-visible')
        self.assertEqual(search.query('input_sort=Theory358SparseAncillaInput')['status'],
                         'advisory-matches')
        for value in [True, {}, 17, '', ' Theory358SparseAncillaInput']:
            with self.assertRaises(ValueError):
                search.query('sparse', input_sort=value)

    def test_sort_only_and_interface_only_visibility(self):
        for field in ['input_sort', 'output_sort', 'interface']:
            with self.subTest(field=field):
                value = self.rows[-1]['native_binding'][field]
                result = search.query('', **{field: value})
                self.assertEqual(result['status'], 'advisory-matches')
                self.assertEqual(result['matches'][0]['id'], self.rows[-1]['id'])

    def test_unlabelled_camelcase_is_lexical_only(self):
        self.assertEqual(old.query('SparseAncillaConstruction')['matches'], [])
        result = search.query('SparseAncillaConstruction', limit=4)
        self.assertTrue(any(m['native_binding']['interface'] == 'actual-all-finite-sparse-ancilla'
                            for m in result['matches']))
        retained = [p['id'] for f in result['retained_family_profiles'] for p in f['profiles']]
        self.assertIn('t358-binding-sparse-ancilla-257', retained)
        self.assertEqual(result['declared_intent'], {})
        self.assertFalse(result['native_input_inferred_from_question'])

    def test_source_suggestions_and_disagreement_survive_binding_abstention(self):
        parent_result = {'question': 'period', 'literature_candidates': {
            'matches': [{'mechanism_id': 'unrelated-source', 'composable': False},
                        {'mechanism_id': 'disagreeing-source', 'residual': 'wrong receiver'}]},
            'reviewed_proposal_service': {'module': 'theory358_mechanisms'},
            'current_manual_receiver_bindings': {'old': True}}
        snapshot = deepcopy(parent_result)
        calls = []

        class Parent:
            def query(self, question, *, limit):
                calls.append((question, limit))
                return parent_result

        result = search.Source(Parent()).query('period', limit=4, input_sort='NonexistentPeriodInput')
        self.assertEqual(calls, [('period', 4)])
        self.assertEqual(parent_result, snapshot)
        for key in ['question', 'literature_candidates', 'reviewed_proposal_service']:
            self.assertEqual(result[key], snapshot[key])
        self.assertEqual(result['current_manual_receiver_bindings']['status'], 'declared-intent-not-visible')

    def test_no_construction_or_promotion_from_any_frozen_literal(self):
        for case in self.frozen['literal_questions']:
            result = search.query(case['question'])
            self.assertEqual(result['automatic_promotions'], 0)
            self.assertEqual(result['native_checker_calls'], 0)
            self.assertFalse(result['query_executes_constructors'])
            self.assertFalse(result['source_card_cast'])
            self.assertFalse(result['mathematical_no_path_claimed'])
            self.assertEqual(result, search.query(case['question']))


if __name__ == '__main__':
    unittest.main()
