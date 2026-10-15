"""The complete trace-constrained gradient on the actual M27+M27 state algebra."""
from pathlib import Path
import json
D=Path(__file__).resolve().parent
src=Path('campaign-code/theory413/analytic/npt_tangent_v1.py').read_text();ns={'__file__':str(D/'npt_full_gradient_v1.py')};exec(src[:src.index('out=dict')],ns)
QQ,AA,R,matrix,spectral,q,lam,evaluate,blocks=[ns[k] for k in ['QQ','AA','R','matrix','spectral','q','lam','evaluate','blocks']]
state=ns['arr']
# Consume the actual best414 relative-population step, without rerunning its search.
best=json.load(open('campaign-code/theory414/analytic/npt-population-output-v1.json'))['best'];fr=best['from_reference'];to=best['to_block'];step=QQ(best['rational_step'])
for sign,(r,k) in [(-1,fr),(1,to)]:state[r][k]=state[r][k]*(1+sign*step/state[r][k].trace())
E,P=evaluate(state);grad=[];logs=[]
for r in range(2):
    logs.append([spectral(A,matrix.identity(AA,A.nrows()))[0]+R(QQ(27)/(q if r==0 else 1-q)).log()*matrix.identity(R,A.nrows()) for A in state[r]])
for r in range(2):
    pr=q if r==0 else 1-q; row=[]
    for k,A in enumerate(state[r]):
        G=lam*(A-matrix.diagonal(AA,A.diagonal()))+A-pr*(state[0][k]+state[1][k])
        dlogG=spectral(A,G)[1];lr=logs[r][k]
        gp=lam*(lr-matrix.diagonal(R,lr.diagonal()))+(1-pr)*lr-(1-pr)*logs[1-r][k]+dlogG
        ge=lr+matrix.identity(R,A.nrows());row.append((E*gp-P*ge)/(E*E))
    grad.append(row)
trace_multiplier=sum(B.trace() for row in grad for B in row)/54
projected=[[B-trace_multiplier*matrix.identity(R,B.nrows()) for B in row] for row in grad]
# Rational approximation gives an exact feasible tangent, with certified negative derivative.
dirs=[[matrix(AA,[[QQ((x.center()*10**8+QQ(1)/2).floor())/10**8 for x in row] for row in (-B).rows()]) for B in rr] for rr in projected]
trace=sum(B.trace() for rr in dirs for B in rr)/54
dirs=[[B-trace*matrix.identity(AA,B.nrows()) for B in rr] for rr in dirs]
assert sum(B.trace() for rr in dirs for B in rr)==0
derivative=sum((G*H.change_ring(R)).trace() for gr,hr in zip(grad,dirs) for G,H in zip(gr,hr));assert derivative.upper()<0
step=QQ(1)/10**8;changed=[[A+step*H for A,H in zip(rr,hh)] for rr,hh in zip(state,dirs)]
assert all(A.det()>0 and A.trace()>0 for row in changed for A in row)
e,p=evaluate(changed);gain=P/E-p/e;assert gain.lower()>0
Cs=[]
for r in range(2):
    C=matrix(AA,3)
    for i in range(3):
        ix=10*i;k=next(k for k,(ids,_) in enumerate(blocks[r]) if ix in ids);pos=blocks[r][k][0].index(ix);C[i,i]=changed[r][k][pos,pos]
    for k,(i,j) in enumerate([(0,1),(0,2),(1,2)]): C[i,j]=C[j,i]=changed[r][k][0,1]
    Cs.append(C.det())
assert any(v<0 for v in Cs)
out={'schema':'Theory415FullActualNPTGradient-v1','status':'PASS','receiver':'Actual M27 directsum M27 pinching/reset state, trace one, reference q2/5 and lambda17/10, after the best414 population step. The field is constant over original L81.','real_tangent_dimension':1457,'all_gradient_blocks':[[[[str(x) for x in row] for row in A.rows()] for A in rr] for rr in grad],'trace_multiplier_ball':str(trace_multiplier),'rational_direction':[[[[str(x) for x in row] for row in A.rows()] for A in rr] for rr in dirs],'step':str(step),'directional_derivative_ball':str(derivative),'strict_improvement_ball':str(gain),'old_quotient_ball':str(P/E),'new_quotient_ball':str(p/e),'partial_transpose_determinants':list(map(lambda x:str(R(x)),Cs)),'full_gradient_argument':'The state, logarithm, generator output and Frechet-log derivative all preserve the same three2x2 plus21singleton decomposition in each27corner. Every off-block and imaginary first variation therefore pairs to zero. The displayed real blocks give the full gradient, not only the formerly tested six angles and five block masses. Trace projection removes one scalar multiplier.','stationarity':'The full gradient is not scalar, so this actual point is not stationary in the entire1457-dimensional trace-constrained state algebra. A rational full-gradient step gives a new positive NPT strict descent. This is not a global optimum.','nonclaims':['No all-spatial stationary classification or geometric smooth metric.','No off-diagonal reset-corner extension to M54 is inferred; the receiver algebra is M27+M27.'],'automatic_promotions':0,'native_composable':False}
(D/'npt-full-gradient-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS full1457 tangent gradient and positive NPT descent',gain)
