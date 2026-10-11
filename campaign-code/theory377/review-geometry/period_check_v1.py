import sympy as s,json
from pathlib import Path
p=Path('/home/ogi-agent/github/poly_complex/campaign-code/theory377/review-geometry')
z,t=s.symbols('z t'); a=s.Rational(15,19);b=s.Rational(16,19);c=s.Rational(32,19)
L=z*(1-z)*a*(a+1)*t*t/(1-z*t)**2+(c-(a+b+1)*z)*a*t/(1-z*t)-a*b
R=-a*t*(1-t)/(1-z*t)
logder=(b-1)/t-(c-b-1)/(1-t)+a*z/(1-z*t)
assert s.factor(L-s.diff(R,t)-R*logder)==0
out={'identity_Lw_equals_dt_Rw':True,'a':str(a),'b':str(b),'c':str(c),'endpoint_exponents':[str(b),str(c-b)],'endpoint_terms_vanish':bool(b>0 and c-b>0),'j3_differential':'dx/y^3','character':16,'family':'y^19=x(x-1)(x-lambda)^5','automatic_promotions':0}
(p/'independent-period-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out))
