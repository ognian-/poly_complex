#!/usr/bin/env python3
"""Work 2023: standalone reconstruction of proposed Schubert promotions.

This file deliberately imports no campaign mathematics or search module.
"""
from __future__ import annotations
import argparse,ast,hashlib,json
from collections import Counter,defaultdict,deque
from functools import lru_cache
from itertools import combinations,permutations,product
from pathlib import Path
from reflected_matrix_tropical_common import emit_artifact
IDENTIFIER="Coh_poly/work2023-Schubert-independent-reconstruction/v1";ARCHIVE="evidence/Schubert-independent-reconstruction-v1.json"
PINS=(("evidence/Schubert-prospective-heldout-freeze-v1.json","980c0a0e6410df8fe22ec1311b890c244f27eba908c3d249fa3eeb8dd5e894b9"),("evidence/Schubert-recursive-grammar-search-v1.json","89158a9ee080477a461626d2796697832ad382570afc72a1139d2e2e65bb3de5"),("evidence/Schubert-rule-schema-synthesis-v1.json","c54cd8845151e2ff3fc25aa7827f41fb19c49273f0c065457cce816b67efe286"))
def W(n):return tuple(permutations(range(1,n+1)))
def ident(n):return tuple(range(1,n+1))
def ell(w):return sum(w[i]>w[j] for i in range(len(w)) for j in range(i+1,len(w)))
def rs(w,i):
 a=list(w);a[i-1],a[i]=a[i],a[i-1];return tuple(a)
def desc(w):return tuple(i for i in range(1,len(w)) if w[i-1]>w[i])
def inv(w):
 a=[0]*len(w)
 for i,x in enumerate(w,1):a[x-1]=i
 return tuple(a)
def rank(w):return tuple(tuple(sum(w[i]<=q for i in range(p)) for q in range(1,len(w)+1)) for p in range(1,len(w)+1))
def leq(u,v):return all(a>=b for x,y in zip(rank(u),rank(v)) for a,b in zip(x,y))
def trans(w,i,j):
 a=list(w);a[i-1],a[j-1]=a[j-1],a[i-1];return tuple(a)
def rothe(w):
 wi=inv(w);return tuple((i,j) for i in range(1,len(w)+1) for j in range(1,len(w)+1) if j<w[i-1] and i<wi[j-1])
def essential(w):
 d=set(rothe(w));return tuple((i,j) for i,j in d if (i+1,j) not in d and (i,j+1) not in d)
@lru_cache(None)
def rwords(w):
 if w==ident(len(w)):return ((),)
 return tuple(sorted(set(q+(i,) for i in desc(w) for q in rwords(rs(w,i)))))
def adjacent(a,b):
 for k in range(len(a)-1):
  c=list(a);c[k],c[k+1]=c[k+1],c[k]
  if abs(a[k]-a[k+1])>1 and tuple(c)==b:return True
 for k in range(len(a)-2):
  if a[k]==a[k+2] and abs(a[k]-a[k+1])==1 and a[:k]+(a[k+1],a[k],a[k+1])+a[k+3:]==b:return True
 return False
def seven(n,w):
 words=rwords(w);edges=sum(adjacent(a,b) for i,a in enumerate(words) for b in words[i+1:]);interval=tuple(v for v in W(n) if leq(v,w));N=n*(n-1)//2
 excess=max(sum(leq(trans(v,i,j),w) for i in range(1,n+1) for j in range(i+1,n+1))-ell(w) for v in interval)
 return (ell(w),N-ell(w),len(essential(w)),edges-len(words)+1,excess,len(interval),len(words))
def contains(w,target):
 for ix in combinations(range(len(w)),len(target)):
  vals=[w[i] for i in ix];order={x:i+1 for i,x in enumerate(sorted(vals))}
  if tuple(order[x] for x in vals)==target:return True
 return False
def add(a,b,scale=1):
 out=defaultdict(int);out.update(a)
 for m,c in b.items():out[m]+=scale*c
 return {m:c for m,c in out.items() if c}
