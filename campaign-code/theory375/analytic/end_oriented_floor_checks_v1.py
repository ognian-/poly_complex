from pathlib import Path
import sympy as s,json
r=s.symbols('r',positive=True);R=s.symbols('R',positive=True,integer=True);q=s.Integer(1139)
ynorm=R;Cnorm=q*(R-1)+1;pair=-s.sqrt(q)*(R-1)
xnorm=s.expand(ynorm-2*r*pair+r*r*Cnorm);ratio=(1-r*r)*R/xnorm
beta=(1-r*r)/(1+r*s.sqrt(q))**2
assert s.simplify(s.limit(ratio,R,s.oo)-beta)==0
# The root-parent term contributes exactly r²; dropping it changes finite data.
assert s.expand(xnorm-(R+2*r*s.sqrt(q)*(R-1)+r*r*q*(R-1)))==r*r
gauss_at_max=s.exp(-2)*4/s.pi**2
assert float(gauss_at_max)<1
obj=dict(status='PASS',q=str(q),y_norm_square=str(ynorm),C_y_norm_square=str(Cnorm),y_C_y_pairing=str(pair),x_norm_square=str(xnorm),finite_Gram_ratio=str(ratio),sharp_limit=str(beta),parent_correction=str(r*r),Gaussian_floor_maximum=str(gauss_at_max),automatic_promotions=0)
Path('campaign-code/theory375/analytic/end-oriented-floor-checks-v1.json').write_text(json.dumps(obj,indent=2)+'\n');print(json.dumps(obj))
