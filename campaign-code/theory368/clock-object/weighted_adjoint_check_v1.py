"""Exact new weighted-divergence hostile on its declared Euclidean patch."""
from pathlib import Path
import json
import sympy as S
x,y,z=S.symbols('x y z',real=True)
mu=1+x*x
u=S.Matrix([1,0,0])
v=u/mu
div=lambda a:sum(S.diff(a[i],t) for i,t in enumerate((x,y,z)))
assert div(u)==0
assert S.expand(div(mu*u))==2*x
assert S.simplify(div(mu*v))==0
out=dict(schema='Theory368WeightedAdjointHostile-v1',status='PASS',
    automatic_promotions=0,mu=str(mu),original_velocity=list(map(str,u)),
    flat_divergence=str(div(u)),original_weighted_divergence=str(div(mu*u)),
    corrected_velocity=list(map(str,v)),corrected_weighted_divergence='0',
    domain='Euclidean open patch; actual periodic/compact support realization and guards in separate proof',
    forcing_prescribed=False,original_native_chain_map=False)
with (Path(__file__).resolve().parent/'weighted-adjoint-receipt-v1.json').open('x') as f:
    json.dump(out,f,indent=2,sort_keys=True);f.write('\n')
print('PASS exact flat-divergence hostile and density-corrected weighted transport')
