"""Independent elementary-family checks, including symbolic hostile controls."""
from pathlib import Path
from itertools import product,combinations
from math import prod
import json,os,hashlib,importlib.util
import sympy as s
D=Path(__file__).resolve().parent;os.chdir(D.parents[2]);out={'schema':'Theory411BreadthElementaryChecks-v1','automatic_promotions':0}
def done(k,v):
 out[k]=v;(D/'independent-elementary-output-v1.json').write_text(json.dumps(out,indent=2,default=str)+'\n');print(k,'PASS',flush=True)

r,y=s.symbols('r y',real=True); coeff=s.symbols('a0:6 b0:6',real=True);mon=[1,r,y,r*r,r*y,y*y]
ux=sum(coeff[i]*mon[i] for i in range(6));uy=sum(coeff[6+i]*mon[i] for i in range(6))
sol=s.solve(s.Poly(s.diff(r*ux,r)+s.diff(r*uy,y),r,y).coeffs(),[coeff[0],coeff[2],coeff[5],coeff[8],coeff[10],coeff[11]],dict=True)[0]
ux=s.expand(ux.subs(sol));uy=s.expand(uy.subs(sol));assert s.diff(ux,y)==coeff[4]*r
u=s.Matrix([ux,uy]);acc=r*u.jacobian([r,y])*u
visc=s.Matrix([s.diff(r*s.diff(v,r),r)+r*s.diff(v,y,2) for v in u]);res=acc-visc-s.Matrix([0,r-1])
curl=s.expand(s.diff(res[1],r)-s.diff(res[0],y));assert s.Poly(curl,r,y).coeff_monomial(y**3)==2*coeff[4]**2
# Arbitrary coefficient time derivatives have y-degree at most2 and cannot
# change this decisive y3 coefficient.
done('quadratic_physical',{'general_divergence_solution':{str(k):str(v) for k,v in sol.items()},'decisive_y3':str(2*coeff[4]**2),
 'scope':'All real degree<=2 weighted-divergence-free polynomial velocities; higher-degree/nonseparable fields remain.'})

t=s.symbols('t',real=True);ell=s.Rational(25,49);g=t**2*(ell-t)**2*(t-ell/2);V=-1/(4*(1+t)**2)
assert s.integrate(g,(t,0,ell))==0
assert all(f.subs(t,x)==0 for f in [g,s.diff(g,t)] for x in [0,ell])
paired=s.factor(g*(V-V.subs(t,ell-t)))
assert s.simplify(paired-(g*V+(g*V).subs(t,ell-t)))==0
assert s.simplify(s.diff(V,t))==1/(2*(t+1)**3)
done('cable',{'zero_mean_and_endpoint_data':True,'paired_integrand':str(paired),
 'positive_H_mean_proof':'On (0,ell/2), g<0 and V(s)<V(ell-s), so paired potential integral>0; derivative integral vanishes.',
 'scope':'Obstructs PH=Lbar P on this corrected cable domain; memory/enlarged observables and full physical PDE remain.'})

bases=[list(combinations(range(4),k)) for k in range(4)]
def d(k,a,ch):
 return [sum((-1)**j*(ch[x]-1)*a[bases[k].index(I[:j]+I[j+1:])] for j,x in enumerate(I)) for I in bases[k+1]]
def cup(k,a,l,b,ch,ps):
 result=[]
 for I in bases[k+l]:
  val=0
  for J in combinations(I,k):
   K=tuple(x for x in I if x not in J);sg=(-1)**sum(x>y for x in J for y in K)
   val+=sg*prod(ps[x] for x in J)*a[bases[k].index(J)]*b[bases[l].index(K)]
  result.append(val)
 return result
checks=0
for ch,ps in product(list(product([-1,1],repeat=4)),repeat=2):
 target=tuple(x*y for x,y in zip(ch,ps))
 for k in range(3):
  for l in range(3-k):
   for i,j in product(range(len(bases[k])),range(len(bases[l]))):
    a=[int(x==i) for x in range(len(bases[k]))];b=[int(x==j) for x in range(len(bases[l]))]
    lhs=d(k+l,cup(k,a,l,b,ch,ps),target)
    left=cup(k+1,d(k,a,ch),l,b,ch,ps);right=cup(k,a,l+1,d(l,b,ps),ch,ps)
    assert lhs==[x+(-1)**k*y for x,y in zip(left,right)];checks+=1
assert checks==9472
done('twisted_cups',{'character_pairs':256,'Leibniz_basis_checks':checks,
 'qualification':'Transferred full-CW unit is the SDR projection; original attaching diagonal/global inverse wedge compatibility remains.'})

# A changed canonical partition and all 81 singleton blocks exercise the
# request-independent finite source; full seven-rule/radix receipts remain
# producer evidence reviewed at the algorithm level.
p=Path('campaign-code/theory411/integral-history/partition_dispatcher_v1.py')
sp=importlib.util.spec_from_file_location('review_recorder',p);mod=importlib.util.module_from_spec(sp);sp.loader.exec_module(mod)
groups=[[i] for i in range(81)]
req={'schema':'Theory411PartitionRecorderRequest-v1','mode':'history','partition':groups,'counts':[1]*81,'history':[0,1],'conditioned_vertices':[]}
ans=mod.execute(req);assert ans['status']=='PASS' and ans['execution']['program_request_independent']
code=mod.encode_partition(groups);assert mod.decode_partition(code)==groups
bad=dict(req);bad['partition']=[[True]]+groups[1:]
try:mod.execute(bad)
except ValueError:pass
else:raise AssertionError('Boolean vertex admitted')
done('arbitrary_partition',{'changed_partition_blocks':81,'history':[0,1],'status':ans['status'],
 'steps':ans['execution']['steps'],'bool_guard':True,'state_count_sha256':hashlib.sha256(ans['execution']['source_initialization']['finite_state_count'].encode()).hexdigest(),
 'scope':'Finite bounded source dispatcher independently executed; seven-rule/radix lowering reviewed and consumed, no physical-clock inference.'})
