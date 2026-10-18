"""Entire classical Bernoulli boundary of the actual NPT product family."""
from sage.all import *
from service_common_v1 import run,rational,pin
R=RealBallField(224);q=QQ(2)/5;N=140
# D(q+v||q)=v^2 A(v), exact Taylor coefficients; |v|<=1/5 is inside radius2/5.
co=[((-1)**n/q**(n-1)+1/(1-q)**(n-1))/(n*(n-1))for n in range(2,N+3)]
def vals(v):
 out=[]
 for j in range(4):
  a=[R(co[k]*prod(k-i for i in range(j)))for k in range(j,len(co))];acc=R(0)
  for c in a[::-1]:acc=acc*v+c
  # Coefficient bound |co_k| <= 5*(5/2)^k; derivative tail bounded by geometric ratio<=3/5 after N=140.
  err=R(5)*(R(N+1)**j)*R(QQ(5)/2)**(N+1)*R(QQ(1)/5)**(N+1-j)/(1-R(QQ(3)/5));out.append(acc+R(0,err.upper()))
 A,B,C,D=out;d=B/A+v*(C/A-B*B/(A*A));dd=2*C/A-2*B*B/(A*A)+v*(D/A-3*B*C/(A*A)+2*B**3/A**3)
 return 2+v*B/A,d,dd

def evaluate(z):
 if type(z)is not dict or set(z)!={'schema','receiver','cells','delta'}or z['schema']!='Theory432NPTGlobalBoundaryRequest-v1'or z['receiver']!='actual-M27-plus-M27-q2over5-product-NPT-family':raise ValueError('exact product NPT boundary receiver required')
 nc=z['cells'];delta=rational(z['delta'],QQ,QQ(1)/10**7,QQ(1)/100)
 if type(nc)is not int or not 1000<=nc<=4000:raise ValueError('global compact interval cells1000..4000 required')
 lower=None
 for i in range(nc):
  vv=R(QQ(2*i+1)/(10*nc),QQ(1)/(10*nc));dd=vals(vv)[2].lower();lower=dd if lower is None else min(lower,dd)
 assert lower>0
 lo=QQ(4998624708)/10**10-q;hi=QQ(4998624709)/10**10-q;assert vals(R(lo))[1].upper()<0 and vals(R(hi))[1].lower()>0
 out=vals(R((lo+hi)/2,(hi-lo)/2))[0];det=(delta**4-delta**2/4)/(2+25*delta*delta)**2;assert det<0
 return dict(schema='Theory432NPTGlobalBoundaryOutput-v1',status='PASS',request=z,global_minimizer_bracket=list(map(str,[lo+q,hi+q])),global_EP_over_D_minimum=str(out),source_alpha_infimum=str(out/2),global_compact_second_derivative_lower_bound=str(lower),all_compact_cells_checked=nc,Taylor_order=N,Taylor_tail_proof='For A(v)=sum c_(k+2)v^k, |c_(k+2)|<=5*(5/2)^k. On0<=v<=1/5, j<=3 derivative-tail ratios afterN=140 are at most3/5, yielding the displayed geometric-tail construction. All coefficient and interval operations are exact/outward.',global_reduction_proof='For w<=q or w>=1-q, P_C(w)-2D_C(w)>=0. For w>q, write it as integral_0^((w-q)/2)2s[fsecond(m+s)-fsecond(m-s)]ds, m=(w+q)/2. fsecond=1/[u(1-u)], whose reflected difference has sign2m-1. For w<q reverse orientation gives positive sign. Thus every value below2 lies in(q,1-q). The checked strict convexity and bracket give its unique global minimizer.',strict_NPT_determinant=str(det),product_family_infimum='The quantum factor has EP/D>=17/5>2, strictly. The full product quotient is an entropy-weighted average of the classical quotient and quantum quotient, so the displayed classical minimum is the global infimum over all w in(0,1),delta in(0,1/2) in this family, approached as delta→0 and never attained at strict NPT.',remaining='Other conditional-marginal NPT families and the unrestricted quantum complete MLSI infimum; no global quantum optimum, Floer or geometric clock comparison.',source=pin('../poly-assist/sources/arxiv/2609.15902v1/source/main.tex'),automatic_promotions=0,native_composable=False)
if __name__=='__main__':run(evaluate)
