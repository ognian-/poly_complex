"""Equal exposed-checker budgets with canonical memoized deterministic executions.

Policy/budget companions share actual checker receipts and are not independent
training samples. Evaluation labels are read only after action selection.
"""
from pathlib import Path
from hashlib import sha256
from collections import Counter
import json,gzip,subprocess,copy,re,os
R=Path(__file__).resolve().parents[4];D=Path(__file__).resolve().parent

def canonical(x):return json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False).encode()
def pin(p):
 b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def tokens(x):return set(re.findall('[a-z0-9]+',x.casefold()))
f=json.loads((D/'frozen-v1.json').read_bytes())
for ref in f['inputs']:assert pin(R/ref['path'])==ref,ref['path']
cache={};traces=[];summary={}
def invoke(action,x):
 key=sha256(canonical(dict(action=action['id'],input=x))).hexdigest()
 if key in cache:return copy.deepcopy(cache[key]),True
 ip=D/('input-'+key[:16]+'.json');ip.write_bytes(canonical(x)+b'\n')
 cmd=['./campaign-code/theory361/run-python.sh','campaign-code/theory388/review-runtime/trajectory/action_runner_v1.py','--action',action['id'],'--input',str(ip.relative_to(R))]
 p=subprocess.run(cmd,cwd=R,capture_output=True,text=True,timeout=240,env=dict(os.environ,OPENBLAS_NUM_THREADS='1'))
 op=D/('output-'+key[:16]+'.json.gz');op.write_bytes(gzip.compress(p.stdout.encode(),mtime=0));ep=D/('stderr-'+key[:16]+'.txt');ep.write_text(p.stderr)
 try:y=json.loads(p.stdout)
 except Exception:raise RuntimeError(p.stderr[-2000:])
 assert p.returncode in (0,2) and y['status']==('checked'if p.returncode==0 else'guard-rejected'),(cmd,p.returncode,p.stderr)
 if p.returncode==0:assert y['result'].get('schema',y['result'].get('sort'))==action['output_sort'],(action['id'],y['result'].keys())
 receipt=dict(action=action['id'],input=pin(ip),output=pin(op),stderr=pin(ep),returncode=p.returncode,status=y['status'],result=y.get('result'),input_state_hash=sha256(canonical(x)).hexdigest(),output_state_hash=sha256(canonical(y)).hexdigest())
 cache[key]=copy.deepcopy(receipt);return receipt,False
for policy in f['policies']:
 episodes=[]
 for case in f['cases']:
  for budget in f['budgets']:
   x=copy.deepcopy(case['input']);steps=[];spent=0;status='bounded-no-path';partial=False;ast=dict(object='source');states=[sha256(canonical(x)).hexdigest()]
   for depth in range(f['max_steps']):
    typ=x.get('schema',x.get('sort'));available=[a for a in f['actions']if a['input_sort']==typ]
    available.sort(key=lambda a:(-len(tokens(case['question'])&tokens(a['semantic']))if policy=='typed-token-overlap'else 0,a['id']))
    if not available:
     status='useful-partial'if partial else'bounded-no-path';break
    action=available[0]
    if spent+action['cost']>budget:status='useful-partial'if partial else'budget-stop';break
    rec,reused=invoke(action,x);spent+=action['cost'];steps.append({k:v for k,v in rec.items()if k!='result'}|dict(deterministic_receipt_reused=reused,checker_cost=action['cost'],guard_retained=True));states.append(rec['output_state_hash']);ast=dict(action=action['id'],inputs=[ast])
    if rec['returncode']:status='invalid';break
    x=rec['result'];partial=True
    if x.get('schema',x.get('sort'))==case['target_sort']:status='validated';break
    status='useful-partial'
   role=case['evaluation_role']
   if role=='hostile':assert status=='invalid',(case['id'],status)
   if role=='missing-producer':assert status=='bounded-no-path'
   if role=='missing-next-producer':assert status=='useful-partial'
   if role=='valid'and budget==3:assert status=='validated',(case['id'],status)
   residual=('Actual rational surface H1 maps and divisor kernels remain absent'if case['target_sort']=='RationalH1Map'else'Budget-limited typed construction; reopen with a larger frozen checker budget'if status=='useful-partial'else'Guard rejection applies to supplied literal request'if status=='invalid'else'No unprovided geometry, original receiver or native promotion follows')
   ep=dict(schema='AtlasTrajectory-v1',trajectory_id='trajectory-'+str(len(traces)),campaign=388,frozen_commit=f['frozen_commit'],origin_class=f['origin'],family=case['family'],case_id=case['id'],policy=policy,checker_budget=budget,source_interface=case['input'].get('schema'),target_interface=case['target_sort'],initial_visible_slice=f['initial_visible_slice'],versions=f['inputs'][:6],canonical_construction_ast=ast,dependency_order=[s['action']for s in steps],state_hashes=states,actions=steps,substitutions={'source_sha256':sha256(canonical(case['input'])).hexdigest()},guards=['Exact literal source type','Positive shape or SPD grading where required','Producer and source-family identity retained'],residual_ast=dict(kind='receiver-local',text=residual),checker_calls=spent,terminal_class=status,authority_before='candidate',authority_after='computational scoped executor receipt; root mathematical admission still required',blindness='New changed inputs frozen before these probes; authors and earlier reviews were visible',retrieval=False,model=None,decoding_budget=dict(max_steps=f['max_steps'],checker_calls=budget),manual_decision='not promoted; root-only review',automatic_promotions=0,training_episode=False)
   traces.append(ep);episodes.append(ep)
 terms=Counter(t['terminal_class']for t in episodes)
 hostile=[t for t in episodes if next(c for c in f['cases']if c['id']==t['case_id'])['evaluation_role']=='hostile']
 summary[policy]=dict(questions=len(episodes),checker_budget_per_question=f['budgets'],primitive_checker_calls=sum(t['checker_calls']for t in episodes),terminal_classes=dict(terms),useful_partials=terms['useful-partial'],hostile_cases=len(hostile),hostile_guard_rejections=sum(t['terminal_class']=='invalid'for t in hostile),hostile_abstention_rate='1',complete_route_recovery=dict(at_budget3=sum(t['terminal_class']=='validated'and t['checker_budget']==3 for t in episodes),valid_case_denominator=5),valid_action_rate_scope='Invalid literal hostile inputs are rejected by exact action checks; compatible sort alone is insufficient',top_k_action_recovery='Not informative: at most one compatible action per state',guard_retention='All five literal hostile families rejected; no CM11 pairing to rational H1 promotion.')
