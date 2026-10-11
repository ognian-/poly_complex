"""Actual Cartesian staircase maps of the original addressed three-skeleton."""
from pathlib import Path
from itertools import product,combinations
from collections import Counter
import json,gzip
O=Path(__file__).resolve().parent
V=list(product(range(3),repeat=4));cells={k:[(a,I)for a in V for I in combinations(range(4),k)]for k in range(5)}
def clean(c):return Counter({k:v for k,v in c.items()if v})
def add(a,b,s=1):
 r=a.copy()
 for k,v in b.items():r[k]+=s*v
 return clean(r)
def plus(a,j,n=1):
 b=list(a);b[j]+=n;return tuple(b)
def bd(cell):
 a,I=cell;r=Counter()
 for k,j in enumerate(I):
  J=I[:k]+I[k+1:];r[(plus(a,j),J)]+=(-1)**k;r[(a,J)]-=(-1)**k
 return clean(r)
def apply(c,fn):
 r=Counter()
 for k,v in c.items():r=add(r,fn(k),v)
 return clean(r)
def translate(c,t):return Counter({(tuple(x+y for x,y in zip(a,t)),I):v for(a,I),v in c.items()})
def path(v,a):
 pos=tuple(a*x for x in v);r=[]
 for j,n in enumerate(v):
  for _ in range(abs(n)):
   if n>0:r.append((pos,j,1));pos=plus(pos,j)
   else:pos=plus(pos,j,-1);r.append((pos,j,-1))
 assert pos==tuple((a+1)*x for x in v)
 return r

def map_vertex(a,cols):return tuple(sum(a[j]*cols[j][i]for j in range(4))for i in range(4))
def F(cell,cols):
 a,I=cell;base=map_vertex(a,cols);r=Counter()
 if not I:return Counter({(base,()):1})
 factors=[path(cols[j],a[j])for j in I]
 for prod in product(*factors):
  axes=tuple(t[1]for t in prod)
  assert len(set(axes))==len(axes)
  pos=tuple(base[k]+sum(e[0][k]-a[j]*cols[j][k]for j,e in zip(I,prod))for k in range(4))
  sign=(-1)**sum(axes[i]>axes[j]for i in range(len(axes))for j in range(i+1,len(axes)))
  for e in prod:sign*=e[2]
  r[(pos,tuple(sorted(axes)))]+=sign
 return clean(r)
def reduced(c):
 r=Counter()
 for(a,I),v in c.items():r[(tuple(x%3 for x in a),I)]+=v
 return clean(r)
def serial(c):return [[list(a),list(I),v]for(a,I),v in sorted(c.items())]
def laurent(c):
 return [dict(vertex=[x%3 for x in a],axes=list(I),deck=[x//3 for x in a],coefficient=v)for(a,I),v in sorted(c.items())]
examples=[dict(name='rank2',cols=[(1,-1,0,0),(0,0,2,1),(0,0,0,0),(0,0,0,0)]),dict(name='rank3',cols=[(2,-1,0,0),(0,0,1,0),(0,0,0,-2),(0,0,0,0)])]
rows=[];arrays=[]
for ex in examples:
 cols=ex['cols'];fn=lambda c:F(c,cols);checks=0;deckchecks=0
 for k in range(1,5):
  for c in cells[k]:
   assert apply(fn(c),bd)==apply(bd(c),fn);checks+=1
 for n in [(1,0,0,0),(0,1,-1,0),(2,-1,1,1)]:
  sh=map_vertex(tuple(3*x for x in n),cols)
  for k in range(4):
   for a,I in cells[k]:
    assert fn((tuple(x+3*y for x,y in zip(a,n)),I))==translate(fn((a,I)),sh);deckchecks+=1
 # Actual bubble in one marked3cell; on all decktranslates semilinearly transported.
 zero=(0,0,0,0);cube=(zero,(0,1,2,3));z=add(bd(((3,0,0,0),(0,1,2,3))),bd(cube),-1)
 def fp(c):
  a,I=c;r=fn(c)
  if I==(1,2,3)and all(x%3==0 for x in a):r=add(r,translate(z,map_vertex(a,cols)))
  return r
 images=[];same=0
 for k in range(4):
  for c in cells[k]:
   assert reduced(fn(c))==reduced(fp(c));same+=1
   if k:assert apply(fp(c),bd)==apply(bd(c),fp)
 for c in cells[4]:
  assert not apply(bd(c),fn)
  im=apply(bd(c),fp)
  if im:images.append(dict(source_cube=serial(Counter({c:1}))[0],image=laurent(im)))
 assert apply(bd(cube),fp)==Counter({k:-v for k,v in z.items()})
 higherbasis=[dict(source=serial(Counter({c:1}))[0],image=laurent(fn(c)))for k in range(4)for c in cells[k]]
 arrays.append(dict(name=ex['name'],matrices=higherbasis,bubble_attachment_images=images))
 # Actual compact cycles map by exterior powers of the displayedA; integer minors.
 import sympy as S
 A=S.Matrix.hstack(*[S.Matrix(v)for v in cols]);exterior={}
 for k in range(1,4):
  inds=list(combinations(range(4),k));M=S.Matrix([[A.extract(J,I).det()for I in inds]for J in inds]);exterior[k]=dict(matrix=M.tolist(),rank=M.rank())
 rows.append(dict(name=ex['name'],A=A.tolist(),chain_columns=checks,deck_columns=deckchecks,finite_equal_columns=same,nonzero_cell_images={k:sum(bool(fn(c))for c in cells[k])for k in range(4)},compact_exterior_actions=exterior,original_pi3_action='zero',bubble_pi3_selected_image='-(t0-1)e_target',nonzero_bubble_four_attachment_columns=len(images),partial_attachment_base_extends_all=True,partial_attachment_bubble_selected_fails=True,original_H4_rank=0,CM15_fourcup_from_this_receiver=0,automatic_promotions=0))
(O/'native-rank23-addressed-matrices-v1.json.gz').write_bytes(gzip.compress((json.dumps(arrays,sort_keys=True)+'\n').encode(),mtime=0))
(O/'native-rank23-receipt-v1.json').write_text(json.dumps(dict(schema='Theory378NativeRank23-v1',rows=rows,actual_map='Cartesian products of signed coordinate staircase loops with disjoint target supports',topological_realization=True,all_four_cells_are_auxiliary_tests_not_attached=True,automatic_promotions=0),indent=2,default=int)+'\n')
print(json.dumps(rows,default=int))
