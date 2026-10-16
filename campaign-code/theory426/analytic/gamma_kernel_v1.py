"""Positive Gamma selection and corrected source Mellin continuation."""
from sage.all import *
from service_common_v1 import run,rational
R=RealBallField(224);C=ComplexBallField(224)
def rising(x,n):return prod(x+j for j in range(n))
def evaluate(z):
 if type(z)is not dict or set(z)!={'schema','receiver','alpha','selection_shape','s','order'} or z['schema']!='Theory426GammaSelectionRequest-v1' or z['receiver']!='original-k1-r2-b3over4-Gamma-Thorin-selected':raise ValueError('exact schema and selected-law receiver required')
 alpha=rational(z['alpha'],QQ,QQ(1)/64,32);a=rational(z['selection_shape'],QQ,QQ(1)/64,32);s=rational(z['s'],QQ,QQ(1)/64,32);N=z['order']
 if type(N)is not int or not 1<=N<=12:raise ValueError('integer order1..12 required')
 b=QQ(3)/4;P=PowerSeriesRing(QQ,'x',default_prec=N+1);x=P.gen()
 A=sum(alpha*(-1)**n*factorial(2*n)/(n*b**n)*x**n for n in range(1,N+1)).exp()
 H=[sum(A[n]*(-1)**(ell-n)*rising(alpha+a,ell)/rising(alpha,n)/factorial(ell-n)*a/(a+ell-n)for n in range(ell+1))for ell in range(N+1)]
 assert H[0]==1
 residues=[]
 for n in range(N):
  coeff=-rising(a,n+1)/factorial(n)*sum(binomial(n,j)/(a+j)for j in range(n+1))
  residues.append(dict(s=str(-a-n),coefficient_of_sin_pi_a_over_pi=str(coeff),genuine_simple_pole=a.denominator()!=1,residue='0 (removable)' if a.denominator()==1 else str(R(coeff)*(R(a)*R.pi()).sin()/R.pi())))
 # Source M_a(s) = regularized incomplete beta I_(1/2)(a,s), not the actual selected normalizer.
 M=C(QQ(1)/2).hypergeometric([C(a),C(1-s)],[C(a+1)]).real()*R(2)**(-a)*R(a+s).gamma()/(R(a+1).gamma()*R(s).gamma())
 assert M.lower()>0 and M.upper()<1
 integer_control=None
 if a.denominator()==1:
  alt=1-R(2)**(-s)*sum(R(rising(s,j))/(2**j*factorial(j))for j in range(int(a)))
  assert(M-alt).contains_zero();integer_control=str(M-alt)
 return dict(schema='Theory426GammaSelectionOutput-v1',status='PASS',request=z,actual_selected_large_s_exponent=str(alpha+a),actual_selected_asymptotic_relative_coefficients=list(map(str,H)),jet_semantics='finite asymptotic jet of actual selected Laplace transform; not a convergent series or normalized transform evaluator',source_kernel_M=str(M),source_kernel_semantics='I_(1/2)(a,s); source auxiliary positive kernel is not the actual Gamma-Thorin selected normalizer',source_kernel_poles=residues,all_poles_theorem='For noninteger a>0 exactly simple poles s=-a-n, n>=0, with displayed nonzero residues; positive integer a gives an entire finite expression.',integer_identity_residual=integer_control,source_corrections=['k_1(s)=(1-2^(-s))*zeta(s), not eta(s)=(1-2^(1-s))*zeta(s).','Shifted positive integral converges exactly for Re(s)>2-a, not Re(s)>1-2a. Its factor is zeta(s+a-1) M_a(s+a-1).'],real_positive_branches=True,remaining='Actual selected normalizer, arbitrary Fox-H inversion/continuation, original81observer image/score/Fisher/RKHS and physical clock remain.',automatic_promotions=0,native_composable=False)
if __name__=='__main__':run(evaluate)
