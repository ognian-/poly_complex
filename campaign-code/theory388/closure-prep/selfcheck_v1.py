"""Pure hostile closure predicates; no campaign stage or repository mutation."""
from pathlib import Path
from hashlib import sha256
import copy,json
import finish_campaign_v1 as c
D=Path(__file__).resolve().parent;R=D.parents[2]
checks=[]
def passcheck(name,fn):fn();checks.append(dict(name=name,status='PASS'))
def reject(name,fn):
 try:fn()
 except(ValueError,KeyError,TypeError):checks.append(dict(name=name,status='PASS'));return
 raise AssertionError('Hostile accepted: '+name)
base=dict(campaign=388,successor_campaign=389,clean_tree=True,actual_clean_receipt_verified=True,complete_successor_verified=True,documentary_receipt_committed=True,baseline_is_ancestor=True,synthesis_is_ancestor=True,head='a'*40,upstream_head='a'*40,remote_head='a'*40,automatic_promotions=0)
passcheck('actual clean documentary pushed state eligible but goal staysfalse',lambda: (lambda r: c.need(r['eligible_for_tool_goal_completion']and r['goal_complete']is False,'tool goal prematurely closed'))(c.final_state_assertions(base)))
for k,v in [('campaign',387),('successor_campaign',388),('clean_tree',False),('actual_clean_receipt_verified',False),('complete_successor_verified',False),('documentary_receipt_committed',False),('baseline_is_ancestor',False),('synthesis_is_ancestor',False),('head','x'*40),('upstream_head','b'*40),('remote_head','c'*40),('automatic_promotions',True)]:
 reject('reject final '+k,lambda k=k,v=v:c.final_state_assertions(dict(base,**{k:v})))
# Deliberately tiny different partition; verifies exactsets without assuming2290.
pair=dict(commitment_id='old-parent',facet_id='old-completed',evidence='frozen proof')
old=dict(automatic_promotions=0,completed_bindings=[pair]);life=dict(automatic_promotions=0,adjudicated_by='root',completed_bindings=[copy.deepcopy(pair)],all_broad_original_parents_pending=True,preserve_all_historical_contexts=True,operative_exclusions_are_exact_completed_bindings=True)
view=dict(automatic_promotions=0,all_historical_pairs=[['old-parent','old-completed'],['new-parent','new-question']],completed_local_pairs=[['old-parent','old-completed']],operative_pairs=[['new-parent','new-question']],historical_contexts_preserved=True,scoped_results_are_inputs=True,pending_record_ids=[])
local=dict(automatic_promotions=0,root_adjudicated=True,adjudicated_by='root',completed_bindings=[],record_ids=[],new_whole_binding_closures=0,full_parent_closed=False,remaining_broader_questions_retained=True,old_completed_inputs=1,new_completed_inputs=1,prospective_binding_investigations=1)
review=dict(automatic_promotions=0,recommendation='PRESERVE-EXACT-COMPLETED-PREFIX',bindings=[],record_ids=[],new_producers=[],completed_prefix_exactly_preserved=True,new_whole_binding_closures=0,broad_parent_closures=0,do_not_rewrite_historical_record_or_contexts=True,preserve_completed_binding_as_input_and_reopen_after_dependency_change=True,old_completed_inputs=1,total_completed_inputs=1)
res=dict(automatic_promotions=0,root_adjudicated=True,residual_targets={'clause':dict(full_parent_closed=False,new_pending_records=[],existing_bindings=[dict(commitment_id='new-parent',facet_id='new-question')])})
args=[old,life,view,copy.deepcopy(view),local,review,res]
passcheck('different exact completed and operative partition accepted',lambda:c.exact_partition(*args))
mutations=[('changed completed evidence',1,lambda x:x['completed_bindings'][0].update(evidence='rewritten')),('duplicate historical pair',2,lambda x:x['all_historical_pairs'].append(x['all_historical_pairs'][0])),('dropped operative pair',3,lambda x:x.update(operative_pairs=[])),('completed overlaps operative',3,lambda x:x['operative_pairs'].append(['old-parent','old-completed'])),('unreviewed whole binding closure',4,lambda x:x.update(new_whole_binding_closures=1)),('fake producer for no closure',4,lambda x:x.update(record_ids=['new-clause'])),('generated pass count differs',4,lambda x:x.update(prospective_binding_investigations=2)),('independent review promotes parent',5,lambda x:x.update(broad_parent_closures=1)),('residualpoints completed binding',6,lambda x:x['residual_targets']['clause'].update(existing_bindings=[dict(commitment_id='old-parent',facet_id='old-completed')]))]
for name,i,mut in mutations:
 trial=copy.deepcopy(args);mut(trial[i]);reject(name,lambda trial=trial:c.exact_partition(*trial))
pub=dict(cumulative_reviewed_records=5,cumulative_scoped=3,cumulative_pending=2)
pr=dict(status='PASS',automatic_promotions=0,aliases_equal_published_snapshots=True,published_manual_and_config_unchanged=True,literal_fenced_commands=1,checked_invocations=[dict(service_id='fresh-service',passed=True,returncode=0,command=['python3','checker','execute'],input=dict(path='input.json',bytes=2,sha256='a'*64),output=dict(path='output.json',bytes=2,sha256='b'*64))],manual_commands=[dict(command=['check'],passed=True,returncode=0,expected_returncode=0)],reviewed_library=dict(total=5,scoped_results=3,pending_questions=2))
passcheck('different valid public review counts accepted',lambda:c.public_review_counts(pr,{'fresh-service'},pub))
reject('uninvoked fresh service rejected',lambda:c.public_review_counts(pr,{'fresh-service','unrun'},pub))
x=copy.deepcopy(pr);x['checked_invocations'][0]['returncode']=2;reject('only hostile service call cannot establish positive invocation',lambda:c.public_review_counts(x,{'fresh-service'},pub))
x=copy.deepcopy(pr);x['manual_commands'][0]['expected_returncode']=2;reject('manual command unexpected exit rejected',lambda:c.public_review_counts(x,{'fresh-service'},pub))
# Actual prepared local partition, read-only and independent ofpublication stage.
b=c.read(c.BASELINE);cv=c.read('campaign-code/theory388/root/local-debt-lifecycle-v1.json');op=c.read_pinned(c.R,b['operative_binding_view']);lc=c.read('campaign-code/theory388/root/local-binding-completion-v1.json');rv=c.read(c.LOCAL_REVIEW);rd=c.read('campaign-code/theory388/root/root-residual-decisions-v1.json')
passcheck('actual94 prefix and2290 pending partition conserved',lambda:c.exact_partition(c.read_pinned(c.R,b['local_debt_lifecycle']),cv,op,copy.deepcopy(op),lc,rv,rd))
result=dict(schema='Theory388ClosureEngineeringSelfcheck-v1',status='PASS',automatic_promotions=0,checks=checks,closure_stages_executed=False,global_mutations=False,implementation_sha256=sha256((D/'finish_campaign_v1.py').read_bytes()).hexdigest())
(D/'selfcheck-v1.json').write_text(json.dumps(result,indent=2,sort_keys=True)+'\n');print(json.dumps(dict(status='PASS',checks=len(checks))))
