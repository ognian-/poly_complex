"""Literal integral group-ring Fox identities and quotient-lift associator."""
from fractions import Fraction as Q
from collections import Counter,deque
from pathlib import Path
from itertools import product
import json
D=Path(__file__).parent;I=(1,0,0,1);S=(0,-1,1,0);U=(0,-1,1,1)
def mul(a,b):return(a[0]*b[0]+a[1]*b[2],a[0]*b[1]+a[1]*b[3],a[2]*b[0]+a[3]*b[2],a[2]*b[1]+a[3]*b[3])
def inv(a):return(a[3],-a[1],-a[2],a[0])
def ev(w,G):
 x=I
 for a in w:x=mul(x,G[abs(a)-1]if a>0 else inv(G[-a-1]))
 return x
def plus(a,b):
 c=a.copy()
 for k,v in b.items():c[k]+=v
 return Counter({k:v for k,v in c.items()if v})
def times(a,b):
 c=Counter()
 for x,v in a.items():
  for y,w in b.items():c[mul(x,y)]+=v*w
 return Counter({k:v for k,v in c.items()if v})
def single(g):return Counter({g:1})
def conj(w,g):return mul(mul(w,g),inv(w))
def phi(w,a):return Counter({conj(w,g):v for g,v in a.items()})
def fox(word,G):
 x=I;rows=[Counter()for _ in G]
 for a in word:
  j=abs(a)-1
  if a>0:rows[j]=plus(rows[j],single(x));x=mul(x,G[j])
  else:x=mul(x,inv(G[j]));rows[j]=plus(rows[j],Counter({x:-1}))
 return x,rows
old=json.load(open('campaign-code/theory397/integral-history/s-integer-original31-relators-v1.json'));base=[ev(w,[S,U])for w in old['vertex_free_basis_words']]
G=base+[(g[0],Q(g[1],2),2*g[2],g[3])for g in base]
rels=[r['amalgam_relator']for r in old['relators']];F=[fox(r,G)for r in rels];assert all(x==I for x,r in F)
# Fundamental Fox boundary identity uses left Fox coefficients.
for word in rels:
 g,f=fox(word,G);v=Counter()
 for a,x in zip(f,G):v=plus(v,times(a,plus(single(x),Counter({I:-1}))))
 assert v==plus(single(g),Counter({I:-1}))
words=[[1,2,-1,-2],[5,-11,3],[1,-4,12,-1]];checks=[]
for word in words:
 w,dw=fox(word,G);J=[]
 for j,x in enumerate(G):
  wi=conj(w,x);row=[]
  for i in range(22):row.append(plus(single(w)if i==j else Counter(),times(plus(single(I),Counter({wi:-1})),dw[i])))
  assert row==fox(word+[j+1]+[-x for x in word[::-1]],G)[1];J.append(row)
 for rid,(_,fr)in enumerate(F):
  for i in range(22):
   lhs=Counter()
   for j in range(22):lhs=plus(lhs,times(phi(w,fr[j]),J[j][i]))
   assert lhs==times(single(w),fr[i])
 checks.append({'conjugating_word':word,'actual_matrix':list(map(str,w)),'unaugmented_coefficient_identities':31*22,'nonzero_Fox_terms':sum(len(x)for row in J for x in row),'J':[[(list(map(str,g)),v)for g,v in sorted(a.items())]for row in J for a in row]})
# Actual quotient section through SL2(Z); defects remain in the actual principal5kernel.
mod=lambda g:tuple(int(x)%5 for x in g)
section={mod(I):I};q=deque([mod(I)])
while q:
 a=q.popleft()
 for b in[S,U]:
  g=mul(section[a],b);k=mod(g)
  if k not in section:section[k]=g;q.append(k)
assert len(section)==120
GG=sorted(section);idx={g:i for i,g in enumerate(GG)};prod=lambda a,b:mod(mul(a,b))
def defect(a,b):return mul(mul(section[a],section[b]),inv(section[prod(a,b)]))
ns={(a,b):defect(a,b)for a in GG for b in GG};assert all(mod(n)==mod(I)for n in ns.values())
count=0
for a,b,c in product(GG,GG,[mod(S),mod(U)]):
 assert mul(ns[a,b],ns[prod(a,b),c])==mul(conj(section[a],ns[b,c]),ns[a,prod(b,c)]);count+=1
non=next((a,b,n)for(a,b),n in ns.items()if n!=I and any(conj(n,x)!=x for x in G))
# A strict quotient action fails on this actual original generator; a natural transformation by n repairs it.
a,b,n=non;x=next(x for x in G if conj(n,x)!=x)
lhs=conj(section[a],conj(section[b],x));rhs=conj(section[prod(a,b)],x);assert lhs!=rhs and lhs==conj(n,rhs)
def enc(g):return list(map(str,g))
out={'schema':'Theory399OriginalUnaugmentedFoxAndWeakQuotient-v1','actual_ring':'Z[N], N=ker(SL2(Z[1/2])->SL2(F5)); coefficients stored as exact2x2 rational matrices','actual22generators':list(map(enc,G)),'actual31FoxRows':[[[(enc(g),v)for g,v in sorted(a.items())]for a in f]for _,f in F],'inner_conjugation_checks':checks,'identity':'phi_w(D) J_w = w D, with left Fox coefficients and literal31 relators; J_w[j,i]=w delta_ij+(1-w x_j w^-1) d_i w','quotient_section':[[g,enc(section[g])]for g in GG],'all14400defects':[[idx[a],idx[b],enc(n)]for(a,b),n in ns.items()],'nonabelian_associator_checks':count,'strict_action_hostile':{'g':a,'h':b,'defect':enc(n),'generator':enc(x),'composed':enc(lhs),'chosen_product_lift':enc(rhs)},'groupoid_coherence':'c_s(g)c_s(h)=c_n(g,h)c_s(gh); conjugator n gives an actual natural isomorphism on the one-object groupoid N. Nonabelian associator equality supplies its pentagon. Nerve realizes a homotopy coherent quotient action preserving AW naturally.','residual':'All120 outer maps are explicit on actual N matrices, but their expressions in the22-generator presentation and cell-level degree2 fillers are not computed. Inner31-relator Fox identities are not a full outer cellular action or transported unaugmented Smith SDR. Q8 coefficient transgression remains separate.','automatic_promotions':0}
(D/'unaugmented-fox-and-associator-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('literal Fox',len(F),'inner identities',3*31*22,'nonabelian coherence',count,'strict hostile')
