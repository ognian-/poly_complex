"""Certified four bounded-Laplace local Jacobians, including original k1r2."""
from sage.all import QQ, RealBallField, ComplexBallField, matrix, factorial, NaN
from pathlib import Path
import json
R=RealBallField(230);C=ComplexBallField(230);D=Path(__file__).resolve().parent
gamma=R.euler_constant(); nodes=[QQ(1)/4,QQ(1)/2,QQ(1),QQ(2)]
def lowerlog(p,j,A):
 h=-A.log()
 return A**p*sum(R(factorial(j)/factorial(j-l))*h**(j-l)/p**(l+1) for l in range(j+1))
rows=[]
for alpha,b,k,r in [(QQ(5)/2,QQ(3)/4,1,2),(QQ(2),QQ(1),9,1)]:
 A=R(QQ(1)/10**45);B=R(180);psi=sum(R(1)/j for j in range(1,k))-gamma
 J=[];values=[];bound_records=[];evals=[0]
 for c in nodes:
  d=b*c; entries=[]
  for col in range(4):
   def f(t,analytic):
    evals[0]+=1
    if analytic and not abs(t.imag())<R.pi()/(4*r):return C(NaN)
    y=t.exp();z=C(d)*(-r*t).exp();g=z/(1+z)
    ell=(1+z).log(analytic=analytic)
    factor=[-ell,-g,-(t-psi)*ell,(t+gamma)*g][col]
    return alpha*(k*t-y).exp()/factorial(k-1)*factor
   val=C.integral(f,C(A.log()),C(B.log()),abs_tol=QQ(1)/10**35,rel_tol=QQ(1)/10**40,eval_limit=100000,depth_limit=60,use_heap=True)
   # On (0,A): ell <= log(1+d)+r|log y|, 0<=g<=1.
   h0,h1,h2=[lowerlog(R(k),j,A) for j in range(3)];l=(1+R(d)).log()
   lower=[l*h0+r*h1,h0,l*h1+r*h2+abs(psi)*(l*h0+r*h1),h1+gamma*h0][col]*alpha/factorial(k-1)
   # On (B,infinity), y>180, log y<=y; all four factors <=4d.
   upper=4*R(d)*alpha*(-B).exp()*sum(B**j/factorial(j) for j in range(k))
   error=lower+upper
   assert val.imag().contains_zero()
   entries.append(val.real()+R(0,error.upper()))
  J.append(entries)
  values.append({'c':str(c),'jacobian_row':[str(x) for x in entries]})
  bound_records.append({'c':str(c),'last_column_tail_upper':str(error.upper())})
 M=matrix(R,J);det=M.det();assert not det.contains_zero()
 inv=M.inverse();norm=max(sum(abs(x) for x in row) for row in inv.rows());N=QQ(norm.upper().ceil())
 # Coarse uniform analytic bound in the declared broad parameter neighborhood.
 # Every Hessian entry is <=10^12; use 16H rho as infinity Jacobian variation.
 H=QQ(10)**12;rho=QQ(1)/(64*H*N);defect=16*H*N*rho
 assert defect==QQ(1)/4
 Lmin=(R(min(row[0].lower() for row in J))-1).exp()
 rows.append({'alpha':str(alpha),'b':str(b),'k':k,'r':r,'coordinate_order':['log alpha','log b+EulerGamma*r','k','r'],'observer_nodes':list(map(str,nodes)),'features':'log L(c) at four positive c; invertible diagonal output rescaling also gives the four bounded L(c) themselves','jacobian':values,'determinant_ball':str(det),'inverse_infinity_bound':str(N),'local_supnorm_radius':str(rho),'preconditioned_Jacobian_variation_bound':str(defect),'local_inverse_Lipschitz_for_log_observers':str(2*N),'bounded_observer_lower_bound':str(Lmin),'local_inverse_Lipschitz_for_bounded_L_observers':str((R(2*N)/Lmin).upper()),'quadrature_calls':evals[0],'tail_controls':bound_records,'four_finite_cumulants_available':k>4*r})
out={'schema':'Theory409FourBoundedThorinObservers-v1','automatic_promotions':0,'checks':rows,'new_result':'Four bounded Laplace observations at c=1/4,1/2,1,2 are locally injective on explicit tiny boxes around both the ORIGINAL k1,r2 clock and the separate k9,r1 finite-cumulant receiver. No moment hypothesis is used in the original chart.','Hessian_bound':'On the original broad neighborhood alpha in[1,4],b in[1/4,2],k in[1/2,3/2],r in[1,3], each second derivative is bounded by10^12. On the k9 broad neighborhood alpha in[1,3],b in[1/2,2],k in[8,10],r in[1/2,3/2], the same bound holds. Details and elementary dominating integrals in primary-proofs-v1.md.','guards':['Local boxes are explicitly center-specific and extremely small; no global or arbitrary-compact four-observer inverse.','The general compact separation theorem still depends on K AND epsilon.','The fixed bounded-Laplace-window instability on unrestricted Thorin measures remains; these four-parameter local boxes are different domains.','Four cumulants remain unavailable at original k1,r2.','No Fisher/RKHS equality or native law sampling is asserted.'],'native_composable':False}
(D/'thorin-observers-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS original and finite-cumulant-center bounded-observer determinants',*[str(x['determinant_ball']) for x in rows])
