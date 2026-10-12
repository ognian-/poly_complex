"""Root reconstruction of two discoveries made during independent review."""
import json
from pathlib import Path
import sympy as S

t,r,q,n,g=S.symbols('t r q n g', positive=True)
def metric(t,r):
    return S.Matrix([[q,0,0],[0,r*r/q,-t*r*r/q],[0,-t*r*r/q,q+t*t*r*r/q]])
J=S.diag(n,n*n,n)
assert S.simplify(J.T*metric(n*t,r)*J-n*n*metric(t,n*r))==S.zeros(3)
# The volume is spatially constant, so divergence drift is zero. The
# coordinate change is linear: this symbol equality is also the full operator.
assert S.simplify(J*metric(t,n*r).inv()*J.T-n*n*metric(n*t,r).inv())==S.zeros(3)
ext=1+90*g+g*(g-1)/2
bound=3+g*(2*g-1)
gap=S.expand(bound-ext)
assert gap==(3*g*g-181*g+4)/2
assert all(gap.subs(g,k)<0 for k in range(1,61))
assert gap.subs(g,61)==63 and S.expand(gap.subs(g,g+1)-gap)==3*g-89
assert ext.subs(g,512)==176897 and bound.subs(g,512)==523779
d=dict(schema='Theory388RootCrossReview-v1',automatic_promotions=0,
 finite_cover_metric_and_full_operator_identity=True,
 finite_cover_domain='integer n>=1, real r>0, forward time s>=0',
 metric_identity='delta_n^* g_r(s)=n^2 g_(nr)(s/n^2)',
 heat_identity='F(tau,x)=f(n^2 tau,delta_n x)',
 K3_Ext_bound_gap=str(gap),numerical_bound_holds_exactly_for_positive_integer_g_ge=61,
 K3_g512_Ext=176897,K3_g512_bound=523779,
 source_prescribed_algebraic_Mukai_component_still_missing=True,
 original_Work2_Psi_adapter_supplied=False)
p=Path(__file__).with_name('cross-review-v1.json')
b=json.dumps(d,indent=2,sort_keys=True)+'\n'
if p.exists(): assert p.read_text()==b
else:p.write_text(b)
print(json.dumps(d))
