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
import generate_successor_helpers_v2 as generator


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


    def test_actual_finalizer_is_taken_from_final_validation(self):
        implementation={'path':'campaign-code/theory410/publication-engineering/finish_campaign_v6.py','bytes':1,'sha256':'b'*64}
        pointer={'active_campaign':'Theory410','active_campaign_status':'actual-clean-closed',
                 'next_campaign_opened':False,'current_validation':{'path':'validation'}}
        receipt=dict(status='PASS',head='a'*40,upstream_head='a'*40,remote_head='a'*40,goal_complete=False)
        def git(*args):
            if args==('rev-parse','HEAD'):return 'a'*40
            if args==('status','--porcelain'):return ''
            return 'c'*40
        completed=types.SimpleNamespace(returncode=0,stderr='',stdout=json.dumps(receipt))
        with patch.object(generator,'git',git),patch.object(generator,'read',return_value=pointer), \
             patch.object(generator,'checked',return_value={'closure_implementation':implementation}), \
             patch.object(generator,'pin',return_value=implementation), \
             patch.object(generator.subprocess,'run',return_value=completed) as run:
            _,result=generator.closure_gate('a'*40)
            self.assertEqual(result,receipt)
            self.assertEqual(run.call_args.args[0],['python3','-B',implementation['path'],'verify-final'])

    def test_active_dependency_guard_preserves_history_and_rejects_stale_pins(self):
        ns={};exec(self.outputs[generator.NEW+'publication-engineering/publication_live_dependencies_v1.py'],ns)
        current=dict(path='apoly/live.py',bytes=3,sha256='a'*64)
        historical=dict(path='apoly/live.py',bytes=2,sha256='b'*64)
        config={'reviewed_frontier':{'operator_dependencies':[current]},
                'reviewed_frontier_ranking_helper':{'operator_dependency':current},
                'historical_prior_dependencies':[historical]}
        class Plan:
            capture={'current_search':{'path':'config'}}
            def read(self,path):return config
            def check(self,ref):
                if ref!=current:raise ValueError('Changed live dependency')
        preserved=copy.deepcopy(config)
        result=ns['validate_live_operator_dependencies'](Plan())
        self.assertEqual(result['active_unique_dependencies'],1)
        self.assertFalse(result['automatic_pin_refresh'])
        self.assertEqual(config,preserved)
        config['reviewed_frontier']['operator_dependencies']=[historical,current]
        with self.assertRaises(ValueError):ns['validate_live_operator_dependencies'](Plan())
        config['reviewed_frontier']['operator_dependencies']=[current]
        config['reviewed_frontier_ranking_helper']['operator_dependency']=historical
        with self.assertRaises(ValueError):ns['validate_live_operator_dependencies'](Plan())


    def test_inherited_native_component_reader_drift_is_rejected(self):
        ns={};exec(self.outputs[generator.NEW+'publication-engineering/publication_live_dependencies_v1.py'],ns)
        reader=dict(path='apoly/qualified.py',bytes=3,sha256='a'*64)
        stale=dict(path=reader['path'],bytes=2,sha256='b'*64)
        admission_ref=dict(path='native-admission.json',bytes=5,sha256='c'*64)
        review=dict(path='review.json',bytes=1,sha256='d'*64)
        admission=dict(root_adjudicated=True,automatic_promotions=0,status='ADMITTED-NATIVE-COMPOSITION',
                       dependencies=[reader],evidence=[review])
        config={'reviewed_frontier':{'operator_dependencies':[reader]},
                'native_composition_extension':{'admission':admission_ref}}
        class Plan:
            capture={'current_search':{'path':'config'}}
            def read(self,path):return config if path=='config' else admission
            def check(self,ref):
                if ref not in (reader,admission_ref,review):raise ValueError('Changed native dependency')
        result=ns['validate_live_operator_dependencies'](Plan())
        self.assertEqual(result['native_component_admission_checked'],admission_ref)
        admission['dependencies']=[stale]
        with self.assertRaises(ValueError):ns['validate_live_operator_dependencies'](Plan())


if __name__=='__main__':
    unittest.main()
