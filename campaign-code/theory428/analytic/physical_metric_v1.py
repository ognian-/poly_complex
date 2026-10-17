"""Literal twelve endpoints: exact expansion and weighted Jacobian obligations."""
from sage.all import *
from pathlib import Path
import json
from service_common_v1 import pin
D=Path(__file__).parent;p=Path('campaign-code/theory402/integral-history/all-history-tubes-v1.json');x=json.load(open(p));rows=[]
for a,b in zip(x['records'],x['paths']):rows.append(dict(id=a['id'],start=list(map(QQ,b[0][:2])),end=list(map(QQ,b[-1][:2]))))
pairs=[]
for i,a in enumerate(rows):
 for b in rows[i+1:]:
  d=max(abs(u-v)for u,v in zip(a['start'],b['start']));dd=max(abs(u-v)for u,v in zip(a['end'],b['end']));pairs.append(dict(ids=[a['id'],b['id']],initial_distance=str(d),final_distance=str(dd),ratio=str(dd/d)))
mx=max(QQ(p['ratio'])for p in pairs);assert mx==49
# Exact interpolation at all10 distinct points on the common noncharacteristic line.
P=PolynomialRing(QQ,'y');y=P.gen();r0=1+rows[0]['start'][0];same=[r for r in rows if 1+r['start'][0]==r0];assert len(same)==10
pts=[(r['start'][1],r['end'][0]-r['start'][0])for r in same];v=P.lagrange_polynomial(pts);f0=(r0*v).integral()
assert all(v(a)==b for a,b in pts)
out=dict(schema='Theory428PhysicalMetricOutput-v1',status='PASS-EXACT-ENDPOINT-METRIC-OBLIGATION',input=pin(p),all66_pairs=pairs,max_expansion=str(mx),maximizers=[p for p in pairs if QQ(p['ratio'])==mx],required_integrated_Lipschitz_lower=str(RealBallField(192)(49).log()),weighted_Jacobian_law='For any C1 common flow of div(r*u)=0 on r>0, det D Phi_T(x)=r(x)/r(Phi_T(x)). This follows from Jacobi/Liouville and dlog r/dt=u_r/r.',metric_implication='At a point of an initial joining segment the infinity operator norm of D Phi_T is at least49. Gronwall requires integral_0^T Lip_infinity(u_t)dt>=log49. If the entire flow region has r in[1,2], determinant<=2 and a corresponding Euclidean norm conversion gives condition number at least49^2/4. This conditional domain is not asserted by CK.',common_line_CK_interpolation=dict(number_of_literal_points=len(same),r0=str(r0),horizontal_velocity_degree=int(v.degree()),psi_initial_degree=int(f0.degree()),horizontal_velocity_coefficients=list(map(str,v.list())),psi_initial_coefficients=list(map(str,f0.list())),radial_derivative_data='psi_r=psi_rr=psi_rrr=0; the earlier exact noncharacteristic PDE gives a local analytic solution for these data.'),remaining='The other two actual initial points have a different radius, so their velocities are not independently prescribed on this single CK line. Ten initial velocities matching numerical displacements do not solve any common-time endpoints. Quantitative CK radius, trajectory containment, all12 shooting, force/pressure/boundary constraints, third coordinate and iid recorder clock remain.',automatic_promotions=0,native_composable=False)
(D/'physical-metric-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS all66 ratios; maximum49; actual10-point CK data')
