"""Freeze public-review inputs without executing any not-yet-active frontend."""
from pathlib import Path
from copy import deepcopy
import json
R=Path.cwd();D=Path(__file__).resolve().parent;I=D/'inputs';I.mkdir(exist_ok=True)
def read(p):return json.loads((R/p).read_bytes())
def put(n,v):
 p=I/(n+'.json');b=(json.dumps(v,indent=2,sort_keys=True)+'\n').encode()
 if p.exists():assert p.read_bytes()==b
 else:p.write_bytes(b)
 return str(p.relative_to(R))
base='campaign-code/theory415/runtime/native/public-ready-'
given=read(base+'given-v1.json');request=read(base+'request-v1.json');goal=read(base+'goal-v1.json')
put('native-request',request);put('native-goal',goal)
cases=[]
def case(name,g,budget,status,kind,exit=0):
 cases.append(dict(case=name,given=put('native-'+name,g),goal=str((I/'native-goal.json').relative_to(R)),checker_budget=budget,max_steps=2,expected_status=status,case_class=kind,expected_returncode=exit))
g=deepcopy(given);g[0]['value'].update(left=5,right=7);g[1]['value']['divisor_coefficients']=[-2*x for x in g[1]['value']['divisor_coefficients']];case('changed',g,2,'constructed','changed')
z=deepcopy(g);z[0]['value'].update(left=0,right=11);case('zero',z,2,'constructed','changed')
case('global-one-callback',g,1,'budget-stop','partial')
p=deepcopy(g);p[0]['value']['recorder_step_budget']=7;case('local-seven-steps',p,2,'budget-stop','partial')
bad=deepcopy(z);bad[1]['value']['divisor_coefficients']=[0]*60;bad[1]['value']['divisor_coefficients'][-1]=1;case('nonrelation-at-zero',bad,2,'no-certificate','hostile')
large=deepcopy(g);large[1]['value']['divisor_coefficients']=[10000*x for x in large[1]['value']['divisor_coefficients']];case('coefficient-bound',large,2,'no-certificate','hostile')
for sort in ['RecordedIntegerProduct415','RecorderPartial415','PrincipalPower60_415','Source']:
 b=deepcopy(g);b[0]['type']=sort;b[0]['value']={'product':35};case('forged-'+sort,b,2,'rejected','hostile',2)
wrong=deepcopy(goal);wrong['label']='different-public-expected-goal';wp=put('wrong-native-goal',wrong);case('wrong-goal',g,2,'rejected','hostile',2);cases[-1]['goal']=wp
put('source-empty-given',[])
eg=[dict(id='public_euler',type='EulerRequest388',value=dict(schema='Theory388EulerRequest-v1',a='5/4',b='7/6',n=16,bits=96,budget=1000))]
er=dict(interface='Euler-normalization388',inputs=['public_euler'])
egoal=dict(output_type='DirichletInterval388',alternatives=[dict(rule='interval-final-reciprocal388',inputs=[dict(rule='shared-Euler-Beta388',inputs=[dict(rule='shared-Euler-factors388',inputs=[dict(object='public_euler')])])])],accepted_statuses=['constructed','obstructed'],label='Euler-normalization388')
for n,v in [('euler-given',eg),('euler-request',er),('euler-goal',egoal)]:put(n,v)
plan=dict(schema='Theory415IndependentPublicInputPlan-v1',before_activation=True,execution_performed=False,native_cases=cases,native_request=str((I/'native-request.json').relative_to(R)),source_given=str((I/'source-empty-given.json').relative_to(R)),euler=dict(given=str((I/'euler-given.json').relative_to(R)),request=str((I/'euler-request.json').relative_to(R)),goal=str((I/'euler-goal.json').relative_to(R))),automatic_promotions=0)
p=D/'frozen-input-plan-v1.json';b=(json.dumps(plan,indent=2)+'\n').encode()
if p.exists():assert p.read_bytes()==b
else:p.write_bytes(b)
print(json.dumps(dict(status='PREPARED-ONLY',native_cases=len(cases),automatic_promotions=0)))
