"""C49 cochain recovery, conditional inverse, CK and independent NPT functional."""
from sage.all import *
from pathlib import Path
import json,hashlib,importlib.util,copy,time
import mpmath as mp
import sympy as sy
D=Path(__file__).resolve().parent;ROOT=D.parents[2];pins={};beg=time.time();mp.mp.dps=60
def read(p):
    raw=(ROOT/p).read_bytes();pins[p]=hashlib.sha256(raw).hexdigest();return json.loads(raw)
def pin(p):pins[p]=hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
ribbon=read('campaign-code/theory424/root/ns-ribbon-homology-output-v2.json');loops=read('campaign-code/theory427/root/ns-phi-loop-coordinates-output-v1.json')
H=matrix(ZZ,98,324,{(i,j):v for i,j,v in ribbon['integral_basis_sparse']});d2=matrix(ZZ,324,36,{(i,j):v for i,j,v in ribbon['d2_sparse']});J=matrix(ZZ,ribbon['basis_intersection'])
crosscount=0
for comp in loops['components']:
    edge=matrix(ZZ,3,324)
    for crossing in comp['crossings']:
        crosscount+=1
        assert crossing['orientation'] in [-1,1] and len(crossing['sheets'])==18
        for sheet in crossing['sheets']:edge[sheet['component'],36*crossing['branch_index']+sheet['sheet']]+=crossing['orientation']
    assert edge==matrix(ZZ,comp['edge_pairings']) and edge*d2==0
    assert edge*H.transpose()*J.inverse()==matrix(ZZ,comp['coordinates'])
old=matrix(ZZ,read('campaign-code/theory425/root/ns-old-loop-coordinates-output-v1.json')['coordinates'])
hdeck=matrix(ZZ,next(g['matrix'] for g in ribbon['deck_generators'] if g['shift']==[1,0,0]))
assert old*hdeck==old
p='campaign-code/theory427/root/c49_expanded_observer_v1.py';pin(p);sp=importlib.util.spec_from_file_location('conditional',ROOT/p);svc=importlib.util.module_from_spec(sp);sp.loader.exec_module(svc)
req={'schema':'Theory427ExpandedObserverRequest-v1','receiver':svc.RECEIVER,'mode':'forward','coefficients':[2,-1,3,-4,5,0,7,-2]};f=svc.run(req)
inv={'schema':req['schema'],'receiver':req['receiver'],'mode':'inverse','elliptic_pushforward':f['result']['elliptic_pushforward'],'period_boxes':f['result']['period_boxes']};g=svc.run(inv)
assert g['result']['coefficients']==req['coefficients'] and not g['result']['existence_certified'] and g['status']=='UNIQUE-CONDITIONAL-CANDIDATE'
bad=copy.deepcopy(inv);bad['period_boxes'][0]=['0','0','0','0'];refused=False
try:svc.run(bad)
except ValueError:refused=True
assert refused
print('C49 all cochain recoveries and conditional changed inverse PASS',flush=True)
# Derive the unrestricted physical curl directly in components, independently
# of the author's matrix-Jacobian expression.
r,y=sy.symbols('r y',positive=True);psi=sy.Function('psi')(r,y)
vel=[sy.diff(psi,y)/r,-sy.diff(psi,r)/r];force=[0,r-1];res=[]
for i in range(2):
    res.append(r*(vel[0]*sy.diff(vel[i],r)+vel[1]*sy.diff(vel[i],y))-sy.diff(r*sy.diff(vel[i],r),r)-r*sy.diff(vel[i],y,2)-force[i])
