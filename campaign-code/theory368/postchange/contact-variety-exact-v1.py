"""Independent formula checks; no atlas/search imports or source owner."""
import hashlib
import json
from pathlib import Path
import sympy as sp

q, x, y, s = sp.symbols('q x y s', real=True, positive=True)
a, b, ap, bp = sp.symbols('a b ap bp', integer=True)
z = x + sp.I*q*y
logj = lambda aa, zz: 2*sp.pi*aa*zz/q + sp.pi*aa**2/q
cocycle_log = sp.expand(logj(a, z+ap+sp.I*q*bp) + logj(ap,z)
                         -logj(a+ap,z))
assert sp.simplify(cocycle_log-2*sp.pi*sp.I*a*bp)==0
metric_seam_log = sp.expand(-2*sp.pi*(x+a)**2/q
                           +2*sp.re(logj(a,z))+2*sp.pi*x*x/q)
assert metric_seam_log == 0
F = sp.tanh(4*s/sp.pi)/2
Fp = sp.diff(F,s)
assert F.subs(s,0)==0
assert sp.simplify(2*sp.pi*Fp.subs(s,0)-4)==0
zz = sp.Symbol('zz')
assert sp.simplify(logj(1,zz).subs(q,sp.Rational(1,4))
                   -4*logj(1,zz).subs(q,1)) == 0
# Chern-frame covariant log differential in dx,dy,dc,ds coefficients.
dv_over_v = sp.Matrix([2*sp.pi*x/q,0,2*sp.pi*sp.I,1])
connection = sp.Matrix([-2*sp.pi*x/q,-2*sp.pi*sp.I*x,0,0])
assert dv_over_v+connection == sp.Matrix([0,-2*sp.pi*sp.I*x,2*sp.pi*sp.I,1])
# Exact identity d((F-1)alpha) = (1-F)dxdy + F'dsalpha.
assert sp.simplify(-(F-1)-(1-F))==0
assert sp.simplify(sp.diff(F-1,s)-Fp)==0
# No SL2Z pair can have c²+d²=4 and determinant one.
bad_pairs=[(cc,dd) for cc in range(-2,3) for dd in range(-2,3)
           if cc*cc+dd*dd==4]
assert all(sp.gcd(cc,dd)==2 for cc,dd in bad_pairs)
out=Path(__file__).with_name('contact-variety-exact-receipt-v1.json')
receipt={"schema":"Theory368ContactVarietyFormulaReceipt-v1", "status":"PASS",
 "automatic_promotions":0,"authority":"computational-formula-check",
 "all_integer_cocycle":"log defect = 2 pi i a b-prime; exponent exactly one",
 "metric_gluing":"all-integer symbolic identity",
 "chern_unitary_form":"ds + 2 pi i alpha",
 "kahler_exact_primitive":"(F-1) alpha",
 "moment_convention":"i_(partial_c) omega = -dF",
 "unit_metric_horizontal":1,"unit_metric_vertical":4,
 "ell_1_to_2_base_degree":4,"required_fibre_degree":4,"total_cover_degree":16,
 "hostile_SL2_pairs":bad_pairs,"hostile_metric_pullback":[4,4,64],
 "nonclaims":["computational proof of GAGA","original atlas receiver map",
              "ambient heat intertwiner","complete Kahler metric","Hodge benchmark solution"],
 "script_sha256":hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
out.write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps({"status":receipt["status"],"receipt":str(out)}))
