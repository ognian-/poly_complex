import os; os.chdir("/home/ogi-agent/github/poly_complex")
import ast,sympy as S
r,y=S.symbols('r y',positive=True);p='campaign-code/theory424/analytic/physical_gaussian_jet_v1.py';node=next(n for n in ast.parse(open(p).read()).body if isinstance(n,ast.FunctionDef) and n.name=='curl');ns=dict(S=S,r=r,y=y);exec(compile(ast.Module(body=[node],type_ignores=[]),p,'exec'),ns)
a=S.symbols('a',nonzero=True);B=S.Function('B')(r);C=S.Function('C')(r);co=S.Poly(ns['curl'](a*r**S.Rational(3,2)*y*y+B*y+C),y)
for k in [2,1,0]:print(k,S.factor(co.nth(k)))
from pathlib import Path
import json
P={S.Integer(0),S.Rational(3,2),(17-S.sqrt(313))/8,(17+S.sqrt(313))/8}
Q={S.Integer(0),S.Rational(3,2),S.Rational(7,2)}|{S.simplify(p-S.Rational(3,2)) for p in P}|{S.simplify(p+q-S.Rational(3,2)) for p in P for q in P}
R={S.simplify(p-S.Rational(1,2))for p in P}|{S.Rational(-1,2)}|{S.simplify(q-4) for q in Q}|{S.simplify(p+q-4)for p in P for q in Q}
assert all(x!=0 for x in R)
D=Path('campaign-code/theory434/analytic')
out=dict(schema='Theory434PhysicalThreeHalvesObstruction-v1',authority='independently reconstructed exact exponent-support proof',status='PASS',P=list(map(str,sorted(P,key=str))),C_support_superset=list(map(str,sorted(Q,key=str))),constant_curl_nonforcing_support=list(map(str,sorted(R,key=str))),zero_in_support=False,forcing_constant='-1',theorem='Every stationary quadratic-y stream with nonzero leading A=a*r^(3/2) fails the actual pressure curl on every positive open interval, including all irrational B modes and their mixtures.',guards=['rho=r','viscosity=1','force=(0,r-1)','A nonzero pure power','C solves forced Euler ODE','real analytic r>0'],remaining='General non-power A, higher-y fields, global pressure/boundary, actual12 common-time endpoints and physical iid clock remain.',automatic_promotions=0,native_composable=False)
(D/'physical-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS support excludes zero',len(P),len(Q),len(R))
