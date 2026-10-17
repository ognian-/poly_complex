"""Actual beta Euler period: retained linear moments and fourth-order defect."""
from sage.all import *
from service_common_v1 import run,rational,pin
R=RealBallField(192);C=ComplexBallField(192)
def evaluate(z):
 if type(z)is not dict or set(z)!={'schema','receiver','sector','t','level'}or z['schema']!='Theory429PeriodLinearRequest-v1'or z['receiver']!='actual-octic-selected-beta-Euler-period':raise ValueError('exact actual beta Euler receiver required')
 k=z['sector'];n=z['level'];t=rational(z['t'],QQ,QQ(1)/256,8)
 if type(k)is not int or k not in[1,2]or type(n)is not int or not 1<=n<=4:raise ValueError('sector1or2 and level1..4 required')
 a=QQ(1)/8;b=QQ(k)/8;c=QQ(k+5)/8;beta=R(b).gamma()*R(QQ(5)/8).gamma()/R(c).gamma();N=2**n
 def mom(x,j):
  if x==0:return R(0)
  if x==1:return R(rising_factorial(b,j)/rising_factorial(c,j))
  return (C(x)**(b+j)*C(x).hypergeometric([C(b+j),C(QQ(3)/8)],[C(b+j+1)])/((b+j)*beta)).real()
 def v_of(u):
  if u in[0,1]:return C(u)
  q=C(u/(1-u))**(QQ(1)/8);return q/(1+q)
 def fun(v,analytic,key,j):
  vv=v**8;dd=vv+(1-v)**8;ee=dd+t*vv
  if dd.contains_zero()or ee.contains_zero():return C(NaN)
  u=vv/dd;base=8*v**(k-1)*(1-v)**4/dd.pow(C(c),analytic=analytic)/beta
  f=(dd/ee).pow(C(a),analytic=analytic);bb=-a*vv/ee
  return base*u**j*(f if key=='f'else bb)
 old=R(0);new=R(0);bound=R(0);cells=[]
 for i in range(N):
  l=QQ(i)/N;u=QQ(i+1)/N;mm=[mom(u,j)-mom(l,j)for j in range(3)];G=matrix(R,[[mm[0],mm[1]],[mm[1],mm[2]]]);det=G.det();assert det.lower()>0
  fs={key:vector(R,[C.integral(lambda v,analytic:fun(v,analytic,key,j),v_of(l),v_of(u),abs_tol=QQ(1)/10**25,rel_tol=QQ(1)/10**23,eval_limit=50000,depth_limit=30).real()for j in range(2)])for key in['f','b']}
  if not all(v.is_finite()for ar in fs.values()for v in ar):raise ValueError('certified moment budget exhausted')
  p0=fs['f'][0]*fs['b'][0]/mm[0];p1=fs['f']*(G.inverse()*fs['b']);old+=p0;new+=p1
  cb=mm[0]*R(a*a*(a+1)*t**3*(u-l)**4/32)/(1+R(t*l))**(a+5);bound+=cb
  assert(p1-p0).lower()>0
  cells.append(dict(interval=list(map(str,[l,u])),moments=list(map(str,mm)),Gram_determinant=str(det),linear_improvement=str(p1-p0),local_error_bound=str(cb)))
 direct=-R(a*b/c)*C(-t).hypergeometric([C(a+1),C(b+1)],[C(c+1)]).real();err=direct-new;globalbound=R(QQ(9)*t**3/(16384*N**4));assert abs(err).upper()<bound.lower()and bound.upper()<=globalbound.upper()
 return dict(schema='Theory429PeriodLinearOutput-v1',status='PASS',request=z,cells=cells,old_Haar_projection=str(old),retained_linear_projection=str(new),actual_derivative=str(direct),actual_error=str(err),certified_adaptive_error=str(bound),all_level_bound='abs(Jprime-<P1 b,P1 f>)<=9*t^3*16^(-n)/16384; cellwise weighted denominator (1+t*l)^(-41/8) improves this bound.',uniform_continuation_bound='On0<t<=T, integrating this derivative approximation over an interval of lengthL costs at mostL*9*T^3*16^(-n)/16384, in addition to certified numerical quadrature and initial-value error.',identity='Orthogonality gives residual <(I-P1)b,(I-P1)f>. Centered Taylor remainders each cost sup|second derivative|*cellwidth^2/8 in weighted L2. No sign for this second-order residual is assumed.',source=pin('../poly-assist/sources/arxiv/2609.39171/source/hemisph_arxiv.tex'),source_guard='Only the source cellwise oscillation strategy is rebuilt. Spherical equal-area assumptions and theorem are not transported to the beta receiver.',remaining='Original24/Pham marking, Euler-cover correspondence, full geometric period operator and Gamma-Haar state/generator identity remain. This is an improved actual selected-period observer, not a native constructor.',automatic_promotions=0,native_composable=False)
if __name__=='__main__':run(evaluate)
