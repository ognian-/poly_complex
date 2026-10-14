from pathlib import Path
from fractions import Fraction as F
import importlib.util,json,hashlib
from integer_filter_v1 import execute,transition
D=Path(__file__).parent
def module(p,n):
 s=importlib.util.spec_from_file_location(n,p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
old=module('campaign-code/theory402/root/retained_filter_cli_v1.py','old_filter')
tm=module('campaign-code/theory403/integral-history/finite_machine_arithmetic_v1.py','tm')
g=[list(range(40)),list(range(40,81))];cases=[]
for counts,hist in [([1]*81,[0,0]),([1]*81,[1,0]),([1 if i==0 else 0 for i in range(81)],[0,0,0])]:
 req=dict(schema='Theory403IntegerFilterRequest-v1',partition=g,counts=counts,history=hist);z=execute(req)
 w=old.execute(dict(schema='Theory402Work2RetainedFilterRequest-v1',partition=g,initial=[str(F(x,sum(counts)))for x in counts],history=hist))
 for k in ['posterior','history_probability','next_coarse_law']:assert z[k]==w[k]
 cases.append(dict(request=req,response=z))
A,q,h=transition();assert q==610
actual=[];failures=[]
for a in sorted(set(A[i][0]for i in range(81))):
 try:actual.append(tm.unary('mul',a,1))
 except AssertionError as e:failures.append(dict(op='mul',args=[a,1],bounded_failure=str(e),bound=1000000))
v=[A[i][0] for i in range(81)];v2=[sum(a*x for a,x in zip(row,v))for row in A]
assert sum(v2)==610**2
hostiles=[]
for key,val in [('counts',[True]*81),('history',[2]),('partition',[[0],[0]+list(range(1,81))])]:
 bad=cases[0]['request'].copy();bad[key]=val
 try:execute(bad);raise RuntimeError('hostile accepted')
 except ValueError as e:hostiles.append(dict(field=key,rejection=str(e)))
out=dict(schema='Theory403IntegerWork2Lowering-v1',automatic_promotions=0,cases=cases,actual_TM_scalar_operands=actual,actual_TM_bounded_failures=failures,transition_denominator=q,transition_nonzeros=sum(x!=0 for r in A for x in r),two_step_integer_mass=sum(v2),two_step_maximum=max(v2),source_tape_guard='Every listed scalar execution is the literal single-tape add/mul semantics. Sparse host scheduling and DAG layout are still external; full input/carry/clock composition is not claimed.',hostiles=hostiles,all_three_exact_old_new_comparisons=True)
(D/'integer-filter-probe-v1.json').write_text(json.dumps(out,indent=2)+'\n')
(D/'integer-filter-positive-v1.json').write_text(json.dumps(cases[0]['request'],indent=2)+'\n')
print('PASS3 original Work2 integer filters, changed TM operands,3 hostiles; physical/native guards retained')