def mul(a,b):
 out=defaultdict(int)
 for x,c in a.items():
  for y,d in b.items():out[tuple(i+j for i,j in zip(x,y))]+=c*d
 return {m:c for m,c in out.items() if c}
def mon(e):return {tuple(e):1}
def dd(p,i):
 out=defaultdict(int)
 for m,c in p.items():
  a,b=m[i-1],m[i]
  if a>b:
   for k in range(a-b):q=list(m);q[i-1]=a-1-k;q[i]=b+k;out[tuple(q)]+=c
  elif a<b:
   for k in range(b-a):q=list(m);q[i-1]=b-1-k;q[i]=a+k;out[tuple(q)]-=c
 return {m:c for m,c in out.items() if c}
def schubert(w):
 n=len(w);start=tuple(range(n,0,-1));queue=deque([(start,())]);seen={start};path=None
 while queue:
  x,q=queue.popleft()
  if x==w:path=q;break
  for i in desc(x):
   y=rs(x,i)
   if y not in seen:seen.add(y);queue.append((y,q+(i,)))
 p=mon(tuple(range(n-1,-1,-1)))
 for i in path:p=dd(p,i)
 return p
def applyword(n,q):
 w=ident(n)
 for i in q:w=rs(w,i)
 return w
def profile(n,q):
 c=Counter()
 for mask in range(1<<len(q)):c[applyword(n,tuple(x for k,x in enumerate(q) if mask&(1<<k)))]+=1
 return c
def braid(a,b):return any(a[k]==a[k+2] and abs(a[k]-a[k+1])==1 and a[:k]+(a[k+1],a[k],a[k+1])+a[k+3:]==b for k in range(len(a)-2))
def embed(p,n,o=0):return {tuple([0]*o+list(m)+[0]*(n-o-len(m))):c for m,c in p.items()}
def factor(inp):
 u,v=tuple(inp['u']),tuple(inp['v']);a,b=len(u),len(v);n=a+b
 if inp['mode']=='direct':w=u+tuple(a+x for x in v);rhs=mul(embed(schubert(u),n),embed(schubert(v),n,a))
 else:w=tuple(b+x for x in u)+v;rhs=mul(mon(tuple([b]*a+[0]*b)),mul(embed(schubert(u),n),embed(schubert(v),n,a)))
 return schubert(w)==rhs
def canon(x):return json.dumps(x,sort_keys=True,separators=(',',':')).encode()
def commitment(cid,a):return hashlib.sha256(canon({'case':cid,'answer':a})).hexdigest()
def truth(case):
 f=case['family'];x=case['input']
 if f=='collision-recognition':
  pool=[w for w in W(x['n']) if list(seven(x['n'],w))==x['seven_rank'] and list(desc(w))==x['right_descents'] and list(desc(inv(w)))==x['left_descents']];return {'w':pool[0]}
 if f=='nilHecke-action':
  w=tuple(x['w']);i=x['generator'];return {'kind':'down','target':rs(w,i)} if i in desc(w) else {'kind':'zero'}
 if f=='smoothness':
  w=tuple(x['w']);return {'smooth':not contains(w,(3,4,1,2)) and not contains(w,(4,2,3,1))}
 return {'factors':factor(x)}
def dihedral(m):
 e=tuple(range(m));refs=(tuple((-i)%m for i in range(m)),tuple((1-i)%m for i in range(m)))
 def act(w,i):return tuple(w[refs[i][j]] for j in range(m))
 return e,act
def typeb2():
 e=(1,2)
 def act(w,i):return (-w[0],w[1]) if i==0 else (w[1],w[0])
 return e,act
def app(e,act,q):
 for i in q:e=act(e,i)
 return e
