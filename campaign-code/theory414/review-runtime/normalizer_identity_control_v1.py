"""Independent real-integral identity control for the new a=1 backend call.

High-precision quadrature is a numerical hostile/control comparison; the
certified output remains the candidate's exact rational interval.
"""
from pathlib import Path
from hashlib import sha256
import json
import mpmath as mp
D=Path(__file__).resolve().parent;ROOT=D.parents[2]
def pin(p):
 b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
p=D/'responses/normalizer-new-order-three-identity.json';doc=json.loads(p.read_text());out=doc['output']
mp.mp.dps=90
# Psi(1) = 1/2 E[log(1+(3/4)/T^2)], T exponential of mean1.
# Integration by parts yields the actual Ci/Si expression, independently of
# the vertical contour and its third-order subtraction used by the service.
psi=mp.quad(lambda t:mp.exp(-t)*mp.log1p(mp.mpf(3)/(4*t*t))/2,[0,mp.mpf(1)/8,1,8,mp.inf])
z=mp.sqrt(mp.mpf(3)/4)
closed=mp.log(z)+mp.euler-mp.cos(z)*mp.ci(z)-mp.sin(z)*(mp.si(z)-mp.pi/2)
assert abs(psi-closed)<mp.mpf('1e-80')
value=-mp.expm1(-psi/128)
def rational(s):
 a,*b=s.split('/');return mp.mpf(a)/(mp.mpf(b[0])if b else 1)
lo,hi=map(rational,out['value_interval_rational']);assert lo<value<hi and hi-lo<mp.mpf(2)/1000
answer=dict(schema='Theory414IndependentNormalizerIdentityControl-v1',status='PASS',automatic_promotions=0,request=dict(u='1/128',a='1',order=3),backend_response=pin(p),independent_positive_real_integral=True,decimal_precision=90,psi1=str(psi),value=str(value),left_margin=str(value-lo),right_margin=str(hi-value),rational_interval=out['value_interval_rational'],authority='Independent numerical identity control only; certified interval authority remains the reviewed Arb contour theorem, not mpmath quadrature.')
(D/'normalizer-identity-control-v1.json').write_text(json.dumps(answer,indent=2,sort_keys=True)+'\n')
print('PASS independent a=1 real-integral identity inside exact rational output interval')
