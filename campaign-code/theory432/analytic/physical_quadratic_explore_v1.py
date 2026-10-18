import sympy as S,json
from pathlib import Path
r,y=S.symbols('r y',positive=True);A=S.Function('A')(r);B=S.Function('B')(r);C=S.Function('C')(r)
raw=json.load(open(Path(__file__).with_name('physical-prospective-symbolic-v1.json')));co={int(k):S.sympify(v,locals=dict(r=r,y=y,A=S.Function('A'),B=S.Function('B'),C=S.Function('C')))for k,v in raw.items()}
a,m=S.symbols('a m',nonzero=True)
for n in range(-2,7):
 sub={A:a*r**n};res=S.factor(co[3].subs(sub).doit());print('power',n,res)
 if res==0:
  qs=[S.factor(co[k].subs(sub).doit())for k in [2,1,0]];print('LOWER',qs)
