"""Independent all-fixed-scheme norm check; no semisimple shortcut."""
from sage.all import *
from pathlib import Path
import json,time
D=Path(__file__).parent;start=time.time();K=GF(729,'a');g=K.multiplicative_generator();c=g**13
A=matrix(K,[[c,c,0],[-c**27,c**27,0],[0,0,1]])
B=matrix(K,[[1,0,0],[0,c,c],[0,-c**27,c**27]])
M=A*B;N=diagonal_matrix(K,[1,g**26,1])*M.apply_map(lambda x:x**27)
R=PolynomialRing(K,names=('s','t'));s,t=R.gens();cache={};traces=[]
def scheme_trace(C):
    first=next(a for a in C.list() if a);key=tuple(a/first for a in C.list())
    if key in cache:return cache[key]
    C=matrix(K,3,3,key);assert not C.is_scalar();length=0
    for v,cut in [(vector(R,[s,t,1]),[]),(vector(R,[s,1,t]),[t**56]),(vector(R,[1,s,t]),[s**56,t**56])]:
        w=C*v
        equations=[v[i]*w[j]-v[j]*w[i] for i,j in [(0,1),(0,2),(1,2)]]
        equations.append(sum(a**28 for a in v));equations.extend(cut)
        length+=R.ideal(equations).vector_space_dimension()
    cache[key]=2-length;return 2-length
total=0
for a in range(4):
 for b in range(14):
    P=diagonal_matrix(K,[g**(182*a),g**(52*b),1])
    for j in range(14):
     for k in range(7):
        Q=diagonal_matrix(K,[g**(52*j),g**(104*k),1])
        total+=scheme_trace(P*M.inverse()*Q*N)
    if b%7==0:print(a,b,len(cache),time.time()-start,flush=True)
assert total==-12
out=dict(schema='Theory410IndependentHermitianTraceNorm-v1',status='PASS',automatic_promotions=0,method='All 5488 deck products evaluated by fixed-scheme lengths on disjoint projective charts; no eigenvalue counting shortcut.',products=4*14*14*7,unique_fixed_schemes=len(cache),mixed_H1_trace=int(total),mixed_Rosati_pairing=int(total//2),elliptic_trace_norm=str((QQ(72)+total)/4),not_threefold_degree=True,seconds=time.time()-start)
(D/'Hermitian-norm-independent-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS all-scheme Hermitian norm',time.time()-start,flush=True)
