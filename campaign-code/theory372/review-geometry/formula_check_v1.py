"""Independent local differential and arithmetic formula checks."""
import json,pathlib
from sage.all import QQ, PolynomialRing, NumberField
import sympy as s
R=pathlib.Path(__file__).parent; P=R.parent/'geometry'; checks=[]
rec=json.loads((P/'cubic-exact-cotangent-Kahler-graph-v1.json').read_text())
t,y,u,v=s.symbols('t y u v',real=True); d=1+3*t*y*y
# Differentiate x=y+t*y³, rather than taking the published Jacobian as input.
dx_dy=s.diff(y+t*y**3,y); dy_dx=1/dx_dy; dy_dt=-s.diff(y+t*y**3,t)/dx_dy
D=s.Matrix([[dy_dx,0],[s.diff(d*u,y)*dy_dx,d]])
omega=s.Matrix([[0,1],[-1,0]]); standard=s.Matrix([[0,-1],[1,0]])
metric=D.T*D; complex_structure=D.inv()*standard*D
assert s.simplify(D.T*omega*D)==omega
assert s.simplify(metric.det())==1
assert s.simplify(omega*complex_structure-metric)==s.zeros(2)
assert s.simplify(complex_structure**2+s.eye(2))==s.zeros(2)
assert (D*standard-standard*D).subs({t:1,y:1,u:0})==s.Matrix([[0,s.Rational(15,4)],[s.Rational(15,4),0]])
H=-v*y**3/d
vdot=s.simplify((s.diff(d,t)+s.diff(d,y)*dy_dt)*v/d)
assert s.simplify(s.diff(H,v)-dy_dt)==0 and s.simplify(-s.diff(H,y)-vdot)==0
checks.append(dict(name='Exact cotangent differential/Kahler/Hamiltonian formulas',status='PASS',t_domain='[0,1]',original_standard_complex_preserved=False,compactness_or_Floer_functor=False))

surface=json.loads((P/'CM15-principal3-surface-and-both-switch-inputs-v1.json').read_text())
U=PolynomialRing(QQ,'T'); T=U.gen(); f=T**4-T**3-4*T**2+4*T+1
assert f.is_irreducible()
st_var=s.Symbol('T'); st=[U([QQ(str(a)) for a in reversed(s.Poly(p,st_var).all_coeffs())]) for p in s.sturm(st_var**4-st_var**3-4*st_var**2+4*st_var+1,st_var)]
def changes(x):
 signs=[1 if p(x)>0 else -1 for p in st if p(x)];return sum(a!=b for a,b in zip(signs,signs[1:]))
intervals=[tuple(map(QQ,q)) for q in surface['real_embedding_intervals']]
assert all(changes(a)-changes(b)==1 for a,b in intervals)
F=NumberField(f,'t'); z=F.gen(); coeff={x['label']:F(U([QQ(c) for c in x['coefficient_vector']])) for x in surface['theta_line_coefficients']}
for x in surface['theta_line_coefficients']:
 poly=U([QQ(c) for c in x['coefficient_vector']]);expected=list(reversed(x['exact_embedding_signs']))
 assert [1 if poly((a+b)/2)>0 else -1 for a,b in intervals]==expected
for x in surface['exceptional_switches']:
 labels=x['normalized_holomorphic_source_labels']; ratio=coeff[labels[0]]*coeff[labels[1]]/(coeff[labels[2]]*coeff[labels[3]])
 expected=(z+1)**2 if labels==[1,6,5,2] else ((z+1)*(2*z-1))**2
 assert ratio==expected
assert [1 if 3-2*((a+b)/2)>0 else -1 for a,b in intervals]==[1,1,1,-1]
checks.append(dict(name='CM15 real roots/Hermitian signatures and two exact determinant norm ratios',status='PASS',rational_pair_isometry_matrix=False,same_surface_maps=False,period=False))
out=dict(schema='Theory372FreshGeometryFormulaReconstruction-v1',status='PASS-BOUNDED',checks=checks,automatic_promotions=0)
(R/'formula-reconstruction-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out))
