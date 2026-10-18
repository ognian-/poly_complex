"""Certified actual inverse value of the selected complex geometric period."""
from sage.all import *
import mpmath as mp
from fractions import Fraction
from service_common_v1 import run,rational,pin
R=RealBallField(256);C=ComplexBallField(256)
def evaluate(z):
 if type(z)is not dict or set(z)!={'schema','receiver','sector','center','observation_offset'}or z['schema']!='Theory432PeriodInverseRequest-v1'or z['receiver']!='actual-octic-beta-period-principal-complex-inverse':raise ValueError('exact selected geometric inverse receiver required')
 k=z['sector'];t0=rational(z['center'],QQ,QQ(1)/2,2);off=z['observation_offset']
 if type(k)is not int or k not in[1,2]or type(off)is not list or len(off)!=2:raise ValueError('sector and rational complex offset required')
 dx=rational(off[0],QQ,-QQ(1)/10000,QQ(1)/10000);dy=rational(off[1],QQ,-QQ(1)/10000,QQ(1)/10000);a=QQ(1)/8;b=QQ(k)/8;c=QQ(k+5)/8
 def J(t):return (-t).hypergeometric([C(a),C(b)],[C(c)])
 def J1(t):return -C(a*b/c)*(-t).hypergeometric([C(a+1),C(b+1)],[C(c+1)])
 def J2(t):return C(a*(a+1)*b*(b+1)/(c*(c+1)))*(-t).hypergeometric([C(a+2),C(b+2)],[C(c+2)])
 W=J(C(t0))+C(dx)+C.gen(0)*dy;mp.mp.dps=70
 aa,bb,cc=[mp.mpf(int(x.numerator()))/int(x.denominator())for x in[a,b,c]];tt=mp.mpf(int(t0.numerator()))/int(t0.denominator());ww=mp.hyp2f1(aa,bb,cc,-tt)+mp.mpc(mp.mpf(int(dx.numerator()))/int(dx.denominator()),mp.mpf(int(dy.numerator()))/int(dy.denominator()))
 v=mp.findroot(lambda v:mp.hyp2f1(aa,bb,cc,-v)-ww,tt);vr=QQ(Fraction(str(mp.re(v))));vi=QQ(Fraction(str(mp.im(v))));cand=C(vr)+C.gen(0)*vi;E=abs(J(cand)-W);M=R(abs(J1(cand)).lower());rad=R(2)*R(E.upper())/M;L=R(a*(a+1))/(1+R(vr)-rad)**2
 assert vr>0 and rad.upper()<QQ(1)/100 and (M*rad-L*rad*rad/2-E).lower()>0 and(L*rad).upper()<M.lower()
 disc=C(R(vr,rad.upper()),R(vi,rad.upper()));inverse_der=1/J1(disc);inverse_second=-J2(disc)/J1(disc)**3
 return dict(schema='Theory432PeriodInverseOutput-v1',status='PASS',request=z,observation_definition='Exact J_k(center)+the requested rational complex offset, with principal beta(k/8,5/8) branch.',observation_enclosure=str(W),certified_inverse_center=[str(vr),str(vi)],certified_inverse_radius=str(rad.upper()),inverse_value_enclosure=str(disc),residual_bound=str(E),derivative_floor=str(M),second_derivative_bound=str(L),inverse_first_derivative=str(inverse_der),inverse_second_derivative=str(inverse_second),proof='On the disk, positive Euler measure gives |Jsecond|<=a(a+1)/(1+Re(center)-radius)^2. The strict M*r-L*r²/2>E inequality gives one zero by Rouche; L*r<M gives univalence. The Newton iterate is only the candidate; the outward residual and derivative inequalities certify the exact observation inverse.',geometric_scope='This is an actual inverse value and inverse derivatives for the already established selected octic period, extending the prior existence disk. The Euler cover normalization and original cyclic quotient remain distinct; the old degree-one base-map obstruction is retained, and no higher correspondence or full marked GaussManin follows.',source=pin('campaign-code/theory430/analytic/sources/5.12.E1.txt'),remaining='Marked Euler/actual-curve algebraic correspondence, full original24/Pham period matrix and geometric Haar/RDIC state-operator identification; original observer map is not created by scalar inversion.',automatic_promotions=0,native_composable=False)
if __name__=='__main__':run(evaluate)
