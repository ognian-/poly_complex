"""Actual Gamma-Thorin density, selection score and exact local integrability threshold."""
from sage.all import *
from service_common_v1 import run,rational,pin
R=RealBallField(192)
def evaluate(z):
 if type(z)is not dict or set(z)!={'schema','receiver','alpha','selection_shape','x'}or z['schema']!='Theory429GammaScoreRequest-v1'or z['receiver']!='original-k1-r2-b3over4-Gamma-Thorin-selected':raise ValueError('exact original selected law required')
 alpha=rational(z['alpha'],QQ,QQ(1)/4,4);a=rational(z['selection_shape'],QQ,QQ(1)/8,1);x=rational(z['x'],QQ,QQ(1)/1024,16)
 # P(a,x)=x^a exp(-x)/Gamma(a+1) * sum_{j>=0} x^j/(a+1)_j.
 term=R(1);total=term;j=0
 while True:
  j+=1;term*=R(x)/(a+j);total+=term;ratio=R(x)/(a+j+1)
  if ratio.upper()<1:
   tail=term*ratio/(1-ratio)
   if tail.upper()<(R(2)**(-150)).lower():break
  if j>10000:raise ValueError('series work cap exhausted')
 total+=R(tail.upper()/2,tail.upper()/2)
 P=R(x)**a*(-R(x)).exp()/R(a+1).gamma()*total;dens=R(x)**(a-1)*(-R(x)).exp()/R(a).gamma();chi=dens/P;der=chi*((a-1)/R(x)-1-chi)
 assert chi.lower()>0 and der.upper()<0 and(chi-R(a)*(-R(x)).exp()/x).lower()>0 and(R(a)/x-chi).lower()>0
 C=(-R(alpha)*(R(QQ(3)/4).log()+2*R.euler_constant())).exp()
 return dict(schema='Theory429GammaScoreOutput-v1',status='PASS',request=z,Gamma_selection_CDF=str(P),density_score_correction=str(chi),score_correction_derivative=str(der),certified_series_terms=j,normalizer_independent_identity='d_x log f_selected(x)-d_x log f_original(x)=Gamma(a)^(-1)*x^(a-1)*exp(-x)/P(a,x); the actual scalar selection normalizer cancels.',original_density='X=G_alpha*M with G_alpha independent of the actual Dirichlet mean M of 3/(4E^2). f_X(x)=x^(alpha-1)/Gamma(alpha)*E[M^(-alpha)*exp(-x/M)] for x>0; all derivatives on compact positive intervals exist.',negative_mixing_moment=str(C),negative_moment_identity='E[M^(-alpha)]=(3/4)^(-alpha)*exp(-2alpha*EulerGamma), obtained by monotone s^alpha L(s) limit of the exact Thorin transform.',near_zero='f_selected(x)~C*x^(alpha+a-1)/(Gamma(alpha)*Gamma(a+1)*N_a(0)); chi_a(x)~a/x.',selection_score_correction_L2_finite=bool(alpha+a>2),exact_threshold='E_selected[chi_a(X)^2] is finite iff alpha+a>2. At equality the divergence is logarithmic. This is the added selection-score term, not a full original81 Fisher matrix.',remaining='A numerical base-density score or all81 inverse/Fisher/RKHS chart, whole complex FoxH inversion, physical recorder clock and native lowering remain. Density existence and this exact score correction are now actual-law operands.',source=pin('campaign-code/theory401/analytic/james-roynette-yor-0708.3932v2.pdf'),automatic_promotions=0,native_composable=False)
if __name__=='__main__':run(evaluate)
