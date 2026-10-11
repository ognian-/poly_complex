"""MPFI outward arithmetic on new expressions, not a proof of source theorems."""
from sage.all import RealIntervalField
from pathlib import Path
import json
RIF=RealIntervalField(160);O=Path(__file__).resolve().parent
def fmt(x):return {'lower':str(x.lower()),'upper':str(x.upper()),'decimal_display_only':True}
e=RIF(2)**-20;T=RIF(16);X=RIF(1);u=RIF(4);c=RIF(3).sqrt()/2;kappa=RIF.pi()*c/2
delta=3*RIF(2).log()/64;a=c*c*X*X
Elow=(e*e*(1+a/(e*e)).log()+a*(1+e*e/a).log())/4
E=Elow+delta/2+(-T).exp()*(1+a/(T*T)).log()/2
d=c*e+(delta.exp()-1)*kappa+c*(-T).exp()/(2*T)
corner=e/2*(1+a/(e*e)).log()+c*X*(e/(c*X)).arctan()
c0=(-RIF(2)/3).exp()/40
rows={'precision_bits':160,'backend':'Sage RealIntervalField / MPFI; independent exact rational checks separate',
 'epsilon':fmt(e),'delta':fmt(delta),'value_exponent_error_X1':fmt(E),
 'one_sided_derivative_exponent_error_global':fmt(d),'transform_value_error_u4_X1':fmt(u*E),
 'transform_one_sided_derivative_error_u4_X1':fmt(u*d+u*u*kappa*E),
 'exact_low_corner_value_x1':fmt(corner),'original_and_corner_right_slope_exponent':fmt(kappa),
 'Levy_c45_lower':fmt(c0),'reset_a_u1_lower':fmt((1-(-c0).exp())/3),
 'reset_a_u4_lower':fmt((1-(-4*c0).exp())/3),
 'critical_base_time_log1139over2':fmt(RIF(1139).log()/2),
 'base_s4_exact_beta':fmt((1-(-RIF(8)).exp())/(1+RIF(1139).sqrt()*(-RIF(4)).exp())**2),
 'automatic_promotions':0,'analytic_proof_required':True}
assert E.upper()<RIF('0.017').lower() and d.upper()<RIF('0.046').lower()
assert (u*d+u*u*kappa*E).upper()<RIF('0.55').lower()
(O/'outward-cusp-reset-checks-v1.json').write_text(json.dumps(rows,indent=2)+'\n')
print(json.dumps(rows,indent=2))
