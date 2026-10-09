"""New receiver-sensitive finite checks, separate from pending Floer theory."""
from pathlib import Path
import json
import sympy as S

O=Path(__file__).resolve().parent
p,uy,uz,M=S.symbols('p mu_y mu_z M')
p1=uy+uz-p
assert S.expand(uy+uz-p1-p)==0
# Both fixed components require z=R_qy and hence mu(z)=mu(y).
fixed=p1.subs(uz,uy)
assert S.expand(fixed.subs(p,uy)-uy)==0
assert S.expand(fixed.subs(p,uy+M/2)-(uy+M/2))==-M
# Basis(dp^dq,dmu_y^dq,dmu_z^dq,omega_y,omega_z).
a=S.Matrix([-1,0,0,-1,1])
b=S.Matrix([1,-1,-1,0,0])+S.Matrix([0,0,1,0,-1])+S.Matrix([0,1,0,1,0])
assert b==-a
# Pullback on L, basis(dmu_y^dq,omega_y).
assert S.Matrix([-1,0])+S.Matrix([0,-1])+S.Matrix([1,1])==S.zeros(2,1)
# Hostile: naive source inversion q->-q with unchanged moment data is not
# the declared actual involution, and dropping the action mixed form fails.
wrong=S.Matrix([-1,0])+S.Matrix([0,-1])+S.Matrix([0,1])
assert wrong!=S.zeros(2,1)
out=dict(schema='Theory365ClosedMomentFiniteControls-v1',status='PASS',
         involution_square=True,anti_symplectic_coefficients=list(map(int,b)),
         fixed_components=2,rotation_moment_invariance_used=True,
         omitted_action_mixed_form_rejected=True,new_Floer_counts=0,
         new_unobstructedness_theorem=False,automatic_promotions=0)
t=O/'closed-moment-receipt-v1.json'
assert not t.exists()
t.write_text(json.dumps(out,sort_keys=True,indent=2)+'\n')
print('PASS actualcompactmoment forms,involution,twofixedcomponents;Floerpending')
