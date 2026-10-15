"""Changed observations outside416box; new uniformHessian640 certificate."""
from sage.all import *
from pathlib import Path
import json
D=Path(__file__).resolve().parent;R=RealBallField(220);C=ComplexBallField(220);gam=R.euler_constant();H=QQ(640);N=QQ(16623);radius=QQ(1)/250000000;contraction=16*N*H*radius
J=matrix(R,[[R(x)for x in row]for row in json.load(open('campaign-code/theory412/analytic/thorin-k2-output-v1.json'))['jacobian']]);inv=J.inverse()
assert max(sum(abs(v)for v in row)for row in inv.rows())<N and contraction<1

def forward(delta):
 alpha=R(QQ(5)/2)*R(delta[0]).exp();k=R(2)+delta[2];r=R(2)+delta[3];b=R(QQ(3)/4)*(R(delta[1])-gam*delta[3]).exp();out=[]
 # |delta|<=1e-11; safe tails follow density y^(k-1), log(1+bs y^-r)<=10(1+|logy|) at0.
 lo=QQ(1)/10**30;hi=QQ(200);left=R(1000)*R(lo)**R(QQ(199)/100)*(1-R(lo).log());right=R(1000)*(-R(hi)).exp()*R(hi)**4
 for node in [QQ(1)/4,QQ(1)/2,QQ(1),QQ(2)]:
  def f(t,analytic):
   if analytic and not abs(t.imag())<R.pi()/16:return C(NaN)
   return -C(alpha/k.gamma())*(C(k)*t-t.exp()).exp()*(1+C(b*node)*(-C(r)*t).exp()).log(analytic=analytic)
  v=C.integral(f,R(lo).log(),R(hi).log(),abs_tol=QQ(1)/10**40,rel_tol=QQ(1)/10**36,eval_limit=150000,depth_limit=60,use_heap=True).real()+R(0,(left+right).upper())
  assert v.is_finite();out.append(v)
 return vector(R,out)
base=forward([0]*4)
def inverse_observation(y,iterations=3):
 d=inv*(y-base);bound=max(abs(x)for x in d)
 if not bound<(1-contraction)*radius:raise ValueError('observation is outside the certified image ball; no global no-solution conclusion')
 x=vector(R,[v.center()for v in d]);steps=[]
 for _ in range(iterations):
  resid=inv*(forward(x)-y);e=R((max(abs(t)for t in resid)/(1-contraction)).upper())
  assert max(abs(t)for t in x)+e<radius
  steps.append({'center':list(map(str,x)),'error_radius':str(e)})
  x=vector(R,[(v-w).center()for v,w in zip(x,resid)])
 resid=inv*(forward(x)-y);e=R((max(abs(t)for t in resid)/(1-contraction)).upper())
 return x,e,steps
rows=[]
for actual in [[QQ(1)/10**10,-QQ(1)/10**10,QQ(1)/2/10**10,QQ(1)/3/10**10],[-QQ(1)/10**10,QQ(1)/2/10**10,-QQ(1)/3/10**10,QQ(1)/4/10**10]]:
 y=forward(actual);x,e,steps=inverse_observation(y)
 assert all(abs(x[i]-actual[i]).upper()<=e.upper() for i in range(4))
 rows.append({'observation':list(map(str,y)),'inverse_center':list(map(str,x)),'certified_radius':str(e),'known_changed_input_used_only_for_validation':list(map(str,actual)),'steps':steps})
try:inverse_observation(base+vector(R,[1,1,1,1]))
except ValueError:hostile=True
else:hostile=False
assert hostile
out={'schema':'Theory417LargerObservationOnlyInverse-v1','status':'PASS','receiver':'Original four log-Laplace values at1/4,1/2,1,2, Euler-sheared center alpha5/2,b3/4,k2,r2.','actual_forward_center':list(map(str,base)),'parameter_radius':str(radius),'contraction_constant':str(contraction),'acceptance':'||J0^-1(y-F0)||infty < (1-q)radius; depends only on supplied observations.','checks':rows,'hostile_outside_image_rejected':True,'proof':'Fixed point x=J0^-1(y-F0)-J0^-1(F(x)-F0-J0*x) contracts the radius ball. At any iterand, distance to unique inverse <=||J0^-1(F(x)-y)||/(1-q).','remaining':'This constructs an observation-only inverse on an explicit local image ball, not a selector covering the entire81-chart image or a global fixed-feature inverse. Actual density Fisher/RKHS and larger domains remain.','automatic_promotions':0,'native_composable':False}
(D/'observer-inverse-larger-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actual observation-only inverse on two changed inputs')
