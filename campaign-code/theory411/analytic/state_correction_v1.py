"""Exact original M81 state correction for a smooth CP sandwich."""
from sage.all import *
from pathlib import Path
import json
D=Path(__file__).resolve().parent
K=QuadraticField(1609,'r',embedding=AA(1609).sqrt()); r=K.gen()
L=matrix(QQ,json.load(open('campaign-code/theory398/root/marked-flux-metric-v1.json'))['boundary_capacitance'])
Q=matrix(K,[[QQ(8)/15,QQ(4)/15],[QQ(6)/25,QQ(9)/25]])
la=(67+r)/150; other=(67-r)/150
h=(Q-other*identity_matrix(K,2))*vector(K,[1,1])/(la-other)
p=vector(K,[9*h[0]**2 if i<40 else 10*h[1]**2 for i in range(81)]);p/=sum(p)
sigma=diagonal_matrix(p); ident=identity_matrix(K,81)
m0=QQ(floor(min(AA(v)for v in p)*10**6))/10**6
rows=[]
for e in [QQ(1)/20,QQ(1)/200]:
    S=(identity_matrix(QQ,81)+e*(identity_matrix(QQ,81)+L)).inverse().change_ring(K)
    A=S*sigma*S
    diff=A-sigma
    row_bound=max(sum(abs(AA(v))for v in row)for row in diff.rows())
    delta=QQ(ceil(row_bound*10**8))/10**8
    assert AA(delta)>=row_bound and 0<m0<=min(AA(v)for v in p)
    eta2=m0/(m0+delta); kappa=1-eta2*A.trace()
    tau=(sigma-eta2*A)/kappa
    assert tau.trace()==1 and eta2*A+kappa*tau==sigma and AA(kappa)>0
    def phi(B):return eta2*S*B*S+(tau*B).trace()*(ident-eta2*S*S)
    assert phi(ident)==ident
    E=matrix(K,81);E[0,42]=1
    modular=phi(sigma*E*sigma.inverse())-sigma*phi(E)*sigma.inverse()
    assert modular!=0
    old_drift=A+(1-A.trace())*ident/81-sigma
    assert old_drift!=0
    rows.append(dict(epsilon=str(e),row_norm_upper=str(delta),minimum_state_lower=str(m0),amplitude_square=str(eta2),preparation_weight=str(kappa),tau_trace_one=True,state_identity_exact=True,unital_exact=True,
                     positivity_proof='A<=sigma+delta I<=(1+delta/m0)sigma, so sigma-eta2 A>=0. Thus tau is a genuine state and the two-summand map is UCP.',
                     old_tracial_preparation_defect_max=str(max(abs(AA(v))for v in old_drift.list()).n(50)),
                     modular_covariance_defect_witness=[0,42],modular_defect_nonzero_exact=True))
out=dict(schema='Theory411ActualStateCorrectedCP-v1',status='PASS',automatic_promotions=0,
 receiver='Actual 40/41 faithful PF head state on literal M81 and original L81 resolvent; geometric form-domain theorem uses the already realized retained-tail representation and any normal extension rho of this state.',
 checks=rows,
 general_formula='S_e=(I+eH)^-1, sigma_e=pi_*(S_e rho S_e), delta_e=||sigma_e-sigma||, eta_e^2=m/(m+delta_e), kappa=1-eta_e^2 Tr sigma_e, tau_e=(sigma-eta_e^2 sigma_e)/kappa. Phi_e(A)=eta_e^2 S_e pi(A) S_e+tau_e(A)(I-eta_e^2 S_e^2).',
 theorem='For faithful finite head sigma, this is a rho-to-sigma state-preserving UCP map, preserves D(H^1/2), and converges strongly to pi(A). State convergence in trace norm gives delta_e->0 and eta_e->1. If kappa=0 choose any preparation state: its contribution has zero rho expectation and unitality is retained.',
 limits=['No general modular covariance: explicit exact witness fails.','No original F2/building action or physical clock identification.','A normal retained-tail state extension is specified; no tracial state is asserted on full B(L2).','Actual geometric quantitative delta rates require regularity of the chosen normal extension.'],native_composable=False)
(D/'state-correction-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS two exact81state corrections; modular obstruction retained')
