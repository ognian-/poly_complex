from fractions import Fraction as F
from pathlib import Path
import json
import sympy as s
D=Path(__file__).resolve().parent
u=s.symbols('u',real=True)
theta=s.symbols('theta',positive=True)
inv=s.acos(u)
der=s.diff(inv,u)
metric=s.simplify(der**2)
assert s.simplify(metric-1/(1-u**2))==0
assert s.simplify(s.diff(s.cos(theta),theta)**2-s.sin(theta)**2)==0
normalization=s.gamma(s.Rational(1,2))**2/s.gamma(1)
assert s.simplify(normalization-s.pi)==0
cases=[]
for value in ['-3/5','0','1/2','3/5']:
 q=F(value);v=s.Rational(q.numerator,q.denominator)
 cases.append({'u':value,'metric':str(metric.subs(u,v)),'inverse_derivative':str(der.subs(u,v)),'positive_metric':bool(metric.subs(u,v)>0)})
assert metric.subs(u,s.Rational(3,5))==s.Rational(25,16)
hostiles=[]
for value in ['-1','1','-6/5','6/5']:
 q=F(value);hostiles.append({'u':value,'rejected':not(-1<q<1),'reason':'strict invertible real chart required'})
assert all(r['rejected'] for r in hostiles)
# Even a perfectly retained inverse chart does not make the interval an additive group.
assert s.simplify(s.acos(s.cos(4*s.pi/3))-4*s.pi/3)!=0
out={'schema':'Theory358CosineMetricProbe-v1','map':'u=cos(theta),0<theta<pi','inverse':'theta=arccos(u),-1<u<1','inverse_derivative':str(der),'inverse_metric':str(metric),'forward_metric':'sin(theta)^2','source_probability':'dtheta/pi','target_density':'1/(pi*sqrt(1-u^2))','beta_gamma_normalization':str(normalization),'cases':cases,'hostiles':hostiles,'global_arccos_cos_hostile':{'x':'4*pi/3','arccos_cos':'2*pi/3','equal_to_x':False},'difference_chart_hostile':{'theta1':'pi/4','theta2':'3*pi/4','difference':'-pi/2','lies_in_retained_chart':False},'native_rdIC_semigroup_claim':False,'original_poly_metric_adapter_supplied':False,'authority':'written change-of-variables derivation plus exact symbolic local checks; not source/global generation theorem','automatic_promotions':0}
(D/'cosine-metric-probe.json').write_text(json.dumps(out,sort_keys=True,indent=2)+'\n')
print('Cosine metric, Gamma-normalized density and6chart/closure hostiles pass')
