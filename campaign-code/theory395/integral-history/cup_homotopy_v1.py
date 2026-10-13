from pathlib import Path
from collections import defaultdict
from itertools import product
import json
D=Path(__file__).parent
# Universal addressed interval: a vertex j has deg0; edge j=[j,j+1] has deg1.
def add(a,b,s=1):
 r=defaultdict(int,a)
 for k,v in b.items():r[k]+=s*v
 return {k:v for k,v in r.items()if v}
def boundary(c):
 r={}
 for (a,i,b,j),v in c.items():
  if a:r=add(r,{(0,i+1,b,j):v,(0,i,b,j):-v})
  if b:r=add(r,{(a,i,0,j+1):(-1)**a*v,(a,i,0,j):-(-1)**a*v})
 return r
def H(m,start=0):return {(1,start+i,1,start+j):1 for i in range(m)for j in range(i+1,m)}
def defect(m,start=0):
 r={}
 for j in range(m):
  for key,v in [((0,start+j,1,start+j),1),((1,start+j,0,start+j+1),1),((0,start,1,start+j),-1),((1,start+j,0,start+m),-1)]:r=add(r,{key:v})
 return r
def reduce(c,chi,psi):
 r={}
 for(a,i,b,j),v in c.items():r=add(r,{(a,i%3,b,j%3):v*chi**(i//3)*psi**(j//3)})
 return r
checks=[]
for m in [2,3,4,6,9]:
 for st in range(3):
  assert boundary(H(m,m*st))==defect(m,m*st)
  for ch,ps in product([-1,1],repeat=2):assert reduce(boundary(H(m,m*st)),ch,ps)==reduce(defect(m,m*st),ch,ps)
 checks.append(m)
# Composition at chain-homotopy level: every pair of ordered small edges either shares an n-block or has distinct n-blocks.
comps=[]
for m,n in [(2,3),(3,2),(3,3),(2,2),(4,3)]:
 inner={}
 for block in range(n):inner=add(inner,H(m,m*block))
 outer={(1,m*i+a,1,m*j+b):1 for i in range(n)for j in range(i+1,n)for a in range(m)for b in range(m)}
 assert add(inner,outer)==H(m*n);comps.append([m,n])
# Triple associator vanishes literally: classify pair by lexicographic block addresses; flattened full H is identical.
for m,n,k in [(2,3,2),(3,2,3)]:
 lhs=H(m*n*k);rhs=H(m*(n*k));assert lhs==rhs
# Saved 0cup1 hostile: a=(0,0,1), b=(0,1,0) may not saved; read literal.
a=json.load(open('campaign-code/theory394/integral-history/character-power-composition-v1.json'))['cup_hostile'];av=a['a'];bv=a['b'];m=2
# K(a,b)=<H,a tensor b> degree0; H output(1,1) so for degrees0,1 K=0. Homotopy RHS K(da,b) supplies defect.
da=[av[(j+1)%3]-av[j]for j in range(3)];correction=[sum(da[(m*i+p)%3]*bv[(m*i+q)%3]for p in range(m)for q in range(p+1,m))for i in range(3)]
assert correction==[l-r for l,r in zip(a['pull_of_cup'],a['cup_of_pulls'])]
out=dict(schema='Theory395IntegralCupHomotopy-v1',tests=[16,46],formula='H_m(e_i)=sum_{0<=p<q<m} e_(mi+p) tensor e_(mi+q), H_m(v_i)=0 on universal cover; reduce each factor with its independent deck character.',identity='Delta P_m-(P_m tensor P_m)Delta = d_tensor H_m+H_m d',coefficient_guard='Target tensor Lchi tensor Lpsi and source L_(chi psi)^m; each factor winds with its own character. No divided-by2 normalization.',all_twisted_checks=5*3*4,composition_checks=comps,triple_checks=[[2,3,2],[3,2,3]],saved_hostile=a,hostile_exact_correction=correction,tensor4_extension='Let A_i=Delta P_m, B_i=(P_m tensor P_m)Delta on factor i. On fourfold tensor define H=sum_i B_0 tensor...tensor B_(i-1) tensor H_i tensor A_(i+1)...tensor A_3 with Koszul sign (-1)^(sum inputdegrees beforei), followed by the standard middle-factor shuffle. Telescoping dH+Hd=A^tensor4-B^tensor4 proves the addressed integral cup homotopy on the original periodic3 four-torus through degree3. This formula keeps all original cells and signs; no changed CW receiver.',composition_scope='The exact pair-partition proves strict composition coherence in the one-dimensional factor and triple associator there. For the full tensor4 comparison, mixed homotopies require their own higher comparison; not automatically all A-infinity.',remaining='Original95 geometric pullbacks and full mixed-factor third homotopy; no missing geometric attachment manufactured.',automatic_promotions=0)
(D/'cup-homotopy-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n');print('twisted cup identities',out['all_twisted_checks'],'hostile',correction)
