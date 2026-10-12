"""Deterministic typed two-policy execution; expected roles never rank actions."""
from pathlib import Path
from hashlib import sha256
from collections import Counter
import json,subprocess,re,copy
R=Path(__file__).resolve().parents[4];D=Path(__file__).resolve().parent

def pin(p):
 b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def canonical(x):return json.dumps(x,sort_keys=True,separators=(',',':'))
def tokens(x):return set(re.findall('[a-z0-9]+',x.casefold()))
f=json.loads((D/'frozen-v1.json').read_bytes())
for ref in f['inputs']:assert pin(R/ref['path'])==ref
traces=[];summary={}
for policy in f['policies']:
 rows=[]
 for case in f['cases']:
  for budget in f['budgets']:
   x=copy.deepcopy(case['input']);trace=[];spent=0;steps=0;status='bounded-no-path';partial=None
   while steps<2:
    sort=x.get('schema',x.get('sort'));actions=[a for a in f['actions'] if sort in a['input_schemas']]
    actions.sort(key=lambda a:(-len(tokens(case['question']) & tokens(a['semantic'])) if policy=='semantic-token-overlap-then-id' else 0,a['id']))
    if not actions:break
    action=actions[0]
    if spent+action['cost']>budget:
     status='useful-partial' if partial else 'budget-stop';break
    ip=D/f'input-{len(traces)}-{steps}.json';ip.write_text(canonical(x)+'\n')
    cmd=['./campaign-code/theory361/run-python.sh','campaign-code/theory387/review-runtime/trajectory/action_runner_v1.py','--action',action['id'],'--input',str(ip.relative_to(R))]
    proc=subprocess.run(cmd,cwd=R,text=True,capture_output=True,timeout=240)
    op=D/f'output-{len(traces)}-{steps}.json';op.write_text(proc.stdout)
    ep=D/f'stderr-{len(traces)}-{steps}.txt';ep.write_text(proc.stderr)
    y=json.loads(proc.stdout);spent+=action['cost'];steps+=1
    trace.append(dict(action=action['id'],input=pin(ip),output=pin(op),stderr=pin(ep),returncode=proc.returncode,primitive_checker_cost=action['cost'],status=y['status']))
    if proc.returncode:
     assert proc.returncode==2 and y['status']=='guard-rejected';status='guard-rejected';break
    assert y['status']=='checked';out=y['result'];partial=out
    if action['id']=='chain-cancellation':
     n=len(out['remaining_indices']);assert 1<=n<=31
     x=dict(schema='ExactMetricPointsInput-v1',points=[[0]*n]+[[int(i==j) for j in range(n)]for i in range(n)],metric=dict(kind='matrix',matrix=out['metric']),simplices=[[0,1,2],[0,1,2,3]])
     status='useful-partial'
    elif action['id']=='finite-ggc-source':x=out;status='useful-partial'
    else:status='useful-partial' if case['requested_conclusion']=='rational-H1' else 'validated';break
   # Role is first read here, after all selection and execution.
   role=case['evaluation_role']
   if role=='hostile':assert status in ('guard-rejected','budget-stop')
   if role=='missing-producer':assert status=='bounded-no-path'
   if role=='valid' and budget==2:assert status in ('validated','useful-partial')
   rows.append(dict(case_id=case['id'],family=case['family'],policy=policy,budget=budget,primitive_checker_calls=spent,invocations=steps,status=status,trace=trace,canonical_case_sha256=sha256(canonical(case['input']).encode()).hexdigest(),retained_residual=('No rational H1 producer' if case['requested_conclusion']=='rational-H1' else 'No global native or unsupplied geometric promotion'),automatic_promotions=0))
   traces.append(rows[-1])
 summary[policy]=dict(questions=len(rows),checker_budget_per_question=[1,2],primitive_checker_calls=sum(x['primitive_checker_calls'] for x in rows),outer_invocations=sum(x['invocations']for x in rows),terminal_classes=dict(Counter(x['status'] for x in rows)),hostile_abstentions=sum(x['status']in ('guard-rejected','bounded-no-path')for x in rows),useful_partials=sum(x['status']=='useful-partial'for x in rows),guard_retention='No metric-to-H1, integral torsion cancellation, same-family independence or non-Euclidean metric accepted.')
(D/'trajectories-v1.jsonl').write_text(''.join(canonical(x)+'\n'for x in traces))
assert [(x['case_id'],x['budget'],x['status'],x['primitive_checker_calls'])for x in traces[:18]]==[(x['case_id'],x['budget'],x['status'],x['primitive_checker_calls'])for x in traces[18:]]
out=dict(schema='Theory387FreshTrajectoryEvaluation-v1',status='PASS',automatic_promotions=0,freeze=pin(D/'frozen-v1.json'),trajectories=pin(D/'trajectories-v1.jsonl'),raw_case_count=len(f['cases']),raw_trace_count=len(traces),canonical_execution_count=len(f['cases']),canonical_mathematical_families=len(set(x['family']for x in f['cases'])),family_groups={x['id']:x['family']for x in f['cases']},duplicate_quotient_sizes=[4]*len(f['cases']),policy_results=summary,comparison_limit='Two deterministic typed symbolic policies execute equal primitive-checker budgets. Unique compatible sorts produce a tie; no learned ranking superiority or independent companion samples.',training_performed=False,learned_model_used=False,training_effective_sample_size=0,reinforcement_readiness=False,ranking_gain_claimed=False,readiness_reason='No trained model or independent held-out gain; generated cases grouped by four mathematical families.',temporal_holdout=dict(status='UNSCORED',reason='Current questions and action inputs frozen before probes; no trained model to evaluate.'),whole_lineage_holdout=dict(status='UNSCORED',reason='Four complete families declared, with CM11 rational-H1 absence kept in CM family; no training.'),leakage_audit=dict(status='PASS-DECLARED-VISIBILITY',ranking_features=['literal input sort','question tokens','action semantic text','action id'],excluded_features=['evaluation_role','expected status','proof text','path','work number'],expected_outcome_used_only_after_execution=True,canonicalization='Canonical input bytes and whole mathematical family; policies and budgets are repeated measurements, not new samples.',no_test_independence_claim=True),bounded_no_path=dict(scope='Five frozen local actions, four mathematical families, two steps, budgets1and2 primitive checks; global native remains427rules439interfaces.',reopen_on=['Admitted rational H1 producer','New compatible action or changed guard']),service_interfaces=len(f['actions']))
(D/'evaluation-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n');print(json.dumps({'status':'PASS','traces':len(traces),'policies':summary}))
