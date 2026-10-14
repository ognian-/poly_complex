"""Bounded selector/mutation tests; no campaign research or historical replay."""
from pathlib import Path
import copy
from functools import lru_cache
import importlib.util
import json
import sys
import types
import unittest
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import generate_successor_helpers_v1 as generator


@lru_cache(maxsize=1)
def completeness():
    result = {}
    outputs, _ = generator.helper_plan()
    exec(outputs[generator.NEW + 'publication-engineering/opening_completeness_v1.py'], result)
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

    def test_batch_current_index_four_and_no_goal_completion(self):
        ns = {}
        exec(self.outputs[generator.NEW + 'publication-prep/campaign_authorization_v1.py'], ns)
        value = dict(authorized_campaigns=[410,411,412,413], requested_campaign_count=4, campaign_index=4)
        result = ns['validate_batch_authorization'](value, value, value)
        self.assertEqual(result['campaign'], 413)
        self.assertFalse(result['eligible_for_tool_goal_completion'])
        for delta in ({'authorized_campaigns':[411,412,413,413]}, {'campaign_index':True},
                      {'campaign_index':3}, {'requested_campaign_count':True}):
            with self.assertRaises(ValueError):
                ns['validate_batch_authorization'](dict(value, **delta), value, value)

    def test_campaign_tokens_preserve_unrelated_history_and_authorized_batch(self):
        source = ('C=412\nP=411\nN=413\nA=[410,411,412,413]\n'
                  'x=f"Theory412:{C}:theory411"\nh="theory399 4110"\n')
        text, _ = generator.advance(source)
        ns = {}; exec(text, ns)
        self.assertEqual((ns['P'],ns['C'],ns['N']), (412,413,414))
        self.assertEqual(ns['A'], [410,411,412,413])
        self.assertEqual(ns['x'], 'Theory413:413:theory412')
        self.assertEqual(ns['h'], 'theory399 4110')

    def test_opening_installs_actual_complete_selector_and_union_views(self):
        source = self.outputs[generator.NEW + 'publication-engineering/prepare_opening_scope_v1.py'].decode()
        self.assertIn('complete_context_inventory=exact_complete_contexts(scope,capture,checked,context_inventory)', source)
        self.assertNotIn("complete_context_inventory=scope['complete_inputs']['historical_contexts']", source)
        self.assertIn('literal_binding_obligations=literal_views[role]', source)
        self.assertIn('([410, 411, 412, 413],4,4)', source)
        self.assertNotIn('([410, 411, 412, 413],4,3)', source)
        self.assertIn("capture['actual412_final_readiness']", source)
        self.assertNotIn("capture['actual411_final_readiness']", source)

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
                'active_campaign':'Theory412','active_campaign_status':'open','next_campaign_opened':False}):
            with self.assertRaisesRegex(ValueError,'not actually closed'):
                generator.closure_gate('a'*40)

    def test_reject_generation_on_dirty_or_different_head(self):
        for head,dirty in [('b'*40,''),('a'*40,'?? local-unpublished')]:
            def git(*args):return head if args==('rev-parse','HEAD') else dirty
            with patch.object(generator,'git',git):
                with self.assertRaises(ValueError):generator.closure_gate('a'*40)

    def test_actual_finalizer_version_selected_by_final_validation(self):
        implementation = dict(path=generator.OLD+'publication-engineering/finish_campaign_v37.py',bytes=1,sha256='b'*64)
        pointer = dict(active_campaign='Theory412',active_campaign_status='actual-clean-closed',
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

    def test_remote_mismatch_or_goal_completion_rejects_generation(self):
        implementation=dict(path=generator.OLD+'publication-engineering/finish_campaign_v37.py',bytes=1,sha256='b'*64)
        pointer=dict(active_campaign='Theory412',active_campaign_status='actual-clean-closed',
                     next_campaign_opened=False,current_validation={'path':'validation'})
        for mode in ('remote','upstream','goal'):
            receipt=dict(status='PASS',clean_tree=True,head='a'*40,upstream_head='a'*40,
                         remote_head='a'*40,goal_complete=False)
            receipt[{'remote':'remote_head','upstream':'upstream_head','goal':'goal_complete'}[mode]]=True if mode=='goal' else 'b'*40
            def git(*args):
                if args==('rev-parse','HEAD'):return 'a'*40
                if args==('status','--porcelain'):return ''
                return 'c'*40
            completed=types.SimpleNamespace(returncode=0,stderr='',stdout=json.dumps(receipt))
            with patch.object(generator,'git',git),patch.object(generator,'read',return_value=pointer), \
                 patch.object(generator,'checked',return_value={'closure_implementation':implementation}), \
                 patch.object(generator,'pin',return_value=implementation), \
                 patch.object(generator.subprocess,'run',return_value=completed):
                with self.assertRaises(ValueError):generator.closure_gate('a'*40)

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

    def context_roles_fixture(self):
        roles = {key: dict(path='fixture/'+key+'.json', bytes=1, sha256='c'*64)
                 for key in generator.CONTEXT_ROLES}
        extra = {'required_'+str(i): ref for i,ref in enumerate(
            generator.prepared_sources()['required_reconciliation_inputs'])}
        ref = dict(path='fixture/advisory-v3.json',bytes=2,sha256='d'*64)
        value = dict(schema='Theory412SuccessorContextRoleMap-v1', root_adjudicated=True,
                     adjudicated_by='root', automatic_promotions=0, continuity_advisory=ref,
                     roles=roles, additional_roles=extra)
        return value,ref,dict(successor_preservation=roles['successor_preservation'])

    def test_explicit_context_roles_and_additional_aliases_are_retained(self):
        value,ref,continuity = self.context_roles_fixture()
        value['additional_roles']['source_identity_aliases'] = dict(path='fixture/aliases.json',bytes=3,sha256='e'*64)
        with patch.object(generator,'verified_ref',side_effect=lambda ref: ref):
            roles,extra = generator.context_role_selection(value,ref,continuity)
        self.assertEqual(roles,value['roles']);self.assertEqual(extra,value['additional_roles'])
        opening = self.outputs[generator.NEW+'publication-engineering/prepare_opening_scope_v1.py'].decode()
        self.assertIn("capture['additional_context_roles'].items()",opening)
        self.assertIn("refs['predecessor_explicit_context_role_map']=capture['context_role_map']",opening)
        self.assertEqual(opening.count('from opening_completeness_v1 import'),1)

    def test_actual_parent_adoption_version_and_publisher_import_are_preserved(self):
        evidence=self.outputs[generator.NEW+'publication-prep/publication_evidence_v1.py'].decode()
        publisher=self.outputs[generator.NEW+'publication-prep/publish_scoped_math_v2.py'].decode()
        self.assertIn("ADOPTION=D+'root/publication-evidence-adoption-v2.json'",evidence)
        self.assertIn("from publication_evidence_v1 import ADOPTION",publisher)
        self.assertIn("read(ADOPTION)['roles']['runtime']['path']",publisher)
        self.assertNotIn("read('campaign-code/theory413/root/publication-evidence-adoption-v1.json')",publisher)
        self.assertIn("NOTE=current_document('mathematical_adjudication'",publisher)

    def test_context_roles_reject_wrong_current_selector_or_missing_reconciliation(self):
        for mode in ('continuity','preservation','missing-reconciliation','missing-role','automatic-promotion'):
            value,ref,continuity = self.context_roles_fixture()
            if mode == 'continuity': value['continuity_advisory']=dict(ref,path='old-advisory.json')
            elif mode == 'preservation': continuity['successor_preservation']=dict(value['roles']['successor_preservation'],path='old-preservation.json')
            elif mode == 'missing-reconciliation': value['additional_roles']={}
            elif mode == 'missing-role': value['roles'].pop('discovery_identity_merges')
            else:value['automatic_promotions']=True
            with patch.object(generator,'verified_ref',side_effect=lambda ref: ref):
                with self.assertRaises(ValueError):generator.context_role_selection(value,ref,continuity)

    def test_non_json_qualification_ref_is_checked_as_bytes_not_parsed(self):
        value,ref,continuity=self.context_roles_fixture()
        known=generator.pin('campaign-code/theory412/root/mathematical-adjudication-v2.md')
        value['additional_roles']['mathematical_adjudication']=known
        real_verify=generator.verified_ref
        def verify(ref):
            return ref if ref['path'].startswith('fixture/') else real_verify(ref)
        with patch.object(generator,'verified_ref',side_effect=verify):
            _,extra=generator.context_role_selection(value,ref,continuity)
            self.assertEqual(extra['mathematical_adjudication'],known)
        changed=dict(known,sha256='0'*64)
        with self.assertRaises(ValueError):real_verify(changed)

    def test_historical_peer_metadata_is_not_a_live_pin(self):
        ref=generator.prepared_sources()['required_reconciliation_inputs'][0]
        reconcile=generator.checked(ref)
        old=generator.checked(reconcile['original_mixed_output'])
        current=generator.checked(reconcile['new_current_input_check'])
        self.assertNotEqual(old['analytic_peer_pin'],current['analytic_peer_pin'])
        self.assertEqual({k:v for k,v in old.items() if k!='analytic_peer_pin'},
                         {k:v for k,v in current.items() if k!='analytic_peer_pin'})
        self.assertEqual(current['analytic_peer_pin'],reconcile['current_peer'])
        generator.checked(reconcile['current_peer'])
        with self.assertRaises(ValueError):generator.checked(old['analytic_peer_pin'])
        self.assertTrue(reconcile['historical_input_identity']['current_file_no_longer_has_these_bytes'])

    def test_source_attribution_is_carried_without_aliasing_mathematical_sources(self):
        ref=generator.prepared_sources()['required_reconciliation_inputs'][1]
        doc=generator.checked(ref)
        self.assertIn('2609.18454',str(doc))
        self.assertIn('1908.03221',str(doc))
        # An exact reference survives as an extra role; the generator never
        # rewrites source identities or turns a consumer into mechanism origin.
        self.assertNotIn('2609.18454',(HERE/'generate_successor_helpers_v1.py').read_text())

    def test_actual_opening_complete_views_still_match_without_replay(self):
        capture=generator.read('campaign-code/theory412/publication-engineering/predecessor-input-pins-v1.json')
        portfolio=generator.checked(capture['roles']['successor_portfolio'])
        scope=generator.checked(capture['roles']['complete_successor'])
        inventory=generator.read('campaign-code/theory412/opening-continuity/inventory-v1.json')
        routing=inventory['role_test_ordinals']
        from importlib.util import spec_from_file_location,module_from_spec
        spec=spec_from_file_location('captured_compact',generator.ROOT/'campaign-code/theory412/publication-prep/compact_questions_v1.py')
        module=module_from_spec(spec)
        with patch.object(sys,'path',[str(generator.ROOT/'campaign-code/theory412/publication-prep')]+sys.path):
            spec.loader.exec_module(module)
        c=completeness()
        selected=c['exact_complete_contexts'](scope,capture,generator.checked,module.context_inventory)
        self.assertEqual(selected,inventory['complete_inputs']['complete_context_inventory'])
        bindings=generator.checked(portfolio['complete_binding_handoff'])['rows']
        rows=generator.checked(portfolio['complete_receiver_routing'])['rows']
        views=c['literal_role_views'](routing,portfolio['tests'],bindings,rows,
             portfolio['complete_binding_handoff'],portfolio['complete_receiver_routing'],capture['roles']['successor_portfolio'])
        discoveries=c['discovery_role_views'](routing,portfolio['tests'],
             generator.checked(portfolio['new_discovery_handoff']),portfolio['new_discovery_handoff'])
        for role,ref in inventory['roles'].items():
            published=generator.checked(ref)
            self.assertEqual(views[role],published['literal_binding_obligations'])
            self.assertEqual(discoveries[role],published['complete_current_discovery_consumers'])
        self.assertEqual(sum(len(v['owned_literal_binding_indices']) for v in views.values()),len(bindings))
        self.assertEqual(sum(map(len,discoveries.values())),inventory['counts']['discovery_consumer_pairs'])


if __name__ == '__main__':
    unittest.main()
