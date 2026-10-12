"""Small synthetic state/count controls; no real successor preparation."""
import json
import transition_v1 as t

checks=[]
def check(label,ok):
    if not ok:raise ValueError(label)
    checks.append(dict(name=label,status='PASS'))
def reject(label,fn):
    try:fn()
    except (ValueError,KeyError):check(label,True);return
    raise ValueError('Hostile accepted: '+label)

for n in range(391,395):
    engine=t.engine(n)
    check('all engines parse for '+str(n),len(engine)==12)
    sample="C=390;NEXT=391;PREVIOUS=389\np='apoly/current_atlas_search_389.py'\nq='theory389 theory390 theory391 t390-example'\n"
    result=t.translate(sample,n)
    check('simultaneous campaign substitution '+str(n),f'C={n};NEXT={n+1};PREVIOUS={n-1}' in result and f'theory{n-1} theory{n} theory{n+1} t{n}-example' in result)
    check('historical router retained '+str(n),'apoly/current_atlas_search_389.py' in result)
    closure=engine[f'campaign-code/theory{n}/closure-prep/finish_campaign_v3.py'].decode()
    check('campaign closure cannot complete enclosing goal '+str(n),'eligible_for_tool_goal_completion=False' in closure)

good=dict(status='PASS',campaign=390,successor_campaign=391,clean_tree=True,head='abc',upstream_head='abc',remote_head='abc',automatic_promotions=0,actual_clean_receipt_verified=True,complete_successor_verified=True,documentary_receipt_committed=True,baseline_is_ancestor=True,synthesis_is_ancestor=True)
pointer=dict(active_campaign=390,active_campaign_status='actual-clean-closed',next_campaign_opened=False,pending_discussion_supplements=[],goal_complete=False,enclosing_goal_still_active=True)
t.state_gate(391,good,pointer);check('correct predecessor state accepted',True)
for name,key,value in [('dirty predecessor','clean_tree',False),('unpushed predecessor','remote_head','other'),('wrong campaign','campaign',389),('missing clean receipt','actual_clean_receipt_verified',False),('missing documentary commit','documentary_receipt_committed',False)]:
    reject(name,lambda key=key,value=value:t.state_gate(391,dict(good,**{key:value}),pointer))
for name,key,value in [('already opened successor','next_campaign_opened',True),('pending discussion','pending_discussion_supplements',['x']),('prematurely completed goal','goal_complete',True),('wrong predecessor phase','active_campaign_status','active')]:
    reject(name,lambda key=key,value=value:t.state_gate(391,good,dict(pointer,**{key:value})))
for n in (390,395,True):reject('campaign bound '+str(n),lambda n=n:t.campaign(n))

previous=dict(question_storage='pinned-complete-records-with-exact-core-projection',questions=[dict(commitment_id='parent',question='unchanged',completion_test='whole')],inherited_complete_scope={'path':'original','sha256':'literal'},question_addenda=[{'path':'first-addendum','sha256':'literal'}],complete_inputs={'portfolio':'inherited-68-test-portfolio','current_root_roles':'historical-roles'},complete_current_inputs={'root_input_versions':'all-seven-current-roles','portfolio':'current-69-test-portfolio'},successor_campaign=391,successor_opened=False)
request=dict(goal={'path':'same-active-goal'},mathematical_scope={'path':'fresh-root-scope'},assignments={'lane':'full'},routing='root')
current_inputs={'portfolio':'current-69-test-portfolio','current_root_roles':'all-seven-current-roles'}
predecessor_scope={'path':'previous-compact-scope','sha256':'literal'}
before=t.encode(previous);scope=t.compact_successor(previous,391,request,current_inputs,predecessor_scope)
check('original question refs and addenda retained',scope['questions']==previous['questions'] and scope['question_addenda']==previous['question_addenda'] and t.encode(previous)==before)
check('all current roles retained',scope['complete_current_inputs']==previous['complete_current_inputs'])
check('active phase and subsequent successor',scope['campaign_index']==391 and scope['successor_campaign']==392 and not scope['successor_opened'] and not scope['campaign_scope_achieved'] and scope['root_finalization_pending'] and scope['complete_successor_freeze_pending'])
portfolio_fixture={'inherited-68-test-portfolio':list(range(68)),'current-69-test-portfolio':list(range(69))}
check('opening advances inherited68 to actual69 portfolio',len(portfolio_fixture[previous['complete_inputs']['portfolio']])==68 and len(portfolio_fixture[scope['complete_inputs']['portfolio']])==69)
check('inherited complete inputs retained by exact historical ref',scope['historical_predecessor_complete_inputs']==dict(manifest=predecessor_scope,json_pointer='/complete_inputs',full_record_preserved=True) and previous['complete_inputs']['portfolio']=='inherited-68-test-portfolio')
reject('stale68 opening portfolio',lambda:t.compact_successor(previous,391,request,dict(current_inputs,portfolio='inherited-68-test-portfolio'),predecessor_scope))
reject('stale opening role map',lambda:t.compact_successor(previous,391,request,dict(current_inputs,current_root_roles='historical-roles'),predecessor_scope))
reject('scope already opened',lambda:t.compact_successor(dict(previous,successor_opened=True),391,request,current_inputs,predecessor_scope))
reject('unreviewed storage migration',lambda:t.compact_successor(dict(previous,question_storage='expanded'),391,request,current_inputs,predecessor_scope))

for count in (2,7):
    live=[['parent',f'facet{i}'] for i in range(count)];done=[['parent','old']]
    view=dict(operative_pairs=live,completed_local_pairs=done,all_historical_pairs=live+done)
    coverage=dict(rows=[dict(commitment_id=p,facet_id=f) for p,f in live],active_contexts=count*2,completed_input_contexts=1,historical_contexts=count*2+1)
    life=dict(completed_bindings=[dict(commitment_id='parent',facet_id='old')])
    records=[dict(id=f'new{i}') for i in range(count+1)]
    tests=[dict(ordinal=i+1,id=f'test{i}',consumes_record_ids=[r['id']]) for i,r in enumerate(records)]
    portfolio=dict(tests=tests,complete_consumption_mapping=[dict(record_id=r['id'],successor_test_ordinals=[i+1]) for i,r in enumerate(records)])
    sources=dict(source_actions=list(range(count)),additional_source_followups=['extra'])
    args=(previous,view,coverage,portfolio,sources,life,records)
    result=t.dynamic_counts(*args)
    check('changed count derived '+str(count),result['bindings']==count and result['mandatory_tests']==count+1 and result['inherited_clauses']==count+1 and result['contexts']==count*2+1)
    reject('missing clause consumer '+str(count),lambda:t.dynamic_counts(previous,view,coverage,dict(portfolio,complete_consumption_mapping=[]),sources,life,records))
    reject('changed context partition '+str(count),lambda:t.dynamic_counts(previous,view,dict(coverage,historical_contexts=0),portfolio,sources,life,records))

report=dict(schema='SequentialCampaignTransitionEngineeringChecks-v1',status='PASS',checks=checks,count=len(checks),real_successor_opened=False,baseline_captured=False,authoritative_writes=0,automatic_promotions=0)
ref=t.store('selfcheck-transition-v2.json',t.encode(report))
print(json.dumps(dict(status='PASS',checks=len(checks),receipt=ref),indent=2))
