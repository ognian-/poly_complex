from pathlib import Path
from hashlib import sha256
from itertools import product
from fractions import Fraction as Q
import json
import sympy as s
ROOT=Path(__file__).resolve().parents[2]
e=s.symbols('e',real=True)
vertices=list(product(range(3),repeat=4)); a={x:Q(1) if x[0]==0 else Q(-1,2) for x in vertices}
assert sum(a.values())==0 and sum(v*v for v in a.values())/81==Q(1,2)
for x in vertices:
 assert sum(a[tuple((x[i]+v[i])%3 for i in range(4))] for v in vertices)==0
 lap=sum(a[x]-a[tuple((x[j]+delta)%3 if j==i else x[j] for j in range(4))] for i in range(4) for delta in (1,2))
 assert lap==3*a[x]
D=((1+e)*s.log(1+e)+2*(1-e/2)*s.log(1-e/2))/3
EP=e*(s.log(1+e)-s.log(1-e/2))/3
assert s.simplify(s.diff(D,e)*e-EP)==0
assert s.limit(D/e**2,e,0)==s.Rational(1,4)
assert s.limit(EP/e**2,e,0)==s.Rational(1,2)
assert s.limit(EP/D,e,0)==2
assert s.simplify(D.subs(e,s.Rational(1,2))-s.log(s.Rational(9,8))/2)==0
assert s.simplify(EP.subs(e,s.Rational(1,2))-s.log(2)/6)==0
assert 9**6>2*8**6
out={'schema':'Theory356GammaTangentEvidence-v1','automatic_promotions':0,'trace':'Tr81/81','actual_character_values':['1','-1/2'],'multiplicities':[27,54],'E_A':0,'tau_A2':'1/2','graph_eigenvalue':3,'positive_density_interval':'-1<epsilon<2','D':str(D),'EP_div_Psi3':str(EP),'D_second_order':'1/4','EP_second_order_div_Psi3':'1/2','lim_EP_over_D':'2Psi(3)','finite_witness_epsilon':'1/2','finite_D':'log(9/8)/2','finite_EP':'Psi(3)log(2)/6','strict_upper_check':[9**6,2*8**6],'c_opt_lower':'81q4','c_opt_upper':'Psi(3)log(2)/(3log(9/8))','c_opt_upper_strictly_below_2Psi3':True,'optimality_proved':False,'producer_sha256':sha256(Path(__file__).read_bytes()).hexdigest()}
(ROOT/'theory356-gamma-evidence.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n');print('PASS actual81 character and relative entropy tangent bound')
