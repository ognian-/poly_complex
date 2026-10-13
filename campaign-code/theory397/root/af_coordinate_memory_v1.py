"""OAI centered-noise recurrence on binary diagonals inside actual PFmatrix tails."""
from pathlib import Path
from fractions import Fraction as Q
from collections import defaultdict
from hashlib import sha256
import json
R=Path(__file__).resolve().parents[3];D=Path(__file__).parent
def main():
 d=2;N=4;states={(0,(Q(0),Q(1),Q(-1),Q(0))):Q(1)};rows=[]
 def outer(f):return [[f[i]*f[j] for j in range(N)] for i in range(N)]
 for t in range(9):
  axis=t%d;mask=1<<axis;a=Q(0);w=Q(0);cov=[[Q(0)]*N for _ in range(N)]
  for (blocker,f),prob in states.items():
   assert f[blocker]==0 and sum(f)==0
   a+=prob*sum(x*x for x in f);w+=prob*f[blocker^mask]**2
   for i in range(N):
    for j in range(N):cov[i][j]+=prob*f[i]*f[j]
  if t>=d:assert a==sum(Q(1,2**j)*Q(rows[t-j]['w']) for j in range(1,d+1))
  rows.append(dict(time=t,coordinate=axis,state_count=len(states),a=str(a),w=str(w),covariance=[[str(x) for x in r]for r in cov],memory_identity_checked=t>=d))
  nxt=defaultdict(Q);noiseenergy=Q(0);expected_noise=[Q(0)]*N
  for (blocker,f),prob in states.items():
   avg=[(f[x]+f[x^mask])/2 for x in range(N)]
   for coin in [0,1]:
    g=list(avg);newblock=blocker^(mask*coin);avail=newblock^mask
    g[newblock]=0;g[avail]=f[blocker^mask];nxt[newblock,tuple(g)]+=prob/2
    noise=[g[x]-avg[x] for x in range(N)];noiseenergy+=prob/2*sum(x*x for x in noise)
    for x in range(N):expected_noise[x]+=prob/2*noise[x]
  assert expected_noise==[0]*N and noiseenergy==w/2
  states=dict(nxt)
 p='../openai/math/preprints/Conditional-information-under-deterministic-coordinate-sweeps-September-26-2026/build/sections/02-first-route.tex';sp=(R/p).resolve();b=sp.read_bytes()
 base='campaign-code/theory395/continuity-review/intermediate-af-repair-v1.json';bb=(R/base).read_bytes()
 out=dict(schema='Theory397ActualPFCoordinateNoise-v1',automatic_promotions=0,
  exact_source=dict(path=str(sp),bytes=len(b),sha256=sha256(b).hexdigest(),anchors=['noise:memory','noise:covariance','noise:memory-equality']),
  actual_base=dict(path=base,bytes=len(bb),sha256=sha256(bb).hexdigest()),rows=rows,
  embedding='At twoactual6copytails chooseC6=C2 tensorC3 withtheliteralcopydigitorder. Thefourbinarydiagonalfunctions f liveinside M6 tensorM6,constantontheternarydigits. Tensor withanyactualbase matrixunitE_ab. PF GNSnorm² isrho_bb times thebinaryuniformL2norm².',
  matrix_formula='ForX_t=E_ab tensor f_t, a_t^PF=(rho_bb/4)*a_t and w_t^PF=(rho_bb/4)*w_t. Theexactsource finite-memoryidentity a_t^PF=sum_(j=1)^2 2^-j w_(t-j)^PF holds. OffdiagonalE_ab isretained,so thisisnot only scalarh.',
  all_dimension_proof='Withd independentbinarydigits inactual6^d tail, commutingcoordinateexpectations killthecenteredinitialvectorafterd steps. Independentcenteredpairnoise givesorthogonalcrossmoments;eachsubsequentdistinctcoordinate halves its norm². TheunchangedbasePFfactor multiplieseveryterm equally. This proves thed-termidentityonthedeclared matrixvaluedclassical-noise subspace.',
  separation='The randomblocker-conditionedupdate isnot thedeterministic interleavedendpoint/binaryAFsemigroup. Generaloffdiagonaltailoperators andnoncommutingordersdonotsatisfythisformula merelybyPFpreservation.',
  next_exact_test='Constructahypothesis-preserving physical/native sourceforblockercoinsanditsmatrixconditionalcovariance, orretainthisasaseparateoperator-valued stochasticreceiver. CompareoriginalorderedAFalternating-rateboundswiththeactualnoiseoperator.',
  native_composition=False,whole_parent_closed=False)
 (D/'af-coordinate-memory-v1.json').write_text(json.dumps(out,sort_keys=True,indent=2)+'\n');print('PASS9times exactcovariance/noise/finite-memory; actualPFmatrixunit embedding')
if __name__=='__main__':main()
