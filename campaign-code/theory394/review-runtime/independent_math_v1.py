from common_v1 import *
from sage.all import QQ,ZZ,matrix,vector,ComplexBallField,RealBallField,RealIntervalField
from math import factorial
checks=0;gasket=[]
for case in ['gasket-positive','gasket-changed','gasket-zero']:
 z=read(str((D/'outputs'/ (case+'-v1.json')).relative_to(R)))['output'];A=lambda k:matrix(QQ,z[k]);B=A('actual_original_boundary');delta=A('declared_perturbation');d=A('changed_boundary');i=A('perturbed_inclusion');p=A('perturbed_projection');h=A('perturbed_homotopy');small=A('effective_differential');P=A('oblique_chain_projector');H=A('positive_split_metric');Q=A('Euclidean_image_projection');I=matrix.identity(QQ,6);a,b=QQ(z['alpha']),QQ(z['beta']);v=vector(QQ,[0,0,0,1,1,0]);v2=vector(QQ,[0,0,0,1,-1,-2]);c=vector(QQ,[0,0,0,1,-1,1]);u=B*v;u2=B*v2
 obligations=[d==B+delta,d*d==0,p*i==matrix.identity(QQ,4),i*p==P,P*P==P,d*P==P*d,d*h+h*d==I-P,h*h==0,p*h==0,h*i==0,d*i==i*small,p*d==small*p,small*small==0,small[2,1]==-a*b,d*vector(QQ,z['retained_cycle'])==0,H==H.transpose(),P.transpose()*H==H*P,Q==Q.transpose(),Q*Q==Q,Q*i==i,delta==a*u.column()*c.row()/(c*c)+b*u2.column()*v.row()/(v*v)]
 obligations += [H[:j,:j].det()>0 for j in range(1,7)]
 assert all(obligations);checks+=len(obligations)
 assert (d*Q-Q*d).rank()==z['Euclidean_chain_commutator_rank'];checks+=1
 gasket.append(dict(case=case,identities=len(obligations)+1,second_order=str(small[2,1]),euclidean_chain_defect_rank=int((d*Q-Q*d).rank()),original_adjoint_guard_released=bool(a or b)))
# Independently sum the convergent heat series, rather than the candidate's
# meromorphic triangular acceleration. A global geometric tail certifies it.
C=ComplexBallField(350);RBF=RealBallField(350);RIF=RealIntervalField(350)
c0=RBF.euler_constant()+RBF(QQ(3)/4).log()/2
traces=[]
for case in ['trace-classical','trace-matrix']:
 z=read(str((D/'outputs'/(case+'-v1.json')).relative_to(R)))['output']['result'];re,im=map(QQ,z['t']);t=C(re,im);b,d=z['b'],z['d'];q=b*(-t*C(4).log()).exp();total=C(1);N=70
 for k in range(1,N+1):
  u=QQ(1)/16**k
  if k<=10:
   X=250
   f=lambda x,analytic:(-x).exp()*(1+QQ(4)/3*u*x*x).log(analytic=analytic)/2
   finite=C.integral(f,0,X,abs_tol=RBF(2)**-300,rel_tol=RBF(2)**-300,eval_limit=100000).real()
   tail=RBF(QQ(2)/3*u*(X*X+2*X+2))*(-RBF(X)).exp();r=finite.add_error(tail)
  else:
   # log(1+z) alternating upper/lower bounds hold for every z>=0.
   r3=sum((QQ((-1)**(j+1)*factorial(2*j))/(2*j))*(QQ(4)/3*u)**j for j in range(1,4));rem=(QQ(factorial(8))/8)*(QQ(4)/3*u)**4
   r=RBF(r3-rem/2).add_error(RBF(rem/2))
  total+=QQ(d)/b*q**k*(-t*(C(c0)+C(r))).exp()
 qabs=RBF(b)*(-RBF(re)*RBF(4).log()).exp();tail=QQ(d)/b*(-re*c0).exp()*qabs**(N+1)/(1-qabs)
 total=C(total.real().add_error(tail),total.imag().add_error(tail))
 comps=[]
 for label,actual in [('real_interval',total.real()),('imag_interval',total.imag())]:
  lo,hi=map(QQ,z[label]);iv=RIF(actual);assert lo<=iv.upper() and hi>=iv.lower();assert hi-lo<QQ(2)**-z['requested_absolute_bits'];checks+=2
  comps.append(dict(component=label,independent_interval=[str(iv.lower().exact_rational()),str(iv.upper().exact_rational())],intersects_candidate=True,candidate_width_below_request=True))
 traces.append(dict(case=case,series_terms=N,geometric_tail=str(tail),independent_value=str(total),components=comps,scope='Convergent half-plane cross-check only; continuation elsewhere relies on the separately reviewed triangular proof.'))
save('independent-mathematics-v1.json',dict(schema='Theory394IndependentRuntimeMathematics-v1',status='PASS',checks=checks,gasket=gasket,trace=traces,implementation=pin(Path(__file__)),automatic_promotions=0))
print('PASS independent identities',checks)
