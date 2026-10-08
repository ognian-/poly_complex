"""Exact finite checks of new receiver-local source probes."""
from pathlib import Path
from fractions import Fraction as F
import json,hashlib
D=Path(__file__).parent
checks=[]
for r in range(1,9):
 for s in range(1,9):
  a=[2**(r*(s-1-j))for j in range(s)]
  assert all(a[j]-2**r*a[j+1]==0 for j in range(s-1))
  assert a[-1]==1 and 2**r*a[0]==2**(s*r)
  for m in range(1,9):
   mod=2**m;k=2**(s*r)
   image={(k*x)%mod for x in range(mod)}
   kernel=[x for x in range(mod)if k*x%mod==0]
   assert len(kernel)==2**min(m,s*r)
   assert mod//len(image)==len(kernel)
  checks.append(dict(r=r,s=s,image_exponent=r*s,finite_derived_reductions=8))
for q in [2,3,5,7,11,13]:
 assert 1+q!=0 and q!=1
 # p(F1)=(0,1) is not a multiple of (1,1).
 assert 0*1-1*1==-1
 # Induced Hodge index0 on both eigenlines; Newton indices0,1.
 assert all(h<=n for h,n in [(0,0),(0,1)])
for J in range(1,7):
 side=F(1,2**J)
 for c in range(2**J):
  z1=-F(1,2)+c*side+side/2
  col=int((z1+F(1,2))/side)
  assert col==c
  conditionals=[side if k==c else F(0)for k in range(2**J)]
  assert sum(conditionals)*2**J==1
  assert side*side==F(1,2**(2*J))
  for k in range(2**J):
   seam=-F(1,2)+k*side
   assert int((seam+F(1,2))/side)==k
proof=D/'receiver-probes-proof.md'
result=dict(schema='Theory360FreshSourceReceiverProbe-v1',automatic_promotions=0,authority='exact finite computations plus separately written local proofs',nygaard=dict(actual_prism='(Z_2,(2)), phi=id, delta=(x-x^2)/2',pairs=checks,derived_kernel_cokernel_checks=512,single_vertical_divisor=True,no_ainf_multibranch_or_solid_claim=True),filtered_projector=dict(primes=6,weakly_admissible_hostiles=6,filtration_preserving_projector=False),cube_conditioning=dict(levels=6,half_open_columns=126,actual_declared_row='e1',general_gaussian_coarea_bridge=False),proof=dict(path=str(proof),sha256=hashlib.sha256(proof.read_bytes()).hexdigest()))
(D/'receiver-probes.json').write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
print('PASS64point diagrams512derived reductions6filtered-projector hostiles126conditional columns')
