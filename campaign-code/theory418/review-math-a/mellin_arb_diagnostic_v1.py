from sage.all import *
from pathlib import Path
import importlib.util,json
sp=importlib.util.spec_from_file_location('clock','campaign-code/theory412/analytic/regularized_normalizer_v1.py');clock=importlib.util.module_from_spec(sp);sp.loader.exec_module(clock)
R,C=clock.R,clock.C;u=QQ(6);a=QQ(1);b=QQ(1)/2;q=a+b
row=json.loads(Path('campaign-code/theory418/analytic/noninteger-mellin-output-v1.json').read_text())['cases'][2];T=QQ(row['tail_cutoff']);eps=QQ(1)/10**20
opt=dict(abs_tol=QQ(1)/10**23,rel_tol=QQ(1)/10**21,eval_limit=100000,depth_limit=70)
def low(t,analytic):
 r=t.exp();return (q*t-u*clock.psi(r,analytic)).exp()/R(q).gamma()
def high(t,analytic):
 r=t.exp();h=(r**b-(r-1)**b)/b
 return r*h*(-u*clock.psi(r,analytic)).exp()/(R(a).gamma()*R(b).gamma())
def guarded(t,analytic):
 r=t.exp()
 if analytic and not(r-1).real()>0:return C(NaN)
 h=((b*r.log(analytic=analytic)).exp()-(b*(r-1).log(analytic=analytic)).exp())/b
 return r*h*(-u*clock.psi(r,analytic)).exp()/(R(a).gamma()*R(b).gamma())
def stable(t,analytic):
 r=t.exp()
 if analytic and not(r-1).real()>0:return C(NaN)
 h=2/(r.sqrt()+(r-1).sqrt())
 return r*h*(-u*clock.psi(r,analytic)).exp()/(R(a).gamma()*R(b).gamma())
print('T',T,flush=True)
print('low',C.integral(low,R(eps).log(),0,**opt),flush=True)
for name,fun in [('original',high),('guarded',guarded),('stable',stable)]:
 print(name,C.integral(fun,R(1+eps).log(),R(T).log(),**opt),flush=True)
