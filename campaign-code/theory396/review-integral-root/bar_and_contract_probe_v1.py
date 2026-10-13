"""Changed-weight signed DGA review; no primary output files are written."""
from pathlib import Path
from fractions import Fraction as Q
from itertools import product
import json,sys
ROOT=Path(__file__).resolve().parents[3];D=Path(__file__).parent
sys.path.insert(0,str(ROOT/'campaign-code/theory396/root'))
from concurrent_bar_service_v1 import Rectangle,execute
A=Rectangle([Q(1,5),Q(1,5),Q(3,5)]);basis=[A.basis_form(k,i)for k in range(3)for i in range(len(A.basis[k]))]
def eq(a,b):return A.forms[a]==A.forms[b]
for a in basis:
 k=A.deg(a)
 assert eq(A.d(A.d(a)),A.zero(k+2))
 assert eq(A.combine(k,[(A.d(A.h(a)),1),(A.h(A.d(a)),1)]),A.combine(k,[(a,1),(A.P(a),-1)]))
 assert eq(A.P(A.P(a)),A.P(a)) and eq(A.d(A.P(a)),A.P(A.d(a)))
for a,b in product(basis,repeat=2):
 k=A.deg(a)+A.deg(b)+1
 assert eq(A.d(A.cup(a,b)),A.combine(k,[(A.cup(A.d(a),b),1),(A.cup(a,A.d(b)),(-1)**A.deg(a))]))
for n in [2,3]:
 for word in product(basis,repeat=n):assert A.equation(word)[0]
# Full object, module signs, and the Y factor are checked at changed weights.
gens=[A.basis_form(0,0),A.basis_form(0,1),A.basis_form(1,0),A.basis_form(1,2),A.basis_form(2,0),A.basis_form(2,1)]
nonzero_positive=0
for word in product(gens,repeat=4):
 assert A.equation(word)[0]
 v=A.F(word)
 if A.deg(v)>0 and any(A.forms[v][1]):nonzero_positive+=1
request={'schema':'Theory396ConcurrentBarRequest-v1','receiver':'actual-recorder-two-adjacent-squares-2-by-1','weights':['1/5','1/5','3/5'],'word':[{'degree':1,'basis_index':0},{'degree':1,'basis_index':2}],'state':'declared-faithful-first-path-state','sign_convention':'suspension-degree-minus-one'}
assert execute(request)['equation_exact']
rejected=[]
for key,value in [('state','physical-PF-state'),('weights',['0','1/2','1/2']),('word',[{'degree':0,'basis_index':0}]*5),('sign_convention','unsigned')]:
 z=dict(request);z[key]=value
 try:execute(z)
 except ValueError as exc:rejected.append(str(exc))
 else:raise AssertionError('hostile guard accepted')
out={'schema':'Theory396IndependentChangedBarProbe-v1','automatic_promotions':0,'weights':request['weights'],'basis_sizes':[len(A.basis[k])for k in range(3)],'chain_homotopy_checks':15,'Leibniz_pairs':225,'bar_equations':{'2':225,'3':3375,'4':1296},'arity4_generators':[A.encoded(a)for a in gens],'positive_degree_nonzero_F4':nonzero_positive,'strict_contract_hostiles':rejected,'depth':'Primary recursion code executed on a new full rational weight input after separate written sign and all-finite-arity induction review; this is not an independent reimplementation or an infinite analytic statement.'}
(D/'bar-and-contract-probe-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n');print('PASS changed-weight chain/Leibniz/bar checks and 4 service guard controls')
