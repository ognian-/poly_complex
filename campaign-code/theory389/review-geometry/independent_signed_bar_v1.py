"""Independent normalized bar and tensor differential checks on frozen full operands."""
from pathlib import Path
from itertools import product, permutations, combinations
from collections import defaultdict
import json,gzip
P=Path(__file__).parent; G=P.parent/'geometry'
characters=[(-1,1,1,1),(1,-1,1,1),(1,1,1,-1)]
def sum_into(out,key,n):
    out[key]+=n
    if not out[key]:del out[key]
def boundary(bar,char):
    v,paths=bar; n=len(paths); out=defaultdict(int)
    if not n:return out
    dest=tuple((v[i]+paths[0][i])%3 for i in range(4))
    transport=1
    for i in range(4):transport*=char[i]**((v[i]+paths[0][i])//3)
    sum_into(out,(dest,paths[1:]),transport)
    for j in range(n-1):
        merged=tuple(x+y for x,y in zip(paths[j],paths[j+1]))
        sum_into(out,(v,paths[:j]+(merged,)+paths[j+2:]),(-1)**(j+1))
    sum_into(out,(v,paths[:-1]),(-1)**n)
    return out
def shuffle(v,axes):
    return {(v,tuple(tuple(int(a==j) for j in range(4)) for a in order)):(-1)**sum(order[i]>order[j] for i in range(len(order)) for j in range(i+1,len(order))) for order in permutations(axes)}
counts=defaultdict(int)
for char in characters:
    for degree in range(1,5):
        for v in product(range(3),repeat=4):
            for axes in combinations(range(4),degree):
                lhs=defaultdict(int); rhs=defaultdict(int)
                for bar,c in shuffle(v,axes).items():
                    for face,d in boundary(bar,char).items():sum_into(lhs,face,c*d)
                for j,a in enumerate(axes):
                    nextv=list(v);nextv[a]=(nextv[a]+1)%3
                    for fv,sgn in [(tuple(nextv),char[a] if v[a]==2 else 1),(v,-1)]:
                        for bar,c in shuffle(fv,axes[:j]+axes[j+1:]).items():sum_into(rhs,bar,(-1)**j*sgn*c)
                assert lhs==rhs;counts[degree]+=1
pack=json.load(gzip.open(G/'signed-bar-full-operands-v1.json.gz'))
def decode(rows):
    return {tuple((tuple(v),tuple(tuple(p) for p in paths)) for v,paths in row['bars']):row['coefficient'] for row in rows}
F,Fd,lower=(decode(pack[k]) for k in ['F3','F3d','lower'])
def total_boundary(data):
    out=defaultdict(int)
    for tensor,c in data.items():
        before=0
        for j,bar in enumerate(tensor):
            for face,d in boundary(bar,characters[j]).items():sum_into(out,tensor[:j]+(face,)+tensor[j+1:],c*d*(-1)**before)
            before+=len(bar[1])
    return out
df=total_boundary(F); assert not total_boundary(df)
for k,v in Fd.items():sum_into(df,k,-v)
assert dict(df)==lower
out={'schema':'Theory389IndependentSignedBarReview-v1','frozen_degrees1_to3_checks':sum(counts[i] for i in [1,2,3]),'changed_degree4_checks':counts[4],'full_operand_terms':{k:len(pack[k]) for k in pack},'d_squared_full_F3_zero':True,'dF3_minus_F3d_equals_lower':True,'scope':'Directed path-category/bar chains with explicit winding and sign transports; no equivalence with the original unrestricted group bar or missing primitive projection.','automatic_promotions':0}
(P/'independent-signed-bar-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out))
