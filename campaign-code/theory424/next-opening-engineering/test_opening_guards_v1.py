"""Small hostile fixtures for same-goal opening and exact reference transport."""
from copy import deepcopy
from pathlib import Path
import json
import tempfile
import unittest
from hashlib import sha256
import prepare_next_opening_v1 as m

class MemoryStore:
    def __init__(self,cleanup):
        self.values={};self.directory=tempfile.TemporaryDirectory(dir=m.HERE);cleanup(self.directory.cleanup);self.root=Path(self.directory.name)
    def add(self,name,value):
        raw=m.canonical(value);ref=dict(path=name,bytes=len(raw),sha256=sha256(raw).hexdigest());self.values[name]=value;target=self.root/name;target.parent.mkdir(parents=True,exist_ok=True);target.write_bytes(raw);return ref
    def checked(self,ref):return deepcopy(self.values[ref['path']])
    def semantic(self,ref):
        out=self.checked(ref['manifest'])
        for k in ref['json_pointer'].split('/')[1:]:out=out[int(k)]if isinstance(out,list)else out[k]
        return out

class OpeningGuards(unittest.TestCase):
    def goal(self):return dict(goal=dict(threadId='thread',createdAt='original',objective='Theory424–427',status='active'))
    def test_same_goal_index_two(self):
        prior=dict(observed_active_goal=self.goal());later=self.goal();later['goal']['updatedAt']='later'
        got=m.validate_same_goal(prior,later)
        self.assertEqual(got['campaign_index'],2);self.assertFalse(got['new_active_goal_required']);self.assertFalse(got['eligible_for_tool_goal_completion'])
    def test_replacement_goal_rejected(self):
        for key in ['threadId','createdAt','objective']:
            later=self.goal();later['goal'][key]='replacement'
            with self.assertRaises(ValueError):m.validate_same_goal(self.goal(),later)
    def test_closed_or_new_goal_rejected(self):
        later=self.goal();later['goal']['status']='complete'
        with self.assertRaises(ValueError):m.validate_same_goal(self.goal(),later)
        later=self.goal();later['new_goal']=True
        with self.assertRaises(ValueError):m.validate_same_goal(self.goal(),later)
    def baseline(self):
        commit='a'*40
        obs=dict(clean_tree=True,head=commit,upstream_head=commit,remote_head=commit,predecessor_campaign=424,new_campaign_files_created=False)
        closure=dict(campaign=424,clean_tree=True,head='b'*40)
        pointer=dict(active_campaign='Theory424',active_campaign_status='actual-clean-closed',authorized_campaigns=[424,425,426,427],campaign_index=1,enclosing_goal_still_active=True)
        return obs,closure,pointer,commit
    def test_documentary_head_is_not_relabelled(self):
        args=self.baseline();original=deepcopy(args[1]);self.assertTrue(m.validate_baseline_observation(*args));self.assertEqual(args[1],original)
    def test_unpushed_or_early_opening_rejected(self):
        for key,value in [('remote_head','b'*40),('clean_tree',False),('new_campaign_files_created',True)]:
            args=self.baseline();args[0][key]=value
            with self.assertRaises(ValueError):m.validate_baseline_observation(*args)
    def test_old_batch_rejected(self):
        args=self.baseline();args[2]['authorized_campaigns']=[423]
        with self.assertRaises(ValueError):m.validate_baseline_observation(*args)
    def test_execution_view_retains_every_field(self):
        store=MemoryStore(self.addCleanup);original=[dict(ordinal=1,id='first',completion=['unchanged',None],receiver={'field':'K','rank':98}),dict(ordinal=2,id='second',negative=False)]
        ref=store.add('portfolio.json',dict(tests=original));view=m.execution_view(ref,dict(tests=original));got=m.materialize_tests(view,store)
        self.assertEqual([{k:v for k,v in t.items()if k!='source'}for t in got],original)
        view['test_occurrences'][0]['exact_inherited_test']['json_pointer']='/tests/1'
        with self.assertRaises(ValueError):m.materialize_tests(view,store)
    def test_execution_view_drops_and_source_overwrite_rejected(self):
        store=MemoryStore(self.addCleanup);data=dict(tests=[dict(ordinal=1,id='a',source='original')]);ref=store.add('p.json',data);view=m.execution_view(ref,data)
        with self.assertRaises(ValueError):m.materialize_tests(view,store)
        view['test_occurrences']=[]
        with self.assertRaises(ValueError):m.materialize_tests(view,store)
    def test_compact_serializer_is_lossless_and_bounded(self):
        original={'literal':'π\noriginal','values':[None,False,0,1.0,{'nested':'same'}]}
        raw=m.canonical(original);self.assertEqual(json.loads(raw),original);self.assertIs(type(json.loads(raw)['values'][3]),float)
        with self.assertRaises(ValueError):m.canonical(original,max_bytes=len(raw))
        with self.assertRaises(ValueError):m.canonical({1:'coercion'})
        with self.assertRaises(ValueError):m.canonical({'nan':float('nan')})
    def test_physical_pin_mutation_rejected(self):
        with tempfile.TemporaryDirectory(dir=m.HERE)as td:
            path=Path(td)/'value.json';raw=b'{"value":1}\n';path.write_bytes(raw)
            ref=dict(path='value.json',bytes=len(raw),sha256=sha256(raw).hexdigest());store=m.Inputs(td)
            self.assertEqual(store.checked(ref),{'value':1});path.write_bytes(b'{"value":2}\n')
            with self.assertRaises(ValueError):store.checked(ref)
    def test_literal_role_partition_and_peer_only_join(self):
        binding=dict(commitment_id='c',facet_id='f',binding_index=7)
        route=dict(binding,execution_owner='owner',current_array_index=0,current_changed_producer_test_ordinals=[2],actual_primary_pass={'exact':'evidence'})
        roles={'owner':[1],'producer':[2]};refs={'path':'p','bytes':1,'sha256':'d'}
        result=m.completeness.literal_role_views(roles,[{},{}],[binding],[route],refs,refs,refs)
        self.assertEqual(result['owner']['mandatory_literal_binding_indices'],[0]);self.assertEqual(result['producer']['watched_literal_binding_indices'],[0]);self.assertFalse(result['owner']['peer_only_owned_bindings'][0]['own_line_execution_inferred'])
        with self.assertRaises(ValueError):m.completeness.literal_role_views({'owner':[1],'producer':[1]},[{},{}],[binding],[route],refs,refs,refs)
    def test_pending_and_completed_partition_must_be_disjoint(self):
        contexts=[dict(commitment_id='c',facet_id='f'),dict(commitment_id='c',facet_id='done')]
        view=dict(all_historical_pairs=[['c','f'],['c','done']],operative_pairs=[['c','f']],completed_local_pairs=[['c','done']])
        self.assertEqual(m.partition_helper.derive(contexts,view)['completed_bindings'],1)
        view['completed_local_pairs'].append(['c','f'])
        with self.assertRaises(ValueError):m.partition_helper.derive(contexts,view)
    def blind_fixture(self):
        store=MemoryStore(self.addCleanup);prefix='campaign-code/theory425/blind/'
        receipt=store.add(prefix+'receipt.json',{'probe':{'guard':'elementary fixture only','witness':2}})
        clients=['classical-hodge','categorical-kahler','discrete-lie','condensed-perfectoid']
        rows=[dict(client_id=c,baseline_spec=receipt,exact_probe={'receipt':receipt,'json_pointer':'/probe'},query={'receipt':store.add(prefix+c+'.json',dict(client_id=c,query='fixture query',matches=[])),'query':'fixture query'},hard_gates_discharged=0,reopening_condition='changed guard',residual='pending')for c in clients]
        freeze=store.add(prefix+'freeze.json',dict(queries=rows,created_utc='2026-10-16T00:00:00Z'))
        packet=dict(schema='Theory425BlindAdvisoryPacket-v1',repository_commit='a'*40,automatic_promotions=0,all_four_ran=True,hard_gates=15,hard_gates_discharged=0,sentinels=rows,input_freeze=freeze,created_utc='2026-10-16T00:01:00Z',blindness=dict(new425_results_read=False,new425_scope_read=False,new_corpus_read=False,parent_expected_conclusions_read=False,prior_published_exposure=['published424'],qualification='No425 exposure'))
        pref=store.add(prefix+'packet.json',packet);seal=store.add(prefix+'seal.json',dict(schema='Theory425BlindSeal-v1',packet=pref,automatic_promotions=0,policy='before any new corpus or425 frontier exposure',artifacts=[pref,freeze,receipt]+[r['query']['receipt']for r in rows]))
        blind=dict(schema='Theory425BlindRootAdjudication-v1',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,source_phase_may_begin=True,all_four_clients_received_fresh_sentinel=True,blind_packet=pref,blind_seal=seal,blindness=dict(corpus_consulted=False,new_campaign_expected_conclusions_read=False,successor_mathematical_recommendations_read=False),basis='Fresh inspected probes')
        return store,blind
    def test_fresh_blind_preserves_four_clients_and_exposure_guards(self):
        store,blind=self.blind_fixture();self.assertTrue(m.validate_blind(blind,store,'a'*40))
        store.values[blind['blind_packet']['path']]['sentinels'][0]['client_id']='categorical-kahler'
        with self.assertRaises(ValueError):m.validate_blind(blind,store,'a'*40)
    def test_old_blind_or_new_frontier_exposure_rejected(self):
        store,blind=self.blind_fixture();blind['blind_packet']['path']='campaign-code/theory424/blind/packet.json'
        with self.assertRaises(ValueError):m.validate_blind(blind,store,'a'*40)
        store,blind=self.blind_fixture();store.values[blind['blind_packet']['path']]['blindness']['new425_results_read']=True
        with self.assertRaises(ValueError):m.validate_blind(blind,store,'a'*40)



    def test_blind_unsealed_or_empty_probe_rejected(self):
        store,blind=self.blind_fixture();store.values[blind['blind_seal']['path']]['artifacts']=[]
        with self.assertRaises(ValueError):m.validate_blind(blind,store,'a'*40)
        store,blind=self.blind_fixture();packet=store.values[blind['blind_packet']['path']];probe_ref=packet['sentinels'][0]['exact_probe']['receipt'];store.values[probe_ref['path']]['probe']={}
        with self.assertRaises(ValueError):m.validate_blind(blind,store,'a'*40)


    def test_candidate_keeps_original_scope_and_only_stages(self):
        from unittest.mock import patch
        from types import SimpleNamespace
        store=MemoryStore(self.addCleanup);obs,closure,pointer,commit=self.baseline()
        refs={}
        refs['prior_goal']=store.add('prior-goal.json',dict(observed_active_goal=self.goal()))
        refs['goal_continuation']=store.add('continuation.json',self.goal())
        refs['actual_clean_closure']=store.add('closure.json',closure)
        refs['baseline_observation']=store.add('observation.json',obs)
        for key in ['root_input_versions','qualifications','current_search','current_manual']:refs[key]=store.add(key+'.json',{})
        tests=[dict(ordinal=1,id='literal',completion_test='original compound remains pending')]
        portfolio_ref=store.add('portfolio.json',dict(tests=tests))
        partition=dict(all_historical_pairs=[['parent','facet']],operative_pairs=[['parent','facet']],completed_local_pairs=[])
        part_ref=store.add('partition.json',partition)
        prefix=dict(address_type='logical-segment-prefix-v1',manifest={'fixture':'manifest'},bytes=20,events=2,sha256='0'*64)
        scope=dict(active_goal=refs['prior_goal'],opening_prefix=prefix,opening_event_count=2,pending_discussion_supplements=[],complete_current_inputs={'portfolio':portfolio_ref},operative_binding_view=part_ref,completed_campaigns_in_batch=[424],carried_commitment_ids=['parent'],must_attempt_commitment_ids=['parent'],questions=['exact original'],question_addenda=['all clauses'],inherited_complete_scope={'old':'pin'},local_debt_lifecycle={'completed':'exact pin'})
        refs['complete_successor_scope']=store.add('scope.json',scope)
        pointer.update(active_goal=refs['prior_goal'],commitment_scope=refs['complete_successor_scope'],root_input_versions=refs['root_input_versions'],current_qualified_record_manifest=refs['qualifications'],operational_search=refs['current_search'],current_manual=refs['current_manual'],actual_clean_closure=refs['actual_clean_closure'])
        for key in ['current_validation','current_count_semantics_qualification','checked_source_services','active_publication']:pointer[key]=store.add(key+'.json',{'status':'PASS-WITH-EXPLICIT-GUARDS'})
        refs['predecessor_pointer']=store.add('pointer.json',pointer)
        refs['blind_adjudication']=store.add('blind.json',{})
        contract=dict(root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,campaign=425,campaign_index=2,authorized_campaigns=[424,425,426,427],complete_scope=refs['complete_successor_scope'],inherited_test_portfolio=portfolio_ref,planned_effort=dict(protected_implementation_units=1,total_substantive_units=4),opening_changes=dict(lines=['watched changes'],inputs=['exact inputs']))
        for key in ['mathematical_scope','mathematical_priorities','success_criteria','hostile_controls','nonclaims','opening_reason']:contract[key]='root supplied'
        refs['prospective_contract']=store.add('contract.json',contract)
        class LedgerFixture:
            legacy_preview=False;event_count=2;plan=None
            def ledger_prefix(self):return deepcopy(prefix)
            def verify_prefix(self,p,n):self_outer.assertEqual((p,n),(prefix,2))
            def stage_opening(self,events):
                self.events=events;self.plan=SimpleNamespace(manifest_ref={'new':'staged manifest'})
                return dict(opening_prefix={'new':'staged logical prefix'},opening_event_count=3)
        self_outer=self;ledger=LedgerFixture()
        inventory=dict(successor_portfolio=portfolio_ref,operative_partition=partition,counts={'tests':1})
        with patch.object(m,'derive_inventory',return_value=inventory),patch.object(m,'validate_blind',return_value=True),patch.object(m,'check_raw',return_value=b''):
            result=m.build_candidate(store,dict(refs=refs,repository_commit=commit,role_test_ordinals={'root':[1]}),ledger)
        candidate=result['scope_candidate'];self.assertEqual(candidate['questions'],scope['questions']);self.assertEqual(candidate['completed_campaigns_in_batch'],[424]);self.assertFalse(candidate['current_goal_authorization']['new_goal']);self.assertEqual(candidate['campaign_index'],2)
        self.assertFalse(result['actual_opening']);self.assertFalse(candidate['root_adjudicated']);self.assertTrue(candidate['root_adoption_required']);self.assertEqual(len(ledger.events),1);self.assertEqual(store.values['scope.json'],scope)

if __name__=='__main__':unittest.main()
