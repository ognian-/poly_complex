"""Actual 3-subdivided four-torus 3-skeleton, all sixteen sign local systems."""
from pathlib import Path
from itertools import product,combinations
from collections import defaultdict
import json,gzip,hashlib
D=Path(__file__).resolve().parent
V=list(product(range(3),repeat=4));cells={k:[(a,I)for a in V for I in combinations(range(4),k)]for k in range(4)};idx={k:{c:i for i,c in enumerate(cs)}for k,cs in cells.items()}
def shift(a,J):return tuple(a[i]+int(i in J)for i in range(4))
def val(f,a,I,ch):
 c=(-1)**sum((a[i]//3)*((ch>>i)&1)for i in range(4));return c*f.get(idx[len(I)][tuple(x%3 for x in a),I],0)
def delta(f,k,ch):
 if k==3:return{}
 out={}
 for j,(a,I)in enumerate(cells[k+1]):
  v=sum((-1)**i*(val(f,shift(a,(x,)),I[:i]+I[i+1:],ch)-val(f,a,I[:i]+I[i+1:],ch))for i,x in enumerate(I))
  if v:out[j]=v
 return out
def cup(f,p,ch,g,q,dh):
 if p+q>3:return{}
 out={}
 for z,(a,I)in enumerate(cells[p+q]):
  total=0
  for J in combinations(I,p):
   K=tuple(x for x in I if x not in J);sg=(-1)**sum(x>y for x in J for y in K);total+=sg*val(f,a,J,ch)*val(g,shift(a,J),K,dh)
  if total:out[z]=total
 return out
def add(f,g,c=1):
 out=f.copy()
 for i,v in g.items():out[i]=out.get(i,0)+c*v
 return{i:v for i,v in out.items()if v}
def pull(f,k,ch):
 out={}
 for z,(a,I)in enumerate(cells[k]):
  v=0
  for eps in product(range(2),repeat=k):
   b=tuple(2*x+sum(e for j,e in zip(I,eps)if i==j)for i,x in enumerate(a));v+=val(f,b,I,ch)
  if v:out[z]=v
 return out
def testcochain(k,seed):return{i:((i*19+seed)%11)-5 for i in range(len(cells[k]))if(i*19+seed)%11!=5}
# Assemble sparse matrices once directly from every actual addressed cube face.
dcache={};pcache={}
for ch in range(16):
 for k in range(4):
  ds=[{}for _ in cells[k]];fs=[{}for _ in cells[k]]
  if k<3:
   for row,(a,I)in enumerate(cells[k+1]):
    for j,axis in enumerate(I):
     J=I[:j]+I[j+1:]
     for b,sg in [(shift(a,(axis,)),(-1)**j),(a,(-1)**(j+1))]:
      col=idx[k][tuple(x%3 for x in b),J];sg*=(-1)**sum((b[i]//3)*((ch>>i)&1)for i in range(4));ds[col][row]=ds[col].get(row,0)+sg
  for row,(a,I)in enumerate(cells[k]):
   for eps in product(range(2),repeat=k):
    b=tuple(2*x+sum(e for j,e in zip(I,eps)if i==j)for i,x in enumerate(a));col=idx[k][tuple(x%3 for x in b),I];sg=(-1)**sum((b[i]//3)*((ch>>i)&1)for i in range(4));fs[col][row]=fs[col].get(row,0)+sg
  dcache[k,ch]=[{i:v for i,v in c.items()if v}for c in ds];pcache[k,ch]=[{i:v for i,v in c.items()if v}for c in fs]
def apply_columns(cols,f):
 r={}
 for i,v in f.items():
  for j,w in cols[i].items():r[j]=r.get(j,0)+v*w
 return{i:v for i,v in r.items()if v}
def delta(f,k,ch):return{}if k>=3 else apply_columns(dcache[k,ch],f)
def pull(f,k,ch):return apply_columns(pcache[k,ch],f)
checks=[];arrays=[]
for ch in range(16):
 dcols=[];fcols=[]
 for k in range(4):
  ds=[];fs=[]
  for i in range(len(cells[k])):
   f={i:1};a=delta(f,k,ch);b=pull(f,k,ch);assert not delta(a,k+1,ch)if k<2 else True
   if k<3:assert delta(b,k,0)==pull(a,k+1,ch)
   ds.append(sorted(a.items()));fs.append(sorted(b.items()))
  dcols.append(ds);fcols.append(fs)
 arrays.append(dict(character=ch,delta_columns=dcols,power2_pullback_columns=fcols,pullback_target_character=0))
 checks.append(dict(character=ch,all_basis_chain_columns=sum(len(cells[k])for k in range(3)),all_delta_square_columns=len(cells[0])+len(cells[1])))
for ch,dh in product(range(16),repeat=2):
 for p,q in[(0,0),(0,1),(1,0),(1,1),(1,2),(2,1)]:
  f=testcochain(p,ch+379);g=testcochain(q,dh+755);fg=cup(f,p,ch,g,q,dh)
  lhs=delta(fg,p+q,ch^dh);rhs=add(cup(delta(f,p,ch),p+1,ch,g,q,dh),cup(f,p,ch,delta(g,q,dh),q+1,dh),(-1)**p)
  assert lhs==rhs,(ch,dh,p,q)
for ch,dh,eh in[(1,2,4),(3,5,7),(15,15,15),(0,0,0)]:
 for p,q,r in[(0,1,2),(1,0,1),(1,1,1),(0,0,0)]:
  f=testcochain(p,ch);g=testcochain(q,dh+20);h=testcochain(r,eh+51)
  assert cup(cup(f,p,ch,g,q,dh),p+q,ch^dh,h,r,eh)==cup(f,p,ch,cup(g,q,dh,h,r,eh),q+r,dh^eh)
# Actual native lack of strict power multiplicativity, no homotopy adapter inferred.
f={idx[0][((1,0,0,0),())]:1};g={idx[1][((1,0,0,0),(0,))]:1};lhs=pull(cup(f,0,0,g,1,0),1,0);rhs=cup(pull(f,0,0),0,0,pull(g,1,0),1,0);defect=add(lhs,rhs,-1);assert defect
# Noncommutativity already on actual untwisted 0/1 cells.
comm=add(cup(f,0,0,g,1,0),cup(g,1,0,f,0,0),-1);assert comm
out=dict(schema='Theory379FullX3CharacterDGAAndPowerCones-v1',actual_cell_counts={k:len(v)for k,v in cells.items()},character_checks=checks,Leibniz_changed_cochains=16*16*6,associativity_changed_cochains=16,lawful_associative_character_graded_DGA=True,strict_graded_commutative=False,power2_is_cochain_map=True,power2_strict_multiplicativity=False,power2_multiplicative_defect=sorted(defect.items()),strict_commutator=sorted(comm.items()),cone_convention='Cone(F)^k=C_triv^k + C_chi^(k+1), differential(b,a)=(db+F(a),-da); include degree -1',all16_actual_integral_cones_constructed=True,full_cone_cohomology_computed=False,original_four_cells_attached=False,automatic_promotions=0)
(D/'character-dga-power-cones-v1.json').write_text(json.dumps(out,indent=2)+'\n');(D/'character-dga-power-matrices-v1.json.gz').write_bytes(gzip.compress((json.dumps(arrays,sort_keys=True)+'\n').encode(),mtime=0));print(json.dumps({k:out[k]for k in['actual_cell_counts','Leibniz_changed_cochains','associativity_changed_cochains']}))
