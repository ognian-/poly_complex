"""Actual binary subdivision of every old periodic cell, retaining all85 marks."""
from pathlib import Path
from itertools import product
from collections import defaultdict
import sys,json
from sage.all import ZZ,matrix
D=Path(__file__).parent;R=D.parents[2];sys.path.insert(0,str(R/'apoly'));import theory348_metric as C
def clean(z):return {k:v for k,v in z.items()if v}
def boundary(z,N):
 out=defaultdict(int)
 for (o,axes),c in z.items():
  for j,a in enumerate(axes):
   rest=axes[:j]+axes[j+1:];q=list(o);q[a]=(q[a]+1)%N;out[tuple(q),rest]+=(-1)**j*c;out[o,rest]-=(-1)**j*c
 return clean(out)
def sub(z):
 out=defaultdict(int)
 for (o,axes),c in z.items():
  for bits in product(range(2),repeat=len(axes)):
   q=[2*x for x in o]
   for a,b in zip(axes,bits):q[a]+=b
   out[tuple(q),axes]+=c
 return clean(out)
def collapse(z):
 out=defaultdict(int)
 for (o,axes),c in z.items():
  if any(o[a]%2==0 for a in axes):continue
  out[tuple(x//2 for x in o),axes]+=c
 return clean(out)
def main():
 checks=[]
 for k,n in enumerate(C.FULL_COUNTS):
  for j in range(n):
   o,axes=C.cells._decode(k,j);z={(o,axes):1};s=sub(z);assert collapse(s)==z and boundary(s,6)==sub(boundary(z,3));assert sum(v*v for v in s.values())==2**k
  checks.append(dict(degree=k,all_old_cells=n,subdivision_Gram_diagonal=2**k))
 old=json.loads((R/'campaign-code/theory393/root/experiments/double-periodic-cup-v1.json').read_bytes())['full_marked_comparison'];M=matrix(ZZ,old['columns']);cols=[]
 for j in range(85):
  z={C.cells._decode(3,i):int(M[i,j])for i in range(324)if M[i,j]};s=sub(z);assert not boundary(s,6)and collapse(s)==z
  cols.append(dict(mark=j,coarse_support=len(z),fine_support=len(s),fine_chain=[[list(o),list(aa),c]for (o,aa),c in sorted(s.items())]))
 relation=defaultdict(int)
 for c in cols[:81]:
  for o,a,v in c['fine_chain']:relation[tuple(o),tuple(a)]+=v
 assert not clean(relation)
 # The chosen monotone collapse p is strictly compatible with the ordered
 # one-dimensional cup, checked on every coarse vertex/edge basis pair.
 cupchecks=0
 for f in range(3):
  for e in range(3):
   for j in range(6):
    pu=int(j%2==1 and j//2==e);pf=int(j//2==f);pfr=int(((j+1)%6)//2==f)
    assert pf*pu==int(j%2==1 and j//2==e and e==f)
    assert pu*pfr==int(j%2==1 and j//2==e and (e+1)%3==f);cupchecks+=2
 out=dict(schema='Theory394BinaryPeriodicRefinement-v1',automatic_promotions=0,receiver='Actual full periodic3-coordinate cubical torus and retained3-skeleton, subdivided into6-coordinate cells in each axis',all_degree_chain_checks=checks,old_marks=cols,all85_recovered_exactly=True,old_rank84_primitive_preserved=True,sole_relation_preserved=True,primitive_proof='The integral collapse p is a left inverse to subdivision s on every chain degree. Thus s(C3) is a direct summand; the inherited primitive rank84 marked sublattice stays primitive and has exactly the same relations. All85 cycles were mapped, checked closed, and recovered individually.',cup_basis_checks=cupchecks,cup='The monotone collapse pullback p* preserves the ordered one-dimensional cup exactly; tensor Koszul products give the actual cubical DGA map. The subdivision pullback s* is only a chain inverse and need not be strictly multiplicative.',homotopy='On each1D refined factor h(v_(2j+1))=edge_(2j), h(v_(2j))=0, h(edges)=0 gives dh+hd=1-sp; tensor contractions give the full product homotopy.',Haar_guard='Each local two-child sum/difference block has determinant-2. Primitive cellular subdivision/collapse preserves the integral marks; normalized Haar coordinates and average/detail lattices remain separate. GlobalZ/3 orZ/6 translations are not the exponent2 Cantor group.',metric='Literal flat subdivision Gram is2^k I in degree k. Degreewise fine metric2^-k makes s an isometry on this chosen chain image, but no original sheared/polarization or simultaneous adjoint/prism identification is inferred.',remaining='Use the binary refinement on a specified original85/95 attachment with its own metric/cup/physical producer; retain refinement choices and investigate the higher homotopy of s*.' )
 (D/'experiments/binary-periodic-refinement-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n');print('all85 recovered; chain checks',sum(r['all_old_cells']for r in checks),'cup',cupchecks,flush=True)
if __name__=='__main__':main()
