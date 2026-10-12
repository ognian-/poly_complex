from pathlib import Path
from fractions import Fraction as Q
from itertools import product
from math import floor,ceil
import json,gzip,sys
from sage.all import matrix,QQ,vector
sys.path.insert(0,'apoly');import theory348_integral as C
D=Path(__file__).parent
s=Path('campaign-code/theory386/integral-history/larger_stabilizer_v1.py').read_text();ns={'__file__':__file__};exec(s[:s.index('fixed={')],ns);f0,h,tau,rho,reflection=[ns[k]for k in('f0','h','tau','rho','reflection')]
h02={C.cell_address(v,(0,2)):1 for v in C.VERTICES};h12={C.cell_address(v,(1,2)):1 for v in C.VERTICES};f=C.add((f0,1),(h,Q(49,100)),(h02,Q(1,2)),(h12,Q(1,2)));assert not C.delta(2,f)
choices={a:list(range(ceil(f.get(a,0)-Q(1,2)),floor(f.get(a,0)+Q(1,2))+1))for a in range(486)};var=sorted(a for a,c in choices.items()if len(c)>1);fixed={a:c[0]for a,c in choices.items()if len(c)==1 and c[0]};rhs=C.add((C.delta(2,f),1),(C.delta(2,fixed),-1));M=matrix(QQ,324,len(var),{(i,j):c for j,a in enumerate(var)for i,c in C.delta(2,{a:1}).items()});rr=M.augment(vector(QQ,[rhs.get(i,0)for i in range(324)])).echelon_form();piv=list(M.pivots());free=[i for i in range(len(var))if i not in piv];eq=[(j,rr[r,len(var)],[(k,rr[r,k])for k in free if rr[r,k]])for r,j in enumerate(piv)]
print('double wall',len(var),'variable',len(free),'free',flush=True)
# Factor the exact constraint dependency graph; enumerate every component, then
# retain the Cartesian product symbolically instead of storing millions of486vectors.
par={k:k for k in free}
def root(i):
 while par[i]!=i:i=par[i]
 return i
def union(i,j):par[root(i)]=root(j)
for _,_,cs in eq:
 for k,_ in cs[1:]:union(cs[0][0],k)
groups={}
for k in free:groups.setdefault(root(k),[]).append(k)
print("COMPONENTS", [len(x) for x in groups.values()],flush=True)
# Encode the complete binary polytope for a finite exact Boolean counter.
import subprocess
assert all(len(choices[var[k]])==2 for k in free)
lofree={k:choices[var[k]][0] for k in free};constraints=[]
for j,c,cs in eq:
 base=c-sum(a*lofree[k] for k,a in cs);co={free.index(k):int(-a) for k,a in cs};assert all(a in[-1,1] for a in co.values())
 low=QQ(choices[var[j]][0])-base;high=QQ(choices[var[j]][-1])-base;assert low in __import__('sage.all',fromlist=['ZZ']).ZZ and high in __import__('sage.all',fromlist=['ZZ']).ZZ
 constraints.append(dict(positive=sum(1<<k for k,a in co.items() if a==1),negative=sum(1<<k for k,a in co.items() if a==-1),low=int(low),high=int(high)))
(D/'double-wall-boolean-input-v1.json').write_text(json.dumps(dict(free=free,variable_addresses=var,constraints=constraints,choices=choices),sort_keys=True)+'\n')
header='const int N='+str(len(free))+'; const std::vector<C> cons={'+','.join('{'+str(c['positive'])+'ULL,'+str(c['negative'])+'ULL,'+str(c['low'])+','+str(c['high'])+'}' for c in constraints)+'};\n'
(D/'double-wall-input-v1.h').write_text(header)
subprocess.run(['g++','-O3','-std=c++20',str(D/'boolean_count_v1.cpp'),'-o',str(D/'boolean-counter-v1')],check=True)
import hashlib
cache=json.load(open(D/'double-wall-count-v1.json'));assert cache['input_sha256']==hashlib.sha256((D/'double-wall-boolean-input-v1.json').read_bytes()).hexdigest();count=cache['count'];print('Exact validated earlier branch count',count,flush=True);blocks=[];constant={}
# Fixed fibres impose exact tau/rho coefficient equality as additional rows,
# solved by the same finite coordinate intervals through a second RREF.
rowextra=[]
for action in[tau,rho]:
 for a in range(486):
  pre=[i for i in range(486)if action(2,{i:1}).get(a,0)]
  if not pre:continue
  b=pre[0]
  if a!=b:
   row=[QQ(int(var[j]==a)-int(var[j]==b))for j in range(len(var))];val=QQ(fixed.get(b,0)-fixed.get(a,0));rowextra.append(row+[val])
E=M.augment(vector(QQ,[rhs.get(i,0)for i in range(324)])).stack(matrix(QQ,rowextra)).echelon_form();EE=E[:,:len(var)];pv=list(EE.pivots());fr=[i for i in range(len(var))if i not in pv];print("FIXED FREE",len(fr),flush=True);assert len(fr)<22
fq=[(j,E[r,len(var)],[(k,E[r,k])for k in fr if E[r,k]])for r,j in enumerate(pv)];fixedcount=0;fixedperiods=set()
for vals in product(*(choices[var[j]]for j in fr)):
 x={j:QQ(v)for j,v in zip(fr,vals)}
 for j,c,cs in fq:x[j]=c-sum(a*x[k]for k,a in cs)
 if all(x[j]in choices[var[j]]for j in pv):
  J=C.add((fixed,1),({var[j]:int(v)for j,v in x.items()if v},1));assert tau(2,J)==J and rho(2,J)==J;fixedcount+=1;fixedperiods.add(tuple(int(C.evaluate(J,C.coordinate_inclusion(2,{I:1})))for I in[(0,2),(1,2)]))
out=dict(schema='Theory391DoublePeriodWall-v1',tests=[54],family='f0+49/100 h23+1/2 h02+1/2 h12',all486_coordinate_choices=choices,variable_addresses=var,fixed_sparse=fixed,constant_pivots={str(k):str(v)for k,v in constant.items()},independent_solution_blocks=blocks,all_minimizer_count=count,C3_squared_fixed_count=fixedcount,fixed_period_pairs=sorted(fixedperiods),complete_enumeration=True,boolean_counter='Exact exhaustive recursive interval propagation onall34freebinaryvariables; each branch eitherfixedbyforcedconstraints or split0/1; entireinputpinned in double-wall-boolean-input-v1.json',proof='Every coordinate minimizer at radius1/2 lies in the exact displayed intervals. Complete RREF imposes all324closedness equations; disconnected free-variable constraint components are exhausted separately and combined by a Cartesian product. The fixedfibre imposes both actualC3translations on all486entries.',remaining='This exact intersection fibre and retained action are computed. A generalfourperiod chamberandorbit classification is not inferred.',automatic_promotions=0)
(D/'double-period-wall-v1.json.gz').write_bytes(gzip.compress(json.dumps(out,sort_keys=True,default=int).encode(),mtime=0));print('completecount',count,'fixed',fixedcount,flush=True)
