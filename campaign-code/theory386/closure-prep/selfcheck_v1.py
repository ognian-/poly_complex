"""Engineering checks of the changed closure accounting; no closure stage runs."""
from copy import deepcopy
from pathlib import Path
import ast
import hashlib
import json
import runpy
import subprocess
import tempfile

R=Path(__file__).resolve().parents[3]
D=Path(__file__).resolve().parent
module=runpy.run_path(str(D/'finish_campaign_v1.py'))
from campaign_context_v1 import predecessor_input_path
derive=module['derive_counts']

def read(p):return json.loads((R/p).read_bytes())
def pin(p):
 b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
base=read('theory385-baseline.json')
args=[base,read('theory385-scoped-math-publication-v1.json'),read('campaign-code/theory385/root/publication-contract-v1.json'),
 read('campaign-code/theory385/root/continuity-conservation-v1.json'),read(predecessor_input_path('local_debt_lifecycle')),
 read('campaign-code/theory385/root/official-closure-check-v1.json'),read('campaign-code/theory385/root/official-successor-check-v1.json'),
 read('atlas-deltas/theory385/checked-source-services-v1.json'),read(base['checked_services']['path']),
 read('campaign-code/theory385/review-runtime/review-v1.json'),read('campaign-code/theory385/review-runtime/manual-validation/review-v1.json'),
 read('halo-deltas/theory385/manifest.json'),read('campaign-code/theory385/review-runtime/trajectory/evaluation-v1.json'),
 read('campaign-code/theory385/root/paper-execution-effort-reconciliation-v1.json'),read(predecessor_input_path('selected_records'))]
checks=[]
def ok(name,condition):
 assert condition,name
 checks.append(dict(name=name,status='PASS'))

known=derive(*args)
ok('actual predecessor schema remains consumable',known['current_library']==args[1]['cumulative_reviewed_records'] and known['checked_services_total']==len(args[7]['services']) and known['ledger_events']==args[3]['closing_events'])
f=deepcopy(args)
b,p,c,con,life,close,succ,reg,old,rt,manual,halo,tr,eff,selected=f
p.update(cumulative_reviewed_records=117,cumulative_scoped=92,cumulative_pending=25,scoped_mathematical_records=4,new_checked_services=2,total_checked_services=5)
c.update(record_count=4,new_checked_services=2)
selected['records']=selected['records'][:4]
life['new_completed_scoped_clauses']=4
old['services']=old['services'][:3]
reg['services']=deepcopy(old['services'])+reg['services'][15:17]
rt.update(new_services_tested=2,all_services_discovered=5,inherited_service_records_unchanged=3,actual_public_invocations=17)
rt['unchanged_native_runtime'].update(rules=11,interfaces=13)
manual.update(checked_services_discovered=5,literal_fenced_commands=8)
manual['checked_invocations']=manual['checked_invocations'][:2]
manual['reviewed_library'].update(total=117,scoped_results=92,pending_questions=25)
con.update(opening_events=90,closing_events=90+con['partial_attempts']+con['change_events'])
b['ledger_events']=90
eff.update(protected_fraction='22/71',protected_implementation_units=11.0,total_substantive_units=35.5)
tr.update(canonical_execution_count=7,raw_trace_count=14)
changed=derive(*f)
ok('changed library and record counts are derived',changed['current_library']==117 and changed['current_scoped']==92 and changed['scoped_records']==4)
ok('changed service counts and calls are derived',changed['checked_services_total']==5 and changed['new_checked_services']==2 and changed['total_new_service_public_calls']==19)
ok('changed native/ledger/trajectory counts are derived',changed['native_rules']==11 and changed['native_interfaces']==13 and changed['ledger_events']==90+con['partial_attempts']+con['change_events'] and changed['canonical_trajectory_cases']==7 and changed['symbolic_trajectory_traces']==14)
ok('actual effort fraction is derived',changed['paper_execution_fraction']=='22/71')

def reject(name,mutator):
 trial=deepcopy(f);mutator(trial)
 try:derive(*trial)
 except (AssertionError,KeyError,ValueError,ZeroDivisionError):checks.append(dict(name=name,status='PASS'))
 else:raise AssertionError(name+' accepted')
