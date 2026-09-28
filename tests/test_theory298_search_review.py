"""Independent bounded API review; no analytic or geometric promotions."""
import json
import unittest
from copy import deepcopy
from fractions import Fraction
from hashlib import sha256
from pathlib import Path

import theory297_interfaces as predecessor
from theory269_live_search import catalogue
from theory298_interfaces import RULES, engine, nested_service, relative_service, overlap_service
from theory298_probe import fixtures

ROOT = Path('/home/ogi-agent/github/poly_complex')


class IndependentSearchReview(unittest.TestCase):
    def test_nonliteral_numeric_values_rejected(self):
        bad = [True, False, 1.0, None, Fraction(1, 2), '1.0', '1e0', '1E0',
               ' 1', '1 ', '1/0', '1/-2', 'sqrt(2)', '1+0', '__import__("os")',
               '1' * 25, {}, []]
        for x in bad:
            for tag, fn in [('nested', nested_service), ('relative', relative_service),
                            ('overlap', overlap_service)]:
                v = deepcopy(fixtures()[['nested', 'relative', 'overlap'].index(tag)][4])
                if tag == 'nested':
                    v['d1'][0][0] = x
                elif tag == 'relative':
                    v['a'][0][0] = x
                else:
                    v['weights'][0] = x
                with self.subTest(tag=tag, x=x), self.assertRaises(ValueError):
                    fn(v)

    def test_exact_payload_fields_and_named_receivers(self):
        for row, fn in zip(fixtures(), [nested_service, relative_service, overlap_service]):
            for alteration in ['extra', 'missing', 'R', 'C', 'Z', 'source-record']:
                v = deepcopy(row[4])
                if alteration == 'extra':
                    v['source_record'] = 'unbound'
                elif alteration == 'missing':
                    del v['receiver']
                elif alteration == 'source-record':
                    v['receiver'] = alteration
                else:
                    v['coefficient'] = alteration
                with self.subTest(tag=row[0], alteration=alteration), self.assertRaises(ValueError):
                    fn(v)

    def test_ragged_empty_tuple_and_oversized_shapes(self):
        for m in [[], [[]], [[1], []], ((1,),), [[1] * 9], [[1]] * 9]:
            v = deepcopy(fixtures()[1][4]); v['a'] = m
            with self.subTest(matrix=m), self.assertRaises(ValueError):
                relative_service(v)

    def test_overlap_reduced_bounds(self):
        for q in [0, -1, '-1/2', '1000001', '1/1000001', 1000001]:
            v = {**fixtures()[2][4], 'weights': [q, 3]}
            with self.subTest(q=q), self.assertRaises(ValueError):
                overlap_service(v)
        v = {**fixtures()[2][4], 'weights': ['2000000/2000000', 3]}
        self.assertEqual(overlap_service(v)['result']['weights'], ['1', '3'])

    def test_complete_predecessor_contract_preservation(self):
        prior, current = predecessor.engine([]), engine([])
        additions = {r.name for r in RULES}
        self.assertEqual(set(current._rules) - set(prior._rules), additions)
        self.assertEqual(set(current._interfaces) - set(prior._interfaces), additions)
        for name, rule in prior._rules.items():
            self.assertEqual(rule, current._rules[name])
        for name, interface in prior._interfaces.items():
            self.assertEqual(interface, current._interfaces[name])
        self.assertEqual((len(current._rules), len(current._interfaces), len(catalogue())),
                         (128, 134, 54))

    def test_proof_charts_not_registered_as_new_primitives(self):
        self.assertEqual({r.output for r in RULES}, {
            'NestedCoisometryCertificate', 'RelativeGaugeMomentCertificate',
            'OverlapCirculationResponseCertificate'})
        self.assertTrue(all(r.inputs[0].endswith('Input') for r in RULES))

    def test_reviewed_receipt_pins_and_inner_negatives(self):
        packet = json.loads((ROOT / 'theory298-native-probes-reviewed.json').read_text())
        self.assertEqual(len(packet['events']), 3)
        self.assertEqual(len(packet['hostile_controls']), 18)
        self.assertEqual(packet['source_record_bindings'], 0)
        self.assertEqual(packet['automatic_promotions'], 0)
        for event in packet['events']:
            for path, expected in event['proposal']['source_pins'].items():
                self.assertEqual(sha256((ROOT / path).read_bytes()).hexdigest(), expected, path)
            self.assertEqual(event['probe']['status'], 'constructed')
            self.assertEqual(event['probe']['checker_calls'], 1)
        nested, relative, overlap = [e['probe']['result'] for e in packet['events']]
        self.assertFalse(nested['intermediate_curvature_zero'])
        self.assertTrue(nested['final_curvature_zero'])
        self.assertFalse(nested['quasi_isomorphism_inferred'])
        self.assertFalse(relative['result']['full_moment_preserved'])
        self.assertFalse(relative['full_unitary_gauge_equivalence_inferred'])
        self.assertFalse(overlap['arbitrary_native_filler_inferred'])

    def test_source_ledger_is_exact_contacts_not_constructions(self):
        ledger = json.loads((ROOT / 'theory298-search-reviewed.json').read_text())
        rows = ledger['source_occurrences']
        self.assertEqual(len(rows), 48)
        self.assertEqual(len({r['id'] for r in rows}), 48)
        self.assertEqual(ledger['source_record_bindings'], 0)
        self.assertEqual(ledger['autonomous_new_constructions'], 0)
        self.assertEqual(ledger['automatic_promotions'], 0)

        def find(value, record_id):
            if isinstance(value, dict):
                if value.get('id') == record_id:
                    yield value
                for item in value.values():
                    yield from find(item, record_id)
            elif isinstance(value, list):
                for item in value:
                    yield from find(item, record_id)

        for row in rows:
            path = ROOT / row['source']['path']
            self.assertEqual(sha256(path.read_bytes()).hexdigest(), row['source']['sha256'])
            data = ([json.loads(line) for line in path.read_text().splitlines() if line.strip()]
                    if path.suffix == '.jsonl' else json.loads(path.read_text()))
            self.assertIn(row['exact_record'], list(find(data, row['id'])))
            self.assertFalse(row['native_binding'])
        for key in ['argument', 'question_pin', 'native_probes', 'sketch', 'source_probes']:
            pin = ledger[key]
            self.assertEqual(sha256((ROOT / pin['path']).read_bytes()).hexdigest(), pin['sha256'])


if __name__ == '__main__':
    unittest.main()
