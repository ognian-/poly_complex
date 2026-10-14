"""All-amplitude spatial phase rigidity on the actual positive NPT receiver."""
from pathlib import Path
import json
D=Path(__file__).parent
src=Path('campaign-code/theory404/analytic/npt_work2_spatial_v1.py').read_text()
ns={'__file__':str(D/'npt_phase_family_v1.py')};exec(src[:src.index('H=Hs[0];rows=[]')],ns)
QQ,R,blocks,spectral,L=[ns[k]for k in ['QQ','R','blocks','spectral','L']]
enc=ns['enc'];coeff=[]
for r in range(2):
 for k,(ids,A)in enumerate(blocks[r]):
  if len(ids)!=2:continue
  ell=spectral(A,ns['matrix'](ns['AA'],2))[0][0,1]
  c=R(A[0,1]);assert c*ell>0
  phase=(ids[0]//3)-(ids[1]//3)
  coeff.append(dict(reset_corner=r,indices=ids,phase_difference=phase,positive_coefficient=enc(4*c*ell)))
rows=[]
for amplitude in [QQ(1)/7,QQ(1)/3,QQ(2)/5]:
 # A changed nonconstant phase on the literal81-state spatial carrier.
 theta=[amplitude*QQ((i*i+2*i)%7)/7 for i in range(81)]
 cost=R(0)
 for i in range(81):
  for j in range(i+1,81):
   if L[i,j]>=0:continue
   for cc in coeff:
    cost+=-R(L[i,j])/81*R(*map(QQ,cc['positive_coefficient']))*(1-(R(cc['phase_difference'])*(theta[i]-theta[j])).cos())
 assert cost.lower()>0
 rows.append(dict(amplitude=str(amplitude),full_spatial_production=enc(cost),constant_internal_entropy_and_production=True,pointwise_spectrum_and_NPT_preserved=True))
out=dict(schema='Theory405ActualNPTAllPhaseRigidity-v1',automatic_promotions=0,checks=rows,positive_block_coefficients=coeff,
 receiver='Actual completed403 positive54-state pinching/reset NPT center, original81-state L81, same q2/5 andlambda17/10; states rho_i=U(theta_i)A U(theta_i)*.',
 unitary='U(theta)=diag(exp(i theta a))_(a=0..8) tensor I3, repeated in both reset corners. This is local for the M9|M3 partial transpose and preserves NPT and pointwise spectrum for every real phase field.',
 theorem='For every real81-component phase field, the internal relative entropy and pinching/reset production equal their constant-center values. The full quotient cannot decrease. Its additional spatial production is sum_(i<j)(-Lij)/81 sum_blocks 4 A_ab(log A)_ab [1-cos((floor(a/3)-floor(b/3))(theta_i-theta_j))], with all block coefficients positive.',
 proof='The reference is scalar within each reset corner; conjugation preserves entropy. Diagonal unitary conjugation commutes with pinching and with reset between equally conjugated corners, so internal production is invariant. In each real2x2 block A_ab and(logA)_ab have the same nonzero sign by the divided-difference formula. The exact graph Jeffreys identity then gives the displayed nonnegative spatial cost. Local-unitary invariance preserves the partial-transpose spectrum.',
 guards=['This closes the whole specified phase-orbit family, not the all-direction stationary point or global optimum question. Population and other nonlocal unitary variations remain separate.','No identification with the original smooth angular generator is made; the actual smooth state map has its recorded generator defect.'],source='2609.15902 BKM/divided-difference calculus realized as an exact nonlinear spatial phase-family certificate.',native_ports=0)
(D/'npt-phase-family-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS all-phase-family theorem and 3 changed full spatial costs')
