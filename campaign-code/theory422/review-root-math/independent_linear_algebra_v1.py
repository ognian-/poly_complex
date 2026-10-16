from sage.all import QQ, PolynomialRing, matrix
from pathlib import Path
from itertools import product
from hashlib import sha256
import json

P=Path('campaign-code/theory422/review-root-math')
data=json.loads(Path('campaign-code/theory422/root/ns-elliptic-rr-output-v2.json').read_text())
R=PolynomialRing(QQ,'v');v=R.gen()
ranks=[]
for block in data['blocks']:
    bs=block['basis'];dim=block['dimension']
    if not dim:
        ranks.append(0);continue
    assert len({b['denominator'] for b in bs})==1
    polynomials=[(R(b['a']),R(b['b'])) for b in bs]
    maxdeg=max(max(a.degree(),b.degree()) for a,b in polynomials)
    M=matrix(QQ,[[a[n] for n in range(maxdeg+1)]+[b[n] for n in range(maxdeg+1)] for a,b in polynomials])
    assert M.rank()==dim
    ranks.append(int(M.rank()))
assert sum(ranks)==49

# Verify field inverse without importing root symbolic code.
S=PolynomialRing(QQ,names=('x','y','z')); x,y,z=S.gens()
Y=x+y+z;U=x*x+y*y+z*z;T=x*y*z
for a,b,c in [(x,y,z),(y,z,x),(z,x,y)]:
    assert a*(Y*Y+2*a*a-U)==2*Y*a*a+2*T
    assert Y*Y+2*a*a-U==2*(a+b)*(a+c)

# Character-space projectors in the regular representation, not group-ring
# multiplication from the candidate. Real rational matrices suffice.
G=list(product(range(3),repeat=2));n=9
perm=[]
for a,b in G:
    perm.append(matrix(QQ,n,n,lambda i,j:int(G[i]==((G[j][0]+a)%3,(G[j][1]+b)%3))))
EG=sum(perm)/9
Es=[];genera=[]
for a,b in [(1,0),(0,1),(1,1),(1,2)]:
    E=sum(perm[i] for i,g in enumerate(G) if (a*g[0]+b*g[1])%3==0)/3-EG
    assert E*E==E and E*EG==0 and E.rank()==2
    assert all(E*F==0 for F in Es)
    Es.append(E)
    # Branch orders of z=s^a*p^b at B,P,J3 on Eprime.
    branch_count=8*int((-2*(a+b))%3!=0)+4*int(a%3!=0)+4*int(b%3!=0)
    genera.append(1+branch_count)
assert EG+sum(Es)==matrix.identity(QQ,9)
assert genera==[13,13,17,9]
assert 1+sum(g-1 for g in genera)==49

out=dict(schema='Theory422IndependentNSRankAndProjectorChecks-v1',automatic_promotions=0,
    basis_ranks=ranks,total_rank=49,original_radical_inverses_verified=3,
    rational_regular_representation_projector_ranks=[int(EG.rank())]+[int(E.rank()) for E in Es],
    quotient_genera=genera,jacobian_dimension=49,status='PASS')
raw=(json.dumps(out,indent=2,sort_keys=True)+'\n').encode();path=P/'independent-linear-algebra-output-v1.json';path.write_bytes(raw)
print(json.dumps(dict(path=str(path),bytes=len(raw),sha256=sha256(raw).hexdigest(),status='PASS')))
