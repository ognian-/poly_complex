"""Two rigorously bounded producers for one actual AF zeta output type."""
from pathlib import Path
from hashlib import sha256
import json, argparse, importlib.util
from math import comb
from sage.all import QQ, ComplexBallField, RealBallField, RealIntervalField
R=Path(__file__).resolve().parents[3];D=Path(__file__).parent
spec=importlib.util.spec_from_file_location('old_zeta',R/'campaign-code/theory396/root/shifted_af_zeta_v1.py')
old=importlib.util.module_from_spec(spec);spec.loader.exec_module(old)
SCHEMA='Theory397AFZetaRequest-v1'; OUTPUT='Theory397AFZetaCheckedValue-v1'

def evaluate(z):
 required={'schema','receiver','trace','s','absolute_bits','mode','producer'}
 if type(z)is not dict or set(z)!=required or z['schema']!=SCHEMA:raise ValueError('Exact current request fields and schema required')
 if z['receiver']!='actual-labelled-interleaved-PF-AF' or z['trace']!='Hilbert-space-minus-kernel':raise ValueError('Actual receiver and Hilbert trace required')
 if z['mode'] not in ('zeta','heat-mellin'):raise ValueError('Unknown mode')
 if z['producer'] not in ('meromorphic-expansion','direct-spectrum'):raise ValueError('Unknown typed producer')
 if type(z['s'])is not dict or set(z['s'])!={'real','imag'}:raise ValueError('Exact argument fields required')
 sr,si=[old.exact_rational(z['s'][k]) for k in ('real','imag')]
 bits=z['absolute_bits']
 if type(bits)is not int or not 24<=bits<=80 or abs(si)>8:raise ValueError('Precision24..80 and |Im|<=8 required')
 raw=(R/old.ACTUAL).read_bytes()
 if sha256(raw).hexdigest()!=old.ACTUAL_SHA:raise ValueError('Actual receiver changed')
 C=ComplexBallField(384);B=RealBallField(384);I=RealIntervalField(384);s=C(sr,si)
 removable=si==0 and sr.denominator()==1 and -8<=sr<=0
 method=z['producer']; error=QQ(0);count=0
 if method=='direct-spectrum':
  if not QQ(5)/2<=sr<=4:raise ValueError('Direct spectrum producer requires5/2<=Re(s)<=4')
  # Every positive eigenvalue >=4*6^n or8*6^n. Re>=5/2 gives ratio<1/2.
  # This rational majorant is deliberately uniform and independent of expansion.
  count=bits+110
  error=QQ(419004)*(QQ(3)/16+QQ(32)/64)*QQ(2)**(1-count)
  val=314568*(-s*C(4).log()).exp()
  for n in range(count):
   for a,m in ((26,3),(46,32)):
    lam=QQ(a*6**n-6)/5
    val+=419004*m*36**n*(-s*C(lam).log()).exp()
  val=C(val.real().add_error(B(error)),val.imag().add_error(B(error)))
  if z['mode']=='heat-mellin':val*=s.gamma()
 elif removable:
  if z['mode']!='zeta':raise ValueError('Gamma has a pole at this point; only the removable ZETA value is supplied')
  m=int(-sr);delta=QQ(6)/5;val=C(314568*4**m)
  for a,mult in ((QQ(26)/5,3),(QQ(46)/5,32)):
   finite=sum((QQ((-1)**j*comb(m,j))*(delta/a)**j/(1-QQ(6)**(2+m-j)) for j in range(m+1)),QQ(0))
   # The j=m+2 term is0/0: simple Pochhammer zero divided by simple denominator zero.
   correction=C((-1)**m*delta**(m+2)/((m+1)*(m+2)*a**2))/C(6).log()
   val+=419004*mult*(a**m*finite+correction)
  count=m+2
 else:
  if not -1<=sr<=4:raise ValueError('Expansion domain[-1,4], or exact removable integers-8..0 required')
  request={k:v for k,v in z.items() if k!='producer'};request['schema']='Theory396ShiftedAFZetaRequest-v1'
  result=old.evaluate(request)
  # Preserve the rigorous predecessor intervals, not its display decimal.
  re=I(*[QQ(a) for a in result['real_interval']]);im=I(*[QQ(a) for a in result['imag_interval']])
  val=C(B(re),B(im));count=result['series_terms'];error=QQ(result['absolute_zeta_tail_bound'])
 if not val.real().is_finite() or not val.imag().is_finite():raise ValueError('Finite enclosure required')
 def bounds(a):
  b=I(a)
  if b.absolute_diameter()>=QQ(2)**(-bits):raise ValueError('Width exceeds fixed budget')
  return [str(b.lower().exact_rational()),str(b.upper().exact_rational())]
 return dict(schema=OUTPUT,actual_receiver=dict(path=old.ACTUAL,bytes=len(raw),sha256=old.ACTUAL_SHA),
  argument=dict(real=str(sr),imag=str(si)),trace=z['trace'],mode=z['mode'],producer=method,
  real_interval=bounds(val.real()),imag_interval=bounds(val.imag()),value_ball=str(val),
  absolute_zeta_tail_bound=str(error),terms=count,working_bits=384,requested_absolute_bits=bits,
  removable_integer_evaluated=bool(removable and method=='meromorphic-expansion'),
  integral_representation_domain='Re(s)>2; all other values are meromorphic continuation',
  authority='Separately callable rigorous ball computation on the pinned actual spectrum; written continuation proof is separate',
  native_composition=False,automatic_promotions=0)

