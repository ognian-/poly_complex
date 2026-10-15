"""A second integral for the actual selected inverse first moment."""
from sage.all import *
from pathlib import Path
import importlib.util,json
D=Path(__file__).resolve().parent
s=importlib.util.spec_from_file_location('clock412',D.parents[1]/'theory412/analytic/regularized_normalizer_v1.py');clock=importlib.util.module_from_spec(s);s.loader.exec_module(clock)
C,R=clock.C,clock.R;u=QQ(5);eps=QQ(1)/2**30
def f(x,analytic):
    if analytic and not x.real()>0:return C(NaN)
    return (-u*clock.psi(x,analytic)).exp()
edges=[eps]+[QQ(2)**k for k in range(-29,1)]
I=sum((C.integral(f,a,b,abs_tol=QQ(1)/10**25,rel_tol=QQ(1)/10**20,eval_limit=100000) for a,b in zip(edges,edges[1:])),C(0)).real()+R(eps/2,eps/2)
A=1-(-u*clock.psi(C(1))).exp().real();value=I/A
old=json.load(open(D/'selected-negative-mellin-output-v1.json'))['checks'][1];lo,hi=map(QQ,old['value_interval'])
assert value.lower()<=hi and value.upper()>=lo
out={'schema':'Theory415IndependentSelectedMellinControl-v1','status':'PASS','u':'5','a':'1','q':'1','identity':'Integral_0^infinity(L(t)-L(t+1))dt=integral_0^1 L(t)dt, by positivity and telescoping; L(t) tends to zero.','value_interval':[str(QQ(value.lower())),str(QQ(value.upper()))],'overlaps_positive_difference_receipt':True,'independence':'Different positive integral and tail estimate, sharing the exact original Psi evaluator and Arb arithmetic.','automatic_promotions':0}
(D/'independent-mellin-control-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS independent selected inverse moment integral')
