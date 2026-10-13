"""Bounded changed-boundary controls; no mathematical replay or authority writes."""
from pathlib import Path
from hashlib import sha256
import ast,copy,importlib.util,json
P=Path(__file__).resolve();spec=importlib.util.spec_from_file_location('adapter',P.with_name('transition_v1.py'));m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
checks=[]
def check(name,condition):
 assert condition,name;checks.append(dict(name=name,status='PASS'))
def rejects(name,call):
 try:call()
 except (ValueError,KeyError,AssertionError):checks.append(dict(name=name,status='REJECTED-AS-EXPECTED'));return
 raise AssertionError(name+' was accepted')
for n in m.AUTHORIZED:
 outputs=m.engine(n)
 check(f'{n}: complete latest engine',len(outputs)==12)
 for path,b in outputs.items():ast.parse(b)
 closure=outputs[f'campaign-code/theory{n}/closure-prep/finish_campaign_v5.py'].decode()
 check(f'{n}: current-specific actual closure key',f'actual_Theory{n}_clean_closure=receipt'in closure)
 check(f'{n}: inherited closure key not overwritten',f'actual_Theory{n-1}_clean_closure=receipt'not in closure)
 pub=outputs[f'campaign-code/theory{n}/publication-prep/publish_scoped_math_v8.py'].decode()
 check(f'{n}: historical policy wrapper preserved',"policy_route['entrypoint']=='apoly/policy_bound_search_393.py'"in pub)
 check(f'{n}: old written sorts preserved',"WrittenReceiverSpecification390"in pub)
 assembly=outputs[f'campaign-code/theory{n}/publication-prep/assemble_records_v10.py'].decode()
 check(f'{n}: explicit runtime schema translated',f'Theory{n}TrajectoryPublicationQualification-v1'in assembly and 'explicit_runtime_counts_and_terminal_display'in assembly)
 check(f'{n}: raw legacy union cannot contaminate explicit schema',"'native_runtime_union' not in trajectory"in assembly)
 check(f'{n}: retained legacy branch', 'def qualify_trajectory_display_legacy' in assembly)
 driver=outputs[f'campaign-code/theory{n}/publication-prep/run_publication_v13.py'].decode()
 check(f'{n}: current serializer and goal boundary',"'assemble':'assemble_records_v10.py'"in driver and 'four-campaign goal'in driver and "not successor['goal_complete']"in driver)
for n in (394,399,390,True,'395'):rejects('unauthorized campaign '+repr(n),lambda n=n:m.campaign(n))
rejects('unsupported source base',lambda:m.translate('CAMPAIGN=393',395,393))
check('simultaneous campaign substitution',m.translate('x=(393,394,395); s="Theory393 Theory394 Theory395 apoly/policy_bound_search_393.py"',395).strip()=='x=(394,395,396); s="Theory394 Theory395 Theory396 apoly/policy_bound_search_393.py"')
ref=m.pin('campaign-code/theory394/root/selected-records-input-v1.json');changed=dict(ref,sha256='0'*64)
rejects('changed exact pin',lambda:m.read(changed))
selected=m.read(ref)['records'];r=selected[3]
check('actual source20 ZZ correction preserved',r['ordinal']==4 and 'saturated ZZ Fox kernels'in r['actual_receiver'] and '9mod10'in ' '.join(r['guards']))
check('old false source20 result remains explicitly withdrawn',any('Withdraw v1Z/20 and cokernelZ/2'in g for g in r['guards']))
obs=m.read('campaign-code/theory395/root/baseline-observation-v2.json');pointer=m.read('research-frontier-current.json');gf=m.read(obs['predecessor_goal_final_verification']);final=gf['evidence']['current_campaign_verification'];h=m.INITIAL_BASELINE
args=[obs,final,pointer,gf,h,h,h,'',['campaign-code/theory395/root/allowed.json','campaign-code/theory395-398/engineering/allowed.py','theory395-398-goal-v1.json']]
check('genuine pre-write observation permits named current preparation',m.initial_state_gate(*args))
for field,value in [('root_adjudicated',False),('automatic_promotions',1),('initial_status_porcelain','?? unsafe'),('clean_tree_observed_before_campaign_writes',False),('baseline_commit','a'*40),('initial_head','a'*40),('upstream_head','a'*40),('remote_head','a'*40)]:
 a=copy.deepcopy(args);a[0][field]=value;rejects('initial observation '+field,lambda a=a:m.initial_state_gate(*a))
