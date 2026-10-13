"""Integral AW diagonal homotopy on actual small linking 3-spheres."""
from itertools import combinations,product
from collections import Counter
from fractions import Fraction as Q
from pathlib import Path
import json,hashlib
D=Path(__file__).parent
simp=[list(combinations(range(5),k+1)) for k in range(4)]
def add(c,s,a=1):
 if a:c[s]+=a
 if c[s]==0:del c[s]
def bd(s):
 c=Counter()
 if len(s)>1:
  for i in range(len(s)):add(c,s[:i]+s[i+1:],(-1)**i)
 return c
def lin(f,c):
 o=Counter()
 for s,a in c.items():
  for t,b in f(s).items():add(o,t,a*b)
 return o
z=Counter({s:(-1)**i for i,s in enumerate(simp[3][::-1])})
# Natural boundary orientation is face omitting i, i=0..4.
z=Counter({tuple(j for j in range(5)if j!=i):(-1)**i for i in range(5)})
def proj(s):
 if len(s)==1:return Counter({(0,):1})
 if s==(1,2,3,4):return z.copy()
 return Counter()
def h(s):return Counter({(0,)+s:1}) if 0 not in s and len(s)<4 else Counter()
for k,ss in enumerate(simp):
 for s in ss:
  lhs=lin(bd,h(s));rhs=lin(h,bd(s))
  for x,a in rhs.items():add(lhs,x,a)
  goal=Counter({s:1})
  for x,a in proj(s).items():add(goal,x,-a)
  assert lhs==goal

def aw(s):return Counter({(s[:i+1],s[i:]):1 for i in range(len(s))})
def tbd(pair):
 a,b=pair;c=Counter()
 for x,v in bd(a).items():add(c,(x,b),v)
 for y,v in bd(b).items():add(c,(a,y),(-1)**(len(a)-1)*v)
 return c
def th(pair):
 a,b=pair;c=Counter()
 for x,v in h(a).items():add(c,(x,b),v)
 for x,v in proj(a).items():
  for y,w in h(b).items():add(c,(x,y),(-1)**(len(a)-1)*v*w)
 return c
for ss in simp:
 for s in ss:assert lin(tbd,aw(s))==lin(aw,bd(s))
Az=lin(aw,z);primitive=Counter()
for s,v in z.items():add(primitive,((0,),s),v);add(primitive,(s,(0,)),v)
defect=Az.copy()
for s,v in primitive.items():add(defect,s,-v)
K=lin(th,Az);assert lin(tbd,K)==defect and defect
# Next coherence: the primitive comparison has an explicit degree5 associator filler.
def triple_bd(t):
 c=Counter()
 for i,a in enumerate(t):
  for v,b in bd(a).items():add(c,t[:i]+(v,)+t[i+1:],(-1)**sum(len(x)-1 for x in t[:i])*b)
 return c
def triple_h(t):
 c=Counter()
 for i,a in enumerate(t):
  prefix=[list(proj(x).items())for x in t[:i]]
  for pp in product(*prefix):
   for v,b in h(a).items():
    aa=tuple(x for x,k in pp)+(v,)+t[i+1:];coef=b*(-1)**sum(len(x)-1 for x in t[:i])
    for x,k in pp:coef*=k
    add(c,aa,coef)
 return c
assoc=Counter()
for (a,b),v in K.items():
 for (x,y),c in aw(a).items():add(assoc,(x,y,b),v*c)
 for (x,y),c in aw(b).items():add(assoc,(a,x,y),-v*c)
 add(assoc,(a,b,(0,)),v);add(assoc,((0,),a,b),-v)
assert not lin(triple_bd,assoc)
L=lin(triple_h,assoc);assert lin(triple_bd,L)==assoc
# Geometric affine simplex centred at each actual puncture, inside separated tiny box.
labels=json.load(open('campaign-code/theory398/root/integral-linking-retract-v1.json'))['geometric_labels']
r=Q(1,1000);geom=[]
for row in labels:
 p=list(map(Q,row['new_puncture']));vertices=[[p[j]+r*(int(i==j) if i<4 else -1)for j in range(4)]for i in range(5)]
 assert all(sum(vertices[i][j]for i in range(5))/5==p[j]for j in range(4))
 geom.append({'puncture':row['new_puncture'],'vertices':[[str(q)for q in v]for v in vertices],'orientation':'ordered simplex orientation dx0^dx1^dx2^dx3; signed boundary; reverse z if determinant convention is negative'})
# Character-fibre transport on each chosen tether. Crossing an ambient loop multiplies by chi(loop).
characters=[]
for chi in product([-1,1],repeat=4):
 powers=[]
 for m in [-3,-2,-1,0,2,3]:
  target=tuple(c**m if m>=0 else c**(-m)for c in chi)
  powers.append({'degree':m,'pullback_character':target,'extra_sphere_identity_requires_retained_tether_transport':True,'same_character':target==chi})
 characters.append({'character':chi,'powers':powers,'tether_loop0_transport':chi[0]})
enc=lambda c:[{'simplex_pair':[list(x)for x in s],'coefficient':v}for s,v in sorted(c.items())]
out={'schema':'Theory399GeometricLinkingSphereAW-v1','sphere_count':175,'actual_affine_spheres':geom,'fundamental_cycle':[[list(s),v]for s,v in z.items()],'AW_terms':enc(Az),'primitive_diagonal_terms':enc(primitive),'nonzero_diagonal_defect':enc(defect),'integral_diagonal_homotopy_K':enc(K),'identity':'d K = AW(z) - (v0 tensor z + z tensor v0)','associator_defect':enc(assoc),'integral_degree5_associator_filler':enc(L),'associator_identity':'dL=(AW tensor1)K-(1tensor AW)K+K tensor v0-v0 tensor K','all_simplex_chain_and_SDR_checks':True,'all16_character_transport':characters,'character_hostile':'For chi=(-1,1,1,1), even m changes it to trivial; an endomorphism of the same local system is not supplied. A tether changed by loop0 negates every sphere fibre.','fine_quotient_guard':'This is the actual singular/simplicial AW on each affine geometric linking sphere. It does not descend the old six-vertex Serre cup or supply a common global fine comparison; its mixed terms are explicitly retained.','relative168_166_guard':'A characteristic map/triangulation of every new attachment is needed to glue these local K into the original nonproduct diagonal. Old incidence matrices alone do not determine that map.','automatic_promotions':0}
(D/'geometric-sphere-aw-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('175 geometric spheres; local AW defect',len(defect),'homotopy terms',len(K),'16characters')
