"""Separate cubical recursion and signed-address checks; no primary writes."""
from pathlib import Path
from itertools import product,combinations
from functools import lru_cache
from collections import defaultdict
import json,gzip,runpy
D=Path(__file__).resolve().parent;P=D.parent/'integral-history'
old=runpy.run_path('campaign-code/theory381/integral-history/cubical_ternary_v1.py')
def add(z,key,a):
 z[key]=z.get(key,0)+a
 if not z[key]:del z[key]
def bd(cell):
 v,I=cell;z={}
 for p,i in enumerate(I):
  J=I[:p]+I[p+1:];w=list(v);w[i]+=1;add(z,(tuple(w),J),(-1)**p);add(z,(v,J),-(-1)**p)
 return z
def diagonal(cell):
 v,I=cell;z={}
 for mask in product([False,True],repeat=len(I)):
  L=tuple(i for i,b in zip(I,mask)if not b);R=tuple(i for i,b in zip(I,mask)if b);w=list(v)
  for i in L:w[i]+=1
  inv=sum(i>j for i in L for j in R);add(z,((v,L),(tuple(w),R)),(-1)**inv)
 return z
for n in range(5):
 for I in combinations(range(4),n):
  cell=((0,0,0,0),I);assert bd(cell)==old['bd'](cell)and diagonal(cell)==old['diagonal'](cell)
def differential(z):
 r={}
 for cells,a in z.items():
  degree=0
  for i,c in enumerate(cells):
   for b,v in bd(c).items():add(r,cells[:i]+(b,)+cells[i+1:],a*v*(-1)**degree)
   degree+=len(c[1])
 return r
def tr(z,v,m):return {tuple((tuple(a+m*b for a,b in zip(w,v)),I)for w,I in cells):a for cells,a in z.items()}
def F(n,cell,m):return tr(base(n,cell[1],m),cell[0],m)
def defect(n,cell,m):
 z={}
 for cells,a in F(n-1,cell,m).items():
  for i,c in enumerate(cells):
   for ab,v in diagonal(c).items():add(z,cells[:i]+ab+cells[i+1:],a*v*(-1)**i)
 for left in range(1,n):
  right=n-left
  for (c,e),a in diagonal(cell).items():
   for cc,b in F(left,c,m).items():
    for ee,h in F(right,e,m).items():add(z,cc+ee,a*b*h*(-1)**(left+(right-1)*len(c[1])))
 return z
@lru_cache(None)
def base(n,I,m):
 c=((0,0,0,0),I)
 if n==1:return {(b,):a for b,a in old['power'](c,m).items()}
 if n==2:return old['H'](c,m)
 z=defect(n,c,m)
 for cc,a in bd(c).items():
  for cells,b in F(n,cc,m).items():add(z,cells,a*b*(-1)**(n-1))
 assert not differential(z);ans={}
 for cells,a in z.items():
  coordinates=[q for v,J in cells for q in v];directions={4*i+j for i,(_,J)in enumerate(cells)for j in J};first=min(directions,default=4*n)
  for j in range(first):
   for t in range(coordinates[j]):
    w=[0]*j+[t]+coordinates[j+1:];ii=directions|{j};cc=tuple((tuple(w[4*i:4*i+4]),tuple(k for k in range(4)if 4*i+k in ii))for i in range(n));add(ans,cc,a)
 assert differential(ans)==z;return ans
def decode(z):return {tuple((tuple(v),tuple(I))for v,I in r['cells']):r['coefficient']for r in z}
j=json.load(gzip.open(P/'sevenary-sparse-v1.json.gz'));cell=((0,0,0,0),(0,1,2));u=defect(7,cell,3);f=F(7,cell,3);assert u==decode(j['defect'])and f==decode(j['filler'])
sd=json.load(gzip.open(P/'sevenary-integral-descent-v1.json.gz'));chars=sd['target_characters']
def quotient(z):
 out={}
 for cells,a in z.items():
  reduced=[]
  for (v,I),ch in zip(cells,chars):
   for i,t in enumerate(v):a*=ch[i]**(t//3)
   reduced.append((tuple(t%3 for t in v),I))
  add(out,tuple(reduced),a)
 return out
seam=(tuple(sd['source_cell'][0]),tuple(sd['source_cell'][1]));assert quotient(F(7,seam,3))==decode(sd['filler'])and quotient(defect(7,seam,3))==decode(sd['defect'])
checks=0
for m in [1,2,3]:
 for ch in product([-1,1],repeat=4):
  source=[a**(7*m)for a in ch]
  assert source==[a**m for a in ch];checks+=1
# Independent physical addressed powers in all degrees, arbitrary changed character.
def pwr(cell,m,ch):
 v,I=cell;out={}
 for offsets in product(range(m),repeat=len(I)):
  w=[m*x for x in v]
  for i,t in zip(I,offsets):w[i]+=t
  coeff=1
  for x,c in zip(w,ch):coeff*=c**(x//3)
  add(out,(tuple(x%3 for x in w),I),coeff)
 return out
num=0
for m,n,ch in [(2,3,(-1,1,1,1)),(3,3,(-1,1,1,1)),(3,2,(-1,-1,1,-1))]:
 for k in range(5):
  for I in combinations(range(4),k):
   for v in product(range(3),repeat=4):
    cell=(v,I);z={}
    for c,a in pwr(cell,n,tuple(x**m for x in ch)).items():
     for cc,b in pwr(c,m,ch).items():add(z,cc,a*b)
    assert z==pwr(cell,m*n,ch);num+=1
out={'status':'checked','sevenary_nonzero_defect_terms':len(u),'sevenary_filler_terms':len(f),'independently_rebuilt_diagonal_signs':True,'independently_rebuilt_higher_recursion_matches_every_saved_term':True,'inherited_F1_F2_receiver_used':True,'seam_projection_matches_every_saved_term':True,'character_rule_cases':checks,'signed_power_composition_addressed_columns':num,'automatic_promotions':0,'native_composable':False}
(D/'independent-operations-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(out,flush=True)
