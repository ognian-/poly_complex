from sage.all import *
from pathlib import Path
import json
from higher_normalizer_v1 import evaluate,moments,psi,R,C
D=Path(__file__).resolve().parent
good=json.load(open(D/'normalizer-changed-input-v1.json'));host=[]
mut=[dict(receiver='wrong'),dict(u='1/128'),dict(a='0'),dict(u='13'),dict(a='9'),dict(absolute_error='1/100000000'),dict(order=True),dict(order=3),dict(u='2/128'),dict(extra='x')]
for x in mut:
 req={**good,**x}
 try:evaluate(req);raise AssertionError('hostile accepted')
 except ValueError as e:host.append(dict(request=req,status='REJECT',reason=str(e)))
old=json.load(open(D/'normalizer-integer-output-v3.json'));assert old['status']=='PASS';ind=1-(-R(QQ(1)/32)*psi(C(1))).exp().real();ans=R(old['value_ball']);assert (ans-ind).contains_zero()
rows=[]
for u,z in [(QQ(1)/64,C(1,7)),(QQ(1)/8,C(QQ(1)/8,32)),(QQ(3)/2,C(2,128))]:
 m=u/2;K=R(QQ(3)/4)**(-m)*(-u*R.euler_constant()).exp();mu=moments(u,3)
 ap=K*sum((-1)**j*mu[j]/factorial(j)*z**(-m-j)for j in range(3));err=abs((-u*psi(z)).exp()-ap);bound=K*mu[3]/6*abs(z)**(-m-3);assert err.upper()<bound.lower()
 rows.append(dict(u=str(u),z=str(z),error_ball=str(err),bound_ball=str(bound)))
out=dict(schema='Theory413HigherNormalizerValidation-v1',status='PASS',hostile_checks=host,independent_integer_control=dict(value_ball=str(ind),overlap=True,contour_output='normalizer-integer-output-v3.json'),remainder_probes=rows,strict_public_schema=True,automatic_promotions=0,native_composable=False)
(D/'normalizer-validation-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS10hostiles,independentintegeridentity,3complexremainders')
