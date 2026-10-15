from sage.all import *
from pathlib import Path
from itertools import combinations
from collections import defaultdict
from hashlib import sha256
import json
D=Path(__file__).parent
p='campaign-code/theory415/root/marking/catalog-section-expansion-output-v1.json'
x=json.load(open(p));A=matrix(ZZ,x['NS_class_matrix']);old=matrix(ZZ,x['relation_basis'])
h=vector(ZZ,json.load(open('campaign-code/theory413/root/marking/opposite-tau-sheets-output-v2.json'))['hyperplane_NS_coordinates'])
opp={i:next(j for j in range(96) if A[j]==2*h-A[i]) for i in range(96)}
buckets=defaultdict(list)
for i,j in combinations(range(96),2):buckets[tuple(A[i]+A[j])].append((i,j))
L=old.row_module();selected=[];candidates=0
K=old.right_kernel().basis_matrix();Kp=matrix(GF(1009),K);pivots={};allpairs=[]
for pairs in buckets.values():
 for x,y in combinations(pairs,2):
  if len(set(x+y))<4:continue
  support=list(x)+[opp[j] for j in y]
  if len(set(support))<4:continue
  v=vector(ZZ,192)
  for j in x:v[j]+=1
  for j in y:v[j]-=1
  assert v*A==0;candidates+=1
  allpairs.append((x,y))
  rem=Kp.column(x[0])+Kp.column(x[1])-Kp.column(y[0])-Kp.column(y[1])
  for j in sorted(pivots):
   if rem[j]:rem-=rem[j]*pivots[j]
  if not rem.is_zero():
   j=rem.nonzero_positions()[0];rem/=rem[j];pivots[j]=rem
   selected.append({'positive':list(x),'negative':list(y),'effective_support':support,'vector':list(map(int,v))})
L=matrix(ZZ,list(old.rows())+[vector(ZZ,z['vector']) for z in selected]).row_module()
KF=L.basis_matrix().right_kernel().basis_matrix()
for x,y in allpairs:assert KF.column(x[0])+KF.column(x[1])-KF.column(y[0])-KF.column(y[1])==0
print('selected',len(selected),'rank',L.rank(),flush=True)
sat=L.saturation();index=sat.index_in(L) if False else L.index_in(sat)
o=dict(schema='Theory416SquarefreePairRelationCandidates-v4',status='LATTICE_CANDIDATES_ONLY',automatic_promotions=0,input=dict(path=p,bytes=Path(p).stat().st_size,sha256=sha256(Path(p).read_bytes()).hexdigest()),candidate_count=candidates,old_rank=old.rank(),combined_rank=L.rank(),saturation_index=int(index),new_independent_count=len(selected),selected=selected,remaining_full_catalog_rank=174-L.rank(),guard='No additional function is claimed before its actual restriction matrix and nonzero cofactor certificate are constructed.')
(D/'pair-relation-span-v4.json').write_text(json.dumps(o,indent=2,default=int)+'\n')
print(json.dumps({k:v for k,v in o.items() if k not in ['selected','input']},default=int))
