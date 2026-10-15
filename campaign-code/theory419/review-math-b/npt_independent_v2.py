"""Independent entropy/production and directional derivative on the exact current state."""
from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent
# Only use producer code to reconstruct its exact marked state from original algebraic
# inputs and the retained rational update directions. No producer output is written.
src=Path('campaign-code/theory419/analytic/normalized_npt_gradient_v1.py').read_text()
ns={'__file__':str(D/'npt_independent_v1.py')}
exec(src[:src.index('code=src[src.index')],ns)
state=ns['state'];blocks=ns['blocks']
for step in json.load(open('campaign-code/theory419/analytic/normalized-npt-gradient-output-v1.json'))['steps']:
    h=QQ(step['step']);directions=step['rational_direction']
    state=[[A+h*matrix(AA,[[QQ(x) for x in row] for row in B]) for A,B in zip(aa,bb)] for aa,bb in zip(state,directions)]
R=RealBallField(240);p=[QQ(2)/5,QQ(3)/5];lam=QQ(17)/10
assert sum(A.trace() for aa in state for A in aa)==1
def diag(A):return diagonal_matrix(A.base_ring(),A.diagonal())
def eigenpieces(A):
    A=A.change_ring(R);n=A.nrows()
    if n==1:return [(A[0,0],identity_matrix(R,1))]
    discr=((A[0,0]-A[1,1])**2+4*A[0,1]*A[1,0]).sqrt()
    lp=(A.trace()+discr)/2;lm=(A.trace()-discr)/2;eye=identity_matrix(R,2)
    return [(lp,(A-lm*eye)/discr),(lm,(lp*eye-A)/discr)]
def log(A):
    return sum((v.log()*P for v,P in eigenpieces(A)),zero_matrix(R,A.nrows()))
def dlog(A,H):
    ev=eigenpieces(A);ans=zero_matrix(R,A.nrows())
    for i,(a,P) in enumerate(ev):
        for j,(b,Q) in enumerate(ev):
            c=1/a if i==j else (a.log()-b.log())/(a-b)
            ans+=c*P*H.change_ring(R)*Q
    return ans
def evaluate(st,ds=None):
    marg=[A+B for A,B in zip(st[0],st[1])];E=R(0);P=R(0);floor=R(0);dE=R(0);dP=R(0)
    for r in range(2):
        for k,A in enumerate(st[r]):
            L=log(A);lr=L+(R(27)/p[r]).log()*identity_matrix(R,A.nrows())
            G=lam*(A-diag(A))+A-p[r]*marg[k]
            E+=(A.change_ring(R)*lr).trace();P+=(G.change_ring(R)*lr).trace()
            if ds is not None:
                H=ds[r][k];dG=lam*(H-diag(H))+H-p[r]*(ds[0][k]+ds[1][k])
                ls=diagonal_matrix(R,[R(p[r]*z).log() for z in marg[k].diagonal()])
                dE+=(H.change_ring(R)*(L-ls)).trace()
                dP+=(dG.change_ring(R)*lr+G.change_ring(R)*dlog(A,H)).trace()
    for M in marg:
        floor+=sum(R(x)*(27*R(x)).log() for x in M.diagonal())
    return E-floor,P,floor,dE,dP
E,P,floor,_,_=evaluate(state)
assert floor.lower()>0 and E.lower()>0
pub=json.load(open('campaign-code/theory419/analytic/conditional-npt-gradient-output-v1.json'))['step']
dirs=[[matrix(AA,[[QQ(x) for x in row] for row in B]) for B in row] for row in pub['rational_direction']]
E,P,floor,dE,dP=evaluate(state,dirs);dq=(E*dP-P*dE)/(E*E)
assert dq.upper()<0 and dq.overlaps(R(RealIntervalField(240)(pub['full1457_derivative'])))
h=QQ(pub['step']);changed=[[A+h*B for A,B in zip(ar,br)] for ar,br in zip(state,dirs)]
assert sum(A.trace() for ar in changed for A in ar)==1
assert all(A.det()>0 and A.trace()>0 for ar in changed for A in ar)
ec,pc,fc,_,_=evaluate(changed)
assert (P/E-pc/ec).lower()>0 and (pc/ec).overlaps(R(RealIntervalField(240)(pub['new_conditional_quotient'])))
pt=[]
for r in range(2):
    C=matrix(AA,3)
    for i in range(3):
        label=10*i;k=next(k for k,(ids,_) in enumerate(blocks[r]) if label in ids);j=blocks[r][k][0].index(label);C[i,i]=changed[r][k][j,j]
    for k,(i,j) in enumerate([(0,1),(0,2),(1,2)]):C[i,j]=C[j,i]=changed[r][k][0,1]
    pt.append(C.det())
assert any(x<0 for x in pt)
out={'schema':'Theory419IndependentNPTReview-v1','status':'PASS','automatic_promotions':0,'exact_state_reconstruction':'Original producer state constructor and retained rational directions; the entropy and derivative evaluator below are independent.','independent_conditional_quotient':str(P/E),'independent_after_step':str(pc/ec),'positive_stationary_floor':str(floor),'directional_derivative':str(dq),'original_published_derivative_overlaps':True,'trace_positivity_NPT_exact':True,'partial_transpose_determinants':[str(R(x)) for x in pt],'source_constant_convention':'The source15902 defines alpha as inf P/(2 D_E). These displayed ratios are P/D_E, twice that pointwise source-normalized ratio. No optimum is inferred.','remaining':'No all-spatial optimum, stationary classification, infinite normal-state production density, or physical clock comparison.'}
(D/'npt-independent-output-v2.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS independently evaluated conditional entropy, derivative and NPT descent',flush=True)
