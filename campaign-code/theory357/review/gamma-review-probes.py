"""Independent rational-fibre review, with analytic claims kept written."""
from pathlib import Path
from fractions import Fraction as F
from hashlib import sha256
import json,sys
ROOT=Path(__file__).resolve().parents[3]
OUT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'apoly'))
import theory357_diffuse as native

def mul(A,B):return [[sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
def plus(A,B):return [[A[i][j]+B[i][j] for j in range(2)] for i in range(2)]
def times(c,A):return [[c*v for v in row] for row in A]
def trace(A):return (A[0][0]+A[1][1])/2
def comm(A,B):return plus(mul(A,B),times(-1,mul(B,A)))
I=[[F(1),F(0)],[F(0),F(1)]]
Z=times(0,I)
units=[[[F(int(r==i and s==j)) for s in range(2)] for r in range(2)] for i in range(2) for j in range(2)]
receipts=[]
for a,x in [(F(0),F(1)),(F(1),F(1,2)),(F(2),F(3)),(F(8),F(1,1000000)),(F(1,3),F(2,7))]:
 A=[[x*x+a/2,a/2],[a/2,2*x*x+a/2]];C=plus(A,times(-trace(A),I));h=x**4+a*a
 E=lambda B:times(F(1,2),plus(B,times(4/h,mul(mul(C,B),C))))
 assert mul(C,C)==times(h/4,I)
 assert E(I)==I
 packet=native.fixture();packet['a']=str(a);packet['x']=str(x)
 result=native.receive_packet(packet)['construction']
 ef=[E(B) for B in units]
 for i,B in enumerate(units):
  assert E(E(B))==E(B) and comm(A,E(B))==Z and trace(E(B))==trace(B)
  assert plus(B,times(-1/h,comm(A,comm(A,B))))==E(B)
  assert [[F(z) for z in row] for row in result['matrix_unit_actions'][i]['E_a']]==E(B)
  for j in range(4):assert ef[j][i//2][i%2]==ef[i][j//2][j%2]
 receipts.append({'a':str(a),'x':str(x),'h':str(h),'C_squared_h_over_four':True,
 'expectation_idempotent_unital_trace_preserving':True,'expectation_commutes_with_A':True,
 'HS_selfadjoint_on_all_units':True,'native_matches_independent_involution_average':True})
bad=native.fixture();bad['generator']='Psi(A_a)'
try:native.receive_packet(bad);raise AssertionError('invalid multiplier cast accepted')
except ValueError:pass
bad=native.fixture();bad['trace']='Tr81/81'
try:native.receive_packet(bad);raise AssertionError('invalid trace cast accepted')
except ValueError:pass
paths=['theory357-gamma-observers.md','theory357-gamma-regularity.md','apoly/theory357_gamma.py','apoly/theory357_diffuse.py',
       'theory348-diffuse.md','theory349-ricci.md','theory353-levy.md','theory353-main-integration.md',
       'campaign-code/theory357/review/gamma-review.md','campaign-code/theory357/review/gamma-review-probes.py']
pins={p:sha256((ROOT/p).read_bytes()).hexdigest() for p in paths}
packet={'schema':'Theory357IndependentGammaReview-v1','reviewer':'geometry/source subagent',
 'baseline_commit':'02a2c5802c5fcb364d11f53bdde9641db1547860','automatic_promotions':0,'pins':pins,
 'role':'skeptical independent mathematical reconstruction after geometry20ID freeze',
 'scope':['originalA commutatorGamma channel/domain','a>0 finitecomplete relative entropy and a0hostile',
          'infinite-mean tiltedStein measure identity/kernel/escape','torusrefresh kappa',
          'Ricci fixednormalized spectraltrace versus geometrictrace','positivea MellinBarnes strip'],
 'written_reconstruction':'gamma-review.md','material_rejections':[],
 'priority_verdicts':[
  {'claim':'originalA commutator channel and maximal domain','verdict':'passes independent spectral/projection reconstruction',
   'guard':'L2 superoperator domains differ from original leftA domain; fibre formula not bounded commutator'},
  {'claim':'a>0 relative complete entropy; a0no uniformconstant','verdict':'passes independent convexity/data-processing and local-density hostile',
   'guard':'referenceE tensorId_n rho, relative entropy defined; standard normalCP entropy foundations'},
  {'claim':'tiltedStein equality/characterization/escape','verdict':'passes independent locallyfinite convolution/Laplace uniqueness proof',
   'guard':'a0strictlypositive, Qprobability onhalfline, tightness for vanishingdiscrepancy convergence'},
  {'claim':'torus positive finite kappa and residual','verdict':'passes independent normalizedkernel/residualFourier reconstruction',
   'guard':'standard Gaussianheat bounds, closedform convergence, no numerical/optimalconstant'},
  {'claim':'Ricci normalized determinant','verdict':'passes fixedprobabilitytrace dominated derivative and collapse asymptotic',
   'guard':'frozenweighttrace, fullverticalharmonic sectors, distinctgeometric/zeta trace'},
  {'claim':'positivea heat MellinBarnes','verdict':'passes normalizedhalfmass, realpositivebranches, sharpstrip and absolute inversion',
   'guard':'a>0 and0<Res<1/2; unevaluated spectralintegral isnot finiteGammaquotient/FoxH'}],
 'exact_fibre_probes':receipts,'hostile_native_controls':['wronggeneratorPsi(A_a) rejected','wrongtraceTr81/81 rejected'],
 'analytic_imports':['finite-measure Laplace uniqueness','realanalytic identity principle',
                     'weakcompactness on Polish halfline','spectralcalculus for measurable selfadjoint multipliers',
                     'jointconvexity and data-processing for normalCP maps in finite tracial algebras',
                     'Gaussian compacttorus heatkernel estimates','closed symmetric Dirichletform convergence',
                     'Gamma vertical decay and scalar Mellin inversion'],
 'bounded_nonclaims':['finitechecks do not prove infiniteanalytic statements','no optimalMLSI/refresh constant',
                     'no primitiveentropy law','no generalFoxH reduction','no RDIC adapter','no unguarded discrepancy metric coercivity'],
 'math_status':'advisory independently reconstructed receiver-local arguments; root adjudication still required'}
(OUT/'gamma-review.json').write_text(json.dumps(packet,indent=2,sort_keys=True)+'\n')
print(json.dumps({'priority_claims':len(packet['priority_verdicts']),'material_rejections':0,'exact_fibres':len(receipts),
 'review_json_sha256':sha256((OUT/'gamma-review.json').read_bytes()).hexdigest()},indent=2))
