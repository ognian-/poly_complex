from pathlib import Path
from fractions import Fraction as Q
from itertools import product
from math import floor,ceil
import json,sys,subprocess
from sage.all import matrix,QQ,vector
sys.path.insert(0,'apoly');import theory348_integral as C
D=Path(__file__).parent;s=Path('campaign-code/theory386/integral-history/larger_stabilizer_v1.py').read_text();ns={'__file__':__file__};exec(s[:s.index('fixed={')],ns);f0,h,tau,rho=[ns[k]for k in('f0','h','tau','rho')];h02={C.cell_address(v,(0,2)):1 for v in C.VERTICES};h12={C.cell_address(v,(1,2)):1 for v in C.VERTICES};rows=[]
binary=str(D/'boolean-counter');subprocess.run(['g++','-O3','-std=c++20','campaign-code/theory391/integral-history/boolean_count_v1.cpp','-o',binary],check=True)
actions={}
for a,b in[(1,0),(0,1),(1,1),(1,2)]:
 perm=[]
 for i in range(486):
  w={i:1}
  for _ in range(a):w=tau(2,w)
  for _ in range(b):w=rho(2,w)
  perm.append(next(iter(w)))
 actions[a,b]=perm
for pa,pb in product([Q(1,4),Q(1,2),Q(3,4)],repeat=2):
 f=C.add((f0,1),(h,Q(49,100)),(h02,pa),(h12,Q(49,100)),({C.cell_address(v,(0,3)):1 for v in C.VERTICES},pb));choices={a:list(range(ceil(f.get(a,0)-Q(1,2)),floor(f.get(a,0)+Q(1,2))+1))for a in range(486)};var=[a for a,c in choices.items()if len(c)>1];fixed={a:c[0]for a,c in choices.items()if len(c)==1 and c[0]};M=matrix(QQ,324,len(var),{(i,j):c for j,a in enumerate(var)for i,c in C.delta(2,{a:1}).items()});rhs=-vector(QQ,[C.delta(2,fixed).get(i,0)for i in range(324)]);base=M.augment(rhs);cts={};inputs={}
 for key,gens in [('all',[]),('10',[(1,0)]),('01',[(0,1)]),('11',[(1,1)]),('12',[(1,2)]),('full',[(1,0),(0,1)])]:
  extra=[]
  for g in gens:
   perm=actions[g]
   for a,b in enumerate(perm):
    if a!=b:extra.append([QQ(int(v==a)-int(v==b))for v in var]+[QQ(fixed.get(b,0)-fixed.get(a,0))])
  aug=base.stack(matrix(QQ,extra))if extra else base;rr=aug.echelon_form();mat=rr[:,:len(var)];piv=list(mat.pivots());free=[i for i in range(len(var))if i not in piv]
  if any(all(rr[i,j]==0 for j in range(len(var)))and rr[i,len(var)]!=0 for i in range(rr.nrows())):cts[key]=0;inputs[key]={'inconsistent':True};continue
  cons=[]
  for i,j in enumerate(piv):
   cs={k:-rr[i,k]for k in free if rr[i,k]};basev=rr[i,len(var)]+sum(v*choices[var[k]][0]for k,v in cs.items());co={free.index(k):int(v)for k,v in cs.items()};assert all(v in[-1,1]for v in cs.values());lo=QQ(choices[var[j]][0])-basev;hi=QQ(choices[var[j]][-1])-basev;assert lo.denominator()==hi.denominator()==1;cons.append((sum(1<<k for k,v in co.items()if v==1),sum(1<<k for k,v in co.items()if v==-1),int(lo),int(hi)))
  inp=str(len(free))+' '+str(len(cons))+'\n'+'\n'.join(' '.join(map(str,c))for c in cons)+'\n';res=subprocess.run([binary],input=inp,text=True,capture_output=True,check=True);rrr=res.stdout.split();vals=dict(count=int(rrr[0]),nodes=int(rrr[2]),leaves=int(rrr[4]));cts[key]=vals['count'];inputs[key]=dict(free_addresses=[var[i]for i in free],constraints=cons,receipt=vals)
 print(pa,pb,'var',len(var),'counts',cts,flush=True)
 assert cts['all']>0;full=cts['full'];exact_order3={k:cts[k]-full for k in['10','01','11','12']};trivial=cts['all']-full-sum(exact_order3.values());assert trivial>=0 and trivial%9==0 and all(v%3==0 for v in exact_order3.values())
 rows.append(dict(parameters=[str(pa),str(pb)],radius='1/2',choices=choices,fixed_counts=cts,exact_stabilizer_counts=dict(full=full,order3=exact_order3,trivial=trivial),counter_inputs=inputs,lower_bound='An unaffectedhalf-integralcoordinate oftheactualf0 retainsdistanceatleast1/2toanyinteger; completepositivefibre attains it.'))
out=dict(schema='Theory394TwoIndependentWalls-v1',tests=[54],rows=rows,old_double_wall_count=19232896,proof='All486coordinateintervals atR1/2, all324closedness equationsand subgroupfixedequations areexactly reduced. TheBooleanbranchcounter exhaustseveryfreebinaryassignment. Fullstabilizerclasses inC3² followbysubtractingfullfixedpoints fromthefourorder3subgroups; pairwiseintersection isfullgroup.',guard='Nine exact strata representatives in0<pa,pb<1; allcoordinatechoiceintervals change onlyatpa=1/2 orpb=1/2, establishedbythecoordinatefloor/ceilformulas. Thuscomplete declaredtwo-parameterarrangement; noarbitraryfourperiodclassification.',automatic_promotions=0)
(D/'two-independent-wall-fibres-v1.json').write_text(json.dumps(out,sort_keys=True,indent=2,default=int)+'\n')
