"""Actual selected octic periods: new Picard-Fuchs connection, not full marked GM."""
from sage.all import *
from service_common_v1 import run,rational
R=RealBallField(224);C=ComplexBallField(224)
def evaluate(z):
 if type(z)is not dict or set(z)!={'schema','receiver','rho','k'} or z['schema']!='Theory426OcticPFRequest-v1' or z['receiver']!='actual-octic-selected-x2-form-two-sheet-cycle':raise ValueError('exact schema and actual octic receiver required')
 rho=rational(z['rho'],QQ,QQ(1)/1024,64);k=z['k']
 if type(k)is not int or k not in [0,1,2]:raise ValueError('holomorphic numerator k=0,1,2 required')
 t=rho**8;a=QQ(1)/8;b=QQ(k)/8;c=QQ(k+5)/8
 alpha=QQ(k+1)/8;beta=R(alpha).gamma()*R(QQ(1)/2).gamma()/R(alpha+QQ(1)/2).gamma()/8
 def hyper(a,b,c,t):return C(-t).hypergeometric([C(a),C(b)],[C(c)]).real()
 J=hyper(a,b,c,t);J1=-a*b/c*hyper(a+1,b+1,c+1,t);J2=a*(a+1)*b*(b+1)/(c*(c+1))*hyper(a+2,b+2,c+2,t)
 residual=t*(1+t)*J2+(c+(a+b+1)*t)*J1+a*b*J
 assert residual.contains_zero()
 old=(1+R(t))**(-QQ(1)/8)*C(QQ(t)/(1+t)).hypergeometric([C(a),C(QQ(5)/8)],[C(c)]).real()
 assert (J-old).contains_zero()
 if k==0:assert(J-1).contains_zero() and J1.contains_zero()
 else:assert J1.upper()<0
 conn=[['0','1'],[str(-a*b/(t*(1+t))),str(-(c+(a+b+1)*t)/(t*(1+t)))]]
 # Complete monotonicity comes from the positive Euler measure, not a finite test.
 derivatives=[]
 for n in range(7):
  val=(-1)**n*prod(a+j for j in range(n))*prod(b+j for j in range(n))/prod(c+j for j in range(n))*hyper(a+n,b+n,c+n,t)
  if k and n:assert ((-1)**n*val).lower()>0
  derivatives.append(str(beta*val))
 phase=2*((C.gen(0)*R.pi()*QQ(3*(k+1))/8).exp()-(C.gen(0)*R.pi()*QQ(k+1)/8).exp())
 limits={'t_zero':'J(0)=1, Jprime(0)=-k/[8(k+5)]','infinity': 'J=1 exactly' if k==0 else 'rho*J/log(rho) ->8 Gamma(3/4)/[Gamma(1/8)Gamma(5/8)]' if k==1 else 'rho*J ->Gamma(7/8)Gamma(1/8)/[Gamma(1/4)Gamma(3/4)]'}
 return dict(schema='Theory426OcticPFOutput-v1',status='PASS',request=z,t=str(t),hypergeometric_parameters=list(map(str,[a,b,c])),normalized_period=str(J),radial_period=str(beta*J),closed_period=str(phase*beta*J),first_seven_t_derivatives=derivatives,connection_matrix_at_t=conn,exact_ODE='t(1+t)Jsecond+[(k+5)/8+(k+9)t/8]Jprime+kJ/64=0',ODE_residual=str(residual),Pfaff_difference=str(J-old),complete_monotonicity='For k1,2: (-1)^n J^(n)>0 for all n>=0 from Euler positive measure. k0 constant.',endpoint_limits=limits,positive_branch=True,authority='certified selected-period values with exact rank-two differential equation; not full marked octic Gauss-Manin',remaining='Actual24/Pham integral marking, full cohomology GM and algebraic cycle equations remain; no scalar Haar multiplier is called flat GM.',automatic_promotions=0,native_composable=False)
if __name__=='__main__':run(evaluate)
