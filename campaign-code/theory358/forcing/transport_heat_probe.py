from pathlib import Path
from fractions import Fraction as F
import sys,json,hashlib
ROOT=Path(__file__).resolve().parents[3];sys.path.insert(0,str(ROOT/'apoly'))
import theory358_forcing as f
import sympy as s
D=Path(__file__).resolve().parent
profile=f.compile_profile(f.fixture()['parameters']['machine'],256)
pulse=next(p for p in profile.pulses if p['kind']=='scale' and p['parameter'][0]!=1)
L=profile.route['slot_count'];cx,cy=pulse['center'];z=F(2*pulse['slot']+1,2*L)
point=(6*cx,6*cy,6*z)
value=f.forcing_point(profile,point,1,F(1,10))
delta=min(cx,1-cx,cy,1-cy,z,1-z)/10
intervals=[(v-2*delta,v-delta,v+delta,v+2*delta) for v in (cx,cy,z)]
assert all(0<a<b<c<d<1 for a,b,c,d in intervals)
# Independently selected global f equals(X-6cx)^2 near this exact point.
gradient=(0,0,0);hessian=((2,0,0),(0,0,0),(0,0,0))
commutator=-sum(value['laplacian_W6'][j]*gradient[j] for j in range(3))-2*sum(value['gradient_W6'][j][i]*hessian[i][j] for i in range(3) for j in range(3))
expected=-24*L*s.log(f._rat(pulse['parameter'][0]))
assert s.expand(commutator-expected)==0 and pulse['parameter'][0]!=1
packet={'schema':'Theory358ActualTransportHeatProbe-v1','actual_point':list(map(str,point)),
  'pulse':f.jsonable(pulse),'test_function':'(X-6cx)^2 product_i FlatCutoff_interval_i(X_i/6)',
  'unit_cutoff_intervals':f.jsonable(intervals),'all_cutoff_supports_inside_chart':True,
  'actual_gradient_test':gradient,'actual_hessian_test':hessian,
  'commutator_order':'(W6 dot grad)Delta6 - Delta6(W6 dot grad)',
  'commutator_at_point':str(commutator),'expected':str(expected),'exact_difference':'0',
  'strict_nonzero_reason':'L>0,mu>0,mu!=1 imply reallog(mu)!=0',
  'common_core':'globally smooth periodic scalar functions timesI2 on normalizedside6T3',
  'Gamma_generator_commutator_computed':False,'time_dependent_subordination_identified':False,
  'original_RDIC_response_adapter_supplied':False,'automatic_promotions':0}
p=D/'actual-transport-heat-commutator.json';p.write_text(json.dumps(packet,indent=2,sort_keys=True)+'\n')
paths=[p,D/'transport-heat-question-before-probe.json',Path(__file__).resolve(),ROOT/'apoly/theory358_forcing.py']
(D/'transport-heat-freeze.json').write_text(json.dumps({'schema':'Theory358TransportHeatFreeze-v1','pins':[{'path':str(p.relative_to(ROOT)),'bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()} for p in paths],'automatic_promotions':0},indent=2,sort_keys=True)+'\n')
print(str(commutator))
