"""Actual original addressed twist and AUXILIARY completed-torus contraction.

No original fourth cell is added. Both incidence and tensor matrices are
independently implemented here; no author code or atlas runtime is invoked.
"""
from pathlib import Path
from itertools import combinations, product
from collections import defaultdict
from hashlib import sha256
import json
from sage.all import ZZ, matrix, identity_matrix

OUT=Path(__file__).resolve().parent;ROOT=OUT.parents[3]
V=list(product(range(3),repeat=4)); vi={v:i for i,v in enumerate(V)}
AX={d:list(combinations(range(4),d)) for d in range(5)}
count=[81*len(AX[d]) for d in range(5)]
checks=[]
def ck(n,v):
    assert bool(v),n;checks.append(dict(name=n,passed=True))
def address(v,I):return len(AX[len(I)])*vi[v]+AX[len(I)].index(I)
def decode(d,i):
    v,j=divmod(i,len(AX[d]));return V[v],AX[d][j]
def nonzero(entries):return {ij:int(c) for ij,c in entries.items() if c}

# Build D from the actual signed cubical incidence and the stated front/back
# Serre cup. The only nonzero chi-front face is axis0 at coordinate2.
def direct(d):
    entries=defaultdict(int)
    for target in range(count[d+1]):
        v,K=decode(d+1,target)
        for k,j in enumerate(K):
            face=K[:k]+K[k+1:]
            upper=tuple((x+int(i==j))%3 for i,x in enumerate(v))
            entries[target,address(upper,face)]+=(-1)**k
            entries[target,address(v,face)]-=(-1)**k
        if 0 in K and v[0]==2:
            back=(0,)+v[1:]
            entries[target,address(back,K[1:])]+=1
    return matrix(ZZ,count[d+1],count[d],nonzero(entries),sparse=True)

A=matrix(ZZ,[[-1,1,0],[0,-1,1],[2,0,-1]])
B=matrix(ZZ,[[-1,1,0],[0,-1,1],[1,0,-1]])
ck('first-circle-wrap2-determinant1',A.det()==1)
Ai=A.inverse().change_ring(ZZ)
ck('first-circle-integral-inverse',A*Ai==identity_matrix(ZZ,3) and Ai*A==identity_matrix(ZZ,3))

# Independent tensor differential: input degree per coordinate is 0/1;
# axis order0<1<2<3 contributes the standard tensor Koszul sign.
def tensor(d):
    entries=defaultdict(int)
    for source in range(count[d]):
        v,I=decode(d,source)
        for j in range(4):
            if j in I:continue
            sign=(-1)**sum(i<j for i in I)
            circle=A if j==0 else B
            K=tuple(sorted(I+(j,)))
            for edge in range(3):
                coefficient=int(circle[edge,v[j]])*sign
                if coefficient:
                    w=v[:j]+(edge,)+v[j+1:]
                    entries[address(w,K),source]+=coefficient
    return matrix(ZZ,count[d+1],count[d],nonzero(entries),sparse=True)

def contraction(d):
    entries={}
    for source in range(count[d]):
        v,I=decode(d,source)
        if 0 not in I:continue
        K=I[1:]
        for vertex in range(3):
            c=int(Ai[vertex,v[0]])
            if c:entries[address((vertex,)+v[1:],K),source]=c
    return matrix(ZZ,count[d-1],count[d],entries,sparse=True)

D=[direct(d) for d in range(4)]
H=[None]+[contraction(d) for d in range(1,5)]
ranks=[];smith=[]
for d in range(4):
    ck('actual-vs-tensor-all-entries-degree'+str(d),D[d]==tensor(d))
    ranks.append(int(D[d].rank()))
    # Selective exact Smith checks; dimensions are finite and fixed.
    diagonal=D[d].dense_matrix().smith_form()[0]
    factors=[abs(int(diagonal[i,i])) for i in range(min(diagonal.dimensions())) if diagonal[i,i]]
    smith.append(factors)
    ck('integral-Smith-allunit-degree'+str(d),factors==[1]*ranks[d])
    if d<3:ck('actual-twist-square-degree'+str(d),not D[d+1]*D[d])
for d in range(5):
    result=matrix(ZZ,count[d],count[d],sparse=True)
    if d<4:result+=H[d+1]*D[d]
    if d>0:result+=D[d-1]*H[d]
    ck('full-auxiliary-integral-contraction-degree'+str(d),result==identity_matrix(ZZ,count[d]))
ck('full-twist-ranks',ranks==[81,243,243,81])
native_h=[count[d]-(ranks[d-1] if d else 0)-(ranks[d] if d<3 else 0) for d in range(4)]
ck('native-twisted-homology-free-ranks',native_h==[0,0,0,81])
ck('native-Euler-check',sum((-1)**d*count[d] for d in range(4))==-81)

# D3 maps the native C3 MODULE into the AUXILIARY C4 module. Its surjectivity
# and integral right inverse identify coker(original D2) with auxiliary Z81.
ck('auxiliary-top-surjective-integral-section',D[3]*H[4]==identity_matrix(ZZ,81))
ck('auxiliary-top-kernel-imD2-contraction',H[4]*D[3]+D[2]*H[3]==identity_matrix(ZZ,324))

def encode(M):
    return [[int(i),int(j),int(c)] for (i,j),c in sorted(M.dict().items()) if c]
out=dict(schema='Theory365IndependentFullNativeTwist-v1',automatic_promotions=0,
    authority='exact complete addressed integral matrices and contraction; separate written receiver-local proof; root admission pending',
    original_receiver=dict(degrees=[0,1,2,3],ranks=count[:4],native_fourth_cells_added=0),
    auxiliary_receiver=dict(name='completed four-torus COCHAIN comparison only',ranks=count,original_receiver_mutated=False),
    cochain_convention='front/back cubical Serre; delta is transpose of signed upper-minus-lower cubical incidence; axes ordered0<1<2<3',
    first_circle_matrix=[list(map(int,row)) for row in A],first_circle_inverse=[list(map(int,row)) for row in Ai],
    actual_sparse_differentials=[dict(degree=d,shape=list(D[d].dimensions()),entries=encode(D[d]),native=d<3) for d in range(4)],
    auxiliary_sparse_homotopies=[dict(degree=d,shape=list(H[d].dimensions()),entries=encode(H[d])) for d in range(1,5)],
    differential_ranks=ranks,nonzero_Smith_factors=smith,original_twisted_homology='H0=H1=H2=0;H3=Z81 integrally',
    checks=checks,summary=dict(check_count=len(checks),author_checker_invocations=0,Source_backend_instances=0),
    scope_boundary='Not an integral rank-one flat local system: wrap multiplier2 is not a unit; no subgroup cocycle, building or propertyT claim')
dest=OUT/'full-twist-receipt-v1.json'
if dest.exists():raise FileExistsError(dest)
dest.write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(dict(check_count=len(checks),ranks=ranks,Smith_nonzero_counts=[len(t) for t in smith],original_homology=native_h)))
