from sage.all import *
from sage.numerical.mip import MixedIntegerLinearProgram
from pathlib import Path
from itertools import product
import json,sys
import numpy as np
from scipy.optimize import minimize,LinearConstraint,Bounds
D=Path(__file__).parent;src=Path('campaign-code/theory386/integral-history/work2_metric_v1.py').read_text();ns={'__file__':__file__};exec(src[:src.index('out=[]')],ns);A,Ar,rows=[ns[k]for k in ['A','Ar','rows']];w=vector(QQ,[1+QQ(i%3)/5 for i in range(324)]);B=Ar*diagonal_matrix(w)
p=json.load(open(D/'work2-next-dual-v1.json'));P=PolynomialRing(QQ,'s');s=P.gen();ss=QQ(1)/4;period=vector(QQ,[P(f)(ss)for f in p['full85_periods']]);radius=P(p['radius'])(ss);n=vector(ZZ,p['integer_periods']);u0=vector(QQ,[P(f)(ss)for f in p['scaled324']]);assert A*diagonal_matrix(w)*u0==period-n
pd=json.load(open('campaign-code/theory413/integral-history/work2-poincare-metric-v2.json'));PD=matrix(ZZ,324)
for i,j,z in pd['PD_signed_permutation']:PD[i,j]=z
sys.path.insert(0,'apoly');import theory345_overlap as C
cases=[]
for r in [[1,1,1,1],[1,4,1,4]]:
 wd=diagonal_matrix(QQ,[r[C.decode_cell(1,j)[1][0]]for j in range(324)]);W=PD.T*wd*PD;q=vector(QQ,[W[j,j]*w[j]**2 for j in range(324)]);Qi=diagonal_matrix([1/z for z in q]);K=B*Qi*B.T;Ki=K.inverse();b=vector(QQ,[period[i]-n[i]for i in rows]);bn=np.array(B,dtype=float);qn=np.array(q,dtype=float)
 result=minimize(lambda u:float((qn*u)@u),np.array(u0,dtype=float),jac=lambda u:2*qn*u,bounds=Bounds(-float(radius),float(radius)),constraints=[LinearConstraint(bn,np.array(b,dtype=float),np.array(b,dtype=float))],method='SLSQP',options={'ftol':1e-12,'maxiter':3000})
 act=[(i,1 if x>0 else -1)for i,x in enumerate(result.x)if abs(abs(x)-float(radius))<1e-7];free=[i for i in range(324)if i not in dict(act)];BF=B.matrix_from_columns(free);ind=list(BF.T.pivots());T=BF.matrix_from_rows(ind);Qf=diagonal_matrix([1/q[j]for j in free]);rhs=b-sum((B.column(i)*sg*radius for i,sg in act),vector(QQ,len(rows)));uf=Qf*T.T*(T*Qf*T.T).inverse()*vector(QQ,[rhs[j]for j in ind]);u=vector(QQ,324)
 for j,x in zip(free,uf):u[j]=x
 for j,sg in act:u[j]=sg*radius
 assert B*u==b and max(map(abs,u))<=radius
 lp=MixedIntegerLinearProgram(maximization=False,solver='PPL');z=lp.new_variable(nonnegative=False)
 for j in free:lp.add_constraint(sum(B[i,j]*z[i]for i in range(len(rows)))==-2*q[j]*u[j])
 for j,sg in act:lp.add_constraint(sg*(2*q[j]*u[j]+sum(B[i,j]*z[i]for i in range(len(rows))))<=0)
 lp.set_objective(0);lp.solve();zv=lp.get_values(z);lm=vector(QQ,[zv.get(i,0)for i in range(len(rows))]);gr=2*diagonal_matrix(q)*u+B.T*lm
 assert all(gr[j]==0 for j in free)and all(sg*gr[j]<=0 for j,sg in act)
 energy=u*diagonal_matrix(q)*u;gaps=[]
 for i,row in enumerate(p['all_sector_duals']):
  nn=vector(ZZ,row['integer_periods']);bb=vector(QQ,[period[j]-nn[j]for j in rows]);lower=bb*Ki*bb
  if nn!=n:gaps.append({'index':i,'sector':list(nn),'unconstrained_energy_lower_bound':str(lower),'gap':str(lower-energy)})
 print('r',r,'energy',float(energy),'minGap',min(float(QQ(z['gap']))for z in gaps),'active',len(act),flush=True)
 assert len(gaps)==80 and all(QQ(z['gap'])>0 for z in gaps)
 assert u!=u0
 oldenergy=u0*diagonal_matrix(q)*u0;assert oldenergy>energy
 cases.append({'axis_resistance':r,'primary_radius':str(radius),'phase_parameter_s':str(ss),'full85_periods':list(map(str,period)),'integer_periods':list(n),'original324_optimizer':list(map(str,diagonal_matrix(w)*u)),'scaled324':list(map(str,u)),'secondary_energy':str(energy),'old_optimizer_secondary_energy':str(oldenergy),'strict_improvement':str(oldenergy-energy),'KKT_multipliers':list(map(str,lm)),'active_bounds':act,'all80_secondary_lower_bounds':gaps,'inverse_seam_metric':list(map(str,[QQ(z)/9 for z in r])),'specified_tau_imaginary_part':1 if r[1]==1 else 2,'complex_original_marking_supplied':False})
out={'schema':'Theory416OriginalWork2InverseMetricOptimizer-v1','status':'PASS','automatic_promotions':0,'cases':cases,'primary_objective':'Original weighted l_infty primary problem and complete81integer sectors retained; selected resistance changes the secondary current energy x^T W x. This is not a claim that l_infty weights were changed.','proof':'Each new constrained minimizer has exact85phase equations and PPL KKT dual. All80 competing sectors have strictly larger unconstrained weighted energy lower bounds. Primary81sector supports are inherited necessary input at this new parameter.','remaining':'Full fan; changed primary-weight optimization; original complex period identification and physical state/clock map.'}
(D/'work2-inverse-optimizer-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n')
