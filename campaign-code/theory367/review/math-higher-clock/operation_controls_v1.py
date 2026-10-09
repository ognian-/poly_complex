"""Fresh enriched-fibre, derivative, flat and adjoint controls."""
from pathlib import Path
import json,sympy as S
OUT=Path(__file__).resolve().parent
X,L,A,W,I=S.symbols('X L A W I');relation=L-W*I
derivations={X:S.Integer(1),L:1/X,A:A*(L+1),W:1/(X*I*(1+W)),I:1/(X*(1+W))}
def derive(f):return sum(S.diff(f,v)*d for v,d in derivations.items())
def reduce(f):return S.cancel(f.subs(L,W*I))
polys=[relation*(X**5+W**7*I**4*A**2),(A+X*L-W)**3-(A+X*W*I-W)**3]
assert all(reduce(p)==0 and reduce(derive(p))==0 for p in polys)
assert reduce(derive(relation))==0
operand=(A**3+L**4*X)/(I**2*(1+W)**3)
assert reduce(derive(operand))==S.cancel(derive(reduce(operand)).subs(L,W*I))
x=S.symbols('x',real=True);rho=S.exp(-S.cos(x))
assert S.simplify(S.diff(rho,x,2)-S.diff(S.sin(x)*rho,x))==0
# The flat derivative control is exact: e^16 > 16^4/4! > 256.
assert S.Rational(16)**4/S.factorial(4)>256
out=dict(schema='Theory367IndependentOperationControls-v1',automatic_promotions=0,
 changed_fibre_zero_polynomials=list(map(str,polys)),differential_ideal_checked=True,
 changed_rational_operand=str(operand),derivative=str(S.factor(reduce(derive(operand)))),
 intrinsic_denominator_guard='x>1,I>1,W>0; arbitrary rational denominator separately nonzero',
 flat_derivative_bound='max on |x|<1/4 is128exp(-16)<1/2 by exact positive exponential-series term',
 smooth_equality_reduction_scope='full supplied computable C-infinity local germs, not finite EML terms',
 circle_adjoint_density='exp(-cosx)',stationary_adjoint_equation_checked=True,
 printed_parabolic_norm_indices=[(i,j) for i in range(1,3) for j in range(1,2) if 2*i+j<=1],
 all_degree_fibre_proof='Independent nested-growth argument in advisory-proof-v1.md; finite symbolic checks are controls only')
assert not out['printed_parabolic_norm_indices']
(OUT/'operation-controls-receipt-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
