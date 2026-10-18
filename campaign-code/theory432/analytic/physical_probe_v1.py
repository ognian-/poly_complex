import sympy as S,ast,json
from pathlib import Path
r,y=S.symbols('r y',positive=True);p=Path('campaign-code/theory424/analytic/physical_gaussian_jet_v1.py');node=next(n for n in ast.parse(p.read_text()).body if isinstance(n,ast.FunctionDef)and n.name=='curl');ns=dict(S=S,r=r,y=y);exec(compile(ast.Module(body=[node],type_ignores=[]),str(p),'exec'),ns)
A=S.Function('A')(r);B=S.Function('B')(r);C=S.Function('C')(r);q=S.Poly(ns['curl'](A*y*y+B*y+C),y)
out={str(k[0]):str(S.factor(v))for k,v in q.terms()};Path(__file__).with_name('physical-prospective-symbolic-v1.json').write_text(json.dumps(out,indent=2)+'\n')
for k,v in out.items():print(k,v)