reject('mismatched publication record count rejected',lambda x:x[1].update(scoped_mathematical_records=5))
reject('changed inherited service object rejected',lambda x:x[7]['services'][0].update(id='changed-old-service'))
reject('missing literal source action rejected',lambda x:x[3].update(literal_actions_preserved=x[3]['literal_actions_preserved']-1))
reject('lost whole binding rejected',lambda x:x[3].update(successor_bindings=x[3]['successor_bindings']-1))
reject('new local closure needs new reviewed policy',lambda x:x[4].update(new_exact_local_discharges=1))
reject('below25percent effort rejected',lambda x:x[13].update(protected_fraction='1/5',protected_implementation_units=2))
reject('inconsistent effort fraction rejected',lambda x:x[13].update(protected_fraction='2/5'))
reject('negative denominator rejected',lambda x:x[13].update(protected_fraction='22/71',protected_implementation_units=-11,total_substantive_units=-35.5))
reject('zero denominator rejected',lambda x:x[13].update(total_substantive_units=0))
reject('minimum below25percent rejected',lambda x:x[13].update(minimum_fraction='1/5'))
reject('unequal checker budgets rejected',lambda x:next(iter(x[12]['policy_results'].values())).update(checker_budget_per_question=3))
reject('unreviewed native rule rejected',lambda x:x[1].update(new_native_rules=1))
reject('automatic promotion rejected',lambda x:x[14].update(automatic_promotions=1))
reject('training silently enabled rejected',lambda x:x[12].update(training_performed=True))
reject('manual alias mismatch rejected',lambda x:x[10].update(aliases_equal_published_snapshots=False))
g=module['goal_fields']()
ok('clean synthesis alone cannot complete standalone goal',g['goal_complete'] is False and g['goal_scope_achieved'] is False and g['enclosing_goal_still_active'] is True)
try:module['goal_fields'](385)
except AssertionError:checks.append(dict(name='wrong campaign closure rejected',status='PASS'))
else:raise AssertionError('Wrong campaign accepted')
state=dict(campaign=386,successor_campaign=387,clean_tree=True,actual_clean_receipt_verified=True,
 complete_successor_verified=True,documentary_receipt_committed=True,baseline_is_ancestor=True,
 synthesis_is_ancestor=True,head='a'*40,upstream_head='a'*40,remote_head='a'*40,automatic_promotions=0)
ready=module['final_state_assertions'](state)
ok('actual clean pushed standalone campaign may complete tool goal',ready['eligible_for_tool_goal_completion'] is True and ready['goal_scope_achieved'] is True and ready['goal_complete'] is False)
for key in ('clean_tree','actual_clean_receipt_verified','complete_successor_verified','documentary_receipt_committed','baseline_is_ancestor','synthesis_is_ancestor'):
 bad=deepcopy(state);bad[key]=False
 try:module['final_state_assertions'](bad)
 except AssertionError:checks.append(dict(name='premature final readiness rejected: '+key,status='PASS'))
 else:raise AssertionError('Missing completion premise accepted: '+key)
for key,value in [('upstream_head','b'*40),('remote_head','b'*40),('head','bad'),('successor_campaign',388),('automatic_promotions',1)]:
 bad=deepcopy(state);bad[key]=value
 try:module['final_state_assertions'](bad)
 except AssertionError:checks.append(dict(name='invalid final readiness rejected: '+key,status='PASS'))
 else:raise AssertionError('Invalid completion premise accepted: '+key)
source=(D/'finish_campaign_v1.py').read_text();tree=ast.parse(source)
observe=next(n for n in tree.body if isinstance(n,ast.FunctionDef)and n.name=='observe_clean')
first_assert=next(i for i,n in enumerate(observe.body)if isinstance(n,ast.Assert))
first_put=next(i for i,n in enumerate(observe.body)if isinstance(n,ast.Assign)and isinstance(n.value,ast.Call)and isinstance(n.value.func,ast.Name)and n.value.func.id=='put')
ok('clean Git assertion precedes receipt write',first_assert<first_put)
# Running the CLI in an empty directory is not a safe dry run because R follows
# the script. Optimized --help is a safe explicit rejection before any stage.
p=subprocess.run(['python3','-O',str(D/'finish_campaign_v1.py'),'--help'],capture_output=True,text=True)
ok('optimized execution rejected before mutation',p.returncode!=0 and 'without Python optimization' in p.stderr)
receipt=dict(schema='Theory386ClosureHelperEngineeringChecks-v1',status='PASS',checks=checks,
 fixture_scope='Frozen predecessor schemas plus deliberately changed counts and hostile mutations; no mathematical replay, no authoritative closure stage executed.',
 implementation=pin(D/'finish_campaign_v1.py'),selfcheck=pin(D/'selfcheck_v1.py'),automatic_promotions=0,
 root_adjudicated=False,actual_Theory386_closure_claimed=False)
(D/'engineering-checks-v1.json').write_text(json.dumps(receipt,sort_keys=True,indent=2)+'\n')
print(json.dumps(dict(status='PASS',checks=len(checks),closure_stage_executions=0)))
