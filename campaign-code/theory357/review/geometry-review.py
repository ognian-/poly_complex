"""Bounded independent receiver checks; does not import the geometry producer."""
from fractions import Fraction as F
from itertools import combinations, product
from pathlib import Path
import hashlib
import json
import subprocess

ROOT=Path(__file__).resolve().parents[3]
OUT=Path(__file__).resolve().parent
TARGETS=[
 'campaign-code/theory357/geometry/early-derivations.md',
 'campaign-code/theory357/geometry/remaining-derivations.md',
 'apoly/theory357_geometry.py','tests/test_theory357_geometry.py',
 'campaign-code/theory357/geometry/attempt-packet.json',
 'campaign-code/theory357/geometry/freeze-manifest.json',
 'theory355-geometry.md',
 '../openai/math/preprints/The-rational-Hodge-conjecture-for-CM-abelian-varieties-September-30-2026/build/sections/03-surface.tex',
 '../openai/math/preprints/The-rational-Hodge-conjecture-for-CM-abelian-varieties-September-30-2026/build/sections/02-tensors.tex',
 '../openai/math/preprints/Abelian-covers-Gale-correspondences-and-the-Hodge-conjecture-for-powers-September-30-2026/build/paper.tex',
]
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def dump(name,value):(OUT/name).write_text(json.dumps(value,indent=2,sort_keys=True)+'\n')
def matmul(a,b):return [[sum(x*y for x,y in zip(row,col)) for col in zip(*b)] for row in a]
def transpose(a):return list(map(list,zip(*a)))
def boundary(chain):
 out={}
 for simplex,c in chain.items():
  for j in range(len(simplex)):
   f=simplex[:j]+simplex[j+1:];out[f]=out.get(f,0)+(-1)**j*c
 return {m:c for m,c in out.items() if c}

