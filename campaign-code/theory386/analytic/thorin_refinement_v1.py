"""Refining ORIGINAL positive Thorin measures and a specified constrained objective."""
from common_v1 import *
from sage.all import matrix
def run(d):
 if not isinstance(d,dict) or set(d)!={'schema','level','smax','objective'} or d['schema']!='Theory386ThorinRefinement-v1':raise ValueError('schema')
 level=integer(d['level'],2,8);S=rational(d['smax'])
 if not 0<S<=8 or d['objective']!='sum-of-squared-Laplace-discrepancies-on-fixed-support-simplex':raise ValueError('objective/domain')
 eps=Q(1,2**(2*level));top=Q(2**level);n=2**level;lo=eps;gap=R(0);atoms=[]
 while lo<top:
  hi=min(2*lo,top);step=(hi-lo)/n
  for j in range(n):
   l=lo+j*step;r=l+step;m=(l+r)/2;w=(-ri(l)).exp()-(-ri(r)).exp();fl=(1+ri(3*S/(4*l*l))).log();fr=(1+ri(3*S/(4*r*r))).log();gap+=w*(fl-fr);atoms.append((m,w))
  lo=hi
 near=ri(eps)*((1+ri(3*S/(4*eps*eps))).log()+2);far=ri(3*S/(4*top*top))*(-ri(top)).exp();err=gap+near+far
 # Also k(c)=int exp(-y)/(c+4y²/3)dy. Derivative mesh and tails yield damped x e^-cx control.
 cmin=Q(1,2);kerr=2*ri(eps+Q(1,n))+2*(-ri(top)).exp() # conservative total variation grid via log-Lipschitz partition, see proof
 supports=[Q(1),Q(2),Q(4)];weights=[Q(1,3)]*3;damp=[Q(1,2),Q(1),Q(2)];vectors=[]
 for c in damp:
  f=[(1+ri(c*s)).log() for s in supports];lt=(-sum(ri(w)*x for w,x in zip(weights,f))).exp();vectors.append([lt*(f[i]-f[-1]) for i in range(2)])
 Hess=matrix(R,2,2,lambda i,j:2*sum(v[i]*v[j] for v in vectors));det=Hess.det()
 if det.lower()<=0:raise ValueError('constrained objective rank not certified')
 return dict(status='checked-refining-original-Thorin-objective',level=level,positive_atoms=len(atoms),near_zero_tail=enc(near),far_tail=enc(far),mesh_exponent_error=enc(gap),uniform_Laplace_error_on_0_smax=enc(err),damped_first_moment_error_on_c_ge_half=enc(kerr+2*err),sequence='epsilon=2^-2ell, R=2^ell, dyadic subdivisions=2^ell; all error bounds tend to0',objective='J(w)=sum_c (exp(-sum_i w_i log(1+c s_i))-L_w0(c))², w3=1-w1-w2, w0=(1/3,1/3,1/3)',constrained_Hessian=[[enc(Hess[i,j]) for j in range(2)]for i in range(2)],Hessian_determinant=enc(det),objective_is_not_exponent_Hessian=True,fusion_quotient='combine exactly equal full support vectors before selecting independent simplex coordinates',equal_first_coordinate_hostile={'atoms':[['1','2'],['1','3']],'probe':['1','2'],'dot_products':['5','7'],'distinct':True},intrinsic_law_identification=False)
if __name__=='__main__':cli(run)
