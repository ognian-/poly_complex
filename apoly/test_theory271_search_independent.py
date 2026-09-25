"""Independent cheap guards; never materialize the global source indices."""
from copy import deepcopy
import json
from types import SimpleNamespace
import unittest
from unittest.mock import patch

import theory261_live_search as inherited
import theory271_live_search_current as reviewed
import atlas_search as cli
from theory257_adjudication import ROOT, file_sha
from theory270_live_search import CURRENT as PARENT
from theory271_retrieval import ReceiverPortfolio


UNKNOWN_PATH = 'atlas-deltas/theory258/grammar-v2.jsonl'


class SelectedSourceGuards(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.reader = ReceiverPortfolio()

    def live(self, given=()):
        result = reviewed.AtlasObjectBoundSearch(config=PARENT, use_catalogue=False, given=given)
        self.addCleanup(result.close)
        return result

    def mock_global_index(self, live, source_digest=None):
        calls = []
        row = {'id': 'UNKNOWN-INDEPENDENT-CONTROL', 'text': 'unreviewed source control',
               'source': {'path': UNKNOWN_PATH, 'sha256': source_digest or file_sha(ROOT / UNKNOWN_PATH)}}

        class Index:
            def search(self, *args):
                calls.append(args)
                return {'portfolio': [row]}

        live._eager = SimpleNamespace(source=SimpleNamespace(metadata=Index(), reviewed=Index()), close=lambda: None)
        return calls

    def test_display_cap_polarity_and_authority(self):
        for cap in range(1, 17):
            result = self.reader.select('solid product ordinary envelope finite compact',
                'solid-module-comparison', [{'id': 'UNKNOWN', 'text': 'unreviewed'}], cap, 'missing-witness')
            self.assertLessEqual(len(result['portfolio']), cap)
            self.assertEqual(result['bindings_verified'], 0)
            self.assertFalse(result['no_path_claim'])
            for card in result['portfolio']:
                self.assertFalse(card['executable'])
                self.assertFalse(card['instance_supplied'])
                self.assertEqual(card['automatic_promotions'], 0)
                if card['channel'] == 'same-scope-source':
                    self.assertIn('solid-module-comparison', card['receiver_scopes'])
                    self.assertIn('missing-witness', card['polarities'])
                if card['channel'] == 'polarity-debt':
                    self.assertNotIn('missing-witness', card['polarities'])
                if card['channel'] == 'cross-receiver-surprise':
                    self.assertNotIn('solid-module-comparison', card['receiver_scopes'])

    def test_early_guards_do_not_access_global_source(self):
        live = self.live()
        for bad in (True, 0, 17, 1.5):
            with self.assertRaises(ValueError):
                live.source_proposals('solid product', 'solid-module-comparison', bad)
        for question, polarity in (('', None), ('solid product', 'proven-compatible')):
            with self.assertRaises(ValueError):
                live.source_proposals(question, 'solid-module-comparison', 4, polarity)
        with self.assertRaises(ValueError):
            live.source_proposals('solid product', 'invented-scope')
        self.assertFalse(live.source_materialized)

    def test_unknown_source_verified_pinned_and_future_mutation_rejected(self):
        live = self.live()
        self.assertNotIn(UNKNOWN_PATH, live._pins)
        self.mock_global_index(live)
        result = live.source_proposals('unrelated invented query', 'solid-module-comparison', 4)
        self.assertEqual(result['selected_source_pins'][UNKNOWN_PATH], file_sha(ROOT / UNKNOWN_PATH))
        self.assertIn(UNKNOWN_PATH, live._pins)
        self.assertEqual(result['portfolio'][0]['channel'], 'unknown-source-review')
        with patch.object(inherited, 'file_sha', side_effect=lambda p: '0' * 64 if p == ROOT / UNKNOWN_PATH else file_sha(p)):
            with self.assertRaises(ValueError):
                live.verify()

    def test_stale_unknown_source_rejected_without_partial_pin_update(self):
        live = self.live()
        before = dict(live._pins)
        self.mock_global_index(live, '0' * 64)
        with self.assertRaises(ValueError):
            live.source_proposals('unrelated invented query', 'solid-module-comparison', 4)
        self.assertEqual(dict(live._pins), before)

    def test_small_budget_reservations_are_honest(self):
        live = self.live()
        self.mock_global_index(live)
        for cap in (1, 2, 3):
            result = live.source_proposals('unrelated invented query', 'solid-module-comparison', cap)
            self.assertEqual(result['cross_receiver_and_unknown_slots_reserved'], cap >= 3)
            self.assertLessEqual(len(result['portfolio']), cap)

    def test_wrapper_source_mutation_rejected(self):
        live = self.live()
        path = 'apoly/theory271_live_search_current.py'
        self.assertIn(path, live._pins)
        with patch.object(inherited, 'file_sha', side_effect=lambda p: '0' * 64 if p == ROOT / path else file_sha(p)):
            with self.assertRaises(ValueError):
                live.verify()

    def test_same_instance_unchanged_native_envelope_and_checker_budget(self):
        read = lambda name: json.loads((ROOT / ('search-examples/' + name)).read_text())
        given = read('t270-Mellin-family-inputs.json')
        request = read('t270-Mellin-family-request.json')
        goal = read('t270-Mellin-family-goal.json')
        live, foreign = self.live(given), self.live(given)
        packet = live.propose(request)
        kwargs = dict(goal=goal, reviewer='independent Theory271 guard review',
                      evidence='same supplied real-branch family and independent goal', checker_budget=1)
        with self.assertRaises(ValueError):
            foreign.run(packet, **kwargs)
        altered = deepcopy(packet)
        altered['automatic_promotions'] = 1
        with self.assertRaises(ValueError):
            live.run(altered, **kwargs)
        with self.assertRaises(ValueError):
            live.run(packet, **{**kwargs, 'checker_budget': True})
        stopped = live.run(packet, **{**kwargs, 'checker_budget': 0})
        self.assertEqual(stopped['checker_calls'], 0)
        result = live.run(packet, **kwargs)
        self.assertEqual(result['status'], 'constructed')
        self.assertEqual(result['checker_calls'], 1)
        self.assertFalse(live.source_materialized)

    def test_added_source_boundary_requires_new_native_envelope(self):
        live = self.live()
        packet = live.propose({'interface': 'nonexistent', 'inputs': []})
        self.mock_global_index(live)
        live.source_proposals('unrelated invented query', 'solid-module-comparison', 4)
        with self.assertRaisesRegex(ValueError, 'changed live envelope pins'):
            live.run(packet, goal={}, reviewer='independent review', evidence='pin extension control', checker_budget=0)


class ReviewedCliGuards(unittest.TestCase):
    def test_reviewed_query_dispatch_never_enters_native_planning(self):
        events = []

        class Live:
            def __init__(self, **kwargs):
                self.kwargs = kwargs

            def verify(self):
                events.append('verify')

            def source_proposals(self, question, scope, limit, polarity):
                events.append((question, scope, limit, polarity))
                return {'automatic_promotions': 0}

            def propose(self, *args, **kwargs):
                raise AssertionError('query must not enter native planner')

            def close(self):
                events.append('closed')

        args = cli.parser().parse_args(['query', 'solid product', '--receiver-scope',
                                       'solid-module-comparison', '--polarity', 'condition', '--limit', '2'])
        with patch.object(cli, 'load_backend', return_value=SimpleNamespace(AtlasObjectBoundSearch=Live)):
            result = cli.dispatch(args, {'data': PARENT})
        self.assertEqual(result['automatic_promotions'], 0)
        self.assertIn(('solid product', 'solid-module-comparison', 2, 'condition'), events)
        self.assertEqual(events[-1], 'closed')

    def test_polarity_without_scope_rejected_and_live_closed(self):
        events = []
        live = SimpleNamespace(verify=lambda: None, close=lambda: events.append('closed'))
        args = cli.parser().parse_args(['query', 'solid product', '--polarity', 'condition'])
        with patch.object(cli, 'load_backend', return_value=SimpleNamespace(AtlasObjectBoundSearch=lambda **kw: live)):
            with self.assertRaisesRegex(ValueError, 'requires --receiver-scope'):
                cli.dispatch(args, {'data': PARENT})
        self.assertEqual(events, ['closed'])

    def test_current_backend_suffix_is_explicit_not_arbitrary_import(self):
        path = ROOT / 'search-current.json'
        # Pin the positive configuration in the test, rather than requiring
        # future campaigns to leave the mutable current default at T271.
        supplied = {'backend': 'theory271_live_search_current', 'data': PARENT}
        with patch.object(cli, 'read_json', return_value=supplied):
            config, _ = cli.load_config(path)
        self.assertEqual(config['backend'], 'theory271_live_search_current')
        for invalid in ('theory271_live_search_current.extra', 'theory271_live_search__current', '../theory271_live_search_current'):
            with patch.object(cli, 'read_json', return_value={**config, 'backend': invalid}):
                with self.assertRaises(ValueError):
                    cli.load_config(path)


if __name__ == '__main__':
    unittest.main()
