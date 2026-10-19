"""Actual373reference symmetrizer, lost compact intertwining, and recorder generation boundary."""
from pathlib import Path
from fractions import Fraction as Q
import json,gzip
D=Path(__file__).resolve().parent;R=D.parents[2]
p=json.loads(gzip.decompress((R/'campaign-code/theory423/integral-history/building-boundary-kernel-v1.json.gz').read_bytes()));b=json.loads(gzip.decompress((R/'campaign-code/theory403/integral-history/building-coefficient-extension-v1.json.gz').read_bytes()));rho=list(map(Q,p['source_state']));N=len(rho);assert N==373 and rho[1]==rho[2]
def E(v):
 w=list(v);w[1]=w[2]=(v[1]+v[2])/2;return w
def P(v,perm):return[v[perm[i]]for i in range(N)]
checks=[]
for a in range(4):
 perm={r['source']:r['target']for r in b['four_coefficient_actions'][a][0]};witness=None
 for j in sorted({1,2,*[i for i in range(N)if perm[i]in[1,2]]}):
  f=[Q(int(i==j))for i in range(N)];v=[x-y for x,y in zip(E(P(f,perm)),P(E(f),perm))]
  if any(v):
   for k,r in enumerate(p['incidence_rows']):
    z=sum(v[i]for i in r)/len(r)
    if z:witness=dict(observable_basis=j,boundary_cylinder=k,cylinder_coordinates=p['cylinders'][k],PE_commutator_value=str(z),source_nonzero_coordinates=[[i,str(x)]for i,x in enumerate(v)if x]);break
  if witness:break
 checks.append(dict(compact_generator=a,symmetrized_kernel_intertwining_rejected=bool(witness),witness=witness))
for seed in[17,43]:
 f=[Q((seed*(i+1))%19-9)for i in range(N)];ef=E(f);assert E(ef)==ef and sum(rho[i]*ef[i]for i in range(N))==sum(rho[i]*f[i]for i in range(N));assert sum(rho[i]*ef[i]**2 for i in range(N))<=sum(rho[i]*f[i]**2 for i in range(N))
f=[Q(0)]*N;f[1]=1;f[2]=-1;assert all(v==0 for v in E(f));assert any(c['witness']for c in checks)
out=dict(schema='Theory434Actual373FiniteGenerationBoundary-v1',status='PASS',changed_pair=[1,2],equal_actual_reference_mass=str(rho[1]),changed_action='NontrivialC2swap(1,2), pulled back to originalGamma byv2(det):diag2 maps1,unipotents map0. Actual373coefficient action is not replaced.',symmetrizer='E=(I+swap)/2',Markov_UCP_commutative=True,idempotent=True,reference_preserving=True,rank=372,nonzero_kernel='e1-e2',actual_compact_intertwining_tests=checks,recorder_obstruction='Any deterministic composition of the actual locally reversible recorder transitions remains injective on its defined domain. E kills e1-e2, so no such composition realizes E as linear observable transport. Stochastic averaging or an explicit erased-environment output changes the receiver.',source20329_comparison='Source lazy+invertibleK4binaryfullshift criterion requires16configurations and its exact orbit collapse relations. Our373label action and infinite finite-alphabet recorder tapes are differentGsets; source59712count and length6bound do not transfer. Actual generator commutator above is a new receiver-specific probe.',guards='This is a useful nontrivial reference-preserving projection, but symmetrizing the actual boundary kernel breaks registeredcompactequivariance. Original373operator/core/PFreference, M6/M162matrix units and physicalclock remain unconstructed.',automatic_promotions=0)
(D/'boundary-generation-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actual373 symmetrizer',[(r['compact_generator'],r['symmetrized_kernel_intertwining_rejected'])for r in checks])
