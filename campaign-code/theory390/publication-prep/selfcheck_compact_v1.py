"""Changed-schema conservation checks, without publication or mathematical replay."""
from copy import deepcopy
from pathlib import Path
from hashlib import sha256
import json,tempfile
import publication_io_v1 as io
import compact_questions_v1 as q
from campaign_context_v1 import load_capture

def run():
    checks={}
    def rejected(fn):
        try:fn()
        except (ValueError,KeyError,TypeError):return True
        raise AssertionError('Hostile accepted')
    root=io.ROOT
    with tempfile.TemporaryDirectory(prefix='theory390-compact-questions-') as tmp:
        io.ROOT=Path(tmp);q._CACHE.clear()
        old=dict(commitment_id='literal-parent',question='Full original question?',completion_test='Full original predicate',dependencies=[],watch_lines=['line'],watch_inputs=['input'],lines=['line'],status='pending',next_action={'literal':'original'},current_facet_receiver_interpretations=[dict(facet_id='f',receiver='literal')])
        (io.ROOT/'original.json').write_bytes(io.canon(dict(questions=[old])))
        original=io.pin('original.json')
        scope=dict(question_storage=q.STORAGE,inherited_complete_scope=original,questions=[dict({k:old[k] for k in q.CORE},full_question_ref=q.semantic_ref(original,'/questions/0'),full_question_canonical_sha256=sha256(io.canon(old)).hexdigest())])
        checks['exact_original_restored']=q.resolve_questions(scope)==[old]
        addon=dict(schema='AppendOnlyQuestionAddenda-v1',campaign=390,root_adjudicated=True,automatic_promotions=0,original_complete_scope=original,prior_addenda=[],rows=[dict(commitment_id='literal-parent',additions={'root_theory390_result':{'status':'partial'}})])
        def successor(value):
            (io.ROOT/'addon.json').write_bytes(io.canon(value))
            return dict(scope,question_addenda=[io.pin('addon.json')])
        new=successor(addon);restored=q.preserve_successor_history(scope,new)
        checks['append_only_current_fields_visible']=restored[0]['root_theory390_result']['status']=='partial'
        checks['historical_nested_context_identity_preserved']=restored[0]['current_facet_receiver_interpretations'] is q.resolve_questions(scope)[0]['current_facet_receiver_interpretations']
        checks['original_record_not_mutated']='root_theory390_result' not in q.resolve_questions(scope)[0]
        for key in ('question','completion_test','full_question_canonical_sha256'):
            changed=deepcopy(scope);changed['questions'][0][key]='changed'
            checks['reject_changed_'+key]=rejected(lambda:q.resolve_questions(changed))
        changed=deepcopy(scope);changed['questions'][0]['unexpected']='dropped annotations'
        checks['reject_unrecognized_projection_field']=rejected(lambda:q.resolve_questions(changed))
        changed=deepcopy(addon);changed['rows'][0]['additions']={'completion_test':'shorter'}
        checks['reject_addendum_rewriting_completion']=rejected(lambda:q.resolve_questions(successor(changed)))
        for name,mut in [('missing_parent',lambda x:x.update(rows=[])),('wrong_identity',lambda x:x['rows'][0].update(commitment_id='other')),('unadjudicated',lambda x:x.update(root_adjudicated=False)),('promotion',lambda x:x.update(automatic_promotions=1)),('wrong_ancestry',lambda x:x.update(prior_addenda=[original]))]:
            changed=deepcopy(addon);mut(changed)
            checks['reject_'+name]=rejected(lambda:q.resolve_questions(successor(changed)))
        new=successor(addon);(io.ROOT/'addon.json').write_bytes(b'{}\n')
        checks['reject_changed_addendum_pin']=rejected(lambda:q.resolve_questions(new))
    io.ROOT=root;q._CACHE.clear()
    scope=io.read('campaign-code/theory390/execution-scope-v1.json');capture=load_capture()
    restored=q.resolve_questions(scope);original=q.pinned(scope['inherited_complete_scope'])['questions']
    checks['actual_full_original_records_restored']=restored==original
    checks['actual_original_completion_and_question_exact']=all(x['question']==y['question'] and x['completion_test']==y['completion_test'] for x,y in zip(restored,original))
    view=q.pinned(scope['operative_binding_view']);live=set(map(tuple,view['operative_pairs']));done=set(map(tuple,view['completed_local_pairs']));historical=set(map(tuple,view['all_historical_pairs']))
    checks['actual_partition_exact']=not live&done and live|done==historical and len(live)==capture['counts']['bindings'] and len(done)==capture['counts']['completed_inputs']
    counts=dict(parents=len(restored),facets=len({f for _,f in live}),bindings=len(live),contexts=sum(len(x['current_facet_receiver_interpretations']) for x in restored),completed_inputs=len(done))
    checks['actual_counts_match_pinned_baseline']=all(n==capture['counts'][k] for k,n in counts.items())
    checks['actual_scope_remains_compact']=len(io.canon(scope))<1_000_000
    assert all(checks.values()),checks
    return dict(schema='Theory390CompactQuestionEngineeringChecks-v1',status='PASS',checks=checks,observed_counts=counts,original_scope=scope['inherited_complete_scope'],compact_scope=io.pin('campaign-code/theory390/execution-scope-v1.json'),authoritative_writes=0,automatic_promotions=0)

if __name__=='__main__':print(json.dumps(run(),indent=2,sort_keys=True))
