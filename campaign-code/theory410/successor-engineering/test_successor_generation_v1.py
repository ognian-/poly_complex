"""Bounded tests of changed migration/authority boundaries; no research replay."""
from pathlib import Path
from hashlib import sha256
import ast
import copy
import json
import sys
import types
import unittest
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import generate_successor_helpers_v1 as generator


class SuccessorPreparation(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.outputs, cls.rows = generator.helper_plan()

    def test_actual_sources_and_every_generated_helper_compile(self):
        self.assertEqual(len(self.outputs), len(self.rows))
        for path, raw in self.outputs.items():
            compile(raw, path, 'exec')
            self.assertLess(len(raw), 100_000_000)

    def test_batch_preserved_current_index_two(self):
        ns = {}
        exec(self.outputs[generator.NEW+'publication-prep/campaign_authorization_v1.py'], ns)
        value = dict(authorized_campaigns=[410,411,412,413], requested_campaign_count=4, campaign_index=2)
        result = ns['validate_batch_authorization'](value,value,value)
        self.assertEqual(result['campaign'], 411)
        self.assertFalse(result['eligible_for_tool_goal_completion'])
        for delta in ({'authorized_campaigns':[411,412,412,413]}, {'campaign_index':True},
                      {'campaign_index':1}, {'requested_campaign_count':True}):
            with self.assertRaises(ValueError):
                ns['validate_batch_authorization'](dict(value,**delta),value,value)

    def test_campaign_tokens_do_not_change_other_history(self):
        text, _ = generator.advance('C=410\nP=409\nN=411\nx=f"Theory410:{C}:theory409"\nh="theory399 4100"\n')
        ns = {}; exec(text, ns)
        self.assertEqual((ns['P'], ns['C'], ns['N']), (410,411,412))
        self.assertEqual(ns['x'], 'Theory411:411:theory410')
        self.assertEqual(ns['h'], 'theory399 4100')

    def test_current_qualification_chain_survives_second_successor(self):
        source = self.outputs[generator.NEW+'publication-engineering/assemble_authorized_inputs_v4.py'].decode()
        function = next(n for n in ast.parse(source).body if isinstance(n,ast.FunctionDef) and n.name=='prepare_inputs')
        nodes = function.body
        start = next(i for i,n in enumerate(nodes) if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='previous_search' for t in n.targets))
        stop = next(i for i,n in enumerate(nodes[start:],start) if isinstance(n,ast.Expr) and isinstance(n.value,ast.Call) and isinstance(n.value.func,ast.Attribute) and n.value.func.attr=='write' and 'reviewed-record-receiver-qualifications' in ast.unparse(n))
        qpath = generator.OLD+'root/reviewed-record-receiver-qualifications-v1.json'
        old = generator.read(qpath); ref = generator.pin(qpath)
        class Plan:
            capture = dict(current_search=dict(path='configuration'))
            selected_path = 'current-selection'
            def __init__(self): self.output = None
            def read(self,path):
                return {'reviewed_frontier':{'current_receiver_qualifications':ref}} if path=='configuration' else copy.deepcopy(old)
            def check(self,reference):
                if reference != ref: raise ValueError('Fixture pin differs')
            def pin(self,path): return dict(path=path,bytes=1,sha256='a'*64)
            def math_ref(self): return self.pin('current-root-mathematics')
            def write(self,path,value): self.output = value
        plan = Plan()
        ns = dict(p=plan,d={},H=generator.NEW+'root/',need=generator.need)
        exec(compile(ast.Module(body=nodes[start:stop+1],type_ignores=[]),'actual-qualification-block','exec'),ns)
        self.assertEqual(plan.output['qualifications'], old['qualifications'])
        self.assertEqual(plan.output['previous_qualifications'], ref)
        self.assertNotIn('previous_revision',plan.output)
        self.assertEqual(len(plan.output['qualifications']),len(old['qualifications']))

    def binding_fixture(self):
        module = types.ModuleType('review_count_view_v2')
        exec(self.outputs[generator.NEW+'publication-engineering/review_count_view_v2.py'], module.__dict__)
        with patch.dict(sys.modules, {'review_count_view_v2':module}):
            ns = {}; exec(self.outputs[generator.NEW+'publication-engineering/local_binding_review_preflight_v1.py'],ns)
        values = {
            'opening':dict(schema='OperativeBindingView-v1',automatic_promotions=0,
                historical_contexts_preserved=True,scoped_results_are_inputs=True,
                completed_local_pairs=[['old','f']],operative_pairs=[['pending','f']],
                all_historical_pairs=[['old','f'],['pending','f']]),
            'selected':{'records':[]},
        }
        def pin(path):
            raw=json.dumps(values[path],sort_keys=True).encode()
            return dict(path=path,bytes=len(raw),sha256=sha256(raw).hexdigest())
        values['scope']={'operative_binding_view':pin('opening')}
        review_path=generator.NEW+'review-publication/local-binding-review-v1.json'
        values[review_path]=dict(schema='Theory411IndependentExactBindingReview-v1',status='PASS-ADVISORY',
            automatic_promotions=0,opening_operative_view=pin('opening'),selected_records=pin('selected'),
            recommendation='PRESERVE-EXACT-COMPLETED-PREFIX',independent_of_primary=True,
            broad_parent_closures=0,completed_prefix_exactly_preserved=True,
            do_not_rewrite_historical_record_or_contexts=True,
            preserve_completed_binding_as_input_and_reopen_after_dependency_change=True,
            accepted_bindings=[],new_whole_binding_closures=0)
        class Plan:
            capture={'execution_scope':{'path':'scope'}}
            selected_path='selected'
            def read(self,path):return values[path]
            def pin(self,path):return pin(path)
            def check(self,ref):
                if pin(ref['path'])!=ref:raise ValueError('Changed selected review')
        return ns['validate_selected_binding_review'],Plan(),values,review_path,pin

    def test_early_review_guard_accepts_exact_partition(self):
        validate,plan,values,path,pin=self.binding_fixture()
        projection=validate(plan,dict(local_binding_independent_review=pin(path),new_whole_binding_closures=0))
        self.assertEqual(projection['old_completed_inputs'],1)
        self.assertEqual(projection['total_completed_inputs'],1)

    def test_early_review_guard_rejects_selected_record_audit_and_wrong_count(self):
        validate,plan,values,path,pin=self.binding_fixture()
        with self.assertRaises(ValueError):
            validate(plan,dict(local_binding_independent_review=pin(path),new_whole_binding_closures=1))
        values[path]['schema']='Theory411IndependentSelectedRecordsReview-v1'
        values[path]['status']='PASS'
        with self.assertRaises(ValueError):
            validate(plan,dict(local_binding_independent_review=pin(path),new_whole_binding_closures=0))

    def test_output_confinement_and_direct_closure_path(self):
        for path in ('research-frontier-current.json',generator.NEW+'root/x.json',
                     generator.NEW+'publication-prep/../../root/x.json'):
            with self.assertRaises(ValueError):generator.allowed_output(path)
        text=self.outputs[generator.NEW+'publication-engineering/finish_campaign_v5.py'].decode()
        self.assertNotIn('closure_review_adoption',text)
        self.assertIn("review_count_view(read(ref['path']),ref,opening_ref,selected_ref,read,pin)",text)
        self.assertIn('eligible_for_tool_goal_completion=False',text)

    def test_no_generation_before_actual_closure(self):
        def git(*args): return 'a'*40 if args==('rev-parse','HEAD') else ''
        with patch.object(generator,'git',git),patch.object(generator,'read',return_value={
                'active_campaign':'Theory410','active_campaign_status':'open','next_campaign_opened':False}):
            with self.assertRaisesRegex(ValueError,'not actually closed'):
                generator.closure_gate('a'*40)


if __name__=='__main__':
    unittest.main()
