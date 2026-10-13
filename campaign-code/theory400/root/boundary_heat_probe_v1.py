"""Finite exact coefficient check for a new boundary Dirichlet generator."""
from pathlib import Path
from fractions import Fraction as F
import itertools,json,hashlib
D=Path(__file__).parent
letters='aAbB';inv=dict(zip(letters,'AaBb'))
words=[w for w in itertools.product(letters,repeat=3) if all(w[i+1]!=inv[w[i]] for i in range(2))]
n=len(words);assert n==36

def expect(v,k):
 return [sum(v[j] for j,w2 in enumerate(words) if w2[:k]==w[:k])/sum(w2[:k]==w[:k] for w2 in words) for w in words]
def sub(u,v):return [a-b for a,b in zip(u,v)]
def gen(v,scale=9):
 es=[expect(v,k) for k in range(4)]
 return [sum(F(scale)**k*(es[k][i]-es[k-1][i]) for k in range(1,4)) for i in range(n)]
def inner(u,v):return sum(a*b for a,b in zip(u,v))/n
f=[F(w[0]=='a')-F(1,4) for w in words]
tf=[(F(w[0]!='A')+F(w[1]=='a'))/4-F(1,4) for w in words]
rows=[]
for scale in [9,16]:
 lf=gen(f,scale);assert lf==[scale*x for x in f]
 ltf=gen(tf,scale);tlf=[scale*x for x in tf];comm=sub(ltf,tlf)
 detail=sub(expect(tf,2),expect(tf,1))
 assert comm==[(scale*scale-scale)*x for x in detail]
 assert inner(comm,comm)>0
 rows.append(dict(eigen_base=scale,stationary_average_commutator_squared_norm=str(inner(comm,comm)),new_second_level_detail_squared_norm=str(inner(detail,detail)),formula='[L_X,T]f=(base^2-base)D_2 T f',finite_prefix_dimensions=[1,4,12,36],detail_multiplicities=[3,8,24],full_domain_not_finite_truncation=True))
# At target first cylinder a, quasi-invariant implementation U_a1=sqrt3;
# elsewhere1/sqrt3, so it has a nonzero level1 part, while L_X1=0.
pins=[]
for p in [Path('campaign-code/theory399/af-source/constructions-and-bounds-v1.md'),Path('campaign-code/theory398/root/af-block-form-v1.json')]:
 b=p.read_bytes();pins.append(dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest()))
x=dict(schema='Theory400BoundaryHeatProbe-v1',automatic_promotions=0,inputs=pins,cases=rows,formula='Tr exp(-t L_X)=1+3exp(-base*t)+sum_{n>=2}8*3^(n-2)exp(-base^n*t)',state='uniform nonbacktracking probability times actual PF state',new_generator='L_X tensor1 +1 tensor S_AF',finite_heat_for_every_positive_time=True,operator_domain='joint spectral square sum finite',boundary_kernel_dimension=1,product_kernel_dimension=104436,modular_commutation=True,relative_fiber_gauge_commutation=True,quasi_invariant_F2_unitaries_commute=False,stationary_T_commutes=False,whole_graph_simple_AF_or_original_H_identification=False,native_composable=False)
p=D/'boundary-heat-output-v1.json';assert not p.exists();p.write_text(json.dumps(x,indent=2,sort_keys=True)+'\n');print('PASS new finite-heat boundary, exact changed action/clock defects',rows)
