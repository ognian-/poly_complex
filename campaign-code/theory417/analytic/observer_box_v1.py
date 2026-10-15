"""Direct interval Jacobian certificate on a larger actual four-observer box."""
from sage.all import *
from pathlib import Path
import json,time
D=Path(__file__).parent;R=RealBallField(180);C=ComplexBallField(180);gam=R.euler_constant();nodes=[QQ(1)/4,QQ(1)/2,QQ(1),QQ(2)]
J0=matrix(R,[[R(x)for x in row]for row in json.load(open('campaign-code/theory412/analytic/thorin-k2-output-v1.json'))['jacobian']]);P=J0.inverse()
def box_jac(rad):
 x=[R(0,R(rad).upper())for _ in range(4)];alpha=R(QQ(5)/2)*x[0].exp();k=R(2)+x[2];r=R(2)+x[3];b=R(QQ(3)/4)*(x[1]-gam*x[3]).exp();digamma=k.digamma();lo=QQ(1)/10**24;hi=QQ(150)
 tail=R(10000)*R(lo)**R(QQ(199)/100)*(1-R(lo).log())**2+R(10000)*(-R(hi)).exp()*R(hi)**5
 rows=[]
 for node in nodes:
  row=[]
  for j in range(4):
   def f(z,analytic):
    if analytic and not abs(z.imag())<R.pi()/16:return C(NaN)
    A=C(b*node)*(-C(r)*z).exp();h=(1+A).log(analytic=analytic);ratio=A/(1+A);w=(C(k)*z-z.exp()).exp()/C(k.gamma())
    term=[h,ratio,(z-digamma)*h,-(z+gam)*ratio][j]
    return -alpha*w*term
   val=C.integral(f,R(lo).log(),R(hi).log(),abs_tol=QQ(1)/10**20,rel_tol=QQ(1)/10**18,eval_limit=150000,depth_limit=50,use_heap=True).real()+R(0,tail.upper())
   assert val.is_finite();row.append(val)
  rows.append(row)
 M=identity_matrix(R,4)-P*matrix(R,rows);q=max(sum(abs(t)for t in row)for row in M.rows())
 return rows,M,q
rows=[]
for rad in [QQ(1)/10**7,QQ(1)/10**6]:
 J,M,q=box_jac(rad);print('BOX',rad,'q',q,flush=True)
 rows.append({'radius':str(rad),'jacobian':[[str(x)for x in row]for row in J],'preconditioned_defect':[[str(x)for x in row]for row in M.rows()],'contraction_upper':str(QQ(q.upper())),'pass':bool(q.upper()<1)})
assert any(r['pass']for r in rows)
out={'schema':'Theory417ActualObserverJacobianBox-v1','status':'PASS','receiver':'Originalfour logLaplace observers at1/4,1/2,1,2; Euler-sheared alpha5/2,b3/4,k2,r2.','parameterization':'alpha=(5/2)exp(x0), b=(3/4)exp(x1-gamma*x3),k=2+x2,r=2+x3','cases':rows,'inverse_theorem':'For any accepted boxradiusr and q<1, every y with ||P(y-F0)||infty<(1-q)r has a unique inverse in that box. The residual error at x is <=||P(F(x)-y)||/(1-q).','advance':'Direct preconditioned intervalJacobian replaces coarse universalHessian; no labelledinput is supplied to the inverse.','hostile':'Observations outside the certified image condition remain unadmitted, not impossible; no global81chart coverage.','remaining':['full densityFisher/RKHS','global fixedfeatureinverse','full81chartimage','native analyticprimitives'],'automatic_promotions':0,'native_composable':False}
(D/'observer-box-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
