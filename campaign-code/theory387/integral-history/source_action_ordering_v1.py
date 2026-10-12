"""Host-controlled finite action ordering on new exact chain maps; no trained policy."""
from pathlib import Path
import json,gzip,time
from sage.all import matrix,ZZ,QQ
D=Path(__file__).resolve().parent
x=json.load(open('campaign-code/theory387/root/native-cell-metric-v1.json'));c=x['unit_cancellations'][1];ds=matrix(QQ,x['unit_cancellations'][0]['boundary']);dt=matrix(QQ,c['boundary']);i=matrix(QQ,c['integral_chain_inclusion']);s=matrix(QQ,c['metric_minimizing_section'])
a=matrix(QQ,[[3,1],[0,3]]);b=3*matrix.identity(QQ,2);f1=matrix.diagonal(QQ,[3,1]);f0=matrix(QQ,[[3,-1],[0,1]]);assert b*f1==f0*a
cases=[dict(id='Rees-integral-comparison',family='filtered-CW',left=b*f1,right=f0*a,grade=0,coefficient='Z',expected=True),dict(id='Rees-false-identity',family='filtered-CW',left=b,right=a,grade=0,coefficient='Z',expected=False),dict(id='cube-chain-section',family='native-retained-choice',left=ds*i,right=i*dt,grade=0,coefficient='Q',expected=True),dict(id='cube-metric-section',family='native-retained-choice',left=ds*s,right=s*dt,grade=0,coefficient='Q',expected=False)]
# Independent malformed grading and wrong coefficient requests are not algebraic successes.
cases += [dict(cases[0],id='boolean-grading',grade=True,expected=False),dict(cases[2],id='silent-field-cast',coefficient='Z',declared_matrix=i/2,expected=False)]
def check(z):
 if type(z['grade'])is not int or z['grade']!=0:return False,'invalid-grade'
 if z['coefficient']not in('Z','Q'):return False,'unknown-coefficient'
 if z['coefficient']=='Z'and any(q not in ZZ for q in z.get('declared_matrix',z['left']).list()):return False,'nonintegral-matrix'
 return z['left']==z['right'],'exact-chain-square'if z['left']==z['right']else'nonzero-chain-defect'
for z in cases:assert check(z)[0]==z['expected']
orders={'symbolic-first-valid':[0,2,1,3,4,5],'hostile-priority':[5,4,3,1,2,0]};runs=[]
for budget in(2,6):
 for name,order in orders.items():
  rows=[];start=time.process_time_ns()
  for j in order[:budget]:
   ok,reason=check(cases[j]);rows.append(dict(id=cases[j]['id'],accepted=ok,reason=reason))
  runs.append(dict(order=name,equal_checker_budget=budget,calls=rows,accepted=sum(r['accepted']for r in rows),untried=[cases[j]['id']for j in order[budget:]],required_alternatives_removed=0,cpu_ns=time.process_time_ns()-start))
out=dict(schema='Theory387Source23ActionOrdering-v1',runs=runs,effective_mathematical_families=2,companions_are_independent_examples=False,training='none; hostile priorities injected by host',temporal_holdout='All examples are new Theory387 constructions; no fitted ranking or performance generalization.',whole_lineage_holdout='Heisenberg correction and weight12 block excluded from ordering examples entirely.',useful_partial='The accepted finite Rees/native chain maps leave original geometric prismatic and recorder adapters pending.',rejected_hostiles=4,automatic_promotions=0,RL_readiness=False)
(D/'source23-action-ordering-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('hostile priorities: all4 bad actions rejected; both valid alternatives retained at same6-call budget')
