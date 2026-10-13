"""Fresh direct original-spectrum comparison of the prospective zeta request."""
from pathlib import Path
from hashlib import sha256
import json
from sage.all import QQ,ComplexBallField,RealBallField,RealIntervalField
D=Path(__file__).resolve().parent
C,R,I=ComplexBallField(512),RealBallField(512),RealIntervalField(512)
s=C(4,-3);N=84
v=314568*(-s*C(4).log()).exp()
for n in range(N):
 for coeff,mult in [(26,3),(46,32)]:
  lam=QQ(coeff*6**n-6)/5
  v+=419004*mult*36**n*(-s*C(lam).log()).exp()
# lambda_n >= lambda_0 6^n; absolute tail uses Re(s)=4.
tail=QQ(419004)*(QQ(3)/4**4+QQ(32)/8**4)*QQ(36)**(-N)/(1-QQ(1)/36)
v=C(v.real().add_error(R(tail)),v.imag().add_error(R(tail)))
rows=[]
for mode,value in [('zeta',v),('heat-mellin',v*s.gamma())]:
 p=D/'outputs'/('zeta-independent-'+mode+'.json');z=json.loads(p.read_text())['result']['output']
 intervals=[I(QQ(a),QQ(b))for a,b in [z['real_interval'],z['imag_interval']]]
 overlap=[I(x).overlaps(y)for x,y in zip([value.real(),value.imag()],intervals)]
 assert all(overlap)
 assert all(y.absolute_diameter()<QQ(2)**(-80)for y in intervals)
 rows.append(dict(mode=mode,result_pin=dict(path=str(p.relative_to(D.parents[2])),bytes=p.stat().st_size,sha256=sha256(p.read_bytes()).hexdigest()),interval_overlap=overlap,direct_enclosure=str(value),requested_bits=80,width_pass=True))
out=dict(schema='Theory396IndependentZetaRuntimeArithmetic-v1',status='PASS',argument=dict(real='4',imag='-3'),original_spectrum_levels=N,working_bits=512,tail_bound=str(tail),derivation='lambda_n >= lambda_0*6^n; multiplicity36^n; Re(s)=4 gives 36^-n absolute majorant.',rows=rows,automatic_promotions=0)
(D/'independent-zeta-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
print('PASS',len(rows))
