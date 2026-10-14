from sage.all import *
from pathlib import Path
import json,importlib.util
D=Path(__file__).parent;RB=RealBallField(210);CB=ComplexBallField(210);ii=CB.gen(0)
# Independent branch integration: rational half-angle target and cubic source substitutions.
P=PolynomialRing(QQ,'x');x=P.gen();roots=((QQ(4)/3*x**3+9*x**2-6*x+1).roots(QQbar,multiplicities=False));a=CB(next(z for z in roots if not z.imag()));b=CB(next(z for z in roots if z.imag()>0));d=CB(next(z for z in roots if z.imag()<0))
def period(a,b,d):
 def fun(v,analytic):
  den=v*v+(1-v)**2;U=a+(b-a)*v*v/den;z=U-d
  if analytic and(not den.real()>0 or not(z.imag()>0 or z.imag()<0)):return CB(NaN)
  return 4/(ii*CB(QQ(4)/3).sqrt()*z.sqrt()*den)
 return CB.integral(fun,0,1,abs_tol=QQ(1)/10**30,rel_tol=QQ(1)/10**32)
w1=period(a,b,d);w2=period(a,d,b);area=w1.real()*w2.imag()-w1.imag()*w2.real()
if area.upper()<0:w2=-w2;area=-area
assert area.lower()>0
cc=CB(3)**(QQ(1)/3);zeta=CB(QQbar.zeta(6));rr=list(map(QQ,[-2,-1,0,1,2]));M=matrix(ZZ,2,20);checks=[]
for gap in range(4):
 integrals=[]
 for q,j in [(2,0),(4,1)]:
  def fun(v,analytic):
   z=1-v;den=v**3+z**3;xx=rr[gap]+v**3/den
   if analytic and not den.real()>0:return CB(NaN)
   ans=3*v**(2-q//2)*z**(2-q//2)*den**(QQ(q)/3-2)*xx**j
   for k in range(5):
    if k in [gap,gap+1]:continue
    f=(xx-rr[k])if k<gap else(rr[k]-xx)
    if analytic and not f.real()>0:return CB(NaN)
    ans*=f**(-QQ(q)/6)
   return ans
  vv=CB.integral(fun,0,1,abs_tol=QQ(1)/10**30,rel_tol=QQ(1)/10**32);assert vv.imag().contains_zero();integrals.append(vv.real())
 for sheet in range(5):
  value=CB(0)
  for idx,q in enumerate([2,4]):
   c=QQ(2)/3*cc if q==2 else -QQ(2)/3*cc**2
   value-=c*(1-zeta**(-q))*zeta**(-q*sheet)*(-ii*CB.pi()*QQ(q)*(4-gap)/6).exp()*integrals[idx]
  coords=[(value.real()*w2.imag()-value.imag()*w2.real())/area,(w1.real()*value.imag()-w1.imag()*value.real())/area]
  for k,z in enumerate(coords):
   nearest=ZZ(z.mid().round());assert(z-nearest).contains_zero()and z.lower()>nearest-QQ(1)/2 and z.upper()<nearest+QQ(1)/2;M[k,5*gap+sheet]=nearest
  checks.append({'gap':gap,'sheet':sheet,'integer_pair':list(map(int,M.column(5*gap+sheet)))})
assert M==matrix(ZZ,json.load(open('campaign-code/theory412/analytic/eplus-betti-output-v1.json'))['Betti_matrix'])
print('PASS fresh Eplus period integration',flush=True)
# Changed public evaluator invocation via its callable with independent gamma-shape-one expression.
p=Path('campaign-code/theory412/analytic/regularized_normalizer_v1.py');sp=importlib.util.spec_from_file_location('normalizer412',p);mod=importlib.util.module_from_spec(sp);sp.loader.exec_module(mod)
req={'schema':'Theory412RegularizedNormalizerRequest-v1','receiver':'original-k1-r2-clock','u':'3/4','a':'1','absolute_error':'1/100'}
result=mod.evaluate(req);ball=RB(result['value_ball'])
# Direct positive real auxiliary integral, independent of Ci/Si and contour formula.
# use y variable, with y=e^t, tails at log y=-100 and log y=log 180.
def psi_log(v,analytic):
 if analytic and not abs(v.imag())<RB.pi()/8:return CB(NaN)
 y=v.exp();return y*(-y).exp()*(1+CB(QQ(3)/4)*(-2*v).exp()).log()/2
psi=CB.integral(psi_log,-100,CB(180).log(),abs_tol=QQ(1)/10**25,rel_tol=QQ(1)/10**28).real()+RB(0,QQ(1)/10**35)
control=1-(-RB(QQ(3)/4)*psi).exp();assert ball.overlaps(control)
rej=[]
for key,val in [('u','0'),('a',True),('receiver','changed-clock')]:
 z=dict(req);z[key]=val
 try:mod.evaluate(z);raise AssertionError('hostile admitted')
 except ValueError:rej.append(key)
print('PASS changed small-u normalizer control',flush=True)
# Observer derivative independently integrate in y instead of logarithmic coordinate.
rows=[];gamma=RB.euler_constant()
for node in [QQ(1)/4,QQ(1)/2,QQ(1),QQ(2)]:
 row=[]
 for col in range(4):
  def f(y,analytic):
   if analytic and not y.real()>0:return CB(NaN)
   logy=y.log(analytic=analytic);z=CB(QQ(3)/4*node)/(y*y);ell=(1+z).log(analytic=analytic);g=z/(1+z);v=[-ell,-g,-(logy-1+gamma)*ell,(logy+gamma)*g][col]
   return QQ(5)/2*y*(-y).exp()*v
  val=CB(0)
  cuts=[QQ(1)/10**20,QQ(1)/100,QQ(1)/4,QQ(1),QQ(4),QQ(16),QQ(64),QQ(180)]
  for lo,hi in zip(cuts,cuts[1:]):val+=CB.integral(f,lo,hi,abs_tol=QQ(1)/10**24,rel_tol=QQ(1)/10**27)
  row.append(val.real()+RB(0,QQ(1)/10**33))
 rows.append(row)
jac=matrix(RB,rows);det=jac.det();assert det.lower()>0
old=json.load(open('campaign-code/theory412/analytic/thorin-k2-output-v1.json'))
for r,s in zip(rows,old['jacobian']):
 for z,w in zip(r,s):assert z.overlaps(RB(w))
out={'schema':'Theory412IndependentAnalyticReview-v1','status':'PASS','automatic_promotions':0,'Eplus':{'target_basis_proof':'Two simple branch arcs sharing exactly one branch endpoint lift to an intersection-one symplectic pair; numeric isolation is performed only after geometric integrality.','independent_substitutions':'rational half-angle target; cubic source endpoint removal','periods':[str(w1),str(w2)],'labels':checks,'matches_primary':True},'normalizer':{'changed_request':req,'response':result,'independent_direct_auxiliary_integral_shape1':str(control),'hostiles_rejected':rej},'observer':{'independent_y_coordinate_det':str(det),'all16_primary_entries_overlap':True,'old_radius_not_transferred':True}}
(D/'independent-analytic-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS independent analytic evidence')
