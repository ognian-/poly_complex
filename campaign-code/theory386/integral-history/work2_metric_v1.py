from pathlib import Path
from fractions import Fraction as Q
import json,gzip,time
import numpy as np
from scipy.optimize import minimize,LinearConstraint,Bounds
from sage.all import matrix,vector,QQ
from sage.numerical.mip import MixedIntegerLinearProgram
D=Path(__file__).resolve().parent
s=Path('campaign-code/theory384/integral-history/work2_offdiagonal_v1.py').read_text();ns={'__file__':__file__};exec(s[:s.index('rows=[]')],ns);M,C,cycles,cochain=[ns[k]for k in('M','C','cycles','cochain')]
A=matrix(QQ,[[c.get(i,0)for i in range(324)]for c in cycles]);rows=list(A.transpose().pivots());Ar=A.matrix_from_rows(rows)
def metric(rhs,w,R,primal):
 R=QQ(R)
 B=Ar*matrix.diagonal(QQ,w);b=vector(QQ,[rhs[i]for i in rows]);bn=np.array(B,dtype=float);start=np.array([float(primal.get(i,0)/w[i])for i in range(324)])
 result=minimize(lambda x:float(x@x),start,jac=lambda x:2*x,bounds=Bounds(-float(R),float(R)),constraints=[LinearConstraint(bn,np.array(b,dtype=float),np.array(b,dtype=float))],method='SLSQP',options={'ftol':1e-12,'maxiter':1500})
 active=[(i,1 if x>0 else -1)for i,x in enumerate(result.x)if abs(abs(x)-float(R))<1e-7];activeix={i for i,_ in active};free=[i for i in range(324)if i not in activeix]
 BF=B.matrix_from_columns(free);ba=b-sum((B.column(i)*(sign*R)for i,sign in active),vector(QQ,[0]*len(rows)));ind=list(BF.transpose().pivots());T=BF.matrix_from_rows(ind);bb=vector(QQ,[ba[i]for i in ind]);uf=T.transpose()*(T*T.transpose()).solve_right(bb);u={i:QQ(sign*R)for i,sign in active}|{i:v for i,v in zip(free,uf)}
 uv=vector(QQ,[u[i]for i in range(324)]);assert B*uv==b and max(abs(v)for v in uv)<=R
 # Exact KKT feasibility: 2u+B^t lambda+mu_upper-mu_lower=0.
 lp=MixedIntegerLinearProgram(maximization=False,solver='PPL');lam=lp.new_variable(nonnegative=False)
 for i in free:lp.add_constraint(sum(B[j,i]*lam[j]for j in range(B.nrows()))==-2*u[i])
 for i,sign in active:lp.add_constraint(sign*(2*u[i]+sum(B[j,i]*lam[j]for j in range(B.nrows())))<=0)
 lp.set_objective(0);lp.solve();lv=lp.get_values(lam);vv=vector(QQ,[lv.get(j,0)for j in range(B.nrows())]);grad=2*uv+B.transpose()*vv
 assert all(grad[i]==0 for i in free)and all(sign*grad[i]<=0 for i,sign in active)
 return dict(energy=str(uv*uv),scaled_minimizer=list(map(str,uv)),equality_multipliers=list(map(str,vv)),active_bounds=active,KKT_exact=True,unique_by_strict_convexity=True,proposal_success=bool(result.success),all85_rows_verified=A*vector(QQ,[u[i]*QQ(w[i])for i in range(324)])==vector(QQ,rhs))
out=[]
for a,b,den in[(Q(9,20),Q(23,50),5),(Q(47,100),Q(49,100),5),(Q(43,100),Q(49,100),3)]:
 w=[Q(1)+Q(i%3,den)for i in range(324)];r=M['solve'](cochain(a,b),sector_budget=1500,node_budget=300000,weights=w,allow_ppl=True);R=Q(r['feasible_radius']);mins=[x for x in r['solved_sectors']if Q(x['radius'])==R];print('point',a,b,den,r['status'],R,'minima',len(mins),flush=True)
 mm=[]
 for k,x in enumerate(mins):
  rhs=[Q(p)-n for p,n in zip(r['periods'],x['integer_periods'])];z=metric(rhs,w,R,{i:Q(q)for i,q in x['primal']});z['integer_periods']=x['integer_periods'];mm.append(z);print('metric',k,z['energy'],flush=True)
 out.append(dict(a=str(a),b=str(b),weight_denominator=den,global_radius=r,entire_sector_metric_minima=mm,best_metric_energy=str(min(Q(x['energy'])for x in mm))))
 (D/'work2-metric-v1.json.gz').write_bytes(gzip.compress(json.dumps(dict(schema='Theory386Work2Metric-v1',points=out,metric='sum_j(r_j/w_j)^2',all_periods=85,automatic_promotions=0)).encode(),mtime=0))
