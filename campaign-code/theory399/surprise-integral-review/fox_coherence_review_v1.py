"""Fresh unaugmented Fox word and non-generator section associator checks."""
from pathlib import Path
from fractions import Fraction as Q
from collections import defaultdict
from itertools import product
import json
D=Path(__file__).resolve().parent;ROOT=D.parents[2]
src=json.loads((ROOT/'campaign-code/theory399/integral-history/unaugmented-fox-and-associator-v1.json').read_text())
G=[tuple(map(Q,g))for g in src['actual22generators']];one=(Q(1),Q(0),Q(0),Q(1))
def mm(a,b):return(a[0]*b[0]+a[1]*b[2],a[0]*b[1]+a[1]*b[3],a[2]*b[0]+a[3]*b[2],a[2]*b[1]+a[3]*b[3])
def inv(a):return(a[3],-a[1],-a[2],a[0])
def clean(x):return{k:v for k,v in x.items()if v}
def add(*xs):
 out=defaultdict(int)
 for x in xs:
  for k,v in x.items():out[k]+=v
 return clean(out)
def scale(x,c):return{k:c*v for k,v in x.items()if c*v}
def mult(a,b):
 out=defaultdict(int)
 for x,v in a.items():
  for y,w in b.items():out[mm(x,y)]+=v*w
 return clean(out)
def fox(word):
 d=[defaultdict(int)for _ in G];p=one
 for symbol in word:
  j=abs(symbol)-1
  if symbol>0:d[j][p]+=1;p=mm(p,G[j])
  else:p=mm(p,inv(G[j]));d[j][p]-=1
 return p,[clean(x)for x in d]
old=json.loads((ROOT/'campaign-code/theory397/integral-history/s-integer-original31-relators-v1.json').read_text());words=[r['amalgam_relator']for r in old['relators']]
rows=[fox(w)for w in words]
decode=lambda terms:{tuple(map(Q,g)):v for g,v in terms}
assert all(p==one for p,r in rows)
assert [r for p,r in rows]==[[decode(c)for c in r]for r in src['actual31FoxRows']]
w=[-22,9,4,-9];W,dw=fox(w);Wi=inv(W)
conj=lambda x:mm(mm(W,x),Wi)
J=[]
for j,g in enumerate(G):
 row=[add({W:1}if i==j else {},mult(add({one:1},{conj(g):-1}),dw[i]))for i in range(22)]
 assert row==fox(w+[j+1]+[-q for q in w[::-1]])[1];J.append(row)
checks=0
for p,r in rows:
 for i in range(22):
  lhs=add(*(mult({conj(g):v for g,v in r[j].items()},J[j][i])for j in range(22)))
  assert lhs==mult({W:1},r[i]);checks+=1
# Reconstruct all section defects, then fresh arbitrary-third triple checks.
section={tuple(g):tuple(map(Q,s))for g,s in src['quotient_section']};group=sorted(section)
mod=lambda a:tuple(int(x)%5 for x in a)
gm=lambda a,b:mod(mm(a,b))
def delta(a,b):return mm(mm(section[a],section[b]),inv(section[gm(a,b)]))
stored={(i,j):tuple(map(Q,n))for i,j,n in src['all14400defects']}
assert len(stored)==14400
for i,a in enumerate(group):
 for j,b in enumerate(group):assert delta(a,b)==stored[i,j] and mod(stored[i,j])==(1,0,0,1)
count=0
for ia,ib,ic in product([3,17,49,83],[8,37,62,113],[5,24,78,116]):
 a,b,c=group[ia],group[ib],group[ic];n=delta(b,c);conjn=mm(mm(section[a],n),inv(section[a]))
 assert mm(delta(a,b),delta(gm(a,b),c))==mm(conjn,delta(a,gm(b,c)));count+=1
out={'schema':'Theory399FoxIndependentReview-v1','automatic_promotions':0,'original31rows_reconstructed':True,'new_word':w,'new_unaugmented_coefficient_identities':checks,'all14400_section_defects':True,'new_non_generator_third_triples':count,'all_triple_written_proof':'Both cocycle sides cancel to s(a)s(b)s(c)s(abc)^-1; no finite sample is used to infer universal identity.','qualification':'All120 automorphisms act on concrete N matrices and its nerve. Original22generator outer words,31relation diskfillers, group-ring Smith transfer and based recorderG4/G5 coherence remain unconstructed.'}
(D/'fox-coherence-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS original31unaugmented rows, fresh682identities,14400sectiondefects,64newtriples')
