"""Actual selected-octic quotient and beta-Haar derivative retention."""
from sage.all import *
from service_common_v1 import run,rational
R=RealBallField(192);C=ComplexBallField(192)
def hyper(a,b,c,t):return C(-t).hypergeometric([C(a),C(b)],[C(c)]).real()
def evaluate(z):
 if type(z)is not dict or set(z)!={'schema','receiver','sector','t','level'}or z['schema']!='Theory428OcticQuotientHaarRequest-v1'or z['receiver']!='actual-octic-x2-form-selected-two-sheet-period':raise ValueError('exact selected octic receiver required')
 k=z['sector'];n=z['level'];t=rational(z['t'],QQ,QQ(1)/256,16)
 if type(k)is not int or k not in [1,2]or type(n)is not int or not 1<=n<=4:raise ValueError('sector1or2 and Haar level1..4 required')
 # C -> P1_X has G=C4 x C8. Kernel fixes W=z^(k+1)/x.
 kernel=[(i,j)for i in range(4)for j in range(8)if ((k+1)*j-2*i)%8==0]
 d=8//gcd([8,k+1,2]);exponents=[-2//gcd([8,k+1,2]),(k+1)//gcd([8,k+1,2]),(k+1)//gcd([8,k+1,2]),-2*k//gcd([8,k+1,2])]
 g=1+(-2*d+sum(d-gcd(d,e)for e in exponents))//2;exponents=list(map(int,exponents))
 assert (len(kernel),d,g)==((8,4,3)if k==1 else(4,8,5))
 a=QQ(1)/8;b=QQ(k)/8;c=QQ(k+5)/8;beta=R(b).gamma()*R(QQ(5)/8).gamma()/R(c).gamma()
 def cumulative(x):
  if x==0:return R(0)
  if x==1:return R(1)
  return (C(x)**b*C(x).hypergeometric([C(b),C(QQ(3)/8)],[C(b+1)])/(b*beta)).real()
 N=2**n;edges=[QQ(j)/N for j in range(N+1)];cum=[cumulative(x)for x in edges];mass=[cum[j+1]-cum[j]for j in range(N)]
 assert all(x.lower()>0 for x in mass)
 # Endpoint-regularization u=v^8/(v^8+(1-v)^8) removes both fractional endpoint powers.
 def v_of(u):
  if u in [0,1]:return C(u)
  q=C(u/(1-u))**(QQ(1)/8);return q/(1+q)
 def integrand(v,analytic,kind):
  vv=v**8;dd=vv+(1-v)**8;ee=dd+t*vv
  if dd.contains_zero()or ee.contains_zero():return C(NaN)
  base=8*v**(k-1)*(1-v)**4/dd.pow(C(c),analytic=analytic)/beta
  f=(dd/ee).pow(C(a),analytic=analytic);bb=-a*vv/ee
  return base*({'f':f,'b':bb,'bf':bb*f}[kind])
 moments=[]
 for j in range(N):
  vals={key:C.integral(lambda v,analytic:integrand(v,analytic,key),v_of(edges[j]),v_of(edges[j+1]),abs_tol=QQ(1)/10**25,rel_tol=QQ(1)/10**23,eval_limit=50000,depth_limit=30).real()for key in ['f','b','bf']}
  if not all(x.is_finite()for x in vals.values()):raise ValueError('certified quadrature budget exhausted')
  moments.append(vals)
 projected=sum((v['f']*v['b']/m for v,m in zip(moments,mass)),R(0));direct=-R(a*b/c)*hyper(a+1,b+1,c+1,t)
 integrated=sum((v['bf']for v in moments),R(0));assert(direct-integrated).contains_zero()
 defect=direct-projected;bound=R(a*a*t)/(4*N*N);assert defect.lower()>0 and defect.upper()<bound.lower()
 # Weighted Haar rows in orthonormal leaf coordinates.
 rows=[vector(R,[x.sqrt()for x in mass])]
 for lev in range(n):
  width=N//2**lev
  for start in range(0,N,width):
   mid=start+width//2;end=start+width;ml=sum(mass[start:mid]);mr=sum(mass[mid:end]);mm=ml+mr
   rows.append(vector(R,[((mass[j]*mr/(ml*mm)).sqrt()if start<=j<mid else -(mass[j]*ml/(mr*mm)).sqrt()if mid<=j<end else R(0))for j in range(N)]))
 H=matrix(rows);err=H*H.transpose()-identity_matrix(R,N);assert all(x.contains_zero()for x in err.list())
 assert abs(mass[0]-R(QQ(1)/N)).lower()>0
 return dict(schema='Theory428OcticQuotientHaarOutput-v1',status='PASS',request=z,quotient=dict(map='X=x^4, W=z^(k+1)/x',equation='W^4=(X^2+sX+1)/X'if k==1 else'W^8=(X^2+sX+1)^3/X^2',normalization_required=True,genus=int(g),finite_map_degree=len(kernel),deck_kernel=kernel,branch_exponents=exponents,differential='rho^(3-k)*eta*W*dX/(4*(X^2+sX+1)) pulls back to rho^(3-k)*eta*x^2*dx/z^(7-k)',field_guard='char0, rho>0, s=2sqrt(1+rho^8), eta^4=-1; smooth projective normalizations'),beta_cell_masses=[str(x)for x in mass],actual_derivative=str(direct),retained_average_detail_derivative=str(projected),positive_unresolved_covariance=str(defect),proved_defect_upper=str(bound),all_level_bound='0<Delta_n<=t*4^(-n)/256 on k1,2,t>0; each conditional covariance has positive sign and is at most Lip(f)Lip(b)cellwidth^2/4.',weighted_Haar_orthogonality_checked=True,uniform_Haar_hostile='Beta cell masses are not uniform. Unweighted binary Cantor Haar coordinates are not an isometry for this geometric period measure.',remaining='Actual quotient cohomology pullback is supplied. An algebraic correspondence between this quotient and the Euler cover, original24/Pham integral marking and Gamma-Haar operator/state intertwiner are not supplied.',automatic_promotions=0,native_composable=False)
if __name__=='__main__':run(evaluate)
