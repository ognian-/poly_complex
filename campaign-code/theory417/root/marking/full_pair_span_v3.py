"""Prospective full192 pair scan against the completed principal114 module."""
from sage.all import *
from pathlib import Path
from hashlib import sha256
from collections import defaultdict
from itertools import combinations
import json
D=Path(__file__).resolve().parent;ROOT=D.parents[3]
source='campaign-code/theory416/root/marking/principal114-compilation-v1.json'
x=json.loads((ROOT/source).read_text());A=matrix(ZZ,x['NS_class_matrix']);old=matrix(ZZ,x['relation_basis'])
cat=json.loads((ROOT/'campaign-code/theory409/root/marking/integral-cycle-catalog-v1.json').read_text())
G=matrix(ZZ,cat['primitive_NS_Gram'])
h=vector(ZZ,json.loads((ROOT/'campaign-code/theory413/root/marking/opposite-tau-sheets-output-v2.json').read_text())['hyperplane_NS_coordinates'])
degree=[ZZ(v*G*h) for v in A.rows()]
assert set(degree)=={1,2,4}
lookup=defaultdict(list)
for j,v in enumerate(A.rows()):lookup[tuple(v)].append(j)
opp={i:lookup[tuple(degree[i]*h-A[i])][0] for i in range(192) if lookup.get(tuple(degree[i]*h-A[i]))}
eligible=[i for i in range(192) if degree[i]==2]
buckets=defaultdict(list)
for i,j in combinations(eligible,2):buckets[tuple(A[i]+A[j])].append((i,j))
K=old.right_kernel().basis_matrix();Kp=matrix(GF(1009),K);pivots={};chosen=[];allpairs=[]
for pairs in buckets.values():
    for a,b in combinations(pairs,2):
        if len(set(a+b))<4:continue
        support=[dict(catalog_index=i,sheet_sign=1) for i in a]+[dict(catalog_index=i,sheet_sign=-1) for i in b]
        support_classes=[tuple(A[i]) for i in a]+[tuple(2*h-A[i]) for i in b]
        if len(set(support_classes))<4:continue
        v=vector(ZZ,192)
        for j in a:v[j]+=1
        for j in b:v[j]-=1
        assert v*A==0
        allpairs.append(v)
        rem=Kp.column(a[0])+Kp.column(a[1])-Kp.column(b[0])-Kp.column(b[1])
        for j in sorted(pivots):
            if rem[j]:rem-=rem[j]*pivots[j]
        if not rem.is_zero():
            j=rem.nonzero_positions()[0];rem/=rem[j];pivots[j]=rem
            chosen.append(dict(positive=list(a),negative=list(b),effective_support=support,vector=list(map(int,v))))
L=matrix(ZZ,list(old.rows())+[vector(ZZ,c['vector']) for c in chosen]).row_module()
LK=L.basis_matrix().right_kernel().basis_matrix()
assert all(v*LK.transpose()==0 for v in allpairs)
sat=L.saturation();index=L.index_in(sat)
def pin(p):
    b=Path(p).read_bytes();return dict(path=str(Path(p).relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
out=dict(schema='Theory417FullCatalogPairCandidates-v1',status='LATTICE-CANDIDATES-ONLY',automatic_promotions=0,
    inputs=[pin(ROOT/source),pin(Path(__file__))],eligible_divisors=eligible,opposite_indices=opp,
    candidate_count=len(allpairs),old_rank=old.rank(),combined_rank=L.rank(),saturation_index=int(index),
    new_independent_count=len(chosen),selected=chosen,remaining_full_catalog_rank=174-L.rank(),
    guard='No new principal functions before actual section restriction and nonzero exact minor, followed by full geometric divisor proof.')
p=D/'full-pair-span-v3.json';assert not p.exists();p.write_text(json.dumps(out,indent=2,default=int)+'\n')
print('eligible',len(eligible),'pairs',len(allpairs),'chosen',len(chosen),'rank',L.rank(),'index',index,flush=True)