def request(re,im=0,producer='meromorphic-expansion',mode='zeta'):
 return dict(schema=SCHEMA,receiver='actual-labelled-interleaved-PF-AF',trace='Hilbert-space-minus-kernel',s=dict(real=str(re),imag=str(im)),absolute_bits=60,mode=mode,producer=producer)

def probe():
 inputs=[request(0),request(-1),request(-8),request(3,1),request(3,1,'direct-spectrum'),request('5/2',2,'direct-spectrum'),request(3,1,'direct-spectrum','heat-mellin')]
 out=[evaluate(x) for x in inputs];I=RealIntervalField(384)
 for key in ('real_interval','imag_interval'):
  assert I(*map(QQ,out[3][key])).overlaps(I(*map(QQ,out[4][key])))
 # Same independently implemented spectrum and continuation on changed argument.
 comparison=evaluate(request('5/2',2))
 for key in ('real_interval','imag_interval'):assert I(*map(QQ,out[5][key])).overlaps(I(*map(QQ,comparison[key])))
 hostile=[request(2),request(0,0,'direct-spectrum'),request(0,0,mode='heat-mellin'),request(-9),request('9/4',0,'direct-spectrum'),request(3)]
 hostile[-1]['trace']='normalized-PF-state';rejected=[]
 for z in hostile:
  try:evaluate(z)
  except ValueError as e:rejected.append(dict(input=z,rejection=str(e)))
  else:raise AssertionError('Hostile accepted')
 j=dict(schema='Theory397AFZetaExtensionProbe-v1',inputs=inputs,outputs=out,independent_changed_comparison=comparison,
  two_producer_overlap_cases=2,hostiles=rejected,automatic_promotions=0,
  pole_guard='Real2and1 remain poles. Nonpositive integers are removable forZeta only; GammaZeta is not supplied there.',
  no_trained_policy=True)
 (D/'af-zeta-extension-probe-v1.json').write_text(json.dumps(j,indent=2,sort_keys=True)+'\n')
 sd=D/'service-inputs';sd.mkdir(exist_ok=True)
 for name,z in [('zeta-removable',inputs[0]),('zeta-expansion',inputs[3]),('zeta-spectrum',inputs[4]),('zeta-spectrum-changed',inputs[5]),('zeta-pole-hostile',hostile[0]),('zeta-spectrum-hostile',hostile[1])]:
  (sd/(name+'-v1.json')).write_text(json.dumps(z,indent=2,sort_keys=True)+'\n')
 print('PASS7values,2 independent shared-output comparisons,6guardcontrols',flush=True)
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('--input');a=ap.parse_args()
 if a.input:print(json.dumps(evaluate(json.loads(Path(a.input).read_bytes())),sort_keys=True,indent=2))
 else:probe()
