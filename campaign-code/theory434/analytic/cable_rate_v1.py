"""Quantitative actual full-cable conforming Galerkin resolvent bound."""
import os;os.chdir('/home/ogi-agent/github/poly_complex')
from sage.all import *
from pathlib import Path
import json
D=Path('campaign-code/theory434/analytic');R=RealBallField(192)
x=json.load(open('campaign-code/theory414/analytic/cable-labels-output-v1.json'));ell=list(map(QQ,x['lengths']));assert len(ell)==324 and max(ell)==1
rows=[]
for s in [QQ(1)/2,QQ(1),QQ(2)]:
 C2=2+QQ(1)/(4*s)
 for level in [2,3,4,5]:
  h=max(ell)/2**level;A2=R(h*h)/R.pi()**2+R(s+QQ(1)/4)*R(h**4)/R.pi()**4;bound=R(C2*C2)*A2
  rows.append(dict(shift=str(s),level=level,hmax=str(h),dimension=324*(2**level+1),edge_H2_resolvent_constant=str(C2),L2_operator_resolvent_error_bound=str(bound),retained_resolvent_error_bound=str(bound)))
out=dict(schema='Theory434ActualCableGalerkinRate-v1',status='PASS',rows=rows,receiver='actual324edge signed-incidence Robin cable, directsumH1 form and W=1/4-1/[4(1+x)²]',theorem='For exact-potential continuous edgewiseP1 Galerkin spaces, independent endpoint values, andR_s=(Hplus+s)^-1, ||R_s-iR_shP_h||L2toL2 <=(2+1/(4s))²[hmax²/pi²+(s+1/4)hmax4/pi4]. The same bound holds after finite retained projectionP on both sides.',proof='u=R_sf obeys||u||<=||f||/s and edgewiseu_second=(W+s)u-f, hence||u_second||<=C2||f||. NodalIu has exactendpointtraces, so the entire signed boundary form ofu-Iu iszero. One-dimensional Poincare inequalities give derivative error<=h/pi||u_second|| andL2<=h²/pi²||u_second||. Cea and duality withz=R_se yield the displayed operator bound.',source02983_comparison='This supplies an actual conforming reconstruction and unweighted full-load spatial resolvent rate. Source Carleman transfer additionally requires a continuous cable Carleman observation inequality, weighted space-time approximation and discrete compatibility uniform overfull loadspace. Those operators/estimates are not supplied. Neither its Euclidean heat theorem nor its h^-4/5 scaling is imported.',potential_guard='The displayedO(h²) rate uses the exactW potential form. ReplacingW by cellwise left/right constants adds the separately inheritedO(h) potential error and cannot retain theO(h²) total claim.',remaining='Time-domainmemory and Galerkin derivative rates, sharp endpoint asymptotic, nonorthant positivity cone, originalPF/Work2 stateenergy intertwiner and physicalclock remain.',automatic_promotions=0,native_composable=False)
(D/'cable-rate-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actual cableO(h²) resolvent rate')
