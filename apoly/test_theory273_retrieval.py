"""Small-library guards only: no global index and no six-question pilot."""
from copy import deepcopy
import json
import time
import unittest
from unittest.mock import patch

from theory257_adjudication import ROOT, file_sha, install, json_data
from theory269_retrieval import source_payload
import theory272_retrieval as parent
import theory273_retrieval as new


class ReadingExtensionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.r = new.ReceiverPortfolio()

    def unknown(self):
        return {'id': 'UNREVIEWED-T273-TEST', 'text': 'native observer source',
                'source': new.pin('theory272-main-integration.md')}

    def test_exact_reconstruction_and_counts(self):
        self.assertEqual(new.build_library(), json.loads((ROOT/new.LIBRARY).read_text()))
        self.assertEqual((len(self.r.cards), len(self.r.aliases)), (87, 72))

    def test_inherited_cards_aliases_and_status_unchanged(self):
        old = parent.ReceiverPortfolio()
        for cid, card in old.cards.items():
            self.assertEqual(card, self.r.cards[cid])
        for aid, alias in old.aliases.items():
            self.assertEqual(alias, self.r.aliases[aid])
        self.assertEqual(old.packet['current_scoped_obligations'], self.r.packet['historical_scoped_obligations'])

    def test_every_grammar_has_literal_evidence_and_pinned_receipt(self):
        aliases = [a for a in self.r.aliases.values() if a['kind'] == 'grammar-declaration-subclaim']
        self.assertEqual(len(aliases), 8)
        for alias in aliases:
            payload = source_payload(alias['source'], {})
            self.assertIs(type(payload['evidence']), str)
            self.assertEqual(payload['receipt'], alias['claim_receipt'])
            self.r._check_alias_claim(alias, payload)

    def test_missing_string_receipt_and_wrong_claim_rejected(self):
        alias = deepcopy(self.r.aliases['P44471'])
        payload = source_payload(alias['source'], {})
        for bad in ({**payload, 'receipt': None}, {**payload, 'evidence': 'theory272-mellin.md'},
                    {**payload, 'evidence': alias['claim_evidence']}, {**payload, 'semantic_executable': True}):
            with self.assertRaises(ValueError):
                self.r._check_alias_claim(alias, bad)
        alias['claim_receipt']['sha256'] = '0'*64
        with self.assertRaises(ValueError):
            self.r._check_alias_claim(alias, payload)

    def test_missed_P44471_is_family_alias_not_unknown(self):
        alias = self.r.aliases['P44471']
        pool = [{'id': alias['id'], 'source': alias['source']}, self.unknown()]
        with patch.object(self.r.index, 'search', return_value={'portfolio': [self.r.cards['t271-mellin'], self.r.cards['t272-mellin']]}):
            result = self.r.select('boundary question', 'mellin-residue-contour', pool)
        unknown = [c['id'] for c in result['portfolio'] if c['channel'] == 'unknown-source-review']
        self.assertEqual(unknown, ['UNREVIEWED-T273-TEST'])
        card = next(c for c in result['portfolio'] if c['id'] == 't271-mellin')
        self.assertEqual([a['id'] for a in card['matched_aliases']], ['P44471'])
        self.assertIn('theory271-mellin.md', result['selected_source_pins'])

    def test_aliases_do_not_duplicate_family(self):
        ids = ['P44474', 'T272-ROUTE-solid', 'work-38897']
        pool = [{'id': aid, 'source': self.r.aliases[aid]['source']} for aid in ids]
        with patch.object(self.r.index, 'search', return_value={'portfolio': [self.r.cards['t272-solid']]}):
            result = self.r.select('completion', 'solid-module-comparison', pool)
        self.assertEqual(len(result['portfolio']), 1)
        self.assertEqual(len(result['portfolio'][0]['matched_aliases']), 3)

    def test_global_card_and_alias_sources_checked(self):
        for rid in ('t272-solid', 'P44474'):
            with self.assertRaises(ValueError):
                self.r.select('completion', 'solid-module-comparison', [{'id': rid, 'source': self.unknown()['source']}])
        alias = self.r.aliases['P44474']
        self.r.select('completion', 'solid-module-comparison', [{'id': alias['id'],
            'source': {k: alias['source'][k] for k in ('path', 'sha256')}}])

    def test_status_depth_and_asof_parent(self):
        result = self.r.select('completion and lim1', 'solid-module-comparison', [])
        note = result['current_scoped_obligations'][0]
        self.assertIn('O=0', note['closed'])
        self.assertIn('T-coreflection', note['closed'])
        self.assertIn('LH=0', note['open'])
        self.assertIn('perfectoid', note['open'])
        self.assertEqual(note['as_of_theory'], 272)
        self.assertEqual(result['status_as_of_theory'], 272)
        self.assertIn('theory272-solid-independent-review.md', result['scoped_status_source_pins'])
        ac = next(n for n in self.r.packet['current_scoped_obligations'] if n['reading_scope'] == 'ordinary-AC-ordered-relators')
        self.assertIn('untested AS OF T272', ac['open'])

    def test_four_main_scope_statuses_retain_open_debt(self):
        for scope in ('higher-chow-localization', 'solid-module-comparison', 'ordinary-AC-ordered-relators', 'mellin-residue-contour'):
            result = self.r.select('native question', scope, [])
            self.assertEqual(len(result['current_scoped_obligations']), 1)
            note = result['current_scoped_obligations'][0]
            self.assertTrue(note['closed'] and note['open'] and note['historical_alternate_proofs_preserved'])

    def test_adjacent_scopes_do_not_construct_adapters(self):
        for scope in ('counterfactual-response-observer', 'finite-equivariant-graph-chains'):
            result = self.r.select('native maps and observer', scope, [self.unknown()])
            self.assertFalse(result['current_scoped_obligations'][0]['native_adapter_supplied'])
            self.assertEqual(result['bindings_verified'], 0)

    def test_empty_native_scopes_preserve_honest_abstention(self):
        for scope in ('native-kahler-response', 'equivariant-building-overlap'):
            result = self.r.select('native maps observer', scope, [self.unknown()])
            self.assertEqual(result['same_scope_library_cards'], 0)
            self.assertFalse(result['no_path_claim'])
            self.assertTrue(any(c['channel'] == 'unknown-source-review' for c in result['portfolio']))

    def test_budgets_families_and_no_executable(self):
        for limit in (1, 2, 3, 8, 16):
            result = self.r.select('solid native completion defect', 'solid-module-comparison', [self.unknown()], limit)
            self.assertLessEqual(len(result['portfolio']), limit)
            families = [c['family'] for c in result['portfolio'] if c['family'] is not None]
            self.assertEqual(len(families), len(set(families)))
            self.assertTrue(all(c['instance_supplied'] is False and c['executable'] is False for c in result['portfolio']))
            self.assertEqual(result['automatic_promotions'], 0)

    def test_malformed_queries_before_index(self):
        with patch.object(self.r.index, 'search', side_effect=AssertionError('index called')):
            for question, scope, cap, polarity in [('', 'solid-module-comparison', 8, None),
                ('x', [], 8, None), ('x', 'invented', 8, None), ('x', 'solid-module-comparison', True, None),
                ('x', 'solid-module-comparison', 17, None), ('x', 'solid-module-comparison', 8, []),
                ('x', 'solid-module-comparison', 8, 'proved')]:
                with self.assertRaises(ValueError):
                    self.r.select(question, scope, [], cap, polarity)

    def test_malformed_pool_before_index(self):
        with patch.object(self.r.index, 'search', side_effect=AssertionError('index called')):
            for pool in (None, {}, [None], [{'id': True, 'source': {}}], [self.unknown(), self.unknown()]):
                with self.assertRaises(ValueError):
                    self.r.select('source', 'solid-module-comparison', pool)

    def test_unknown_extra_refs_and_grammar_receipt_retained(self):
        row = self.unknown()
        row['extra_passages'] = [parent.passage('theory272-formal.md')]
        result = self.r.select('native observer', 'native-kahler-response', [row])
        self.assertIn('theory272-formal.md', result['issuance_reference_pins'])
        self.assertIn('theory272-conditioned-halo.md', result['issuance_reference_pins'])

    def test_stale_or_malformed_selected_references(self):
        for source in ({}, {'path': '../missing', 'sha256': '0'*64},
                       {**self.unknown()['source'], 'sha256': '0'*64},
                       {**self.unknown()['source'], 'line': True}):
            with self.assertRaises(ValueError):
                new.validate_selected_sources({'portfolio': [{'source': source}]})

    def test_payload_and_passage_mutation(self):
        card = deepcopy(self.r.cards['t272-solid'])
        card['source_payload_sha256'] = '0'*64
        with self.assertRaises(ValueError):
            self.r._check_record(card, {})
        passage = deepcopy(card['extra_passages'][0]); passage['passage_sha256'] = '0'*64
        with self.assertRaises(ValueError):
            self.r._check_passage(passage)

    def test_source_record_id_guard(self):
        card = deepcopy(self.r.cards['t272-solid'])
        card['source']['record_id'] = 't272-denominator'
        with self.assertRaises(ValueError):
            self.r._check_record(card, {})

    def test_no_native_surface_and_no_future_card(self):
        self.assertFalse(hasattr(self.r, 'native'))
        self.assertFalse(any(c.startswith('t273-') for c in self.r.cards))
        self.assertFalse(self.r.packet['scope_labels_are_types'])
        self.assertFalse(self.r.packet['aliases_are_transports'])


if __name__ == '__main__':
    start = time.perf_counter_ns()
    result = unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.loadTestsFromTestCase(ReadingExtensionTests))
    receipt = {'schema': 'Theory273RetrievalTests-v1', 'tests': result.testsRun,
        'failures': len(result.failures), 'errors': len(result.errors),
        'elapsed_ns': time.perf_counter_ns()-start, 'global_index_instances': 0,
        'native_checker_calls': 0, 'six_question_experiments': 0,
        'library_sha256': file_sha(ROOT/new.LIBRARY),
        'code_sha256': file_sha(ROOT/'apoly/theory273_retrieval.py'),
        'test_sha256': file_sha(ROOT/'apoly/test_theory273_retrieval.py')}
    install('theory273-retrieval-tests.json', json_data(receipt))
    print(json.dumps(receipt, sort_keys=True))
    raise SystemExit(0 if result.wasSuccessful() else 1)
