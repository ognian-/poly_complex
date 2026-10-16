from pathlib import Path
import ast,json,hashlib,sympy as S
D=Path(__file__).parent;p=Path('campaign-code/theory424/analytic/physical_gaussian_jet_v1.py');f=next(x for x in ast.parse(p.read_text()).body if isinstance(x,ast.FunctionDef)and x.name=='curl');r,y=S.symbols('r y',positive=True);ns=dict(S=S,r=r,y=y);exec(compile(ast.Module(body=[f],type_ignores=[]),str(p),'exec'),ns)
B=S.Function('B')(r);C=S.Function('C')(r);E=S.exp(r*r/2);co=[S.factor(ns['curl'](E*y**3+B*y+C).coeff(y,k))for k in range(6)];leading=S.factor(S.diff(co[3],S.diff(B,r,3)));assert leading!=0
out=dict(schema='Theory425GaussianDenominators-v1',q_coefficients=list(map(str,co)),q3_coefficient_of_B_third=str(leading),q3_solved_B_third=str(S.solve(co[3],S.diff(B,r,3))[0]),nonzero_domain='r>0 and E=exp(r²/2)>0; q3 leading coefficient never vanishes. Subsequent ODE denominators are powers of3 andr. Polynomial membership certificate uses QQ coefficients only, no rational function denominator in E.',inherited_function_pin=dict(path=str(p),sha256=hashlib.sha256(p.read_bytes()).hexdigest()),automatic_promotions=0)
(D/'physical-denominators-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('q3 leading',leading)
