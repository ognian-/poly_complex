from sage.all import *
from pathlib import Path
from itertools import product
import json,hashlib,time
D=Path(__file__).parent; start=time.time(); R=PolynomialRing(QQ,'a'); K=NumberField(R.gen()**4+2,'a'); a=K.gen(); S=PolynomialRing(K,'z'); E=K.extension(S.gen()**2-a*a*S.gen()-1,'z'); z=E.gen(); T=PolynomialRing(E,'r'); L=E.extension(T.gen()**2-z,'r'); r=L.gen(); zz=L(z)
triples=list(product(range(8),repeat=3)); index={v:i for i,v in enumerate(triples)}
old=json.load(open('campaign-code/theory427/root/octic-projected-ideals-output-v1.json'))['cycle_equations']
P=[{tuple(e):L(E(c)) for e,c in row['full_primitive_polynomial']} for row in old]
seeds=json.load(open('campaign-code/theory429/geometry/octic-moving-planes-output-v1.json'))['basis']
joint=json.load(open('campaign-code/theory429/geometry/plane-joint-closure-output-v2.json'))
weights=[]; seed_checks=[]
def dft(w):
 a=list(map(L,w))
 for axis in range(3):
  b=[L(0)]*512
  for dst in triples:
   q=list(dst); s=L(0)
   for j in range(8): q[axis]=j; s+=a[index[tuple(q)]]*zz**(j*dst[axis])
   b[index[dst]]=s
  a=b
 return a
def polynomial(w):
 a=dft(w);return {(7-i,i-1,7-k,7-j,j-1,k-1):-512*r**(i+j+k)*a[index[i,j,k]] for i,j,k in product(range(1,8),repeat=3) if a[index[i,j,k]]}
for n,row in enumerate(seeds):
 w=[QQ(0)]*512
 for x in row['plane_weights']:w[index[tuple(x['root_exponents'])]]=QQ(x['coefficient'])
 target={}
 for c,p in zip(row['original64_weights'],P):
  for e,v in p.items():target[e]=target.get(e,L(0))+QQ(c)*v
 target={e:v for e,v in target.items() if v}
 assert polynomial(w)==target
 assert sum(w)==0 and sum(QQ(c) for c in row['original64_weights'])==4
 weights.append(w);seed_checks.append({'seed':n,'full_monomial_comparison':343,'ambient_correction':8})
 print('seed',n,flush=True)
def transform(w,typ,j):
 axis=j//2;gen=j%2;v=[QQ(0)]*512
 for t,c in zip(triples,w):
  b=list(t);a=t[axis]
  if typ=='left-fiber':b[axis]=(a+2)%8 if gen==0 else (-a-1)%8
  elif typ=='right-root-cover':b[axis]=(a+(2 if a%2==0 else -2))%8 if gen==0 else (a+(-1 if a%2==0 else 1))%8
  else:raise ValueError(typ)
  v[index[tuple(b)]]+=c
 return v
jointw=[];jointp=[]
for n,word in enumerate(joint['transport_words']):
 w=weights[word['seed']]
 for typ,j in word['actions']:w=transform(w,typ,j)
 p=polynomial(w);expected={tuple(e):L(E(c)) for e,c in joint['basis'][n]};assert p==expected
 jointw.append(w);jointp.append(p)
print('36 literal word checks',flush=True)
mons=sorted(set(e for p in P+jointp for e in p)); mat=lambda ps:matrix(L,[[p.get(e,0) for p in ps] for e in mons]); A=mat(P);B=mat(jointp);oldrank=A.rank();newrank=B.rank();union=A.augment(B).rank();assert (oldrank,newrank,union)==(36,36,66)
# Cup computation independent of residue comparison: complete shared-label formula.
G=matrix(QQ,512,512,lambda i,j: (1-(-7)**sum(a==b for a,b in zip(triples[i],triples[j])))/8)
W=matrix(QQ,weights);J=matrix(QQ,jointw);GG=W*G*W.T;assert GG.det()==2**56 and (J*G*J.T).rank()==36
# Closure follows from row-space of plane pairing matrix, not donor residue transformations.
space=(J*G).row_space(); closurechecks=0
for w in jointw:
 for typ in ['left-fiber','right-root-cover']:
  for j in range(4):assert vector(QQ,transform(w,typ,j))*G in space;closurechecks+=1
out={'status':'PASS','seed_checks':seed_checks,'joint_literal_words':len(jointw),'joint_closure_checks':closurechecks,'old_rank':oldrank,'plane_rank':newrank,'union_rank':union,'intersection':oldrank+newrank-union,'seed_cup_gram':[list(map(str,row)) for row in GG],'constant_germ_rank_from_reviewed_428':newrank+10-6,'curved_germ_rank_from_reviewed_428':newrank+12-6,'per_fibre_dimension_claim':False,'seconds':time.time()-start}
(D/'octic-independent-output-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n');print(json.dumps(out,default=int))
