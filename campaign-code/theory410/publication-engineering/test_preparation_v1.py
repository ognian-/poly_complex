"""Bounded engineering guards; no mathematical experiment is replayed."""
from pathlib import Path
from hashlib import sha256
import ast
import copy
import importlib.util
import json
import sys
import unittest

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / 'publication-prep'))
import build_adapter_v1 as builder
import verify_predecessor_v1 as predecessor
import review_count_view_v2 as review_view
import finish_campaign_v4 as closure
import assemble_authorized_inputs_v3 as assembler


class Preparation(unittest.TestCase):
    def test_batch_authority_and_index(self):
        from campaign_authorization_v1 import validate_batch_authorization
        value = dict(authorized_campaigns=[410,411,412,413], requested_campaign_count=4, campaign_index=1)
        result = validate_batch_authorization(value,value,value)
        self.assertFalse(result['eligible_for_tool_goal_completion'])
        for mutation in ({'authorized_campaigns':[410]}, {'requested_campaign_count':True}, {'campaign_index':2}, {'campaign_index':True}):
            for index in range(3):
                inputs = [copy.deepcopy(value) for _ in range(3)]
                inputs[index].update(mutation)
                with self.assertRaises(ValueError):
                    validate_batch_authorization(*inputs)

    def test_current_baseline_inputs(self):
        result = predecessor.verify()
        self.assertEqual((result['qualification_count'], result['services']), (26, 241))
        self.assertEqual(result['counts']['bindings'], 2299)

    def test_direct_sources_are_pinned_and_compile(self):
        manifest = json.loads((HERE / 'implementation-manifest-v1.json').read_bytes())
        for row in manifest['outputs']:
            ref = row['output']
            self.assertEqual(builder.pin(ref['path']), ref)
            source = (ROOT / ref['path']).read_text()
            self.assertNotIn('_module.execute(', source)
            compile(source, ref['path'], 'exec')

    def test_output_boundary(self):
        for path in ('research-frontier-current.json', 'campaign-code/theory410/root/test.json',
                     'campaign-code/theory410/publication-prep/../../escape.json'):
            with self.assertRaises(ValueError):
                builder.freeze(path, b'{}')

    def test_namespace_fstrings_and_history(self):
        source = 'C=409\nP=408\nN=410\nx=f"Theory409:{C}:theory408"\nh="theory399 historical 4080"\n'
        migrated, _ = builder.advance(source)
        ns = {}
        exec(migrated, ns)
        self.assertEqual(ns['x'], 'Theory410:410:theory409')
        self.assertEqual(ns['h'], 'theory399 historical 4080')

    def test_final_metadata_merge_and_remote_equality(self):
        state = dict(campaign=410, successor_campaign=411, clean_tree=True,
            actual_clean_receipt_verified=True, complete_successor_verified=True,
            documentary_receipt_committed=True, baseline_is_ancestor=True,
            synthesis_is_ancestor=True, head='a'*40, upstream_head='a'*40,
            remote_head='a'*40, automatic_promotions=0)
        result = closure.final_state_assertions(state)
        merged = closure.merge_final_report(state, result, status='PASS')
        self.assertFalse(merged['eligible_for_tool_goal_completion'])
        self.assertFalse(merged['goal_scope_achieved'])
        self.assertFalse(merged['goal_complete'])
        with self.assertRaises(ValueError):
            closure.final_state_assertions(dict(state, remote_head='b'*40))
        with self.assertRaises(ValueError):
            closure.merge_final_report(state, dict(result, automatic_promotions=1))
        with self.assertRaises(ValueError):
            closure.merge_final_report(state, result, campaign=410)

    def test_qualification_inheritance_and_optional_admission(self):
        source = (HERE / 'assemble_authorized_inputs_v3.py').read_text()
        tree = ast.parse(source)
        function = next(n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == 'prepare_inputs')
        nodes = function.body
        start = next(i for i, n in enumerate(nodes) if isinstance(n, ast.Assign) and any(isinstance(t, ast.Name) and t.id == 'previous_search' for t in n.targets))
        stop = next(i for i, n in enumerate(nodes[start:], start) if isinstance(n, ast.Expr) and isinstance(n.value, ast.Call) and isinstance(n.value.func, ast.Attribute) and n.value.func.attr == 'write' and 'reviewed-record-receiver-qualifications' in ast.unparse(n))
        code = compile(ast.Module(body=nodes[start:stop+1], type_ignores=[]), 'actual-qualification-block', 'exec')
        cfg = predecessor.read('theory409-search-current-v1.json')
        oldref = cfg['reviewed_frontier']['current_receiver_qualifications']
        original = predecessor.checked(oldref)
        class Plan:
            capture = dict(current_search=predecessor.pin('theory409-search-current-v1.json'))
            selected_path = 'campaign-code/theory410/root/selected-records-input-v1.json'
            def __init__(self): self.outputs = {}
            def read(self, path): return copy.deepcopy(predecessor.read(path))
            def check(self, ref):
                if predecessor.pin(ref['path']) != ref: raise ValueError('Changed fixture pin')
            def pin(self, path): return dict(path=path, bytes=1, sha256='a'*64)
            def math_ref(self): return self.pin('campaign-code/theory410/root/mathematical-adjudication-v1.md')
            def write(self, path, value): self.outputs[path] = value
        plan = Plan()
        ns = dict(vars(assembler), p=plan, d={})
        exec(code, ns)
        result = next(iter(plan.outputs.values()))
        self.assertEqual(result['qualifications'], original['qualifications'])
        self.assertEqual(result['previous_qualifications'], oldref)
        self.assertNotIn('additional_current_qualification_admission', result.keys() - original.keys())
        with self.assertRaises(ValueError):
            exec(code, dict(vars(assembler), p=Plan(), d={'historical_qualification_admission': {'path': '../bad'}}))

    def review_fixture(self):
        read = predecessor.read
        # Preserve the actual408 reviewed mathematics, project only campaign
        # metadata into a synthetic409 namespace to test the new validator.
        original = read('campaign-code/theory409/review-publication/local-binding-review-v2.json')
        opening = read(original['opening_operative_view']['path'])
        selected = read(original['selected_records']['path'])
        rows = {'campaign-code/theory410/review-publication/local-binding-review-v1.json': copy.deepcopy(original),
                'campaign-code/theory410/root/opening-view-v1.json': opening,
                'campaign-code/theory410/root/selected-records-input-v1.json': selected}
        paths = list(rows)
        def pin(path):
            raw = json.dumps(rows[path], sort_keys=True).encode()
            return dict(path=path, bytes=len(raw), sha256=sha256(raw).hexdigest())
        review = rows[paths[0]]
        review.update(schema='Theory410IndependentExactBindingReview-v1',
                      opening_operative_view=pin(paths[1]), selected_records=pin(paths[2]))
        def run():
            return review_view.review_count_view(review, pin(paths[0]), pin(paths[1]), pin(paths[2]), rows.__getitem__, pin)
        return review, run

    def test_final408_subclause_review_compatibility(self):
        review, run = self.review_fixture()
        result, projection = run()
        self.assertEqual((result['old_completed_inputs'], result['total_completed_inputs']), (131, 131))
        self.assertEqual(result['recommendation'], 'PRESERVE-EXACT-COMPLETED-PREFIX')
        self.assertFalse(projection['mathematical_authority_expansion'])

    def test_hostile_review_authority_and_whole_closure(self):
        for mutation in ({'automatic_promotions': False}, {'independent_of_primary': False},
                         {'new_whole_binding_closures': 1}, {'pending_bindings': 2302},
                         {'new_producers': ['hidden-closure']}):
            review, run = self.review_fixture()
            review.update(mutation)
            with self.assertRaises(ValueError):
                run()


if __name__ == '__main__':
    unittest.main()
