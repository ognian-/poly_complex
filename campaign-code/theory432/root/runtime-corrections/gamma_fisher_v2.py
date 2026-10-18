"""Full selected location Fisher threshold for the original positive Gamma mixture."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/"analytic"))
from sage.all import *
from service_common_v1 import run,rational,pin
R=RealBallField(224)
def evaluate(z):
 if type(z)is not dict or set(z)!={'schema','receiver','alpha','selection_shape','normalizer_lower_bound'}or z['schema']!='Theory432GammaFisherRequest-v1'or z['receiver']!='original-k1-r2-b3over4-Gamma-Thorin-selected-location-score':raise ValueError('exact selected original law required')
 alpha=rational(z['alpha'],QQ,QQ(5)/4,4);a=rational(z['selection_shape'],QQ,QQ(1)/8,2);n=rational(z['normalizer_lower_bound'],QQ,QQ(1)/1000000,QQ(1)/1000)
 # Supply an independently rigorous universal lower bound, rather than trusting a claimed normalizer.
 # G=4E²/3, M=Dirichlet mean of1/G; E[M^-1]<=E[G]=8/3.
 # Markov gives Pr(M>=3/16)>=1/2; independent Gamma_alpha has Pr(Gamma_alpha>=1)>=exp(-2)/Gamma(alpha)*min(1,2^(alpha-1)).
 # Integrate its density on[1,2]; alpha>1 makes min1. Therefore X>=3/16 has that product lower bound.
 x=R(QQ(3)/16);Plo=(-x).exp()*x**a/(R(a+1).gamma());Nlo=Plo*R(-2).exp()/(2*R(alpha).gamma())
 if not Nlo.lower()>n:raise ValueError("Requested normalizer lower bound is not certified by this available estimate; this is not a proof that the true bound fails")
 C0=R(QQ(3)/4)**(-alpha)*(-2*R(alpha)*R.euler_constant()).exp();near=C0/(R(alpha).gamma()*R(a+1).gamma()*R(alpha+a-2))if alpha+a>2 else None
 inv2=(near+1)/n if near is not None else None;mix2=R(QQ(128)/3)/n
 # chi_a<=a/x for every a>0 by integral t^(a-1)e^-t >= e^-x x^a/a.
 bound=2*R(alpha+a-1)**2*inv2+2*mix2 if inv2 is not None else None
 return dict(schema='Theory432GammaFisherOutput-v1',status='PASS',request=z,certified_normalizer_lower_bound=str(Nlo),requested_weaker_normalizer_bound_verified=True,full_selected_location_Fisher_finite=bool(alpha+a>2),Fisher_upper_bound=None if bound is None else str(bound),full_score='s(x)=(alpha-1)/x-E[M^-1|X=x]+chi_a(x), X=Gamma_alpha*M with the original Dirichlet mean, chi_a=dlogP(a,x).',sufficient_integrability_proof='Jensen for the Dirichlet barycenter gives M^-2<=(integral G²), hence E[M^-2]<=E[G²]=128/3 for G=4E²/3. Posterior Jensen gives E_sel[E(M^-1|X)^2]<=128/(3N). Since0<chi_a<=a/x, s²<=2(alpha+a-1)²/x²+2E(M^-1|X)^2. Onx<1, f(x)<=C0*x^(alpha-1)/Gamma(alpha), P(a,x)<=x^a/Gamma(a+1); onx>=1 the inverse-square term<=1. The resulting explicit bound is valid iffalpha+a>2.',necessity_proof='The same Jensen argument gives every inverse mixing moment finite, so dominated differentiation yields x*fprime/f→alpha-1. Since x*chi_a→a, x*s→alpha+a-1>0. With fsel~const*x^(alpha+a-1), full location Fisher diverges iffalpha+a<=2, logarithmically at equality. This establishes the full score threshold, not only the old added-selection-score term.',normalizer_proof='E[M^-1]<=8/3 implies Pr(M>=3/16)>=1/2. Independently Pr(Gamma_alpha∈[1,2])>=exp(-2)/Gamma(alpha) foralpha>1. Thus N=E[P(a,X)]>=P(a,3/16)*exp(-2)/(2Gamma(alpha)); P(a,x)>=exp(-x)x^a/Gamma(a+1).',observer_boundary='The selected location score is now an actual L2 tangent exactly on this guard. It does not identify the81 original coordinate observables or their Fisher/RKHS matrix; no arbitrary substitute81-feature chart is promoted.',source=pin('campaign-code/theory401/analytic/james-roynette-yor-0708.3932v2.pdf'),remaining='The original81 observer map, full Fisher/RKHS chart, whole complex FoxH continuation and native arithmetic/physical clock.',automatic_promotions=0,native_composable=False)
if __name__=='__main__':run(evaluate)
