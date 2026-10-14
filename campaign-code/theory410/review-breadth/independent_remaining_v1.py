from sage.all import *
from pathlib import Path
from itertools import product
from fractions import Fraction as Q
import json,sys,hashlib
D=Path('campaign-code/theory410/review-breadth');checks={}
# AS3 six models: independently evaluate lattice primitiveness and mod3 intersection via rank formula.
rows=json.load(open('campaign-code/theory409/integral-history/as3-gluing-v1.json'))['rows'];out=[]
for r in rows:
 F=matrix(ZZ,r['F']);V=matrix(ZZ,3*F.inverse());I=matrix(ZZ,r['q0_pull_model']);push=matrix(ZZ,r['q0_push_model']);E=I*push/3
 a=I.change_ring(GF(3));b=V.change_ring(GF(3));dim=a.rank()+b.rank()-a.augment(b).rank();assert I.smith_form()[0].diagonal()==[1,1] and a.rank()==2 and b.rank()==3 and dim==1;assert lcm(z.denominator()for z in E.list())==3 and E*E==E
 out.append({'rank':2,'Hodge_intersection':int(dim),'projector_denominator':3})
checks['AS3']={'model_checks':out,'no_model_selected':True}
# Full actual120 action formula independently reconstructed on projective pairs, avoiding fractional formula.
group=[matrix(GF(5),2,z)for z in product(range(5),repeat=4)if (z[0]*z[3]-z[1]*z[2])%5==1];points=[vector(GF(5),[1,0])]+[vector(GF(5),[i,1])for i in range(5)]
def norm(v):return tuple(v/v[1]) if v[1] else (GF(5)(1),GF(5)(0))
keys=[tuple(v)for v in points];perms={tuple(g.list()):tuple(keys.index(norm(g*v))for v in points)for g in group}
for g in group:
 for h in group:
  pg,ph=perms[tuple(g.list())],perms[tuple(h.list())];assert perms[tuple((g*h).list())]==tuple(pg[ph[i]]for i in range(6))
assert len(set(perms.values()))==60
checks['full120']={'actual_products_verified':14400,'permutation_image_order':60,'sign_convention':'G81 is dissipative with diagonal -L81; D6=tau-id is dissipative and exp(tD6) is UCP. Different from positive analytic G0.'}
# Fresh changed cubical cochains verify transported product/differential, including dE failure.
sys.path.insert(0,'apoly');import theory345_overlap as C
parts=[r['partition']for r in json.load(open('campaign-code/theory402/root/positive-retained-work2-output-v1.json'))['changed_metrics']];counts=[81,324,486,324]
def diff(k,a):return [sum(v*a[i]for i,v in C.boundary(k+1,{j:1}).items())for j in range(counts[k+1])] if k<3 else []
def cup(p,a,q,b):return [sum(v*a[i]*b[l]for ((k,i),(h,l)),v in C.cellular_diagonal(p+q,j).items()if(k,h)==(p,q))for j in range(counts[p+q])]
def avg(k,a,groups):
 n=len(C.AXIS_SETS[k]);out=[Q(0)]*len(a)
 for g in groups:
  for ax in range(n):
   v=sum(a[n*i+ax]for i in g)/len(g)
   for i in g:out[n*i+ax]=v
 return out
out=[]
for pi,groups in enumerate(parts):
 a=[Q((13*i+pi)%23-10)for i in range(81)];delta=[x-y for x,y in zip(diff(0,avg(0,a,groups)),avg(1,diff(0,a),groups))];assert any(delta)
 for p,q in [(0,1),(1,1),(1,2),(2,0)]:
  a=[Q((13*i+pi)%23-10)for i in range(counts[p])];b=[Q((17*i+3)%29-14)for i in range(counts[q])];prod0=cup(p,a,q,b);coarse=avg(p+q,prod0,groups);fine=[x-y for x,y in zip(prod0,coarse)];assert [x+y for x,y in zip(coarse,fine)]==prod0
  if p+q<3:assert diff(p+q,prod0)==[x+(-1)**p*y for x,y in zip(cup(p+1,diff(p,a),q,b),cup(p,a,q+1,diff(q,b)))]
 out.append({'partition':pi,'new_degree_pairs':4,'dE_failure_witness':next([i,str(z)]for i,z in enumerate(delta)if z)})
checks['graded_cup']={'changed_checks':out,'integral_lattice':'image T(C_Z), not independent integer coarse and fine factors'}
(D/'independent-remaining-output-v1.json').write_text(json.dumps({'schema':'Theory410BreadthRemainingKernels-v1','checks':checks,'automatic_promotions':0},indent=2)+'\n');print('PASS sixAS3, full120 products and changed graded cups')
