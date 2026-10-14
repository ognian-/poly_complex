"""Bounded selector/mutation tests; no campaign research or historical replay."""
from pathlib import Path
import copy
import importlib.util
import json
import sys
import types
import unittest
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import generate_successor_helpers_v1 as generator


def completeness():
    result = {}
    exec((HERE / 'opening_completeness_v1.py.in').read_bytes(), result)
    return result


class SuccessorPreparation(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.outputs, cls.rows = generator.helper_plan()

    def test_all_generated_helpers_compile_without_authority_output(self):
        self.assertEqual(len(self.outputs), len(self.rows))
        for path, raw in self.outputs.items():
            compile(raw, path, 'exec')
            self.assertLess(len(raw), 100_000_000)
            generator.allowed_output(path)
        self.assertFalse(any('memoized_commitment_check_v1.py' in p for p in self.outputs))

    def test_batch_current_index_three_and_no_goal_completion(self):
        ns = {}
        exec(self.outputs[generator.NEW + 'publication-prep/campaign_authorization_v1.py'], ns)
        value = dict(authorized_campaigns=[410,411,412,413], requested_campaign_count=4, campaign_index=3)
        result = ns['validate_batch_authorization'](value, value, value)
        self.assertEqual(result['campaign'], 412)
        self.assertFalse(result['eligible_for_tool_goal_completion'])
        for delta in ({'authorized_campaigns':[411,412,413,413]}, {'campaign_index':True},
                      {'campaign_index':2}, {'requested_campaign_count':True}):
            with self.assertRaises(ValueError):
                ns['validate_batch_authorization'](dict(value, **delta), value, value)

    def test_campaign_tokens_preserve_unrelated_history_and_authorized_batch(self):
        source = ('C=411\nP=410\nN=412\nA=[410,411,412,413]\n'
                  'x=f"Theory411:{C}:theory410"\nh="theory399 4110"\n')
        text, _ = generator.advance(source)
        ns = {}; exec(text, ns)
        self.assertEqual((ns['P'],ns['C'],ns['N']), (411,412,413))
        self.assertEqual(ns['A'], [410,411,412,413])
        self.assertEqual(ns['x'], 'Theory412:412:theory411')
        self.assertEqual(ns['h'], 'theory399 4110')

    def test_opening_installs_actual_complete_selector_and_union_views(self):
        source = self.outputs[generator.NEW + 'publication-engineering/prepare_opening_scope_v1.py'].decode()
        self.assertIn('complete_context_inventory=exact_complete_contexts(scope,capture,checked,context_inventory)', source)
        self.assertNotIn("complete_context_inventory=scope['complete_inputs']['historical_contexts']", source)
        self.assertIn('literal_binding_obligations=literal_views[role]', source)
        self.assertIn('([410, 411, 412, 413],4,3)', source)
        self.assertNotIn('([410, 411, 412, 413],4,2)', source)
        self.assertIn("capture['actual411_final_readiness']", source)
        self.assertNotIn("capture['actual410_final_readiness']", source)

    def context_fixture(self):
        rows = [dict(commitment_id='a',facet_id='f',original='base'),
                dict(commitment_id='a',facet_id='f',original='exact additive context')]
        ref = dict(path='full',bytes=1,sha256='a'*64)
        pref = dict(path='preservation',bytes=2,sha256='b'*64)
        capture = dict(roles=dict(complete_context_inventory=ref,successor_preservation=pref),
                       counts=dict(historical_contexts=len(rows)))
        documents = {'full':dict(contexts=copy.deepcopy(rows)),
                     'preservation':dict(all_historical_contexts=ref)}
        return rows,ref,capture,documents

    def test_context_selector_accepts_full_manifest(self):
        rows,ref,capture,docs = self.context_fixture()
        got = completeness()['exact_complete_contexts']({},capture,
                    lambda p:docs[p['path']],lambda s:dict(contexts=rows))
        self.assertEqual(got,ref)

    def test_context_selector_rejects_base_only_even_if_header_lies(self):
        rows,ref,capture,docs = self.context_fixture()
        docs['full']['contexts'] = docs['full']['contexts'][:1]
        with self.assertRaisesRegex(ValueError, 'exact scope reconstruction'):
            completeness()['exact_complete_contexts']({},capture,
                    lambda p:docs[p['path']],lambda s:dict(contexts=rows))

    def test_context_selector_rejects_equal_count_mutation_and_reordering(self):
        for mode in ('mutation','reordering'):
            rows,ref,capture,docs = self.context_fixture()
            if mode == 'mutation': docs['full']['contexts'][1]['original'] = 'changed'
            else: docs['full']['contexts'].reverse()
            with self.assertRaises(ValueError):
                completeness()['exact_complete_contexts']({},capture,
                    lambda p:docs[p['path']],lambda s:dict(contexts=rows))

    def test_context_selector_rejects_wrong_preservation_and_count(self):
        for mode in ('preservation','count'):
            rows,ref,capture,docs = self.context_fixture()
            if mode == 'preservation': docs['preservation']['all_historical_contexts'] = dict(ref,path='base')
            else: capture['counts']['historical_contexts'] += 1
            with self.assertRaises(ValueError):
                completeness()['exact_complete_contexts']({},capture,
                    lambda p:docs[p['path']],lambda s:dict(contexts=rows))

    def routing_fixture(self):
        routing = {'analytic':[1], 'integral-history':[2], 'geometry':[3]}
        tests = [{'ordinal':i} for i in range(1,4)]
        bindings = [dict(commitment_id='c'+str(i),facet_id='f'+str(i),binding_index=10+i)
                    for i in range(3)]
        rows = [dict(b, current_array_index=i, execution_owner=owner,
                     current_changed_producer_test_ordinals=ordinals,
                     actual_primary_pass=dict(manifest={'path':'actual-peer'},json_pointer='/rows/'+str(i)))
                for i,(b,owner,ordinals) in enumerate(zip(bindings,
                    ['analytic','integral-history','geometry'], [[2,3],[1,2],[3]]))]
        return routing,tests,bindings,rows,{'path':'bindings'},{'path':'routing'},{'path':'portfolio'}

    def test_owned_only_peer_row_is_not_dropped_or_fabricated(self):
        views = completeness()['literal_role_views'](*self.routing_fixture())
        self.assertEqual(views['analytic']['owned_literal_binding_indices'], [0])
        self.assertEqual(views['analytic']['watched_literal_binding_indices'], [1])
        self.assertEqual(views['analytic']['mandatory_literal_binding_indices'], [0,1])
        peer = views['analytic']['peer_only_owned_bindings'][0]
        self.assertEqual(peer['current_producer_roles'], ['geometry','integral-history'])
        self.assertEqual(peer['current_producer_test_ordinals'], [2,3])
        self.assertFalse(peer['own_line_execution_inferred'])
        self.assertEqual(peer['mathematical_execution_credit'],0)
        self.assertEqual(views['integral-history']['mandatory_literal_binding_indices'], [0,1])

    def test_role_union_guard_rejects_missing_or_wrong_current_producers(self):
        for ordinals in ([],[4],[True],[2,2]):
            args = self.routing_fixture()
            args[3][0]['current_changed_producer_test_ordinals'] = ordinals
            with self.assertRaises(ValueError): completeness()['literal_role_views'](*args)

    def test_role_union_guard_rejects_wrong_identity_and_duplicate_role(self):
        args = self.routing_fixture(); args[3][0]['facet_id'] = 'wrong'
        with self.assertRaises(ValueError): completeness()['literal_role_views'](*args)
        args = self.routing_fixture(); args[0]['geometry'].append(2)
        with self.assertRaises(ValueError): completeness()['literal_role_views'](*args)

    def test_owner_rename_requires_explicit_map(self):
        args = self.routing_fixture(); args[3][0]['execution_owner'] = 'old-analytic'
        with self.assertRaises(ValueError): completeness()['literal_role_views'](*args)
        views = completeness()['literal_role_views'](*args, historical_owner_roles={'old-analytic':'analytic'})
        self.assertEqual(views['analytic']['owned_literal_binding_indices'],[0])

    def test_actual_predecessor_missing_owner_regression(self):
        routing = generator.read('campaign-code/theory411/opening-continuity/inventory-v1.json')['role_test_ordinals']
        advisory = generator.read('campaign-code/theory410/review-continuity/advisory-packet-v2.json')
        portfolio = generator.read(advisory['successor_test_portfolio']['path'])
        bref = advisory['complete_binding_supplement']; rref = advisory['literal_routing_repair']
        bindings = generator.checked(bref)['rows']; rows = generator.checked(rref)['rows']
        views = completeness()['literal_role_views'](routing,portfolio['tests'],bindings,rows,
                            bref,rref,advisory['successor_test_portfolio'])
        analytic = views['analytic']
        self.assertEqual(len(analytic['peer_only_owned_bindings']),31)
        self.assertEqual(sum(len(v['owned_literal_binding_indices']) for v in views.values()),len(bindings))
        self.assertEqual(set(analytic['mandatory_literal_binding_indices']),
            set(analytic['owned_literal_binding_indices']) | set(analytic['watched_literal_binding_indices']))
        self.assertTrue(all(r['own_line_execution_inferred'] is False
                            for r in analytic['peer_only_owned_bindings']))

    def test_actual_final411_routing_and_discovery_consumers(self):
        routing = generator.read('campaign-code/theory411/opening-continuity/inventory-v1.json')['role_test_ordinals']
        advisory = generator.read('campaign-code/theory411/review-continuity/advisory-packet-v1.json')
        portfolio = generator.checked(advisory['successor_test_portfolio'])
        bref = advisory['complete_binding_supplement']; rref = advisory['literal_routing_repair']
        bindings = generator.checked(bref)['rows']; rows = generator.checked(rref)['rows']
        views = completeness()['literal_role_views'](routing,portfolio['tests'],bindings,rows,
                            bref,rref,advisory['successor_test_portfolio'])
        self.assertEqual(len(views['analytic']['peer_only_owned_bindings']),31)
        dref = advisory['new_discovery_handoff']; complete = generator.checked(dref)
        discoveries = completeness()['discovery_role_views'](routing,portfolio['tests'],complete,dref)
        self.assertEqual(sum(map(len, discoveries.values())),advisory['current_discovery_consumer_pairs'])
        self.assertEqual(len(complete['questions']),advisory['current_discovery_questions'])
        # Every selected pointer addresses the full final handoff, preserving
        # both same-identity views where the predecessor reconciled duplicates.
        self.assertTrue(all(row['complete_current_question']['manifest']==dref
                            for view in discoveries.values() for row in view))

    def discovery_fixture(self):
        routing = {'a':[1],'b':[2]}
        tests = [dict(ordinal=1,inherited_discovery_consumer_followups=[{'discovery_id':'old'}],
                      additional_discovery_questions=[{'id':'new'}]),
                 dict(ordinal=2,inherited_discovery_consumer_followups=[],
                      additional_discovery_questions=[{'id':'new'}])]
        complete = dict(questions=[dict(id='old',declared_primary_next_questions_by_consumer={'1':{}}),
                                   dict(id='new',declared_primary_next_questions_by_consumer={'1':{},'2':{}})])
        return routing,tests,complete,{'path':'final-handoff'}

    def test_discovery_union_includes_new_pairs_and_rejects_old_only_or_wrong_pair(self):
        self.assertEqual(sum(map(len,completeness()['discovery_role_views'](*self.discovery_fixture()).values())),3)
        for mode in ('old-only','same-count-wrong-pair','bad-key'):
            args = self.discovery_fixture()
            if mode=='old-only':args[2]['questions'].pop()
            elif mode=='same-count-wrong-pair':
                args[2]['questions'][0]['declared_primary_next_questions_by_consumer']={'2':{}}
            else:args[2]['questions'][0]['declared_primary_next_questions_by_consumer']={'01':{}}
            with self.assertRaises(ValueError):completeness()['discovery_role_views'](*args)

    def test_confined_outputs(self):
        for path in ('research-frontier-current.json',generator.NEW+'root/x.json',
                     generator.NEW+'publication-prep/../../root/x.json'):
            with self.assertRaises(ValueError): generator.allowed_output(path)

    def test_reject_generation_before_actual_closure(self):
        def git(*args): return 'a'*40 if args==('rev-parse','HEAD') else ''
        with patch.object(generator,'git',git),patch.object(generator,'read',return_value={
                'active_campaign':'Theory411','active_campaign_status':'open','next_campaign_opened':False}):
            with self.assertRaisesRegex(ValueError,'not actually closed'):
                generator.closure_gate('a'*40)

    def test_reject_generation_on_dirty_or_different_head(self):
        for head,dirty in [('b'*40,''),('a'*40,'?? local-unpublished')]:
            def git(*args):return head if args==('rev-parse','HEAD') else dirty
            with patch.object(generator,'git',git):
                with self.assertRaises(ValueError):generator.closure_gate('a'*40)

    def test_actual_finalizer_version_selected_by_final_validation(self):
        implementation = dict(path=generator.OLD+'publication-engineering/finish_campaign_v37.py',bytes=1,sha256='b'*64)
        pointer = dict(active_campaign='Theory411',active_campaign_status='actual-clean-closed',
                       next_campaign_opened=False,current_validation={'path':'validation'})
        receipt = dict(status='PASS',clean_tree=True,head='a'*40,upstream_head='a'*40,
                       remote_head='a'*40,goal_complete=False)
        def git(*args):
            if args==('rev-parse','HEAD'): return 'a'*40
            if args==('status','--porcelain'): return ''
            return 'c'*40
        completed = types.SimpleNamespace(returncode=0,stderr='',stdout=json.dumps(receipt))
        with patch.object(generator,'git',git),patch.object(generator,'read',return_value=pointer), \
             patch.object(generator,'checked',return_value={'closure_implementation':implementation}), \
             patch.object(generator,'pin',return_value=implementation), \
             patch.object(generator.subprocess,'run',return_value=completed) as run:
            _,result,selected = generator.closure_gate('a'*40)
            self.assertEqual(result,receipt); self.assertEqual(selected,implementation)
            self.assertEqual(run.call_args.args[0],['python3','-B',implementation['path'],'verify-final'])

    def test_official_checker_uses_reviewed_sealed_wrapper(self):
        inventory = generator.prepared_sources()
        refs = inventory['official_checker_implementations']
        self.assertEqual(refs['sealed_wrapper']['path'],
            'campaign-code/theory410/review-publication/performance/sealed_commitment_check_v2.py')
        self.assertEqual(refs['original_checker']['path'],'apoly/research_commitments.py')
        shim = self.outputs[generator.NEW+'publication-engineering/official_commitment_check_v1.py'].decode()
        self.assertIn("refs['sealed_wrapper']['path']",shim)
        self.assertIn("parser.add_argument('--scope', required=True)",shim)
        self.assertNotIn("refs['predicate_cache']['path'],",shim)
        literal = refs['sealed_wrapper']['path']
        advanced,_ = generator.advance('PIN='+repr(literal)+'\n')
        ns={};exec(advanced,ns)
        self.assertEqual(ns['PIN'],literal)


if __name__ == '__main__':
    unittest.main()
