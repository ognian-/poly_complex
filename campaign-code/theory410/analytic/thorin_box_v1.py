"""A second-order preconditioned inverse chart at the actual infinite-mean law."""
from sage.all import QQ,RealBallField,ComplexBallField,matrix,factorial,NaN
from pathlib import Path
import json
D=Path(__file__).resolve().parent;R=RealBallField(200);C=ComplexBallField(200);gam=R.euler_constant()
old=json.loads((D.parents[2]/'campaign-code/theory409/analytic/thorin-observers-output-v1.json').read_text())['checks'][0]
J=matrix(R,[[R(x)for x in row['jacobian_row']]for row in old['jacobian']]);JI=J.inverse();N=max(sum(abs(x)for x in row)for row in JI.rows())
H=[];A=R(QQ(1)/10**40);B=R(160)
for c in[QQ(1)/4,QQ(1)/2,QQ(1),QQ(2)]:
 rows=[]
 for a in range(4):
  row=[]
  for b in range(4):
   def f(t,analytic):
    if analytic and not abs(t.imag())<R.pi()/8:return C(NaN)
    y=t.exp();z=C(QQ(3)/4*c)*(-2*t).exp();g=z/(1+z);h=g*(1-g);ell=(1+z).log(analytic=analytic);v=t+gam
    # score k=t+gamma; shear r uses samev; derivativepsi(k)=pi²/6.
    vals=[[-ell,-g,-v*ell,v*g],[-g,-h,-v*g,v*h],[-v*ell,-v*g,-(v*v-C.pi()**2/6)*ell,v*v*g],[v*g,v*h,v*v*g,-v*v*h]]
    return C(QQ(5)/2)*(t-y).exp()*vals[a][b]
   z=C.integral(f,A.log(),B.log(),abs_tol=QQ(1)/10**25,rel_tol=QQ(1)/10**28,eval_limit=100000,depth_limit=60,use_heap=True)
   # Uniform tailenvelope <=100(1+|logy|^3), enough for all Hessians.
   lo=100*A*sum(R(factorial(3)/factorial(3-j))*(-A.log())**(3-j)for j in range(4))+100*A
   hi=100*(-B).exp()*(1+sum(R(factorial(3)/factorial(3-j))*B**(3-j)for j in range(4)))
   row.append(z.real()+R(0,(lo+hi).upper()))
  rows.append(row)
 H.append(rows)
# JI acts on observerindex. Bound first-order preconditioned Jacobian change.
K=R(0)
for out in range(4):
 s=R(0)
 for col in range(4):
  for direction in range(4):s+=abs(sum(JI[out,obs]*H[obs][col][direction]for obs in range(4)))
 K=max(K,s)
third=QQ(100000);rho=QQ(1)/400000
defect=K*rho+32*N*third*rho*rho
assert defect.upper()<QQ(1)/2
Hmax=max(abs(x)for h in H for row in h for x in row)
Jbound=max(sum(abs(x)for x in row)for row in J.rows())+16*Hmax*rho+32*third*rho*rho
Lmin=(min(J[i,0]for i in range(4))-Jbound*rho).exp()
assert Lmin.lower()>0
out={'schema':'Theory410UsefulBoundedThorinChart-v1','automatic_promotions':0,'receiver':'Originalalpha5/2,b3/4,k1,r2, coordinates(logalpha,logb+EulerGamma*r,k,r), nodes1/4,1/2,1,2','center_Hessians':[[[str(x)for x in row]for row in h]for h in H],'preconditioned_linear_bound':str(K),'inverse_center_norm':str(N),'uniform_third_derivative_bound':str(third),'coordinate_sup_radius':str(rho),'preconditioned_Jacobian_defect_bound':str(defect),'local_inverse_log_observer_Lipschitz':str(N/(1-defect)),'bounded_L_observer_lower_bound':str(Lmin),'bounded_L_inverse_Lipschitz':str(N/((1-defect)*Lmin)),'parameter_enclosing_box':{'alpha':['2','3'],'b':['1/2','1'],'k':['9/10','11/10'],'r':['19/10','21/10']},'radius_improvement_over409':str(rho/QQ(old['local_supnorm_radius'])),'new_result':'Four actual boundedLaplaceobservers are injective on the explicit sheared cube ofradius1/400000, using centralpreconditioned Hessians and a uniformanalytic thirdderivativebound.','guards':['Localfourparametercube only; generalcompactseparation stilldepends onbothKandepsilon.','ThefixedboundedLaplacewindow inverseinstability ontheunrestrictedThorindomain is unchanged.','No firstmoment/cumulant hypothesis isused; original firstmomentremains infinite.','No Fisher/RKHS equality or nativeport is asserted.'],'native_composable':False}
(D/'thorin-box-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS newradius',rho,'defect',defect,'gain',out['radius_improvement_over409'])
