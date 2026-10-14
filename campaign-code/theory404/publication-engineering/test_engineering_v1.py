"""Changed-context checks only; no publication or mathematical replay."""
from pathlib import Path
from hashlib import sha256
import copy,json,sys,unittest
ROOT=Path(__file__).resolve().parents[3]
sys.path[:0]=[str(ROOT/'campaign-code/theory404/publication-prep'),str(Path(__file__).resolve().parent)]
import inherited_logic_v1 as reused
import compact_questions_v1 as compact
from derive_context_counts_v1 import derive_counts
from finish_campaign_v1 import final_state_assertions

class Checks(unittest.TestCase):
    def test_all_pinned_sources_and_derived_programs(self):
        for name in reused.SOURCES:
            text=reused.source_for(name)
            compile(text,name,'exec')
        ref=next(iter(reused.SOURCES.values()))
        with self.assertRaises(ValueError):reused._raw(dict(ref,sha256='0'*64))

    def test_campaign_identity_and_actual_clean_boundary(self):
        row=dict(campaign=404,successor_campaign=405,head='a'*40,upstream_head='a'*40,remote_head='a'*40,automatic_promotions=0,**{k:True for k in ('clean_tree','actual_clean_receipt_verified','complete_successor_verified','documentary_receipt_committed','baseline_is_ancestor','synthesis_is_ancestor')})
        self.assertTrue(final_state_assertions(row)['eligible_for_tool_goal_completion'])
        self.assertFalse(final_state_assertions(row)['goal_complete'])
        for k,v in [('campaign',403),('successor_campaign',404),('remote_head','b'*40),('complete_successor_verified',False),('clean_tree',False)]:
            with self.assertRaises(ValueError):final_state_assertions(dict(row,**{k:v}))

    def test_inherited_context_prefix_and_both_discussion_generations(self):
        source=json.loads((ROOT/'planning/after-theory403/scope-v1.json').read_bytes())
        before=compact.resolve_questions(source)
        self.assertEqual(sum(len(compact.current_contexts(q))for q in before),5344)
        proposal=json.loads((ROOT/'campaign-code/theory404/opening-continuity/discussion-context-addenda-proposal-v1.json').read_bytes())
        adopted=copy.deepcopy(proposal);adopted['root_adjudicated']=True
        ref=dict(path='synthetic-root-adoption-for-context-fixture.json',bytes=1,sha256='0'*64)
        scope=copy.deepcopy(source);scope['question_addenda'].append(ref)
        original_pinned=compact.pinned
        # Only synthetic authority; no file/root role is installed. The actual
        # old resolver still checks every retained predecessor annotation.
        adopted['original_complete_scope']=scope['inherited_complete_scope']
        adopted['prior_addenda']=source['question_addenda']
        compact.pinned=lambda r:adopted if r==ref else original_pinned(r)
        try:
            questions=compact.resolve_questions(scope)
            inventory=compact.context_inventory(scope)
            historical=json.loads((ROOT/'campaign-code/theory403/review-continuity/complete-context-inventory-v1.json').read_bytes())['contexts']
            self.assertEqual(inventory['contexts'][:5344],historical)
            self.assertEqual(len(inventory['contexts']),5353)
            self.assertEqual(sum(len(compact.current_contexts(q))for q in questions),5353)
            self.assertEqual(inventory['contexts'][88]['occurrence_index'],0)
            self.assertEqual([r['occurrence_index']for r in inventory['contexts'][5344:]],list(range(5344,5353)))
            # A partial adapted view that loses prior403contexts cannot pass.
            old_current=compact.current_contexts
            compact.current_contexts=lambda q:[*q['current_facet_receiver_interpretations'],*q.get('root_theory404_discussion_contexts',[])]
            try:
                with self.assertRaises(ValueError):compact.context_inventory(scope)
            finally:compact.current_contexts=old_current
        finally:compact.pinned=original_pinned

    def test_global_array_positions_are_not_old_occurrence_fields(self):
        contexts=dict(contexts=[dict(commitment_id='p',facet_id='a',occurrence_index=0),dict(commitment_id='q',facet_id='a',occurrence_index=0)])
        view=dict(all_historical_pairs=[['p','a'],['q','a']],operative_pairs=[['p','a'],['q','a']],completed_local_pairs=[])
        coverage=dict(rows=[dict(commitment_id='p',facet_id='a',all_context_indices=[0]),dict(commitment_id='q',facet_id='a',all_context_indices=[1])])
        self.assertEqual(derive_counts(contexts,coverage,view,None,dict(completed_bindings=[]))['historical_contexts'],2)
        bad=copy.deepcopy(coverage);bad['rows'][1]['all_context_indices']=[0]
        with self.assertRaises(AssertionError):derive_counts(contexts,bad,view,None,dict(completed_bindings=[]))

    def test_full_history_tests_retained_and_discussion_separate(self):
        path=ROOT/'campaign-code/theory404/opening-continuity/execution-test-portfolio-v1.json'
        tests=json.loads(path.read_bytes())['tests']
        prior=json.loads((ROOT/'campaign-code/theory403/root/successor-test-portfolio-v1.json').read_bytes())['tests']
        self.assertEqual(len(tests),89)
        for i,(old,new)in enumerate(zip(prior,tests)):
            self.assertTrue(all(new[k]==v for k,v in old.items()))
            self.assertEqual(new['source']['json_pointer'],'/tests/'+str(i))
        self.assertEqual({t['discussion_question_id']for t in tests[87:]},{'after403-k3-eight-section-conic-realization','after403-k3-original-marking-finite-matrix'})

if __name__=='__main__':unittest.main(verbosity=2)
