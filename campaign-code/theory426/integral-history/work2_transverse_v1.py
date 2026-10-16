from sage.all import *
from sage.numerical.mip import MixedIntegerLinearProgram
from pathlib import Path
from itertools import product
import json,os
D=Path(__file__).resolve().parent;R=D.parents[2];os.chdir(R)
src=Path('campaign-code/theory386/integral-history/work2_metric_v1.py').read_text();ns={'__file__':__file__};exec(src[:src.index('out=[]')],ns);A,Ar,rows=[ns[k]for k in ['A','Ar','rows']];w=vector(QQ,[1+QQ(i%3)/5 for i in range(324)]);B=Ar*diagonal_matrix(w);p=json.load(open(D/'work2-next-v1.json'));PR=PolynomialRing(QQ,'s');s=PR.gen();lo,hi=map(QQ,p['globally_certified_interval']);s0=(lo+hi)/2;period0=vector(QQ,[PR(f)(s0)for f in p['full85_periods']]);n=vector(ZZ,p['integer_periods']);radius=PR(p['radius'])(s0);act=[tuple(z)for z in p['active_bounds']];free=[i for i in range(324)if i not in dict(act)];BF=B.matrix_from_columns(free);ind=list(BF.T.pivots());TT=BF.matrix_from_rows(ind);G=TT.T*(TT*TT.T).inverse();GG=(B*B.T).inverse();primary=json.load(open('campaign-code/theory424/integral-history/work2-next-dual-v1.json'));y=vector(QQ,primary['new_radius_dual']);ys=[vector(QQ,z['dual'])for z in p['all_sector_duals']];norms=[sum(abs(A[i,j])*w[j]for j in range(324))for i in range(85)]
# First free column with actual puncture support gives a declared transverse original input.
j=next(i for i in free if any(A[k,i]for k in range(81)) and y*A.column(i)==0);eps=QQ(1)/10**8;delta=eps*w[j]*A.column(j);period=period0+delta;assert matrix(QQ,[period0,period]).rank()==2;assert matrix(QQ,[vector(QQ,[PR(f).derivative()(s0)for f in p['full85_periods']]),delta]).rank()==2
cc=sum((B.column(i)*sg for i,sg in act),vector(QQ,len(rows)));rhs=vector(QQ,[period[i]-n[i]for i in rows])-cc*radius;u=vector(QQ,324)
for i,v in zip(free,G*vector(QQ,[rhs[k]for k in ind])):u[i]=v
for i,sg in act:u[i]=sg*radius
assert A*vector(QQ,[u[i]*w[i]for i in range(324)])==period-n;assert max(map(abs,u))==radius
lp=MixedIntegerLinearProgram(maximization=False,solver='PPL');v=lp.new_variable(nonnegative=False)
for i in free:lp.add_constraint(sum(B[k,i]*v[k]for k in range(len(rows)))==-2*u[i])
for i,sg in act:lp.add_constraint(sg*(2*u[i]+sum(B[k,i]*v[k]for k in range(len(rows))))<=0)
lp.set_objective(0);lp.solve();sol=lp.get_values(v);lm=vector(QQ,[sol.get(k,0)for k in range(len(rows))]);grad=2*u+B.T*lm;assert all(grad[i]==0 for i in free)and all(sg*grad[i]<=0 for i,sg in act)
boxes=[range(ceil(period[i]-norms[i]*radius),floor(period[i]+norms[i]*radius)+1)for i in range(85)];sectors=[list(z)for z in product(*boxes)if sum(z[:81])==0];cert=[]
for nn in sectors:
 yy=next((z for z in ys if z*(period-vector(ZZ,nn))>=radius),None);assert yy is not None;assert sum(abs(v)*w[i]for i,v in enumerate(A.T*yy))<=1
 rr=vector(QQ,[period[i]-nn[i]for i in rows]);gap=rr*GG*rr-u*u
 if nn!=list(n):assert gap>0
 cert.append(dict(integer_periods=nn,primary_dual=list(map(str,yy)),primary_bound=str(yy*(period-vector(ZZ,nn))),radius_independent_secondary_gap=str(gap)if nn!=list(n)else None))
out=dict(schema='Theory426OriginalWork2TransversePoint-v1',status='PASS',s_center=str(s0),changed_native_column=j,epsilon=str(eps),full85_periods=list(map(str,period)),integer_periods=list(map(int,n)),scaled324=list(map(str,u)),radius=str(radius),energy=str(u*u),multipliers=list(map(str,lm)),active_bounds=act,complete_sector_count=len(sectors),sector_certificates=cert,non_ray_rank=2,guard='One changed rational full84-dimensional input with explicit full85 equations and complete sectors. This is not a neighborhood or the full84 fan.',automatic_promotions=0)
(D/'work2-transverse-output-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n');print('PASS nonraycolumn',j,'sectors',len(sectors),'radius',float(radius))