curl=sy.expand(sy.diff(res[1],r)-sy.diff(res[0],y));top=sy.diff(psi,r,4);assert sy.diff(curl,top)==1
rhs=sy.expand(top-curl);phy=read('campaign-code/theory427/analytic/physical-ck-output-v1.json')
assert sy.simplify(rhs-sy.sympify(phy['normal_form_rhs'],locals={'r':r,'y':y,'psi':sy.Function('psi')}))==0
derivatives=rhs.atoms(sy.Derivative);assert all(sum(n for _,n in t.variable_count)<=4 and sum(n for v,n in t.variable_count if v==r)<4 for t in derivatives)
data=phy['new_CK_data'];r0=sy.Rational(data['r0']);p0=sy.sympify(data['psi_value'],locals={'y':y});given=phy['actual_initialized_pair']
speeds=[sy.simplify(sy.diff(p0,y).subs(y,sy.Rational(a['start'][1]))/r0) for a in given]
assert list(map(str,speeds))==data['distinct_actual_initial_horizontal_speeds'] and speeds[0]!=speeds[1]
print('Independent physical curl normal form and literal speeds PASS',flush=True)
# Load only the inherited425 initialization prefix, which is the necessary
# input state, not427 gradient or any427 author's functional implementation.
p='campaign-code/theory425/analytic/npt_full_gradient_v1.py';pin(p)
src=(ROOT/p).read_text().split('S=[A+B')[0];ns={'__file__':str(D/'inherited_state_context.py')};exec(compile(src,str(ROOT/p),'exec'),ns)
state=ns['state'];blocks=ns['blocks'];first=read('campaign-code/theory425/analytic/npt-full-gradient-output-v1.json');steps=read('campaign-code/theory426/analytic/npt-successive-output-v1.json')
def add(st,h,dr):return [[A+QQ(h)*matrix(AA,[[QQ(v) for v in row] for row in B]) for A,B in zip(rr,hr)] for rr,hr in zip(st,dr)]
state=add(state,first['step']['step'],first['rational_direction'])
for step in steps['rows']:state=add(state,step['step'],step['rational_direction'])
cur=read('campaign-code/theory427/analytic/npt-stationarity-output-v1.json');direc=[[matrix(AA,[[QQ(v) for v in row] for row in B]) for B in rr] for rr in cur['rational_direction']]
assert sum(A.trace() for rr in state for A in rr)==1 and sum(A.trace() for rr in direc for A in rr)==0
def mt(A):return mp.matrix([[mp.mpf(str(RealField(220)(x))) for x in row] for row in A.rows()])
ms=[[mt(A) for A in rr] for rr in state];mh=[[mt(A) for A in rr] for rr in direc]
def tr(A):return sum(A[i,i] for i in range(A.rows))
def diag(A):return mp.diag([A[i,i] for i in range(A.rows)])
def lm(A):
    if A.rows==1:return mp.matrix([[mp.log(A[0,0])]])
    mid=tr(A)/2;v=mp.sqrt(((A[0,0]-A[1,1])/2)**2+A[0,1]**2)
    return (mp.log(mid+v)+mp.log(mid-v))/2*mp.eye(2)+(mp.log(mid+v)-mp.log(mid-v))/(2*v)*(A-mid*mp.eye(2))
def objective(step):
    st=[[A+step*B for A,B in zip(rr,hr)] for rr,hr in zip(ms,mh)];entropy=mp.mpf(0);prod=mp.mpf(0)
    for r in range(2):
        pr=mp.mpf(2 if r==0 else 3)/5
        for k,A in enumerate(st[r]):
            tot=st[0][k]+st[1][k];la=lm(A);log_fixed=mp.log(27/pr)*mp.eye(A.rows);G=mp.mpf(17)/10*(A-diag(A))+A-pr*tot
            entropy+=tr(A*(la-mp.diag([mp.log(pr*tot[i,i]) for i in range(A.rows)])))
            prod+=tr(G*(la+log_fixed))
    return prod/entropy
base=objective(mp.mpf(0));der=mp.diff(objective,mp.mpf(0))
oldder=mp.mpf(cur['directional_derivative'].replace('?',''));assert abs(der-oldder)<mp.mpf('1e-45')
for h in [QQ(1)/10**14,-QQ(1)/10**14,QQ(1)/10**13]:
    arr=[[A+h*B for A,B in zip(rr,hr)] for rr,hr in zip(state,direc)];assert all(min(A.eigenvalues())>0 for rr in arr for A in rr)
    npts=[]
    for r in range(2):
        M=matrix(AA,3)
        for i in range(3):
            ix=10*i;k=next(j for j,(ids,_) in enumerate(blocks[r]) if ix in ids);M[i,i]=arr[r][k][blocks[r][k][0].index(ix),blocks[r][k][0].index(ix)]
        for k,(i,j) in enumerate([(0,1),(0,2),(1,2)]):M[i,j]=M[j,i]=arr[r][k][0,1]
        npts.append(M.det())
    assert min(npts)<0
    if h>0:assert objective(mp.mpf(str(h.n(220))))<base
print('Independent conditional NPT functional/directional derivative and feasibility PASS',flush=True)
out={'status':'PASS-BOUNDED-INDEPENDENT-RECONSTRUCTION','pins':pins,'C49':{'crossings_recovered':crosscount,'cochains_recovered':6,'actual_h_deck_fixes_old':True,'conditional_changed_inverse':True,'corrupted_period_refused':True,'sheet_transport_not_reexecuted':True},'physical':{'radial_top_coefficient':1,'fourth_order_CK_normal_form_equal':True,'distinct_literal_initial_speeds':list(map(str,speeds)),'common_time_endpoint_not_inferred':True},'NPT':{'inherited_state_prefix_reused':True,'independent_mpmath_conditional_functional':True,'quotient':str(base),'directional_derivative':str(der),'derivative_difference':str(abs(der-oldder)),'both_signs_exact_feasible':True,'full_gradient_other_components_argument':'The full block real algebra contains state, logarithm, reset/dephasing action and BKM image, so its Hilbert-Schmidt orthogonal offblock/imaginary directions pair tozero; one negative feasible derivative already rules out full stationarity.','independent_interval_gradient_not_claimed':True},'runtime_seconds':time.time()-beg,'automatic_promotions':0}
(D/'independent-remaining-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
