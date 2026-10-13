from pathlib import Path
from fractions import Fraction as Q
from itertools import product
from math import floor,ceil
import json,sys,subprocess
from sage.all import matrix,QQ,vector
sys.path.insert(0,'apoly');import theory348_integral as C
D=Path(__file__).parent;s=Path('campaign-code/theory386/integral-history/larger_stabilizer_v1.py').read_text();ns={'__file__':__file__};exec(s[:s.index('fixed={')],ns);f0,h,tau,rho=[ns[k]for k in('f0','h','tau','rho')];harm=lambda I:{C.cell_address(v,I):1 for v in C.VERTICES}
binary=str(D/'boolean-counter');subprocess.run(['g++','-O3','-std=c++20','campaign-code/theory391/integral-history/boolean_count_v1.cpp','-o',binary],check=True);actions={}
for a,b in [(1,0),(0,1),(1,1),(1,2)]:
 perm=[]
 for i in range(486):
  w={i:1}
  for _ in range(a):w=tau(2,w)
  for _ in range(b):w=rho(2,w)
  perm.append(next(iter(w)))
 actions[a,b]=perm
rows=[]
for pa,pb,pc in product([Q(1,4),Q(1,2),Q(3,4)],repeat=3):
 f=C.add((f0,1),(h,Q(49,100)),(harm((0,2)),pa),(harm((0,3)),pb),(harm((1,2)),pc));choices={a:list(range(ceil(f.get(a,0)-Q(1,2)),floor(f.get(a,0)+Q(1,2))+1))for a in range(486)};var=[a for a,c in choices.items()if len(c)>1];fixed={a:c[0]for a,c in choices.items()if len(c)==1 and c[0]};M=matrix(QQ,324,len(var),{(i,j):c for j,a in enumerate(var)for i,c in C.delta(2,{a:1}).items()});rhs=-vector(QQ,[C.delta(2,fixed).get(i,0)for i in range(324)]);base=M.augment(rhs);counts={}
 for key,gens in [('all',[]),('10',[(1,0)]),('01',[(0,1)]),('11',[(1,1)]),('12',[(1,2)]),('full',[(1,0),(0,1)])]:
  extra=[]
  for g in gens:
   for a,b in enumerate(actions[g]):
    if a!=b:extra.append([QQ(int(v==a)-int(v==b))for v in var]+[QQ(fixed.get(b,0)-fixed.get(a,0))])
  rr=(base.stack(matrix(QQ,extra))if extra else base).echelon_form();mat=rr[:,:len(var)];piv=list(mat.pivots());free=[i for i in range(len(var))if i not in piv]
  if any(all(rr[i,j]==0 for j in range(len(var)))and rr[i,len(var)]!=0 for i in range(rr.nrows())):counts[key]=dict(count=0,status='inconsistent');continue
  cons=[]
  for i,j in enumerate(piv):
   cs={k:-rr[i,k]for k in free if rr[i,k]};basev=rr[i,len(var)]+sum(v*choices[var[k]][0]for k,v in cs.items());assert all(v in[-1,1]for v in cs.values());lo=QQ(choices[var[j]][0])-basev;hi=QQ(choices[var[j]][-1])-basev;assert lo.denominator()==hi.denominator()==1;cons.append((sum(1<<free.index(k)for k,v in cs.items()if v==1),sum(1<<free.index(k)for k,v in cs.items()if v==-1),int(lo),int(hi)))
  inp=str(len(free))+' '+str(len(cons))+'\n'+'\n'.join(' '.join(map(str,c))for c in cons)+'\n';rec=dict(free_count=len(free),free_addresses=[var[i]for i in free],constraints=cons)
  if len(free)>30:rec.update(status='exact constraints retained; predeclared enumeration cap30',count=None)
  else:
   try:
    p=subprocess.run([binary],input=inp,text=True,capture_output=True,check=True,timeout=8);z=p.stdout.split();rec.update(status='complete exact Boolean enumeration',count=int(z[0]),nodes=int(z[2]))
   except subprocess.TimeoutExpired:rec.update(status='8second enumeration stop; no count inferred',count=None)
  counts[key]=rec
 rows.append(dict(parameters=list(map(str,[pa,pb,pc])),variable_count=len(var),counts=counts));print('stratum',pa,pb,pc,{k:(v.get('free_count'),v.get('count'))for k,v in counts.items()},flush=True)
(D/'three-wall-fan-v1.json').write_text(json.dumps(dict(schema='Theory395ThreeWallFan-v1',test=54,rows=rows,complete_strata=27,wall_equations=['pa=1/2','pb=1/2','pc=1/2'],proof='Each period is added to a disjoint orientation class. Thus all486 nearest-integer boxes are constant on each of27strata and only these3walls occur in(0,1)^3. All324closedness equations and exact subgroup equalities are reduced on each stratum. Completed counts are exact; unenumerated full fibers retain their literal Boolean constraints.',guard='A complete wall arrangement and several exact stabilizer counts do not imply the capped central total has been counted. Radius1/2 lower bound persists at unaffected halfinteger coordinates; positive full-fixed count supplies an attaining cochain.',next='Count the retained central Boolean systems with component decomposition or certified generating functions; preserve original equations and full C3² stabilizers.',automatic_promotions=0),sort_keys=True,indent=2)+'\n')
