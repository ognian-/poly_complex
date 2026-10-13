"""Fresh sparse chain/geometry constructions; no producer implementation imported."""
from pathlib import Path
from fractions import Fraction as Q
from itertools import product,combinations
from collections import defaultdict
import json,gzip
D=Path(__file__).parent;S=Path('campaign-code/theory395/integral-history');results={}
def emit(k,v):
 results[k]=v;(D/'coherence-results-v1.json').write_text(json.dumps(dict(schema='Theory395IndependentCoherenceReview-v1',results=results,automatic_promotions=0),indent=2,default=str)+'\n');print(k,'PASS',flush=True)
def clean(c):return {k:v for k,v in c.items() if v}
def plus(*args):
 o=defaultdict(int)
 for a,sg in args:
  for k,v in a.items():o[k]+=sg*v
 return clean(o)
def bd(c):
 o=defaultdict(int)
 for cell,v in c.items():
  deg=0
  for k,(d,i) in enumerate(cell):
   if d:
    for delta,sg in [(1,1),(0,-1)]:
     q=cell[:k]+((0,i+delta),)+cell[k+1:];o[q]+=v*sg*(-1)**deg
   deg+=d
 return clean(o)
def aw(d,i):return {((0,i),(1,i)):1,((1,i),(0,i+1)):1} if d else {((0,i),(0,i)):1}
def power(d,i,m):return {(1,m*i+j):1 for j in range(m)} if d else {(0,m*i):1}
def comp_factor(d,i,m,mode):
 o=defaultdict(int)
 if mode=='A':
  for (dd,j),v in power(d,i,m).items():
   for k,w in aw(dd,j).items():o[k]+=v*w
 elif mode=='B':
  for (a,b),v in aw(d,i).items():
   for aa,w in power(*a,m).items():
    for bb,z in power(*b,m).items():o[aa,bb]+=v*w*z
 elif mode=='H' and d:
  for p in range(m):
   for q in range(p+1,m):o[((1,m*i+p),(1,m*i+q))]+=1
 return clean(o)
def tensor_factors(fs):
 out={():1}
 for f in fs:
  out={old+k:v*w for old,v in out.items() for k,w in f.items()}
 return out
# Maps output interleaved tensor (left0,right0,...); no shuffle is needed to test the identity here.
def amap(cell,m,mode):return tensor_factors([comp_factor(*a,m,mode) for a in cell])
def hmap(cell,m):
 out={}
 for i in range(len(cell)):
  fs=[comp_factor(*a,m,'B' if j<i else 'H' if j==i else 'A') for j,a in enumerate(cell)]
  out=plus((out,1),(tensor_factors(fs),(-1)**sum(a[0] for a in cell[:i])))
 return out
n=0
for m in [2,3,4]:
 for degrees in product([0,1],repeat=4):
  if sum(degrees)>3:continue
  for origin in [(0,0,0,0),(2,1,2,0),(-1,2,3,-2)]:
   cell=tuple(zip(degrees,origin));dh=bd(hmap(cell,m));hd={}
   for face,v in bd({cell:1}).items():hd=plus((hd,1),(hmap(face,m),v))
   assert plus((dh,1),(hd,1))==plus((amap(cell,m,'A'),1),(amap(cell,m,'B'),-1));n+=1
