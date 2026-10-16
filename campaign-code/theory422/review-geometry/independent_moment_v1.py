"""Independent direct shuffle-definition checker, not the producer's Hom differential."""
from sage.all import *
from itertools import product, permutations, combinations
from pathlib import Path
import json, time

D=Path(__file__).parent
started=time.time()
R=PolynomialRing(QQ,'g'); g=R.gen(); K=R.fraction_field()
zero=vector(K,6)
degrees=[0,0,0,1,1,1]
matrices=[matrix(K,[[1,0],[0,-1]]),matrix(K,[[0,1],[0,0]]),matrix(K,[[0,0],[1,0]])]
T=matrix(K,[[1,g],[0,1]])
P=matrix(K,[[1,0],[0,0]])
def embed(M,deg):
    if deg not in (0,1):
        assert M==0
        return zero
    ans=vector(K,6)
    ans[3*deg:3*deg+3]=[M[0,0],M[0,1],M[1,0]]
    return ans
ops={1:{},2:{},3:{},4:{}}
for a in range(6):
    ops[1][(a,)]=embed(T*matrices[a%3]*T.inverse()-matrices[a%3],1) if a<3 else zero
for a,b in product(range(6),repeat=2):
    A,B=matrices[a%3],matrices[b%3]
    if a<3 and b<3: C=A*B-B*A
    elif a<3 and b>=3: C=A*B-B*T*A*T.inverse(); C-=C.trace()*P
    elif a>=3 and b<3: C=-B*A+A*T*B*T.inverse(); C-=C.trace()*P
    else: C=zero_matrix(K,2)
    ops[2][(a,b)]=embed(C,degrees[a]+degrees[b])
for n,path,key in [(3,'campaign-code/theory421/geometry/moment-full-homotopy-output-v1.json','skew_values'),(4,'campaign-code/theory422/geometry/moment-arity4-output-v2.json','arity4_nonzero_values')]:
    for r in json.load(open(path))[key]:
        inds=tuple(3*d+j for d,j in zip(r['degrees'],r['basis_indices']))
        deg=sum(r['degrees'])+2-n
        v=vector(K,6)
        if n==3: assert K(r['value'][3])==-K(r['value'][0])
        if deg in (0,1): v[3*deg:3*deg+3]=[K(x) for x in r['value'][:3]]
        else: assert all(K(x)==0 for x in r['value'])
        ops[n][inds]=v

def chi(perm,inputs):
    parity=sum(1+degrees[inputs[perm[a]]]*degrees[inputs[perm[b]]]
               for a in range(len(perm)) for b in range(a+1,len(perm)) if perm[a]>perm[b])
    return (-1)**parity

def identity(inputs,which=(1,2,3,4)):
    N=len(inputs); ans=vector(K,6)
    for i in range(1,N+1):
        j=N+1-i
        if i not in which or j not in which: continue
        for first in combinations(range(N),i):
            perm=first+tuple(a for a in range(N) if a not in first)
            inner=ops[i].get(tuple(inputs[a] for a in first),zero)
            remainder=tuple(inputs[a] for a in perm[i:])
            sign=(-1)**(i*(j-1))*chi(perm,inputs)
            for b,coefficient in enumerate(inner):
                if coefficient: ans += sign*coefficient*ops[j].get((b,)+remainder,zero)
    return ans

counts={}
for n in (2,3,4):
    tests=list(product(range(6),repeat=n))
    failures=[xx for xx in tests if identity(xx)!=0]
    assert not failures,(n,failures[:1])
    counts[n]=len(tests)
skew_tests=0
for n in (3,4):
    for xx in product(range(6),repeat=n):
        for j in range(n-1):
            yy=list(xx);yy[j],yy[j+1]=yy[j+1],yy[j]
            sign=-(-1)**(degrees[xx[j]]*degrees[xx[j+1]])
            assert ops[n].get(tuple(yy),zero)==sign*ops[n].get(xx,zero)
            skew_tests+=1
obs=[]
for xx in product(range(6),repeat=4):
    v=identity(xx,which=(2,3))
    at0=vector(QQ,[c(g=0) for c in v])
    if at0: obs.append({'input_indices':list(xx),'value':list(map(str,at0))})
assert len(obs)==216
assert identity((0,1,2,3),which=(2,3)).subs(g=0)==vector(QQ,[2,0,0,0,0,0])
out={'status':'PASS','method':'Unified six-dimensional direct L-infinity shuffle definition, independent of producer dt and contraction implementation','symbolic_identity_counts':counts,'adjacent_skew_tests':skew_tests,'g0_obstruction_count':len(obs),'g0_explicit_witness':{'inputs':['H0','E0','F0','H1'],'value':'2 H0'},'scope':'Exact retained operations through arity four over Q(g); no all-arity, integral, Floer or native assertion','automatic_promotions':0,'seconds':time.time()-started}
(D/'independent-moment-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
