"""Reconstruct final NPT state and check a fresh full-gradient variation."""
from sage.all import *
from pathlib import Path
import json
D=Path(__file__).resolve().parent
p=Path('campaign-code/theory426/analytic/npt_successive_v1.py')
ns={'__file__':str(D/'npt_final_check_v1.py')}
exec(compile(p.read_text().split('rows=[]')[0],str(p),'exec'),ns)
state,cond,npt,gradient,R=[ns[k]for k in ['state','cond','npt','gradient','R']]
saved=json.loads(Path('campaign-code/theory426/analytic/npt-successive-output-v1.json').read_text())
for row in saved['rows']:
 dr=[[matrix(AA,[[QQ(z)for z in r]for r in A])for A in rr]for rr in row['rational_direction']]
 state=[[A+QQ(row['step'])*H for A,H in zip(rr,hr)]for rr,hr in zip(state,dr)]
 assert sum(A.trace()for rr in state for A in rr)==1
 assert all(A.nrows()<=2 and A.trace()>0 and A.det()>0 for rr in state for A in rr)
E,P=cond(state);quot=P/E
assert (quot-R(saved['rows'][-1]['quotient'])).contains_zero()
assert any(v<0 for v in npt(state))
E,P,dr,der=gradient(state)
h=QQ(1)/10**9
ep,pp=cond([[A+h*H for A,H in zip(rr,hr)]for rr,hr in zip(state,dr)])
em,pm=cond([[A-h*H for A,H in zip(rr,hr)]for rr,hr in zip(state,dr)])
fd=(pp/ep-pm/em)/(2*h)
assert abs(fd-der).upper()<QQ(1)/10**6
out=dict(schema='Theory426IndependentNPTFinal-v1',status='PASS',final_quotient=str(quot),fresh_final_gradient_derivative=str(der),fresh_finite_difference=str(fd),difference=str(fd-der),all_steps_positive_trace1=True,final_NPT=True,automatic_promotions=0)
(D/'npt-final-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
