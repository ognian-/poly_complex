from sage.all import *
from pathlib import Path
from itertools import product
import json,gzip
D=Path(__file__).parent;s=Path('campaign-code/theory386/integral-history/work2_metric_v1.py').read_text();ns={'__file__':__file__};exec(s[:s.index('out=[]')],ns);A,Ar,rows=[ns[k]for k in ['A','Ar','rows']];w=vector(QQ,[1+QQ(i%3)/5 for i in range(324)]);B=Ar*diagonal_matrix(w)
o=json.load(open(D/'work2-next-branch-v1.json'));U=PolynomialRing(QQ,'t');t0=U.gen();P=PolynomialRing(QQ,names=('t','s'));t,ss=P.gens();lo,hi=map(QQ,o['global_interval']);mid=(lo+hi)/2;ep=(hi-lo)/8;n=vector(ZZ,o['integer_periods']);p0=vector(P,[P(U(z))for z in o['full85_periods']]);act=[tuple(x)for x in o['active_bounds']];free=[i for i in range(324)if i not in dict(act)];BF=B.matrix_from_columns(free);ind=list(BF.T.pivots());T=BF.matrix_from_rows(ind);Gi=T.T*(T*T.T).inverse()
y=next(vector(QQ,z['dual'])for z in o['all_sector_duals']if z['integer_periods']==list(n));p=p0+ss*A.column(17);R=y*(p-n);rhs=vector(P,[p[i]-n[i]for i in rows])-sum((B.column(i)*sg*R for i,sg in act),vector(P,len(rows)));u=vector(P,324)
for i,v in zip(free,Gi*vector(P,[rhs[j]for j in ind])):u[i]=v
for i,sg in act:u[i]=sg*R
assert A*vector(P,[u[i]*w[i]for i in range(324)])==p-n
l0,l1=[vector(QQ,x)for x in o['endpoint_multipliers']];lm=vector(P,l0)+(t-lo)/(hi-lo)*vector(P,l1-l0);g0=2*u+B.T*lm; zeroact=[i for i,sg in act if g0[i](mid,0)==0]; constraints=free+zeroact; du=vector(QQ,[u[i].monomial_coefficient(ss)for i in constraints]);dl=B.matrix_from_columns(constraints).T.solve_right(-2*du);lm+=ss*dl;g=2*u+B.T*lm;assert all(g[i]==0 for i in free)
# Find a fully rational rectangle; every affine guard is checked at all corners.
eps=QQ(1)/1000
while True:
 corners=list(product([mid-ep,mid+ep],[-eps,eps]));ev=lambda f,c: f(*c)
 ok=all(abs(ev(u[i],c))<=ev(R,c)for c in corners for i in range(324))and all(ev(-sg*g[i],c)>=0 for c in corners for i,sg in act)
 if ok:break
 eps/=2
 assert eps>QQ(1)/10**15
norms=[sum(abs(A[i,j])*w[j]for j in range(324))for i in range(85)];boxes=[range(ceil(min(ev(p[i]-norms[i]*R,c)for c in corners)),floor(max(ev(p[i]+norms[i]*R,c)for c in corners))+1)for i in range(85)];secs=[list(z)for z in product(*boxes)if sum(z[:81])==0];cover=[]
for nn in secs:
 ys=[vector(QQ,z['dual'])for z in o['all_sector_duals']]; yy=next((yy for yy in ys if min(ev(yy*(p-vector(ZZ,nn))-R,c)for c in corners)>=0),None);assert yy is not None;cover.append({'integer_periods':nn,'dual':list(map(str,yy)),'corner_gaps':[str(ev(yy*(p-vector(ZZ,nn))-R,c))for c in corners]})
raw=json.load(gzip.open('campaign-code/theory401/integral-history/work2-all2800-v1.json.gz','rt'));p2800=vector(QQ,[U(z)(2800)for z in o['full85_periods']]);R2800=U(o['radius'])(2800);E=u*u;gaps=[]
for z in raw['all_secondary_results']:
 if z['integer_periods']==list(n):continue
 vv=vector(QQ,z['scaled_minimizer']);ll=vector(QQ,z['equality_multipliers']);gg=2*vv+B.T*ll;mu=sum(-sg*gg[i]for i,sg in z['active_bounds']);lower=QQ(z['energy'])-ll*vector(P,[(p-p2800)[i]for i in rows])-mu*(R-R2800);gap=lower-E;mins=min(ev(gap,c)for c in corners);assert mins>0;gaps.append({'index':z['index'],'gap':str(gap),'minimum_at_corners':str(mins)})
directions=matrix(QQ,[[f.monomial_coefficient(t),f.monomial_coefficient(ss)]for f in p]);assert directions.rank()==2
out={'schema':'Theory409GenuineTwoParameterWork2Chamber-v1','box':{'t':list(map(str,[mid-ep,mid+ep])),'s':list(map(str,[-eps,eps]))},'independent_period_direction_rank':2,'full85_periods':list(map(str,p)),'radius':str(R),'actual_integer_periods':list(n),'active_bounds':act,'scaled324':list(map(str,u)),'multipliers':list(map(str,lm)),'all_sector_duals':cover,'all80_secondary_gaps':gaps,'energy':str(E),'proof':'All affine primal and dual KKT inequalities hold at all four rectangle vertices, hence throughout. Radius support duals cover the exact complete81integer boxes. Each secondary supporting gap is affine minus positive quadratic, hence concave, so positive corner minima prove positivity throughout.','hostile':'A rank1 parameter perturbation would not establish a two-dimensional chamber; exact period direction rank is2. Leaving the rectangle is not licensed.','remaining':'Full84fan, arbitrary independent mixed cones, optimal lifting, equivariant section, actualgeometric P and physical clock remain.','automatic_promotions':0};(D/'work2-chamber-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n');print('PASS 2parameter chamber',out['box'],len(secs),float(min(QQ(z['minimum_at_corners'])for z in gaps)))
