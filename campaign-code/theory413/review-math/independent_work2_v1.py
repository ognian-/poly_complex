from sage.all import *
from pathlib import Path
from itertools import product
import json,sys
D=Path(__file__).parent
src=Path('campaign-code/theory386/integral-history/work2_metric_v1.py').read_text()
ns={'__file__':__file__};exec(src[:src.index('out=[]')],ns)
A,Ar,rows=[ns[x] for x in ['A','Ar','rows']]
w=vector(QQ,[1+QQ(j%3)/5 for j in range(324)])
B=Ar*diagonal_matrix(w)
checks=[]
d=json.load(open('campaign-code/theory413/integral-history/work2-next-primal-v1.json'))
P=PolynomialRing(QQ,'s');s=P.gen()
u=vector(P,[P(x) for x in d['scaled324']]);r=P(d['radius']);p=vector(P,[P(x)for x in d['full85_periods']]);n=vector(ZZ,d['integer_periods'])
assert A*vector(P,[w[j]*u[j]for j in range(324)])==p-n
assert u*u==P(d['energy'])
lam=vector(P,[P(x)for x in d['multipliers']]);g=2*u+B.T*lam
act=dict(d['active_bounds']);lo,hi=map(QQ,d['globally_certified_interval'])
for j in range(324):
    assert all(abs(u[j](v))<=r(v) for v in [lo,hi])
    if j in act: assert all(act[j]*g[j](v)<=0 for v in [lo,hi])
    else:assert g[j]==0
assert {(j,act[j])for j in act if g[j](hi)==0}=={(165,-1),(111,1)}
norm=[sum(abs(A[i,j])*w[j]for j in range(324))for i in range(85)]
boxes=[range(ceil(min((p[i]-norm[i]*r)(lo),(p[i]-norm[i]*r)(hi))),floor(max((p[i]+norm[i]*r)(lo),(p[i]+norm[i]*r)(hi)))+1)for i in range(85)]
sectors={tuple(x)for x in product(*boxes)if sum(x[:81])==0}
assert len(sectors)==81 and sectors=={tuple(x['integer_periods'])for x in d['all_sector_duals']}
for x in d['all_sector_duals']:
    y=vector(QQ,x['dual']);gap=y*(p-vector(ZZ,x['integer_periods']))-r
    assert sum(abs(z)*w[j]for j,z in enumerate(A.T*y))<=1
    assert gap==P(x['gap']) and gap(lo)>=0 and gap(hi)>=0
for x in d['all80_secondary_gaps']:
    f=P(x['gap']);assert f[2]<=0 and min(f(lo),f(hi))==QQ(x['endpoint_min'])>0
checks.append('Exact affine branch: all85 equations,324 KKT signs,81 complete integer sectors/duals,80 strict concave gaps,actual dual releases')
print('PASS exact original next chamber',flush=True)

d=json.load(open('campaign-code/theory413/integral-history/work2-multiparameter-v1.json'))
P=PolynomialRing(QQ,['t','s']);t,s=P.gens();u=vector(P,[P(x)for x in d['scaled324']]);r=P(d['radius']);p=vector(P,[P(x)for x in d['periods85']]);n=vector(ZZ,d['integer_periods'])
assert A*vector(P,[w[j]*u[j]for j in range(324)])==p-n
act=dict(d['active_bounds']);corners=[tuple(map(QQ,c))for c in d['corners']]
for corner,l in zip(corners,d['corner_KKT_duals']):
    ev=lambda f:f(*corner)
    uv=vector(QQ,[ev(x)for x in u]);lam=vector(QQ,l);g=2*uv+B.T*lam
    for j in range(324):
        assert abs(uv[j])<=ev(r)
        assert (act[j]*g[j]<=0 if j in act else g[j]==0)
for x in d['all80_secondary_gaps']:
    f=P(x['gap']);hess=matrix(QQ,2,lambda i,j:f.derivative(P.gen(i)).derivative(P.gen(j)))
    assert hess[0,0]<=0 and hess[1,1]<=0 and hess.det()>=0
    assert all(f(*c)>0 for c in corners)
checks.append('Actual t,s rectangle:85 equations,4 full KKT corners,80 negative-semidefinite gap Hessians and positive corner bounds')
print('PASS exact rectangle',flush=True)

# Reconstruct the compact minimization and compare the saved signed dual map.
d=json.load(open('campaign-code/theory413/integral-history/work2-poincare-metric-v2.json'))
W=diagonal_matrix(QQ,[1/x**2 for x in w]);rhs=matrix(QQ,Ar.nrows(),4)
for k,i in enumerate(rows):
    if i>=81:rhs[k,i-81]=1
lift=W.inverse()*Ar.T*(Ar*W.inverse()*Ar.T).inverse()*rhs
assert A*lift==block_matrix([[zero_matrix(QQ,81,4)],[identity_matrix(QQ,4)]])
G=lift.T*W*lift; assert G==diagonal_matrix(QQ,[QQ(3889)/47628,QQ(5)/66,QQ(5)/66,QQ(5)/66])
PD=matrix(ZZ,324,324)
for i,j,c in d['PD_signed_permutation']:PD[i,j]=c
assert PD.T*PD==1
T=matrix(ZZ,d['compact_period_to_dual_seam_matrix']);assert abs(T.det())==1
assert G==T.T*matrix(QQ,d['old_graph_metric'])*T
assert PD*W*PD.T!=W
checks.append('Actual constrained compact minimum reconstructed; signed integral permutation, unimodular T, quotient metric equality and cellwise weight mismatch')
print('PASS original discrete PD metric',flush=True)
(D/'independent-work2-output-v1.json').write_text(json.dumps(dict(status='PASS',checks=checks,automatic_promotions=0,authority='independent exact reconstruction; no original geometric/current/complex-polarization comparison'),indent=2)+'\n')
