"""Positive-integral selected negative moments on the original clock."""
from sage.all import *
from pathlib import Path
import importlib.util,json
D=Path(__file__).resolve().parent
s=importlib.util.spec_from_file_location('clock412',D.parents[1]/'theory412/analytic/regularized_normalizer_v1.py');clock=importlib.util.module_from_spec(s);s.loader.exec_module(clock)
R=clock.R;C=clock.C
def evaluate(u,q,T=QQ(256)):
    alpha=u/2
    if not u>0 or not 0<q<alpha+1:raise ValueError('positive q below alpha+1 required for this actual selected moment')
    eps=QQ(1)/2**24;K=R(QQ(3)/4)**(-alpha)*(-u*R.euler_constant()).exp()
    A=1-(-u*clock.psi(C(1))).exp().real();assert A>0
    calls=[0]
    def f(x,analytic):
        calls[0]+=1;t=x*x
        if analytic and not t.real()>0:return C(NaN)
        return 2*x**(2*q-1)*((-u*clock.psi(t,analytic)).exp()-(-u*clock.psi(t+1,analytic)).exp())
    edges=[eps]+[QQ(2)**k for k in range(-23,5)]
    if edges[-1]!=T.sqrt():raise ValueError('this receipt uses T=256')
    integral=sum((C.integral(f,a,b,abs_tol=QQ(1)/10**25,rel_tol=QQ(1)/10**20,eval_limit=100000,depth_limit=60) for a,b in zip(edges,edges[1:])),C(0)).real()
    small=R(eps)**(2*q)/q;large=alpha*K/(alpha+1-q)*R(T)**(q-alpha-1)
    result=(integral+R(small/2,small.upper()/2)+R(large/2,large.upper()/2))/(R(q).gamma()*A)
    assert result.is_finite() and result.lower()>0
    return {'u':str(u),'selected_shape':'1','negative_moment_q':str(q),'value_interval':[str(QQ(result.lower())),str(QQ(result.upper()))],'value_display':str(result),'near_zero_omission_bound':str(small),'large_t_omission_bound':str(large),'cutoffs':[str(eps**2),str(T)],'quadrature_calls':calls[0]}
rows=[evaluate(QQ(5),q) for q in [QQ(1)/2,QQ(1),QQ(3)/2]]
try:evaluate(QQ(1),QQ(3)/2)
except ValueError: hostile=True
else: hostile=False
assert hostile
out={'schema':'Theory415ActualSelectedNegativeMellin-v1','status':'PASS','checks':rows,'formula':'For a=1, E_selected[Z^(-q)] = (Gamma(q) A_1)^(-1) integral_0^infinity t^(q-1)(L_u(t)-L_u(t+1)) dt, 0<q<alpha+1.','tail_proof':'Psi prime(t)<=1/(2t), L_u(t)<=K t^(-alpha), so the positive difference is at most alpha K t^(-alpha-1). The omitted tail is alpha K T^(q-alpha-1)/(alpha+1-q). The initial interval is bounded by epsilon^q/q.','hostile_boundary_rejected':True,'remaining':'General selected shape, complex Mellin evaluation, arbitrary precision/budget and native analytic composition remain. The pre-existing sharp strip and finite Fox-H obstruction are completed inputs, not re-proved here.','automatic_promotions':0,'native_composable':False}
(D/'selected-negative-mellin-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS three actual selected negative Mellin moments with positive tail controls')
