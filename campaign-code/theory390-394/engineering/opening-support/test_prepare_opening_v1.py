"""Small hostile ownership checks; no campaign writes or baseline capture."""
from copy import deepcopy
import importlib.util
import json
from pathlib import Path
import sys
import unittest
sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import prepare_opening_v1 as helper


def fixture():
    def pin(name):
        return dict(path=name, bytes=1, sha256='0' * 64)
    inputs = {k: pin(k) for k in ('portfolio', 'literal_and_supplemental_sources',
                                'current_coverage', 'current_root_roles')}
    counts = dict(tests=3, literal_sources=46, supplemental_sources=2, bindings=4)
    capture = dict(campaign=392, inputs=inputs, counts=dict(mandatory_tests=3,
        source_actions=46, additional_source_followups=2, bindings=4))
    pairs = [['parent-a', 'facet-a'], ['parent-a', 'facet-b'],
             ['parent-b', 'facet-c'], ['parent-c', 'facet-c']]
    routing = dict(campaign=392, root_adjudicated=True, automatic_promotions=0,
        expected_counts=counts, reason='Test fixture only', **inputs, lanes={
            'analytic': dict(test_ordinals=[1, 3], literal_source_action_ordinals=list(range(13)),
                            supplemental_source_ids=['new-source'], binding_pairs=pairs[:2]),
            'integral-history': dict(test_ordinals=[2], literal_source_action_ordinals=list(range(13, 46)),
                            supplemental_source_ids=['old-source'], binding_pairs=pairs[2:])})
    portfolio = dict(source_followups=inputs['literal_and_supplemental_sources'], tests=[
        dict(ordinal=i, id=f'test-{i}', source_action_ordinals=[13],
             full_inherited_question_and_guards_ref=pin('inherited-' + str(i)),
             guards=['retain source text and the historical Theory391 token exactly'])
        for i in (1, 2, 3)])
    sources = dict(source_actions=[dict(source_action_ordinal=i) for i in range(46)],
                   additional_source_followups=[dict(id=s) for s in ('new-source', 'old-source')])
    coverage = dict(rows=[dict(commitment_id=p, facet_id=f) for p, f in pairs])
    return capture, routing, portfolio, sources, coverage


class OpeningSupportTests(unittest.TestCase):
    def test_exact_tests_and_source13_once(self):
        args = fixture()
        result, counts = helper.assignments(*args)
        self.assertEqual(sorted([t for a in result.values() for t in a['tests']], key=lambda t: t['ordinal']), args[2]['tests'])
        self.assertEqual(sum(a['literal_source_action_ordinals'].count(13) for a in result.values()), 1)
        self.assertEqual(result['analytic']['cross_lane_source_consumers']['1'],
                         [dict(ordinal=13, primary_owner='integral-history')])
        self.assertEqual(result['analytic']['inputs'], args[0]['inputs'])

    def test_reordered_coverage_resolves_identity(self):
        args = fixture()
        args[4]['rows'].reverse()
        result, _ = helper.assignments(*args)
        self.assertEqual(result['analytic']['binding_row_indices'], [2, 3])
        self.assertEqual(set(map(tuple, result['analytic']['binding_pairs'])),
                         set(map(tuple, args[1]['lanes']['analytic']['binding_pairs'])))

    def test_missing_and_duplicate_ownership(self):
        for field in helper.LANE_KEYS:
            for change in ('missing', 'duplicate-in-lane', 'duplicate-cross-lane'):
                with self.subTest(field=field, change=change):
                    args = fixture()
                    lanes = args[1]['lanes']
                    value = lanes['analytic'][field][0]
                    if change == 'missing':
                        lanes['analytic'][field].pop(0)
                    elif change == 'duplicate-in-lane':
                        lanes['analytic'][field].append(deepcopy(value))
                    else:
                        lanes['integral-history'][field].append(deepcopy(value))
                    with self.assertRaises(ValueError):
                        helper.assignments(*args)

    def test_stale_current_input_pins(self):
        for key in fixture()[0]['inputs']:
            with self.subTest(key=key):
                args = fixture()
                args[1][key] = dict(args[1][key], sha256='1' * 64)
                with self.assertRaisesRegex(ValueError, 'Stale routing input'):
                    helper.assignments(*args)

    def test_stale_capture_counts_and_unreviewed_route(self):
        args = fixture()
        args[0]['counts']['mandatory_tests'] += 1
        with self.assertRaisesRegex(ValueError, 'Capture counts differ'):
            helper.assignments(*args)
        args = fixture()
        args[1]['root_adjudicated'] = False
        with self.assertRaisesRegex(ValueError, 'root-reviewed'):
            helper.assignments(*args)

    def test_duplicate_or_changed_universe(self):
        for name in ('test-id', 'supplemental-id', 'binding-id', 'literal-source'):
            with self.subTest(name=name):
                args = fixture()
                if name == 'test-id':
                    args[2]['tests'][1]['id'] = args[2]['tests'][0]['id']
                elif name == 'supplemental-id':
                    args[3]['additional_source_followups'][1]['id'] = 'new-source'
                elif name == 'binding-id':
                    args[4]['rows'][1] = deepcopy(args[4]['rows'][0])
                else:
                    args[3]['source_actions'][1]['source_action_ordinal'] = 0
                with self.assertRaises(ValueError):
                    helper.assignments(*args)


if __name__ == '__main__':
    unittest.main()
