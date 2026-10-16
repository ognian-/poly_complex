"""A new exponential error schedule: finite attempt moments, not physical bit cost."""
from sage.all import *
from service_common_v1 import run,rational
R=RealBallField(224)
def evaluate(z):
 if type(z)is not dict or set(z)!={'schema','receiver','alpha','selection_shape','global_error','last_attempt'}or z['schema']!='Theory426GEMCostRequest-v1'or z['receiver']!='original-Gamma-GEM-external-iid':raise ValueError('exact schema and external iid receiver required')
 alpha=rational(z['alpha'],QQ,QQ(1)/8,4);a=rational(z['selection_shape'],QQ,QQ(1)/8,8);delta=rational(z['global_error'],QQ,QQ(1)/10**8,QQ(1)/10);N=z['last_attempt']
 if type(N)is not int or not 1<=N<=32:raise ValueError('integer finite schedule prefix1..32 required')
 q=QQ(1)/4;C=R(1+q).gamma()*alpha/q*R(QQ(3)/4)**q*R(1-2*q).gamma();ratio=alpha/(alpha+q)
 beta=min(a,QQ(1));K=1/R(a+1).gamma()if a<1 else R(1)if a==1 else (R(a-1)*R(a-1).log()-(a-1)-R(a).log_gamma()).exp()
 cgap=K*R(6)**beta;ej=1+cgap/(R(2)**beta-1)+delta
 den=(1/R(ratio)).log();c0=1+(C/R(delta)).log()/den;c1=(q+1)*R(2).log()/den
 expected_terms=c0+c1*ej
 rows=[]
 for j in range(1,N+1):
  h=QQ(1)/2**j;dj=delta/2**j;n=0
  while(C*R(ratio)**n/R(h)**q).upper()>dj:n+=1
  assert n<10000
  rows.append(dict(attempt=j,terms=n,h=str(h),unconditional_error=str(dj),tail_probability_upper=str(C*R(ratio)**n/R(h)**q),unresolved_probability_upper=str(cgap*R(2)**(-beta*j)+R(dj))))
 return dict(schema='Theory426GEMCostOutput-v1',status='PASS',request=z,new_schedule='h_j=2^-j; delta_j=delta*2^-j; n_j least integer with C*(alpha/(alpha+1/4))^n_j/h_j^(1/4)<=delta_j. All choices are before observing the same retained iid tape.',rows=rows,expected_attempt_upper=str(ej),expected_retained_GEM_terms_upper=str(expected_terms),all_polynomial_attempt_moments_finite=True,proof='With finite quantile/prefix interval widths<=h_j and good tail Z-Z_n<=h_j, unresolved implies |Z-Q|<=3h_j. Independent Gamma(a) threshold gives concentration<=K*(6h_j)^min(a,1). Thus P(J>j)<=K6^beta2^(-beta*j)+delta2^-j, including all previous stopping events. Geometric tails give every polynomial attempt moment; n_j<=c0+c1*j gives the stated retained-term expectation.',scope='Written all-attempt mathematical algorithm plus callable finite schedule/cost bounds; old423 decision service caps and polynomial risk schedule are preserved. No native unbounded runtime, expected digit/refinement/recorder cost, physical iid producer or exact accept/reject sampler is supplied here.',automatic_promotions=0,native_composable=False)
if __name__=='__main__':run(evaluate)
