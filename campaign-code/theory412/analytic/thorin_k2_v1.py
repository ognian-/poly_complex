"""Certified new k=2 observer center, outside the k=1 scaling orbit."""
from sage.all import *
from pathlib import Path
import json
D=Path(__file__).resolve().parent;R=RealBallField(220);C=ComplexBallField(220);gam=R.euler_constant();lo=R(QQ(1)/10**40);hi=R(180)
rows=[]
for node in [QQ(1)/4,QQ(1)/2,QQ(1),QQ(2)]:
 vals=[]
 for col in range(4):
  def f(t,analytic):
   if analytic and not abs(t.imag())<R.pi()/8:return C(NaN)
   y=t.exp();z=C(QQ(3)/4*node)*(-2*t).exp();g=z/(1+z);ell=(1+z).log(analytic=analytic);score=t-(1-gam)
   v=[-ell,-g,-score*ell,(t+gam)*g][col]
   return C(QQ(5)/2)*(2*t-y).exp()*v
  val=C.integral(f,lo.log(),hi.log(),abs_tol=QQ(1)/10**28,rel_tol=QQ(1)/10**32,eval_limit=150000,depth_limit=60,use_heap=True)
  # At k2, all four columns have <=100 y(1+|logy|²) at0;
  # at y>=180, <=100 y³ e^-y. These explicit envelopes bound omitted ends.
  L=-lo.log();left=100*lo**2*(1+L*L+L+1);right=100*(-hi).exp()*(hi**3+3*hi**2+6*hi+6)
  vals.append(val.real()+R(0,(left+right).upper()))
 rows.append(vals)
J=matrix(R,rows);det=J.det();assert not det.contains_zero();N=max(sum(abs(v)for v in row)for row in J.inverse().rows())
out=dict(schema='Theory412ThorinChangedK2Observer-v1',status='PASS',automatic_promotions=0,receiver='Actual Gamma-Thorin family alpha5/2,b3/4,k2,r2, Euler-sheared coordinates(logalpha,logb+gamma*r,k,r); nodes1/4,1/2,1,2.',jacobian=[[str(v)for v in row]for row in J.rows()],determinant_ball=str(det),inverse_center_norm=str(N),proof='Gamma density at k2 is y exp(-y); its k score is logy-(1-gamma). All four differentiated log-Laplace columns are rigorously integrated with explicit endpoint bounds. Smooth dominated differentiation on a compact positive parameter neighborhood and detJ!=0 give a new local inverse chart. The positivealpha,b adaptive scaling identity extends this new k2,r2 centerorbit.',radius_qualification='Existence of a localchart only: the old radius1/400000 belongs to k1,r2 and is not inherited. A quantitative new neighborhood requires new higher-derivative bounds.',hostile='Using the old k1 score logy+gamma omits the−1 term at k2; using its density exp(-y) changes the law.',remaining='Certified radius at k2, arbitraryk,r centercoverage, effectivecompact chartselection, fixedfeatureglobalinverse, Fisher/RKHS/native maps.',native_composable=False)
(D/'thorin-k2-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS newk2det',det,flush=True)
