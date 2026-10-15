from pathlib import Path
from fractions import Fraction
from collections import defaultdict
import json,gzip
D=Path(__file__).parent
# Pinned original arithmetic group law and words are necessary new-proof input.
f=Path('campaign-code/theory400/integral-history/outer_fox_v1.py').read_text();base={'__file__':__file__};exec(f[:f.index('rows=[];chainchecks=0')],base)
mul,ev,G,rels,fox,I,conj=[base[k]for k in ['mul','ev','G','rels','fox','I','conj']]
def clean(a):return {k:v for k,v in a.items()if v}
def dec(a):return {tuple(map(Fraction,g)):v for g,v in a}
def add(a,b,scale=1):
 for k,v in b.items():a[k]=a.get(k,0)+scale*v
 return clean(a)
def ringprod(a,b):
 z=defaultdict(int)
 for g,c in a.items():
  for h,d in b.items():z[mul(g,h)]+=c*d
 return clean(z)
def transport(a,s):return {conj(s,g):v for g,v in a.items()}
a=json.load(gzip.open('campaign-code/theory400/integral-history/outer-fox-and-relation-disks-v1.json.gz','rt'))['outer_actions']
p=json.load(gzip.open('campaign-code/theory416/integral/q8-pair-edge-disks-v1.json.gz','rt'))['pairs']
claimed=json.load(gzip.open('campaign-code/theory417/integral/q8-face-chains-v1.json.gz','rt'))['pairs']
DF=[fox(word,G)[1]for word in rels]
lifts={k:[[dec(c)for c in face['C2_coefficients']]for face in v['relation31fillers']]for k,v in enumerate(a)}
nonzero=terms=count=0
for ip,rr in enumerate(p):
 g,h=rr['pair'];gh=rr['product'];sg=tuple(map(Fraction,a[g]['section_lift']));sh=tuple(map(Fraction,a[h]['section_lift']));c=ev(rr['basepoint_track'],G)
 hom=[]
 for edge in rr['all22_edge_homotopies']:
  cs=[defaultdict(int)for _ in rels]
  for disk in edge['oriented_original31_disks']:cs[disk['relation']][ev(disk['conjugating_word'],G)]+=disk['orientation']
  hom.append([clean(z)for z in cs])
 for j in range(len(rels)):
  left=[{}for _ in rels];right=[{}for _ in rels]
  for i,coef in enumerate(lifts[h][j]):
   for k,cell in enumerate(lifts[g][i]):left[k]=add(left[k],ringprod(transport(coef,sg),cell))
  for k,cell in enumerate(lifts[gh][j]):left[k]=add(left[k],{mul(c,x):z for x,z in cell.items()},-1)
  for i,coef in enumerate(DF[j]):
   for k,cell in enumerate(hom[i]):right[k]=add(right[k],ringprod(transport(coef,mul(sg,sh)),cell))
  assert left==right
  saved=[dec(z)for z in claimed[ip]['faces'][j]['common_unaugmented_chain']]
  assert saved==right
  n=sum(len(z)for z in right);nonzero+=bool(n);terms+=n;count+=1
print('independent face identities',count,nonzero,terms,flush=True)
# Independently construct bar differential and unit insertion. No producer routines used.
def bd(c):
 o=defaultdict(int)
 for (a,bs),z in c.items():
  n=len(bs)
  o[(mul(a,bs[0]),bs[1:])]+=z
  for i in range(n-1):o[(a,bs[:i]+(mul(bs[i],bs[i+1]),)+bs[i+2:])]+=(-1)**(i+1)*z
  o[(a,bs[:-1])]+=(-1)**n*z
 return clean(o)
def insert(c):return {(I,(a,)+bs):z for (a,bs),z in c.items()}
saved=json.load(gzip.open('campaign-code/theory417/integral/q8-bar-comparison-v1.json.gz','rt'))
for j,f in enumerate(DF):
 d={}
 for i,coef in enumerate(f):
  for a,z in coef.items():d[(a,(G[i],))]=z
 lift=insert(d);assert bd(lift)==clean(d)
 payload=saved['original31_face_comparison'][j]['bar2_terms'];supplied={(tuple(map(Fraction,a)),tuple(tuple(map(Fraction,b))for b in bs)):z for a,bs,z in payload}
 assert lift==supplied
# Identity bars intentionally present: s is Z-linear and not group-ring-linear.
q={(G[0],(G[1],G[2])):1};assert add(bd(insert(q)),insert(bd(q)))==q
out={'status':'PASS','all_face_identities':count,'nonzero_common_chains':nonzero,'group_ring_terms':terms,'all_common_chains_equal_saved':True,'independent_bar_faces':len(DF),'coefficient_ring':'Z[N] with actual arithmetic N, left actions and section discrepancy','source_guard':'s is only Z-linear; extend Phi from cellular generators Z[N]-linearly. Unnormalized bar includes identity bars.','remaining':'No inverse comparison, chosen geometric 3-ball, higher tracks or full periodic totalization. Twisted Q8 H2 remains an independent nonzero producer.'}
(D/'independent-q8-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS independent Q8',flush=True)
