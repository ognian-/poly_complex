#!/usr/bin/env python3
"""Independent bounded successor checks; no Kummer identification."""
import hashlib
import json
from pathlib import Path
import sympy as s
from sympy.matrices.normalforms import smith_normal_form

R = Path(__file__).resolve().parents[3]
a, r, x, y, u, X, v = s.symbols('a r x y u X v')
f = y**2 - x**3 + r**4*(r-1)**2*(r-a**2)**2
transform = {r:a**2/r, x:a**4*x/r**4, y:-a**6*y/r**6}
assert all(s.cancel(t.subs(transform, simultaneous=True)-z)==0
           for z,t in transform.items())
assert s.cancel(f.subs(transform, simultaneous=True)-a**12/r**12*f)==0
form_factor = s.det(s.Matrix([[s.diff(transform[r],r),s.diff(transform[r],x)],
                              [s.diff(transform[x],r),s.diff(transform[x],x)]]))*y/transform[y]
assert s.cancel(form_factor)==1
U=r+a**2/r; V=(r-a**2/r)*y/r**3; XX=x/r**2
assert all(s.cancel(t.subs(transform,simultaneous=True)-t)==0 for t in (U,V,XX))
# Direct rational identity, without reducing the author's output.
assert s.cancel(V**2-(U**2-4*a**2)*(XX**3-(U-1-a**2)**2)
                -(r-a**2/r)**2/r**6*f)==0
assert s.cancel(XX*r**2-x)==0
assert s.cancel(V*r**3/(r-a**2/r)-y)==0
assert s.cancel(r*r-U*r+a*a)==0
fixed=[]
for rr in (a,-a):
    c=s.factor((r**4*(r-1)**2*(r-a*a)**2).subs(r,rr))
    disc=s.factor(s.discriminant(x**3-c,x))
    assert s.factor(disc+27*c*c)==0
    fixed.append(dict(base=str(rr), cubic_constant=str(c), discriminant=str(disc)))
# The proposed next model is checked only as a rational-function identity.
d=u*u-4*a*a
assert s.expand((d*v)**2-(d*X)**3+d**3*(u-1-a*a)**2
                -d*d*(v*v-d*(X**3-(u-1-a*a)**2)))==0

M=s.Matrix([[-8,-8],[8,-8]])
assert M.det()==128
assert sorted(abs(int(t)) for t in smith_normal_form(M,domain=s.ZZ).diagonal())==[8,16]
assert M.inv()==s.Matrix([[-s.Rational(1,16),s.Rational(1,16)],
                          [-s.Rational(1,16),-s.Rational(1,16)]])
sheets=[s.Matrix(t) for t in [(-8,8),(-8,-8),(8,-8),(8,8)]]
assert sum(sheets,s.zeros(2,1))==s.zeros(2,1)
for target in (s.Matrix([1,0]),s.Matrix([0,1])):
    assert s.ilcm(*(z.q for z in M.inv()*target))==16

def pin(name):
    p=R/name;b=p.read_bytes()
    return dict(path=name,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
out=dict(schema='Theory437IndependentSuccessorReviewChecks-v1',status='PASS',
 inputs=[pin('campaign-code/theory437/k3-successor/involution-derivation-v1.md'),
         pin('campaign-code/theory437/k3-successor/check_involution_v1.py'),
         pin('campaign-code/theory437/k3-successor/symbolic-receipt-v1.json'),
         pin('campaign-code/theory437/root/curved/successor-probe-v1.json')],
 k3=dict(order=2,equation_identity=True,two_form_factor=1,invariant_field_identity=True,
         quadratic_recovery=True,fixed_fibre_data=fixed,
         fixed_point_count_written_argument=8,new_Weierstrass_identity=True),
 moving=dict(determinant=128,smith=[8,16],basis_pair_denominator=16,sheet_sum=[0,0]),
 authority='Independent exact identities plus separately stated geometric arguments; advisory review only.',
 non_claims=['No Kummer identification or Shioda-Inose marking of this exact quotient.',
             'No integral Betti interpretation of the moving coordinate index128.',
             'No arithmetic Galois interpretation of the unweighted four-sheet sum.'],
 automatic_promotions=0)
print(json.dumps(out,indent=2,ensure_ascii=False))