left,right=traces[:24],traces[24:];assert [(t['case_id'],t['checker_budget'],t['terminal_class'],t['checker_calls'])for t in left]==[(t['case_id'],t['checker_budget'],t['terminal_class'],t['checker_calls'])for t in right]
raw=b''.join(canonical(t)+b'\n'for t in traces);(D/'trajectories-v1.jsonl.gz').write_bytes(gzip.compress(raw,mtime=0))
out=dict(schema='Theory388FreshTrajectoryEvaluation-v1',status='PASS',automatic_promotions=0,freeze=pin(D/'frozen-v1.json'),trajectories=pin(D/'trajectories-v1.jsonl.gz'),raw_case_count=12,raw_trace_count=len(traces),canonical_execution_count=len(cache),canonical_mathematical_families=5,family_groups={c['id']:c['family']for c in f['cases']},duplicate_quotient_sizes=[4]*12,policy_results=summary,comparison_limit='Two cheap deterministic symbolic rankings, same eight typed actions and checker budgets1/3, tie because compatible actions are unique. Actual deterministic action receipts memoized across policies/budgets; logical costs remain equal. No learned superiority or independent companion samples.',training_performed=False,learned_model_used=False,training_effective_sample_size=0,reinforcement_readiness=False,ranking_gain_claimed=False,temporal_holdout=dict(status='UNSCORED-NO-TRAINING',declared_test_campaign=388,training_campaigns=[],question_and_input_freeze_before_execution=True,limitation='Earlier source and review conclusions visible; this is fresh executor evaluation, not predictive temporal generalization.'),whole_lineage_holdout=dict(status='UNSCORED-NO-TRAINING',complete_test_families=sorted({c['family']for c in f['cases']}),training_families=[],no_within_family_train_test_split=True,limitation='No trained model exists, so no predictive lineage score is claimed.'),leakage_audit=dict(status='PASS-DECLARED-VISIBILITY',ranking_features=['literal input sort','question tokens','action semantic text','semantic action id'],excluded_features=f['feature_exclusions'],expected_role_only_read_after_execution=True,canonicalization='Input and state content hashes; companion policies/budgets quotient to mathematical families; no action-order alternative exists in this singleton visible slice',independence_claim=False),useful_partial_constructions=dict(counts_by_policy={k:v['useful_partials']for k,v in summary.items()},families=['Euler interval retains factors atbudget1','Gamma half retains independently declared polar pair atbudget1','CM11 pairing retains exact metric/pairing while rationalH1 missing'],companion_policies_are_not_independent_constructions=True),bounded_no_path=dict(scope='Only eight frozen local actions, max3steps, checkerbudgets1/3 and literal input sources',reopen_on=['Admitted actual rational H1 producer','New compatible typed action','Changed exact guard']),interval_budget_boundary=dict(unbudgeted_comparison_helper_executed=False,at_budget1_reciprocal_constructed=False,at_budget3_three_exposed_actions_constructed=True),effective_sample_size_reason='Five mathematical families and12 parameter/control cases; zero training-eligible episodes before root adjudication, no learning requested.',public_native_rules=427,public_native_interfaces=439)
(D/'evaluation-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n');print(json.dumps(dict(status='PASS',traces=len(traces),unique_checker_receipts=len(cache),families=5,policies=summary)))
