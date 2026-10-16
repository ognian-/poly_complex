"""Reconstruct the multiplied relation space at a different good place (151)."""
from sage.all import *
from pathlib import Path
from collections import defaultdict
import json, time, hashlib

D=Path(__file__).parent; started=time.time()
old=json.load(open('campaign-code/theory420/geometry/mixed-minimal-output-v1.json'))
syz=json.load(open('campaign-code/theory421/geometry/mixed-syzygies-output-v1.json'))
rows=syz['nonKoszul_syzygies']+old['explicit_exact_degree4_Koszul_syzygies']
k=GF(151); z0=k(32); c0=k(56)
assert z0*z0+z0+1==0 and c0**3==3
P=PolynomialRing(QQ, names=['c','z']+['X'+str(i) for i in range(16)])
R=PolynomialRing(k,16,'X')
def reduce_expression(expression):
    entries=defaultdict(lambda:k(0))
    for exponents,coefficient in P(expression).dict().items():
        entries[tuple(exponents[2:])]+=k(coefficient)*c0**exponents[0]*z0**exponents[1]
    return {e:a for e,a in entries.items() if a}
equations=[R(reduce_expression(f)) for f in old['equations']]
columns=[]; monomial_owner={}; parents=[]
def root(i):
    while parents[i]!=i:
        parents[i]=parents[parents[i]];i=parents[i]
    return i
def union(i,j):
    i,j=root(i),root(j)
    if i!=j:parents[j]=i
for relation in rows:
    parsed=[(r['generator'],reduce_expression(r['coefficient'])) for r in relation['terms']]
    assert sum((R(f)*equations[i] for i,f in parsed),R(0))==0
    for variable in range(16):
        col=defaultdict(lambda:k(0))
        for generator,terms in parsed:
            for monomial,coefficient in terms.items():
                exp=list(monomial);exp[variable]+=1
                col[(generator,tuple(exp))]+=coefficient
        col={m:a for m,a in col.items() if a}
        index=len(columns);parents.append(index);columns.append(col)
        for monomial in col:
            if monomial in monomial_owner:union(index,monomial_owner[monomial])
            else:monomial_owner[monomial]=index
blocks=defaultdict(list)
for i in range(len(columns)):blocks[root(i)].append(i)
details=[]
for indices in blocks.values():
    monomials=sorted({m for i in indices for m in columns[i]})
    locations={m:i for i,m in enumerate(monomials)}
    M=matrix(k,len(indices),len(monomials))
    for r,i in enumerate(indices):
        for monomial,coefficient in columns[i].items():M[r,locations[monomial]]=coefficient
    details.append({'rows':len(indices),'columns':len(monomials),'rank':int(M.rank())})
rank=sum(r['rank'] for r in details)
upper=8*binomial(18,3)+256*binomial(17,2)-(binomial(20,5)-2000)
assert len(rows)==2332 and len(columns)==37312 and rank==upper==27840
out={'status':'PASS','new_prime':151,'zeta_residue':32,'cuberoot3_residue':56,'exact_specialized_relation_checks':len(rows),'multiplied_relations':len(columns),'support_blocks':len(blocks),'rank':rank,'independent_char0_upper_bound':int(upper),'minimal_degree5_second_relations':len(columns)-rank,'block_details':details,'scope':'A second good place independently verifies the characteristic-zero rank sandwich; no coefficientwise lift of the modular kernel or full resolution','automatic_promotions':0,'seconds':time.time()-started}
(D/'independent-mixed-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({k:v for k,v in out.items() if k!='block_details'},indent=2))