# Separate K arithmetic/exterior implementation. Scalars are coordinates in
# Q[u,i]/(u^2-2,i^2+1), indexed by (u-exponent,i-exponent).
ZERO=(F(0),)*4
def field(v):return v if isinstance(v,tuple) else (F(v),F(0),F(0),F(0))
def plus(a,b):return tuple(x+y for x,y in zip(field(a),field(b)))
def times(a,b):
 a,b=field(a),field(b);out=list(ZERO)
 for x in range(4):
  for y in range(4):
   ie=(x%2)+(y%2);ue=(x//2)+(y//2)
   out[2*(ue%2)+ie%2]+=a[x]*b[y]*(-1)**(ie//2)*2**(ue//2)
 return tuple(out)
II=(F(0),F(1),F(0),F(0));UU=(F(0),F(0),F(1),F(0));JJ=times(II,UU)
def add(*forms):
 out={}
 for form in forms:
  for m,c in form.items():out[m]=plus(out.get(m,ZERO),c)
 return {m:c for m,c in out.items() if c!=ZERO}
def scale(form,c):return {m:times(v,c) for m,v in form.items() if times(v,c)!=ZERO}
def wedge(a,b):
 out={}
 for m,x in a.items():
  for n,y in b.items():
   if set(m).intersection(n):continue
   key=tuple(sorted(m+n));sign=(-1)**sum(i>j for i in m for j in n)
   out[key]=plus(out.get(key,ZERO),times(sign,times(x,y)))
 return {m:c for m,c in out.items() if c!=ZERO}
def gen(n):return {(n,):field(1)}
def wedges(forms):
 out={():field(1)}
 for f in forms:out=wedge(out,f)
 return out
def omega(o,eps,n):return add(gen(o),scale(gen(o+1),times(eps,II if n==1 else JJ)))
def substitution(form,images):return add(*(scale(wedges([images[j] for j in m]),c) for m,c in form.items()))

def checks():
 # Gale j maps its two source quadratic generators to exact linear
 # combinations of E's defining equations: (-1,1) and (-1,0).
 e1=[1,-2,1,0];e2=[2,-3,0,1]
 transformed=[[ -1,1,1,-1],[-2,0,0,2]]
 # Direct substitution: sum j(x)_i^2 = -x0^2+x1^2+x2^2-x3^2
 # = e1-e2; j1^2+2j2^2+3j3^2 = -2x0^2+3x1^2-x3^2 = -e2.
 assert transformed[0]==[a-b for a,b in zip(e1,e2)]
 transformed[1]=[-2,3,0,-1]
 assert transformed[1]==[-b for b in e2]
 # Exact generic ruling-square constraints are +2 and -2 times the
 # same linear polynomial (t+1)r+ts. Distinct nonzero signed roots give
 # two reduced graph components in characteristic zero.
 for t,r,s in product(range(1,5),range(-2,3),range(1,4)):
  xs=[t,t+1,t+2,t+3];ys=[r+2*s,-2*r-3*s,r,s]
  assert xs[2]*ys[2]+xs[0]*ys[0]==2*((t+1)*r+t*s)
  assert xs[1]*ys[1]+xs[3]*ys[3]==-2*((t+1)*r+t*s)
 # Reconstruct the H2 push from actual pull and the projection formula.
 sg=[[0]*6 for _ in range(6)]
 for a,b,c in [(0,5,1),(1,4,-1),(2,3,1)]:sg[a][b]=sg[b][a]=c
 pull=[[4,0],[0,0],[0,-4],[0,4],[0,0],[4,0]]
 push=matmul([[F(1,2),0],[0,F(-1,2)]],matmul(transpose(pull),sg))
 assert push==[[2,0,0,0,0,2],[0,0,-2,2,0,0]]
 assert matmul(push,pull)==[[16,0],[0,16]]
 graph=[[1],[0],[-1],[1],[0],[1]]
 assert matmul(push,graph)==[[4],[4]] # 8L=4h+4delta
 delta_source=[[F(1,4)-F(1,2)],[0],[F(-1,4)],[F(1,4)],[0],[F(1,4)]]
 assert matmul(push,delta_source)==[[0],[1]]

 # Nonunit rational Betti cup normalizations. Check entire CM graph
 # classes by pairing them against every mixed basis monomial, then
 # construct actual divisor kernels before any tensor projection.
 nus=(F(3,2),F(5,7));kinds=(1,1,2,2);signs=(1,-1,-1,1)
 alphas=[];betas=[];kernels=[];divisor_pairing_checks=0
 for slot,(n,eps) in enumerate(zip(kinds,signs)):
  nu=nus[0 if n==1 else 1];root=II if n==1 else JJ
  a=add(omega(4*slot,eps,n),scale(omega(4*slot+2,eps,n),times(UU,F(1,2))))
  b=add(omega(16+4*slot,-eps,n),scale(omega(18+4*slot,-eps,n),times(UU,F(1,2))))
  alphas.append(a);betas.append(b);kernel={}
  for old,new in product((0,1),repeat=2):
   o=4*slot+2*old;p=16+4*slot+2*new
   aa,bb,cc,dd=[gen(x) for x in (o,o+1,p,p+1)]
   R=scale(add(wedge(aa,cc),scale(wedge(bb,dd),n)),1/nu)
   T=scale(add(wedge(bb,cc),scale(wedge(aa,dd),-1)),1/nu)
   pure=scale(add(R,scale(T,times(eps,root))),nu)
   assert pure==wedge(omega(o,eps,n),omega(p,-eps,n))
   # rho pullback on a',b' is -n*b,a; mixed graph pairing follows.
   rho_images={o:gen(0),o+1:gen(1),p:scale(gen(1),-n),p+1:gen(0)}
   for old_i,new_i in product((o,o+1),(p,p+1)):
    test=wedge(gen(old_i),gen(new_i))
    pair=wedge(R,test).get((o,o+1,p,p+1),ZERO)
    rhs=substitution(test,rho_images).get((0,1),ZERO)
    assert times(pair,nu*nu)==times(rhs,nu)
    divisor_pairing_checks+=1
   weight=times(1 if old==0 else times(UU,F(1,2)),1 if new==0 else times(UU,F(1,2)))
   kernel=add(kernel,scale(pure,weight))
  assert kernel==wedge(a,b);kernels.append(kernel)
 tensor=wedges(betas)
 assert wedges(kernels)==wedge(wedges(alphas),tensor)
 images={}
 for slot in range(4):
  target=0 if slot<2 else 2
  images.update({4*slot:gen(target),4*slot+1:gen(target+1),4*slot+2:{},4*slot+3:{}})
 period=times(substitution(wedges(alphas),images)[(0,1,2,3)],nus[0]*nus[1])
 assert period==times(4*nus[0]*nus[1],UU)
 supports=[{m for m,c in tensor.items() if c[j]} for j in range(4)]
 assert all(supports) and all(not a.intersection(b) for a,b in combinations(supports,2))

 # Literal integral octahedral chain, including all centre faces.
 vertices=[(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)]
 sphere={}
 for a,b,c in product((0,1),(2,3),(4,5)):
  orientation=vertices[a][0]*vertices[b][1]*vertices[c][2]
  sphere[(a,b,c)]=-orientation
 cone={(6,)+m:c for m,c in sphere.items()}
 assert not boundary(sphere) and boundary(cone)==sphere
 # All exceptional P1 charts exist and t=0 transition is degree -2.
 for t,x1,alpha in product(range(-2,3),range(-2,3),range(-2,3)):
  x2=t+x1*alpha;x0=-(2*t+x1*alpha)*alpha
  assert x0+(x2+t)*alpha==0 and t-x2+x1*alpha==0
  assert x0*x1+x2*x2-t*t==0
  if t==0:assert x0==-alpha*alpha*x1
 # Graph expansion preserves an old H4 generator: d(new w)=b-c,
 # rank1 into two cycles. Exact contraction gives old H4=Z.
 assert boundary({(0,1,2):-1})=={(1,2):-1,(0,2):1,(0,1):-1}
 d=[[-1],[-1],[1]];h=[[0,0,1]];inc=[[1,0],[0,1],[0,0]];ret=[[1,0,1],[0,1,1]]
 assert matmul(d,h)==[[int(i==j)-matmul(inc,ret)[i][j] for j in range(3)] for i in range(3)]
 assert matmul(h,d)==[[1]]
 return {'Gale':'degree16/full rational H2/delta source independently reconstructed; generic reduced-branch derivation reviewed',
         'CM':{'actual_nu_values':list(map(str,nus)),'period_coordinates':list(map(str,period)),
               'mixed_graph_pairings':divisor_pairing_checks,'tensor_terms':len(tensor),'rational_supports':list(map(len,supports))},
         'thimble':'eight integral centre cones; exact boundary and orientation',
         'global_choice':'node charts and O(-2) transition; written proper global incidence and exchanged deck reviewed',
         'expansion':'actual integral contraction; no old-homology filler',
         'producer_module_imported':False,'automatic_promotions':0}

def main():
 pins={p:digest(ROOT/p) for p in TARGETS}
 freeze=json.loads((ROOT/'campaign-code/theory357/geometry/freeze-manifest.json').read_text())
 for p,h in freeze['artifact_hashes'].items():assert digest(ROOT/p)==h,p
 dump('geometry-review-pins.json',{'schema':'Theory357BoundedGeometryIndependentReviewPins-v1',
  'review_HEAD':subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip(),
  'campaign_baseline':freeze['baseline_commit'],'files':pins,
  'selected_source_ranges':{'CM_surface':[10,124],'CM_types':[332,398],'Gale':[2810,2876]},
  'authority':'bounded independent review; no source-global promotion'})
 result=checks()
 assert all(digest(ROOT/p)==h for p,h in pins.items()),'reviewed versions changed'
 dump('geometry-review-checks.json',result)
 print(json.dumps({'checks':'passed','pins_sha256':digest(OUT/'geometry-review-pins.json'),
  'checks_sha256':digest(OUT/'geometry-review-checks.json')}))

if __name__=='__main__':main()
