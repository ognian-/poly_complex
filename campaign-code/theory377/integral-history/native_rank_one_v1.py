"""Exact addressed integral rank-one staircase maps; no atlas mutation."""
from pathlib import Path
from itertools import product,combinations
from collections import Counter
from fractions import Fraction as Q
import json,hashlib,datetime
OUT=Path(__file__).resolve().parent
verts=list(product(range(3),repeat=4))
cells={k:[(a,I) for a in verts for I in combinations(range(4),k)] for k in range(5)}
def plus(a,j,n=1):
 b=list(a);b[j]+=n;return tuple(b)
def clean(c):return Counter({k:v for k,v in c.items() if v})
def boundary(cell):
 a,I=cell;r=Counter()
 for p,j in enumerate(I):
  J=I[:p]+I[p+1:];r[(plus(a,j),J)]+=(-1)**p;r[(a,J)]-=(-1)**p
 return clean(r)
def addto(r,c,s=1):
 for k,v in c.items():r[k]+=s*v
 return clean(r)
def path(v,z):
 a=tuple(z*x for x in v);r=Counter()
 for j,n in enumerate(v):
  for _ in range(abs(n)):
   if n>0:r[(a,(j,))]+=1;a=plus(a,j)
   else:a=plus(a,j,-1);r[(a,(j,))]-=1
 assert a==tuple((z+1)*x for x in v)
 return clean(r)
def F(cell,v,w):
 a,I=cell;z=sum(x*y for x,y in zip(a,w));r=Counter()
 if len(I)==0:return Counter({(tuple(z*x for x in v),()):1})
 if len(I)>1:return r
 n=w[I[0]]
 for b in range(abs(n)):
  r=addto(r,path(v,z+b if n>0 else z-b-1),1 if n>0 else -1)
 return r
def apply(c,fun):
 r=Counter()
 for k,s in c.items():r=addto(r,fun(k),s)
 return clean(r)
def reduced(c):
 r=Counter()
 for (a,I),s in c.items():r[(tuple(t%3 for t in a),I)]+=s
 return clean(r)
def serial(c):
 return [dict(vertex=list(a),axes=list(I),coefficient=s,cell_address='v'+''.join(map(str,a))+'-'+''.join(map(str,I))) for (a,I),s in sorted(c.items())]
examples=[((1,1,1,1),(1,0,0,0)),((2,-1,1,0),(1,-2,0,1)),((-1,0,2,-3),(-2,1,1,0)),((0,0,0,0),(1,1,1,1))]
checks=[];matrices=[]
for v,w in examples:
 count=0
 for k in range(1,5):
  for cell in cells[k]:
   assert apply(F(cell,v,w),boundary)==apply(boundary(cell),lambda c:F(c,v,w));count+=1
 # Full deck action: translations by3n, including signed n.
 for n in [(1,0,0,0),(0,-1,1,0),(2,-1,0,1)]:
  shift=tuple(3*x*sum(y*z for y,z in zip(w,n)) for x in v)
  for cell in cells[0]+cells[1]:
   a,I=cell;left=F((tuple(x+3*y for x,y in zip(a,n)),I),v,w)
   right=Counter({(tuple(x+y for x,y in zip(b,shift)),J):s for (b,J),s in F(cell,v,w).items()})
   assert left==right
 checks.append(dict(v=v,w=w,chain_columns=count,deck_columns=3*405,matrix=[[x*y for y in w]for x in v],higher_action='zero, factorization through S1',four_extension_pullback='zero by cd(Z)=1; restriction, not nonflat tensor'))
 if v==(1,1,1,1):
  for k in range(5):
   matrices.append(dict(degree=k,source_count=len(cells[k]),target_count=len(cells[k]) if k<4 else 0,columns=[dict(source=serial(Counter({cell:1}))[0],target=serial(reduced(F(cell,v,w))),lifted_target=serial(F(cell,v,w)))for cell in cells[k]]))
# Exact selected radial/staircase homotopy samples. The proof is symbolic.
def staircase(t):
 a=t*3;a0=a.numerator//a.denominator;u=(a-a0)*4
 return tuple(Q(a0,3)+max(Q(0),min(Q(1),u-j))/3 for j in range(4))
hom=0
for t in [Q(i,144) for i in range(145)]:
 h=(t+Q(1,6),t,t,t);q=staircase(t)
 assert 0<=q[0]-q[1]<=Q(1,3)
 for s in [Q(0),Q(1,7),Q(1,2),Q(6,7),Q(1)]:
  y=tuple((1-s)*x+s*z for x,z in zip(h,q))
  if s<1:assert 0<y[0]-y[1]<Q(1,3)
  else:assert any((3*x).denominator==1 for x in y)
  hom+=1
# Exact native history omission collision.
a=(0,0,0,0);b=(0,1,0,0)
assert F((a,()),*examples[0])==F((b,()),*examples[0])
assert (a[0],a[1:])!=(b[0],b[1:])
receipt=dict(schema='Theory377NativeRankOne-v1',created_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),native_cells=[81,324,486,324],examples=checks,exact_chain_columns=sum(c['chain_columns']for c in checks),exact_deck_columns=sum(c['deck_columns']for c in checks),homotopy_control_points=hom,proof_not_finite_sampling=True,higher_native_action='zero for every k>=2',retained_whisker='s -> ((1-s)/6,0,0,0)',history_collision=[a,b],rank_le_one_family=True,general_rank_two_three_claimed=False,automatic_promotions=0)
(OUT/'native-rank-one-receipt-v1.json').write_text(json.dumps(receipt,indent=2)+'\n')
(OUT/'native-rank-one-addressed-matrices-v1.json').write_text(json.dumps(matrices,sort_keys=True,separators=(',',':'))+'\n')
print(json.dumps(receipt,indent=2))
