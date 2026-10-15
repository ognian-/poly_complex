"""Actual Q8 normalized-bar degree2 cohomology of retained E8(-2) module."""
from sage.all import *
from pathlib import Path
from hashlib import sha256
import json,gzip,time
D=Path(__file__).resolve().parent;ROOT=D.parents[3];t0=time.time()
mp='campaign-code/theory416/root/marking/work2-q8-NS-module-v1.json';qp='campaign-code/theory402/integral-history/arithmetic-full-coherence-v1.json.gz'
m=json.loads((ROOT/mp).read_text());q=json.load(gzip.open(ROOT/qp,'rt'));labels=sorted(map(int,m['right_representation']));e=m['original_identity_label'];non=[a for a in labels if a!=e];mul=q['quotient_multiplication'];act={a:matrix(ZZ,m['right_representation'][str(a)]).inverse().transpose()for a in labels};I=identity_matrix(ZZ,8)
idx1={a:i for i,a in enumerate(non)};idx2={(a,b):i for i,(a,b)in enumerate((a,b)for a in non for b in non)};idx3={(a,b,c):i for i,(a,b,c)in enumerate((a,b,c)for a in non for b in non for c in non)}
d1=zero_matrix(ZZ,len(idx2)*8,len(idx1)*8,sparse=True)
for (a,b),j in idx2.items():
 for r in range(8):
  for s in range(8):d1[8*j+r,8*idx1[b]+s]+=act[a][r,s]
  ab=mul[a][b]
  if ab!=e:d1[8*j+r,8*idx1[ab]+r]-=1
  d1[8*j+r,8*idx1[a]+r]+=1

d2=zero_matrix(ZZ,len(idx3)*8,len(idx2)*8,sparse=True)
for (a,b,c),j in idx3.items():
 for r in range(8):
  for s in range(8):d2[8*j+r,8*idx2[b,c]+s]+=act[a][r,s]
  ab=mul[a][b];bc=mul[b][c]
  if ab!=e:d2[8*j+r,8*idx2[ab,c]+r]-=1
  if bc!=e:d2[8*j+r,8*idx2[a,bc]+r]+=1
  d2[8*j+r,8*idx2[a,b]+r]-=1
assert d2*d1==0
B=d1.transpose().row_module();Z=B.saturation();rank=B.rank();modrank=matrix(GF(101),d2).rank();assert modrank+rank==d1.nrows()
# Since d2 d1=0 and mod101 rank reaches the rational upper bound, ker_Z d2=Sat(im_Z d1).
Zmat=Z.basis_matrix();C=matrix(ZZ,Zmat.transpose().solve_right(d1));assert Zmat.transpose()*C==d1
sdiag=C.smith_form()[0].diagonal();tors=[int(abs(a))for a in sdiag if abs(a)>1];assert all(8%a==0 for a in tors)

def rows(M):return [list(map(int,row))for row in M.rows()]
def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
out=dict(schema='Theory417OriginalQ8BarH2-v1',status='EXACT_NORMALIZED_BAR_COEFFICIENT_COHOMOLOGY',automatic_promotions=0,
 inputs=[pin(ROOT/mp),pin(ROOT/qp),pin(Path(__file__))],group_labels=labels,identity=e,normalized_cochain_ranks=[56,392,2744],
 d1_rank=rank,d2_mod101_rank=modrank,rational_kernel_dimension=rank,cocycle_lattice_basis=rows(Zmat),coboundary_coordinates=rows(C),
 H2_torsion_invariants=tors,H2_free_rank=0,all_products_original=True,delta_squared_zero=True,
 proof='Normalized actual group multiplication and retained module action give d2d1=0. Mod101 rank attains the rational upper bound, so the saturated image of d1 is exactly the integral kernel of d2. Smith quotient computes H2.',
 guards=['This is H2 of actual Q8 quotient coefficient module, not H2 of the120group nor originalN22 extension.','No bar-to-geometric-cochain comparison, disk-face homotopy, totalH6 or Hodge filtration comparison.','The coefficient action/embedding remains retained choice.'],elapsed_seconds=time.time()-t0)
p=D/'q8-bar-H2-v2.json';assert not p.exists();p.write_text(json.dumps(out,indent=2,default=int)+'\n')
print('PASS Q8 H2',tors,'ranks',rank,modrank,'time',time.time()-t0)
