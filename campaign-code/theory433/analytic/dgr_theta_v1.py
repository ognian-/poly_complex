"""Six convergent analytic sections on the actual DGR divisor, not central theta."""
from sage.all import *
from itertools import product
from service_common_v1 import run,rational,pin
R=RealBallField(224);C=ComplexBallField(224)
E=matrix(ZZ,[[0,3,-2,1],[-3,0,1,-2],[2,-1,0,3],[-1,2,-3,0]])
T=block_diagonal_matrix(matrix(ZZ,[[1,-1],[1,0]]),matrix(ZZ,[[1,-1],[1,0]]))
S=matrix(ZZ,[[1,2,0,-3],[0,1,0,0],[0,0,0,1],[0,-3,1,2]])
D=diagonal_matrix(ZZ,[1,6])
def q(v,l=(1,1,1,1)):
 return (sum(E[i,j]*v[i]*v[j] for i in range(4)for j in range(i+1,4))+sum(l[i]*v[i]for i in range(4)))%2
def evaluate(z):
 if type(z)is not dict or set(z)!={'schema','receiver','point','cutoff','semicharacter'} or z['schema']!='Theory433DGRThetaRequest-v1' or z['receiver']!='actual-DGR-CM3-adjugate-divisor-GU':raise ValueError('actual DGR divisor receiver required')
 if z['semicharacter']!='unique-scalar-zeta6-invariant' or type(z['cutoff'])is not int or not 6<=z['cutoff']<=20:raise ValueError('invariant Pic0 gauge and cutoff6..20 required')
 if type(z['point'])is not list or len(z['point'])!=2:raise ValueError('two real normalized coordinates required')
 w=vector(C,[rational(x,QQ,-1,1)for x in z['point']]);N=z['cutoff'];tau=(C(1)+C(-3).sqrt())/2
 Om=matrix(C,[[(1+tau)/3,-2],[-QQ(1)/3,(tau-2)/3]]);K=Om*D.inverse()
 assert abs(S.det())==1 and T.transpose()*E*T==E and (T-identity_matrix(4)).det()==1
 assert S.transpose()*E*S==block_matrix([[zero_matrix(2),D],[-D,zero_matrix(2)]])
 vv=[vector(ZZ,v)for v in product(range(2),repeat=4)]
 valid=[l for l in product(range(2),repeat=4)if all(q(T*v,l)==q(v,l)for v in vv)];assert valid==[(1,1,1,1)]
 chars=[q(S.column(i))for i in range(4)];assert chars==[1,0,1,0]
 alpha=vector(QQ,[QQ(1)/2,0]);beta=vector(QQ,[QQ(1)/2,0]);values=[]
 # The finite sums are outward; the infinite Gaussian tail below is added.
 # For real w, all linear exponent factors have modulus1.  For every k,
 # |6n+k|>=6(|n|-5/6), |n+1/2|>=|n|-1/2.
 a=R.pi()*R(3).sqrt()/6;b=R.pi()*R(3).sqrt()
 def one_tail(c,h):
  x=R(N+1)-h;return 2*(-c*x*x).exp()/(1-(-c*(2*x+1)).exp())
 def whole(c,h):
  return 1+2*sum((-c*(R(n)-h)**2).exp()for n in range(1,N+1))+one_tail(c,h)
 # Bound the k-dependent second sum by a shift<=5/6; first by1/2.
 tail=one_tail(a,R(1)/2)*whole(b,R(5)/6)+whole(a,R(1)/2)*one_tail(b,R(5)/6)
 for k in range(6):
  acc=C(0)
  for n1,n2 in product(range(-N,N+1),repeat=2):
   r=vector(C,[n1+QQ(1)/2,6*n2+k]);ex=C.pi()*C.gen(0)*(r*(K*r))+2*C.pi()*C.gen(0)*(r*(w+D.inverse()*beta));acc+=ex.exp()
  acc+=C(R(0,tail.upper()),R(0,tail.upper()));values.append(str(acc))
 return dict(schema='Theory433DGRThetaOutput-v1',status='PASS',request=z,polarization_type=[1,6],CM_field='Q(sqrt(-3))',integral_divisor_form=[list(r)for r in E.rows()],symplectic_change=[list(r)for r in S.rows()],sigma_matrix=[list(r)for r in T.rows()],invariant_quadratic_refinement='v0*v1+v0*v3+v1*v2+v2*v3+v0+v1+v2+v3 mod2',unique_invariant_refinement=True,normalized_period_matrix=[['(1+tau)/3','-2'],['-1/3','(tau-2)/3']],theta_characteristics={'alpha':['1/2','0'],'beta':['1/2','0']},six_sections='F_k(w)=sum_{n in Z^2} exp(pi*i*r^T*Omega*D^-1*r+2*pi*i*r^T*(w+D^-1*beta)), r=(n1+1/2,6*n2+k), k=0,...,5.',certified_values=values,absolute_series_tail_bound=str(tail),normalization='Original elliptic Abel coordinates divided by the pinned elliptic real period scale; then w=A^-1*z with A=[[tau,2tau-1],[0,3]]. Original compact cycles reach these via the completed GU marking.',line_bundle_identification='O(Dprime) is scalar-zeta6 invariant. Any two invariant line bundles of the same Chern form differ by an invariant Pic0 point. Since sigma-1 is a unit, that difference is trivial. The unique invariant semicharacter therefore identifies these six sections with H0(O(Dprime)), up to common scalar line-bundle isomorphism.',basis_proof='The six residue frequency supports modulo D Z^2 are disjoint and nonempty. Quasiperiodicity gives the coefficient recurrence, so every section is uniquely their linear combination. Positive imaginary quadratic form gives normal convergence.',remaining='Analytic section basis, not rational algebraic formulas or original printed projective-coordinate comparison. Boundary-section coefficients, algebraic descent, certified Abel inversion and dynamics/physical clock remain.',predecessor=pin('campaign-code/theory432/analytic/cm-public-original-output-v2.json'),automatic_promotions=0,native_composable=False)
if __name__=='__main__':run(evaluate)
