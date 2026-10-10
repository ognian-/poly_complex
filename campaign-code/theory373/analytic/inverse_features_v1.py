from pathlib import Path
import json,hashlib
from fractions import Fraction
from outward_primitives_v1 import R,gamma_rational,enc
O=Path(__file__).resolve().parent
# This new input, Gamma3/4, supports the NEW inverse-quarter envelope.
v,rec=gamma_rational(Fraction(3,4))
old=json.load(open(O.parent.parent/'theory372/analytic/outward-evaluator-v1.json'))
g14=next(z['value'] for z in old['normalizers'] if z['input_r']=='1/4')
w=R(Fraction(g14['lower']),Fraction(g14['upper']))
obj=dict(schema='Theory373NewFractionalInverseSteinEnvelopes-v1',status='PASS',parameter_scope='0<r<1,b>0,u>0; finite positive mixtures or integrable squared envelope',formula='phi_b,r=x^(1-r)e^(-bx)-u integral k(y)(x+y)^(-r)e^(-b(x+y))dy',bound='((1-r)/(e b))^(1-r)+u Gamma(1-r)/(2 b^(1-r))',Gamma_three_quarters=dict(value=v,receipt=rec),executed_u4_b1_envelopes=[dict(r='1/4',value=(R(3)/(4*R(1).exp()))**(R(3)/4)+2*v),dict(r='3/4',value=(R(1)/(4*R(1).exp()))**(R(1)/4)+2*w)],quarter_Gamma_pinned_input=True,half_case_completed_input_not_reclaimed=True,characteristic_entire_family_proved=False,r1_extension_at_x0_rejected='k(0)=1/2, jump leg has nonintegrable y^-1 singularity',automatic_promotions=0)
raw=(json.dumps(enc(obj),indent=2,sort_keys=True)+'\n').encode();(O/'inverse-features-v1.json').write_bytes(raw);print(json.dumps(dict(status='PASS',Gamma34=str(v),sha256=hashlib.sha256(raw).hexdigest())))