for i,label,val in [(4,'changed current HEAD','a'*40),(5,'changed upstream','a'*40),(6,'changed live remote','a'*40),(7,'tracked predecessor changed','search-current.json'),(8,'untracked outside initial prefixes',['campaign-code/theory396/root/too-early.json']),(8,'untracked authority alias',['search-current.json'])]:
 a=copy.deepcopy(args);a[i]=val;rejects(label,lambda a=a:m.initial_state_gate(*a))
for i,path,val,label in [(1,['clean_tree'],False,'historical current verification dirty'),(3,['eligible_for_tool_goal_completion'],False,'previous goal not actually ready'),(3,['state','clean_tree'],False,'previous goal final dirty'),(2,['goal_scope_achieved'],False,'old scope not achieved')]:
 a=copy.deepcopy(args);target=a[i]
 for k in path[:-1]:target=target[k]
 target[path[-1]]=val
 if label=='historical current verification dirty':rejects(label,lambda a=a:m.base.state_gate(395,a[1],a[2]))
 else:rejects(label,lambda a=a:m.initial_state_gate(*a))
newgoal=m.read('campaign-code/theory395-398/active-goal-receipt-v1.json')['goal'];oldgoal=m.read(pointer['campaign_goal'])['goal'];request=dict(requested_campaign_count=4,authorized_campaigns=m.AUTHORIZED)
check('new395 goal accepted with old completed scope',m.goal_gate(395,newgoal,oldgoal,request,pointer))
rejects('same old goal reused at395',lambda:m.goal_gate(395,oldgoal,oldgoal,request,pointer))
rejects('wrong new goal count',lambda:m.goal_gate(395,newgoal,oldgoal,dict(request,requested_campaign_count=5),pointer))
rejects('wrong new goal range',lambda:m.goal_gate(395,newgoal,oldgoal,dict(request,authorized_campaigns=[395,396,397,398,399]),pointer))
rejects('inactive new goal',lambda:m.goal_gate(395,dict(newgoal,status='complete'),oldgoal,request,pointer))
check('later same active goal accepted',m.goal_gate(396,newgoal,newgoal,request,pointer))
rejects('later changed goal rejected',lambda:m.goal_gate(396,newgoal,oldgoal,request,pointer))
# This invokes the inherited current-clean guard and stops before any writes.
rejects('later396 actual-clean gate still rejects current preparation',lambda:m.base.capture(396))
scope=m.read(pointer['commitment_scope']);roles=m.read(pointer['root_input_versions'])['inputs'];portfolio=m.read(roles['successor_portfolio']);sources=m.read(portfolio['source_followups']);coverage=m.read(pointer['current_receiver_coverage']);view=m.read(scope['operative_binding_view']);life=m.read(roles['local_debt_lifecycle'])
counts=m.base.dynamic_counts(scope,view,coverage,portfolio,sources,life,selected)
expected=dict(parents=63,facets=556,bindings=2290,source_actions=46,contexts=5307,completed_inputs=94,inherited_clauses=73,mandatory_tests=73,additional_source_followups=18)
check('derive actual current73/18 instead of stale scope72/17',counts==expected)
wrong=copy.deepcopy(portfolio);wrong['complete_consumption_mapping']=wrong['complete_consumption_mapping'][:-1]
rejects('drop actual current clause',lambda:m.base.dynamic_counts(scope,view,coverage,wrong,sources,life,selected))
wrong=copy.deepcopy(portfolio);wrong['tests'][0]['ordinal']=2
rejects('reorder actual current test',lambda:m.base.dynamic_counts(scope,view,coverage,wrong,sources,life,selected))
current=dict(portfolio=roles['successor_portfolio'],current_root_roles=pointer['root_input_versions'])
request.update(goal=m.pin('campaign-code/theory395-398/active-goal-receipt-v1.json'),mathematical_scope={},assignments={'test':'bounded synthetic'},routing={'test':'bounded synthetic'})
out=m.base.compact_successor(scope,395,request,current,pointer['commitment_scope'])
check('preserve exact question and prior addendum objects',out['questions']==scope['questions'] and out['question_addenda']==scope['question_addenda'])
check('compact new goal replaces inherited campaign_goal',out['campaign_goal']==request['goal'] and out['requested_campaign_count']==4 and out['authorized_campaigns']==m.AUTHORIZED)
check('new campaign goal and parent status remain open',out['goal_complete']is False and out['campaign_goal_status']=='active-under-enclosing-four-campaign-goal')
check('full actual current inputs retained',out['complete_current_inputs']==scope['complete_current_inputs'])
result=dict(schema='Theory395398TransitionBoundaryValidation-v1',status='PASS',checks=checks,check_count=len(checks),actual_current_counts=counts,mathematics_replayed=0,automatic_promotions=0,authority_writes=0,synthetic_controls_are_not_campaign_execution=True)
print(json.dumps(result,indent=2,sort_keys=True))
