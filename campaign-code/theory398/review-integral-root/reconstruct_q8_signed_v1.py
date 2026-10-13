"""Independent normalized bar differential and signed-relation identities."""
from pathlib import Path
from itertools import product
from collections import defaultdict
import json
from sage.all import matrix,ZZ,GF
D=Path(__file__).resolve().parent;R=D.parents[2]
def load(n):return json.loads((R/'campaign-code/theory398/integral-history'/n).read_bytes())
def mul(a,b):return tuple(int(v)%5 for v in (a[0]*b[0]+a[1]*b[2],a[0]*b[1]+a[1]*b[3],a[2]*b[0]+a[3]*b[2],a[2]*b[1]+a[3]*b[3]))
unit=(1,0,0,1)
def boundary(word):
 out=defaultdict(int);out[word[1:]]+=1;out[word[:-1]]+=(-1)**len(word)
 for i in range(len(word)-1):
  v=word[:i]+(mul(word[i],word[i+1]),)+word[i+2:]
  if unit not in v:out[v]+=(-1)**(i+1)
 return {k:v for k,v in out.items()if v}
def chain(rows):return {tuple(map(tuple,r['group_elements'])):int(r['coefficient'])for r in rows}
def delta(c):
 out=defaultdict(int)
 for word,a in c.items():
  for w,b in boundary(word).items():out[w]+=a*b
 return {k:v for k,v in out.items()if v}
j=load('q8-normalized-bar3-v1.json');z=chain(j['bar_chain']);b=chain(j['eightfold_boundary'])
assert not delta(z) and delta(b)=={k:8*v for k,v in z.items()}
group=[tuple(g)for g in j['group']if tuple(g)!=unit]
bas3=list(product(group,repeat=3));ind3={g:i for i,g in enumerate(bas3)}
bas4=list(product(group,repeat=4));d4=matrix(GF(2),343,2401,sparse=True)
for col,w in enumerate(bas4):
 for v,a in boundary(w).items():d4[ind3[v],col]=a
zc=matrix(GF(2),343,1,{(ind3[w],0):a for w,a in z.items()},sparse=True)
assert d4.augment(zc).rank()==d4.rank()+1
# Exact boundary proves order divides 8; the inherited H3=Z/8 plus this odd
# mod-2 class proves generator status. No fabricated coefficient transgression.
s=load('signed-next-relations-v1.json')
first=[matrix(ZZ,x)for x in s['degree9_first_multiplication']]
M=first[0].augment(first[1]).augment(first[2]);K=matrix(ZZ,s['kernel_basis']).transpose()
nexts=[matrix(ZZ,x)for x in s['next_relation_action']]
N=nexts[0].augment(nexts[1]).augment(nexts[2]);L=matrix(ZZ,s['next_relations']).transpose()
assert M.rank()==125 and K.rank()==160 and M*K==0
assert N.rank()==160 and L.rank()==176 and N*L==0
assert list(map(abs,N.smith_form()[0].diagonal()))==[1]*160
out=dict(schema='Theory398IndependentQ8SignedReview-v1',q8_cycle_terms=len(z),q8_eightfold_boundary_terms=len(b),q8_exact_cycle_and_eightfold_boundary=True,q8_mod2_not_boundary=True,signed_first_shape=list(M.dimensions()),signed_kernel_rank=160,all336_old_relations_span_without_torsion=True,next_relation_rank=176,transgression_order_correction='On H3(G), inclusion composed AFTER transfer equals index 15. The primary prose derivation has this order; one receipt reverses its English order.',automatic_promotions=0)
(D/'q8-signed-reconstruction-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n');print('PASS Q8 actual bar chain and odd generator; full signed next relation ranks and saturation')
