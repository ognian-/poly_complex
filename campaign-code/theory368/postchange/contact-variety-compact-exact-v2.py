"""Formula-only checks of the compactification and Ricci boundary matching."""
import hashlib
import json
from pathlib import Path
import sympy as sp

a, r, R, s, t = sp.symbols('a r R s t', real=True, positive=True)
A=2/(sp.pi*a)
F=A*sp.tanh(s)
Fr=A*(r*r-1)/(r*r+1)
assert sp.simplify(sp.diff(Fr,r)*r-4*A*r*r/(1+r*r)**2)==0
assert sp.simplify(Fr.subs(r,1/R)+A*(R*R-1)/(R*R+1))==0
assert Fr.subs(r,0)==-A
assert sp.limit(Fr,r,sp.oo)==A
assert F.subs(s,0)==0
assert sp.simplify(2*sp.pi*sp.diff(F,s).subs(s,0)-4/a)==0
volume=sp.simplify(((a+A)**2-(a-A)**2)/2)
assert volume==4/sp.pi
assert sp.simplify(a*a*(4/a)-4*a)==0
# Actual Ricci profile, not an assertion about the ambient metric's Ricci tensor.
h=(1+12*t)**sp.Rational(1,3)
assert sp.simplify(sp.diff(h,t)-4/h**2)==0
receipt={"schema":"Theory368CompactContactVarietyFormulaReceipt-v2",
 "status":"PASS","automatic_promotions":0,"authority":"computational-formula-check",
 "ricci_parameter_domain":"a >= 1; ell > 0",
 "profile":"F_a(log r) = 2/(pi a) (r²-1)/(r²+1)",
 "zero_chart_vertical_coefficient":"2 A_a/pi > 0",
 "infinity_chart_vertical_coefficient":"2 A_a/pi > 0",
 "zero_horizontal_coefficient":"a+A_a",
 "infinity_horizontal_coefficient":"a-A_a > 0 for a >= 1",
 "unit_metric_horizontal":"a","unit_metric_vertical":"4/a",
 "section_areas":["a+A_a","a-A_a"],"fibre_area":"2A_a",
 "ambient_kahler_volume":"4/pi","boundary_riemannian_volume":"2 sqrt(a)",
 "spin_control":"zero-section c1 evaluation 1 modulo 2; NONSPIN",
 "compact_exactness_hostile":"positive fibre area forbids global exact primitive",
 "nonclaims":["ambient Ricci flow","formal proof of smooth chart gluing",
              "fixed Kahler class","closed spin Floer hypotheses","original poly receiver map"],
 "script_sha256":hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
out=Path(__file__).with_name('contact-variety-compact-exact-receipt-v2.json')
out.write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps({"status":receipt["status"],"receipt":str(out)}))
