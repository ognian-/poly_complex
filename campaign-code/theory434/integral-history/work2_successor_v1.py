"""Receiver-local exact continuation across433's multiplier wall. Numerical proposal, exact admission."""
from sage.all import *
from sage.numerical.mip import MixedIntegerLinearProgram
from pathlib import Path
import json,os,numpy as np
from scipy.optimize import linprog
D=Path(__file__).resolve().parent;R=D.parents[2];os.chdir(R);O=R/'campaign-code/theory432/integral-history';PRE=R/'campaign-code/theory433/integral-history'
src=(R/'campaign-code/theory386/integral-history/work2_metric_v1.py').read_text();ns={'__file__':__file__};exec(src[:src.index('out=[]')],ns)
A,Ar,rows,metric=[ns[k]for k in['A','Ar','rows','metric']];w=vector(QQ,[1+QQ(i%3)/5 for i in range(324)]);B=Ar*diagonal_matrix(w)
base=json.load(open(PRE/'work2-secondary-fan-output-v1.json'));wall=json.load(open(O/'work2-wall-output-v2.json'));P=PolynomialRing(QQ,'s');s=P.gen();period=vector(P,wall['full85_periods']);r=QQ(base['radius']);lo=QQ(base['regions'][0]['interval'][1]);nn=vector(ZZ,base['integer_periods']);b=vector(P,[period[i]-nn[i]for i in rows]);anchor=lo+QQ(1)/10000
rhs=vector(QQ,[x(anchor)for x in period])-nn;bv=vector(QQ,[rhs[i]for i in rows]);prop=linprog(np.zeros(324),A_eq=np.array(B,dtype=float),b_eq=np.array(bv,dtype=float),bounds=[(-float(r),float(r))]*324,method='highs');assert prop.success
q=metric(rhs,w,r,{i:QQ(float(x))*w[i]for i,x in enumerate(prop.x)});active=q['active_bounds'];print('PROPOSAL',len(active),active,flush=True)
ai={i for i,_ in active};free=[i for i in range(324)if i not in ai];BF=B.matrix_from_columns(free);ba=b-sum((B.column(i)*(sg*r)for i,sg in active),vector(P,len(rows)));ind=list(BF.T.pivots());T=BF.matrix_from_rows(ind);bb=vector(P,[ba[i]for i in ind]);uf=T.T*(T*T.T).inverse()*bb;u=vector(P,324)
for i,sg in active:u[i]=sg*r
for i,x in zip(free,uf):u[i]=x
assert B*u==b
la=[BF.T.solve_right(vector(QQ,[-2*x[degree]for x in uf]))for degree in[0,1]];N=BF.T.right_kernel().basis_matrix().T;lp=MixedIntegerLinearProgram(maximization=False,solver='PPL');v=lp.new_variable(nonnegative=False);sp=v[0];lp.add_constraint(sp>=lo);lp.add_constraint(sp<=QQ(1))
for x in u:lp.add_constraint(x[0]+x[1]*sp<=r);lp.add_constraint(x[0]+x[1]*sp>=-r)
for i,sg in active:
 z=sg*(2*u[i]+B.column(i)*vector(P,[la[0][j]+s*la[1][j]for j in range(len(rows))]));ns0=sg*(B.column(i)*N);lp.add_constraint(z[0]+z[1]*sp+sum(ns0[j]*v[j+1]for j in range(N.ncols()))<=0)
ends=[];mult=[]
for direction in[1,-1]:
 lp.set_objective(direction*sp);lp.solve();vals=lp.get_values(v);ep=QQ(vals.get(0,0));lm=la[0]+ep*la[1]+N*vector(QQ,[vals.get(j+1,0)for j in range(N.ncols())]);uv=vector(QQ,[x(ep)for x in u]);grad=2*uv+B.T*lm
 assert all(grad[i]==0 for i in free)and all(sg*grad[i]<=0 for i,sg in active);assert A*vector(QQ,[w[i]*uv[i]for i in range(324)])==vector(QQ,[x(ep)for x in period])-nn;ends.append(ep);mult.append(list(map(str,lm)))
assert ends[0]==lo and ends[0]<anchor<ends[1]
oldactive=set(tuple(x)for x in base['regions'][0]['active_bounds']);newactive=set(tuple(x)for x in active);old_u=vector(P,base['regions'][0]['scaled324']);assert all(x(lo)==y(lo)for x,y in zip(old_u,u));assert u!=old_u
out=dict(schema='Theory434Work2ExactSuccessor-v1',status='PASS',interval=list(map(str,ends)),interval_approx=list(map(float,ends)),anchor=str(anchor),radius=str(r),integer_periods=list(nn),active_bounds=active,removed_bounds=sorted(oldactive-newactive),added_bounds=sorted(newactive-oldactive),scaled324=list(map(str,u)),energy=str(u*u),endpoint_multipliers=mult,stationarity_rank=int(BF.rank()),multiplier_nullity=int(N.ncols()),all85_affine_periods=True,exact_KKT_entire_interval=True,continuous_at_oldwall=True,changed_affine_branch=True,global_sector_comparison_pending=True,hostile_old_branch_after_wall='Retained old affine branch differs from unique KKT minimum; its expired multiplier interval cannot certify secondary optimality.',automatic_promotions=0)
(D/'work2-successor-output-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n');print('PASS exact successor',out['interval_approx'],'removed',out['removed_bounds'],'added',out['added_bounds'],flush=True)