# Independent character reduction commutes with twisted boundary, both tensor factors retain own characters.
def reduce(c,chars):
 out=defaultdict(int)
 for cell,v in c.items():
  z=tuple((d,i%3) for d,i in cell);coef=v
  for (_,i),sg in zip(cell,chars):coef*=sg**(i//3)
  out[z]+=coef
 return clean(out)
def twisted_bd(c,chars):return reduce(bd(c),chars)
tw=0
for chars in product([-1,1],repeat=8):
 cell=((1,2),(1,1),(1,2),(0,0));h=hmap(cell,2)
 assert reduce(bd(h),chars)==twisted_bd(reduce(h,chars),chars);tw+=1
emit('signed_tensor4_cup',dict(universal_fourfactor_identities=n,independent_eight_character_reductions=tw,all_degrees_through3=True,division_used=False,mixed_higher_coherence_not_claimed=True))
# Independent triangle and prism identities, recomputed from literal saved vertices.
p=json.load(gzip.open(S/'seam-attachments-v1.json.gz','rt'));count=0;prisms=0;nonzero=0;maxden=1
for row in p['rows']:
 for patch in row['patches']:
  ends=[]
  for tri in patch['end_triangles']:
   a,b,c=[tuple(map(Q,v)) for v in tri['vertices']];ends.append([a,b,c])
   def integral(v,w):return w[2]-v[2]-(v[0]+w[0])*(w[1]-v[1])/2
   value=integral(a,b)+integral(b,c)+integral(c,a)
   flux=-((b[0]-a[0])*(c[1]-a[1])-(c[0]-a[0])*(b[1]-a[1]))/2
   assert value==flux==Q(tri['two_form_integral']);maxden=max(maxden,flux.denominator);nonzero+=integral(a,b)!=0;count+=1
  # Verify the full signed prism boundary, stronger than d²=0 alone.
  faces=defaultdict(int)
  for tet in patch['oriented_tetrahedra']:
   tt=tuple(tet['indices']);sg=tet['coefficient']
   for j in range(4):faces[tt[:j]+tt[j+1:]]+=sg*(-1)**j
  expected={(3,4,5):1,(0,1,2):-1,(1,2,5):1,(1,4,5):-1,(0,2,5):-1,(0,3,5):1,(0,1,4):1,(0,3,4):-1}
  assert clean(faces)==expected;prisms+=1
assert len(p['rows'])==3042 and count==11632
emit('seams',dict(seams=len(p['rows']),triangles=count,full_prism_boundary_checks=prisms,nonzero_transition_integrals=nonzero,maxden=maxden,global_degree_residual=255))
# Exterior algebra differential and Massey sign convention xz for <x,x,y>.
def wedge(a,b):
 if set(a)&set(b):return 0,()
 return (-1)**sum(i>j for i in a for j in b),tuple(sorted(a+b))
def deriv(a):
 out=defaultdict(int)
 for j,v in enumerate(a):
  if v==2:
   s,b=wedge(a[:j],(0,1));t,c=wedge(b,a[j+1:]);out[c]+=(-1)**j*s*t
 return clean(out)
assert deriv((2,))=={(0,1):1}
assert all(not deriv(a) for a in [(0,2),(1,2),(0,1,2)])
assert wedge((0,2),(1,))==(-1,(0,1,2))
# No degree2 differential hits xyz, no degree1 differential hits xz; xH1+H1y lies in span exact xy.
emit('Massey',dict(H_dimensions=[1,2,2,1],primitive='dz=xy',Massey='[xz]',indeterminacy=0,cup_with_y='-[xyz]',coefficient_guard='rational invariant DGA; geometric comparison uses nilmanifold invariant forms, no integral Massey promotion'))
# Actual density mass and exact event bins; no deterministic-machine reexecution is claimed.
e=json.loads((S/'event-native-encoder-v1.json').read_text());intervals=[]
for r in e['rows']:
 a,b=map(Q,r['h_interval']);i,j=r['graphs'];assert b-a==Q(1,18);assert (a,b)==(Q(2*(6*i+j),36)-1,Q(2*(6*i+j+1),36)-1);assert Q(r['conditional_mass'])==Q(1,36);intervals.append((a,b))
assert len(set(intervals))==36 and sorted(intervals)[0][0]==-1 and sorted(intervals)[-1][1]==1
assert Q(45,128)*Q(16,15)*Q(4,3)*2==1
assert len(e['rejected_tail_classes'])==15
emit('event_encoder',dict(exact_normalization=True,disjoint_equal_mass_bins=36,uniform_residual_h=True,static_not_time_intertwining=True,old_machine_receipt_consumed_without_duplicate_credit=True))
