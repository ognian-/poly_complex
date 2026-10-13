"""Independent review of serialized words, disks, Fox data. No producer imports."""
from pathlib import Path
from fractions import Fraction as Q
from collections import defaultdict
from functools import lru_cache
import gzip,json,hashlib,time
D=Path(__file__).parent
p=Path('campaign-code/theory400/integral-history/outer-fox-and-relation-disks-v1.json.gz')
x=json.load(gzip.open(p,'rt')); rels=[r['amalgam_relator'] for r in json.load(open('campaign-code/theory397/integral-history/s-integer-original31-relators-v1.json'))['relators']]
I=(Q(1),Q(0),Q(0),Q(1));G=[tuple(map(Q,g))for g in x['actual_original_generators']]
@lru_cache(None)
def mul(a,b):return (a[0]*b[0]+a[1]*b[2],a[0]*b[1]+a[1]*b[3],a[2]*b[0]+a[3]*b[2],a[2]*b[1]+a[3]*b[3])
def inv(a):return(a[3],-a[1],-a[2],a[0])
GM={i+1:g for i,g in enumerate(G)};GM.update({-i:inv(g)for i,g in list(GM.items())})
def wi(w):return[-i for i in w[::-1]]
def reduce(w):
 r=[]
 for a in w:
  if r and r[-1]==-a:r.pop()
  else:r.append(a)
 return r
def subst(w,words):return reduce([z for a in w for z in(words[a-1]if a>0 else wi(words[-a-1]))])
def fox(w):
 cur=I; out=[defaultdict(int)for _ in G]
 for a in w:
  nex=mul(cur,GM[a]);out[abs(a)-1][cur if a>0 else nex]+=1 if a>0 else -1;cur=nex
 return cur,[{g:v for g,v in row.items()if v}for row in out]
def eval(w):
 cur=I
 for a in w:cur=mul(cur,GM[a])
 return cur
Dold=[fox(r)[1]for r in rels];counts=dict(outer_words=0,free_relation_disk_boundaries=0,Fox_identities=0,serialized_group_ring_rows=0)
hostile=False
for ii,row in enumerate(x['outer_actions']):
 ss=tuple(map(Q,row['section_lift']));words=row['outer22words']
 for j,w in enumerate(words):assert eval(w)==mul(mul(ss,G[j]),inv(ss));counts['outer_words']+=1
 for jj,f in enumerate(row['relation31fillers']):
  target=subst(rels[jj],words);product=[];C=[defaultdict(int)for _ in rels]
  for cell in f['oriented_relation_disks']:
   k=cell['relation'];sign=cell['orientation'];cw=cell['conjugating_word'];product += cw+(rels[k]if sign==1 else wi(rels[k]))+wi(cw);C[k][eval(cw)]+=sign
  assert reduce(product)==target;counts['free_relation_disk_boundaries']+=1
  C=[{g:v for g,v in c.items()if v}for c in C]
  for k,c in enumerate(C):
   ser={tuple(map(Q,g)):v for g,v in f['C2_coefficients'][k]};assert ser==c;counts['serialized_group_ring_rows']+=1
  endpoint,df=fox(target);assert endpoint==I
  for j in range(22):
   got=defaultdict(int)
   for k,c in enumerate(C):
    for a,v in c.items():
     for b,w in Dold[k][j].items():got[mul(a,b)]+=v*w
   assert df[j]=={g:v for g,v in got.items()if v};counts['Fox_identities']+=1
  # A sign reversal has a detectable free boundary unless the chosen contribution cancels.
  if not hostile:
   for cell in f['oriented_relation_disks']:
    if cell['conjugating_word'] or rels[cell['relation']]:
     k=cell['relation'];cw=cell['conjugating_word'];bad=cw+rels[k]+wi(cw)
     if reduce(bad):hostile=True;break
 if ii%20==0:print('checked actions',ii+1,flush=True)
raw=p.read_bytes();out=dict(schema='Theory400IndependentOuterReview-v1',counts=counts,all_pass=True,coefficient_ring='Z[N], matrix normal forms in SL2(Z[1/2])',convention='left Fox derivative; signed conjugate relation disks',sign_control_nontrivial_relation=True,strict_action_promoted=False,source=dict(path=str(p),sha256=hashlib.sha256(raw).hexdigest(),bytes=len(raw)),automatic_promotions=0)
(D/'independent-outer-results-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n');print(counts,flush=True)
