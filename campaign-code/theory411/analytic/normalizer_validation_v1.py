"""Changed requests and explicit schema/domain/receiver rejection probes."""
from pathlib import Path
import json, subprocess
from selected_normalizer_v1 import R,C,QQ,psi,evaluate
D=Path(__file__).resolve().parent
old=json.load(open(D/'normalizer-integer-control-output-v1.json'))
literal=1-(-10*psi(C(1))).exp().real()
assert (R(old['value_ball'])-literal).contains_zero()
selected=json.load(open('campaign-code/theory410/analytic/selected-density-output-v1.json'))['rows'][0]
f=R(selected['original_density_certificate']['value_ball']);fp=R(selected['original_derivative_certificate']['value_ball'])
z=R(json.load(open(D/'normalizer-positive-output-v1.json'))['value_ball'])
w=R(1).erf();wp=(-R(1)).exp()/R.pi().sqrt()
assert z.lower()>0 and f.lower()>0
base=json.load(open(D/'normalizer-positive-input-v1.json'));hostiles=[]
for key,val in [('a','0'),('a','-1'),('u','1'),('receiver','general-k-r-clock'),('a',True),('absolute_error','1/100000000'),('a','2/4')]:
 request=dict(base);request[key]=val
 try:evaluate(request)
 except (ValueError,TypeError) as exc:hostiles.append(dict(change={key:val},status='REJECT',reason=str(exc)))
 else:raise AssertionError('hostile accepted')
request=dict(base,unknown=1)
try:evaluate(request)
except ValueError as exc:hostiles.append(dict(change={'unknown':1},status='REJECT',reason=str(exc)))
else:raise AssertionError('unknown key accepted')
out=dict(schema='Theory411SelectedNormalizerValidation-v1',status='PASS',automatic_promotions=0,
 integer_a1_direct_control=str(literal),integer_control_overlap=True,hostiles=hostiles,
 new_selected_case=dict(u='10',a='1/2',x='1',normalizer=str(z),density_ball=str(w*f/z),spatial_score_ball=str(wp/w+fp/f)),
 consumed_density_input='Theory410 actualu10x1 density/derivative; no replay or new density credit.',
 mathematical_scope='All reala,u>0 have the contour representation and certifiedpower-tail bound. CLI accepts exact rational bounded requests only and may reject finitework/positivity.' )
(D/'normalizer-validation-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS integercontrol, nonintegerselecteddensity,8hostileguards')
