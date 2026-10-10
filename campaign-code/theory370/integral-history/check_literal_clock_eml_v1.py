from pathlib import Path
from fractions import Fraction as Q
from functools import lru_cache
import json,hashlib
O=Path(__file__).resolve().parent
# Load only the frozen own primitive DAG declarations, never its receipt-writing main.
P=O/'check_clean_eml_v1.py';scope={'__file__':str(P)};exec(compile(P.read_text().split('\ntargets=')[0],str(P),'exec'),scope)
nodes=scope['nodes'];one=scope['one'];lam=scope['x'];clocku=scope['y']
add,mul,Inv,E,neg,L=[scope[x]for x in ['add','multiply','inverse','E','neg','L']]
def integer(n):
 if n==0:return scope['zero']
 if n<0:return neg(integer(-n))
 r=one
 for bit in bin(n)[3:]:
  r=add(r,r)
  if bit=='1':r=add(r,one)
 return r
@lru_cache(None)
def rational(n,d):return mul(integer(n),Inv(integer(d)))if d!=1 else integer(n)
a,b,K,Lambda=Q(1,16),Q(4),16,Q(2);mesh=(b-a)/K;atoms=[];Psi=scope['zero']
for j in range(K):
 xi=a+(Q(j)+Q(1,2))*mesh;c=Q(3,4)/(xi*xi);weightpref=mesh/2
 cn=rational(c.numerator,c.denominator);xn=rational(xi.numerator,xi.denominator);dn=rational(weightpref.numerator,weightpref.denominator)
 wn=mul(dn,E(neg(xn)));argument=add(one,mul(cn,lam));logterm=L(argument);term=mul(wn,logterm);Psi=add(Psi,term)
 atoms.append(dict(index=j,midpoint=str(xi),scale=str(c),positive_weight_prefactor=str(weightpref),weight_DAG=wn,log_argument_DAG=argument,term_DAG=term))
q=E(neg(mul(clocku,Psi)))
reachable=set();stack=[q]
while stack:
 n=stack.pop()
 if n in reachable:continue
 reachable.add(n)
 if nodes[n]['op']=='S':stack.extend(nodes[n]['args'])
assert all(nodes[k]['op']in ['S','constant','input']for k in reachable)
out=dict(schema='theory370-actual-Thorin-clock-finite-EML-approximation-v1',status='PASS',actual_original_Psi='1/2 integral_0^infinity exp(-x)log(1+3lambda/(4x^2))dx',compiled_approximant='sum_i(mesh/2)exp(-x_i)log(1+3lambda/(4x_i^2))',primitive='S(x,y)=exp(x)-Log(y), constant1',guard='lambda>=0,u>0; all rational denominators positive; all log(1+c_i lambda) arguments>=1; every internal EML macro uses its proved positivity guard',parameters=dict(a=str(a),b=str(b),mesh=str(mesh),atoms=K,compact_lambda_max=str(Lambda)),atoms=atoms,nodes=nodes,targets=dict(Psi_atom=Psi,q_atom=q),reachable_primitive_S=sum(nodes[k]['op']=='S'for k in reachable),fixed_cost_per_S=dict(exp=1,positive_log=1,subtraction=1),uniform_error_certificate='A=3L/4; epsilon=(a/2)[log(1+A/a^2)+2]+(A/2)exp(-b)/b^2+((b-a)mesh exp(-a)/8)[log(1+A/a^2)+2/a]; sup_0<=lambda<=L|q_u-q_atom|<=u epsilon',actual_law='SUM of independent Gamma(u w_i,c_i), not product',finite_mean='u sum_i w_i c_i < infinity',actual_original_mean='infinity',origin_separator='Every finite S word with guards holding atlambda0 is real analytic near0 and has finite derivative. Actual Psi derivative tends infinity by monotone convergence of (3/8)exp(-x)/(x^2+3lambda/4). Hence no such finite word is exactlyPsi on[0,L],L>0.',scope_of_obstruction='Closed-origin strict-positive-log guarded finite language only; no exclusion on an interval away from0, special-function/limit primitives or changed receiver',source_used_as_necessary_input=dict(path='campaign-code/theory369/analytic/proof-v1.md',section=5),chosen_macro_pin=dict(path=str(P),sha256=hashlib.sha256(P.read_bytes()).hexdigest()),authority='actual finite primitive DAG construction plus written analytic error/origin proof; approximation law and original law remain separate',native_operation_port=False,automatic_promotions=0)
(O/'literal-clock-EML-approximation-receipt-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(dict(status='PASS',atoms=K,primitive_DAG_nodes=len(nodes),reachable_S=out['reachable_primitive_S'],compact_bound='explicit epsilon',exact_original_clock=False)))