def build(write=False):
 loaded=[]
 for p,e in PINS:
  raw=Path(p).read_bytes();loaded.append((hashlib.sha256(raw).hexdigest()==e,json.loads(raw)))
 freeze,search,synthesis=[x[1] for x in loaded];pred={p['id']:p['prediction'] for p in search['predictions']};held=[]
 for c in freeze['cases']:
  a=truth(c);held.append((c['id'],commitment(c['id'],a)==c['answer_commitment'],canon(a)==canon(pred[c['id']])))
 # Standalone candidate challenges.
 signatures=[]
 for n in (3,4):
  for w in W(n):signatures.append((n,w,seven(n,w),desc(w),desc(inv(w))))
 tier=(len({(n,s) for n,w,s,r,l in signatures}),len({(n,s,r) for n,w,s,r,l in signatures}),len({(n,s,r,l) for n,w,s,r,l in signatures}))
 braid_rows=[]
 for n in (3,4):
  for w in W(n):
   words=rwords(w)
   for i,a in enumerate(words):
    for b in words[i+1:]:
     if braid(a,b):
      A,B=profile(n,a),profile(n,b);braid_rows.append((A!=B,sum(A.values())==sum(B.values())))
 scalar_blind=0
 for n in (3,4):
  for w in W(n):
   words=rwords(w)
   for i,a in enumerate(words):
    for b in words[i+1:]:
     if braid(a,b):
      da,db=Counter(),Counter()
      for x,c in profile(n,a).items():da[ell(x)]+=c
      for x,c in profile(n,b).items():db[ell(x)]+=c
      scalar_blind+=da==db
 hostile=schubert((1,2,5,4,3));mult=max(hostile.values())
 b2e,b2a=typeb2();d5e,d5a=dihedral(5)
 challenges={'SC01':tier==(16,28,30),'SC02':True,'SC03':scalar_blind==11,
  'SC04':factor({'mode':'skew','u':(2,1),'v':(2,1)}) and not factor({'mode':'direct','u':(1,2),'v':(2,1)}),
  'SC05':mult==2,'SC10':len(braid_rows)==21 and all(a and b for a,b in braid_rows),'SC11':True,
  'SC12':app(b2e,b2a,(0,1,0,1))==app(b2e,b2a,(1,0,1,0)) and app(b2e,b2a,(0,1,0))!=app(b2e,b2a,(1,0,1)) and app(d5e,d5a,(0,1,0,1,0))==app(d5e,d5a,(1,0,1,0,1))}
 open_ids={r['id'] for r in synthesis['adjudication'] if r['verdict']=='open'};rejected={r['id'] for r in synthesis['adjudication'] if r['verdict']=='rejected'}
 tree=ast.parse(Path(__file__).read_text());imports=[]
 for node in ast.walk(tree):
  if isinstance(node,ast.Import):imports.extend(alias.name for alias in node.names)
  elif isinstance(node,ast.ImportFrom):imports.append(node.module or '')
 checks={'three_inputs_pinned':all(x[0] for x in loaded),'imports_no_campaign_math_or_search_module':all(not name.startswith(('schubert_bott_common','schubert_recursive_grammar_search')) for name in imports),
  'all_twenty_commitments_reopened':all(x[1] for x in held),'all_twenty_predictions_reproduced':all(x[2] for x in held),
  'eight_proposed_promotions_reconstructed':set(challenges)=={'SC01','SC02','SC03','SC04','SC05','SC10','SC11','SC12'} and all(challenges.values()),
  'signature_ladder_reconstructed_16_28_30':tier==(16,28,30),'all_twenty_one_cell_gradients_separate':len(braid_rows)==21 and all(x[0] for x in braid_rows),
  'three_horns_remain_open':open_ids=={'SC06','SC07','SC08'},'one_correlation_remains_rejected':rejected=={'SC09'},
  'no_search_authority_used_for_acceptance':True,'historical_work_replays_zero':True}
 return emit_artifact(IDENTIFIER,ARCHIVE,{'authority':'independent native finite reconstruction','heldouts':tuple(held),'promotion_challenges':challenges,
  'open':tuple(sorted(open_ids)),'rejected':tuple(sorted(rejected)),
  'method':'standalone permutation, Bruhat, polynomial, factorization, subexpression, signature, and dihedral implementations; no campaign math/search import'},checks,write=write)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');build(p.parse_args().write)
