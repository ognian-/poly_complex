from pathlib import Path
from itertools import product
import json
D=Path(__file__).resolve().parent
basis=[('t',m)for m in range(16)]+[(q,i)for q in ['u','e','v']for i in range(81)]
one=('t',0)
def deg(x):return x[1].bit_count()if x[0]=='t'else {'u':1,'e':2,'v':3}[x[0]]
def smul(a,b):
 if a==one:return {b:1}
 if b==one:return {a:1}
 if a[0]==b[0]=='t':
  if a[1]&b[1]:return {}
  s=(-1)**sum((a[1]>>i)&1 and (b[1]>>j)&1 for i in range(4)for j in range(i))
  return {('t',a[1]|b[1]):s}
 if a[1]==b[1]and a[0]==b[0]=='e':return {('t',15):-1}
 if a[1]==b[1]and {a[0],b[0]}=={'u','e'}:return {('v',a[1]):-1}
 return {}
def df(a):return {('e',a[1]):1}if a[0]=='u'else {('t',15):1}if a[0]=='v'else {}
def F(a):return {a:1}if a[0]=='t'and a[1]!=15 else {('beta',a[1]):-1}if a[0]=='v'and a[1]else {}
def add(*terms):
 o={}
 for scale,d in terms:
  for x,c in d.items():o[x]=o.get(x,0)+scale*c
 return {x:c for x,c in o.items()if c}
def lin(fun,d):return add(*[(c,fun(x))for x,c in d.items()])
def tmul(a,b):
 if a==one:return {b:1}
 if b==one:return {a:1}
 if 'beta'in(a[0],b[0]):return {}
 return {x:c for x,c in smul(a,b).items()if x!=('t',15)}
def bilin(fun,a,b):return add(*[(x*y,fun(i,j))for i,x in a.items()for j,y in b.items()])
def K(a,b):return {('beta',a[1]):-1}if a[0]==b[0]=='e'and a[1]==b[1]and a[1]else {}
count=0
for a,b in product(basis,repeat=2):
 defect=add((1,bilin(tmul,F(a),F(b))),(-1,lin(F,smul(a,b))))
 rhs=add((1,bilin(K,df(a),{b:1})),((-1)**deg(a),bilin(K,{a:1},df(b))))
 assert defect==rhs,(a,b,defect,rhs);count+=1
# Non-unit source products never produce e; target positive products with beta vanish.
assert all(not any(x[0]=='e'for x in smul(a,b))for a,b in product(basis[1:],repeat=2))
triples=set()
for a,b in product([('e',i)for i in range(81)],repeat=2):
 triples.update([(one,a,b),(a,one,b),(a,b,one)])
for a,b,c in triples:
 assoc=add((1,bilin(K,smul(a,b),{c:1})),(-1,bilin(K,{a:1},smul(b,c))),(1,bilin(tmul,K(a,b),F(c))),(-(-1)**deg(a),bilin(tmul,F(a),K(b,c))))
 assert not assoc,(a,b,c,assoc)
# K outputs degree3, so every possible arity4 target product has degree6 and is zero.
assert all(not tmul(('beta',i),('beta',j))for i in range(1,81)for j in range(1,81))
out={'schema':'Theory433IndependentGysinSparseAllArity-v1','status':'PASS','A2_all_basis_pairs':count,'unit_arity3_triples':len(triples),'all_positive_arity3_terms_zero_by_support':True,'all_arity4_K_times_K_terms_zero':True,'arity_at_least5':'Every term contains F_n with n>=3, zero by definition.','scope':'Independent symbolic reconstruction of the actual displayed integral DGA and seam/residue image algebra. Actual cubical seam embedding and closed residues are inherited/local independently checked inputs; no filtered geometric E-infinity identification.','automatic_promotions':0}
(D/'gysin-symbolic-review-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS',count,len(triples))
