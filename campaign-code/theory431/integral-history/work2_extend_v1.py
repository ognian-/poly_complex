"""Extend the actual release13 certificate beyond its prior budget endpoint."""
from sage.all import *
from sage.numerical.mip import MixedIntegerLinearProgram
from pathlib import Path
from itertools import product
import json,os,sys
D=Path(__file__).resolve().parent;R=D.parents[2];os.chdir(R)
src=(R/'campaign-code/theory386/integral-history/work2_metric_v1.py').read_text();ns={'__file__':__file__};exec(src[:src.index('out=[]')],ns)
A,Ar,rows=[ns[k]for k in ['A','Ar','rows']];w=vector(QQ,[1+QQ(i%3)/5 for i in range(324)]);B=Ar*diagonal_matrix(w)
old=json.load(open(R/'campaign-code/theory430/integral-history/work2-global-v2.json'));P=PolynomialRing(QQ,'s');s=P.gen();period=vector(P,old['full85_periods']);rad=P(old['radius']);n=vector(ZZ,old['integer_periods']);u=vector(P,old['scaled324']);lm=vector(P,old['multipliers']);act=[tuple(x)for x in old['active_bounds']];free=[i for i in range(324)if i not in dict(act)];lo=QQ(old['globally_certified_interval'][1]);maxhi=QQ(old['KKT_interval'][1]);E=u*u;GG=(B*B.T).inverse();norms=[sum(abs(A[i,j])*w[j]for j in range(324))for i in range(85)];ys=[vector(QQ,z['dual'])for z in old['all_sector_duals']];attempts=[];best=None
assert A*vector(P,[w[i]*u[i]for i in range(324)])==period-n
for hi in [QQ(58)/100,QQ(59)/100,QQ(60)/100]:
 assert hi<maxhi
 grad=2*u+B.T*lm;assert all(grad[i]==0 for i in free)
 assert all((rad-sg*u[i])(a)>=0 for i in free for sg in [-1,1]for a in[lo,hi])
 assert all(sg*grad[i](a)<=0 for i,sg in act for a in [lo,hi])
 boxes=[range(ceil(min((period[i]-norms[i]*rad)(lo),(period[i]-norms[i]*rad)(hi))),floor(max((period[i]+norms[i]*rad)(lo),(period[i]+norms[i]*rad)(hi)))+1)for i in range(85)]
 rawcount=prod(len(b)for b in boxes);assert rawcount<100000,'Declared sector budget exceeded'
 sectors=[list(z)for z in product(*boxes)if sum(z[:81])==0];cert=[];failure=None
 for nn in sectors:
  found=None
  for yy in ys:
   gap=yy*(period-vector(ZZ,nn))-rad
   if gap(lo)>=0 and gap(hi)>=0:found=yy;break
  if found is None:
   lp=MixedIntegerLinearProgram(maximization=True,solver='PPL');vv=lp.new_variable(nonnegative=False);tt=lp.new_variable(nonnegative=True)
   for ci in range(324):
    expr=sum(B[j,ci]*vv[j]for j in range(len(rows)));lp.add_constraint(tt[ci]>=expr);lp.add_constraint(tt[ci]>=-expr)
   lp.add_constraint(sum(tt[ci]for ci in range(324))<=1)
   tlo=vector(QQ,[(period[i]-nn[i])(lo)for i in rows]);thi=vector(QQ,[(period[i]-nn[i])(hi)for i in rows]);lp.add_constraint(sum(tlo[j]*vv[j]for j in range(len(rows)))>=rad(lo));lp.set_objective(sum(thi[j]*vv[j]for j in range(len(rows))));lp.solve();zz=lp.get_values(vv);yy=vector(QQ,85)
   for j,i in enumerate(rows):yy[i]=QQ(zz.get(j,0))
   gap=yy*(period-vector(ZZ,nn))-rad
   if gap(lo)>=0 and gap(hi)>=0:found=yy;ys.append(yy)
   else:failure=dict(stage='primary',integer_periods=nn,gap=str(gap),endpoint_values=list(map(str,[gap(lo),gap(hi)])));break
  assert sum(abs(x)*w[i]for i,x in enumerate(A.T*found))<=1
  cert.append(dict(integer_periods=nn,dual=list(map(str,found)),gap=str(gap)))
 gaps=[]
 if failure is None:
  for si,z in enumerate(cert):
   if z['integer_periods']==list(n):continue
   rr=vector(P,[period[i]-z['integer_periods'][i]for i in rows]);g=rr*GG*rr-E;points=[lo,hi]
   if g.degree()==2 and g[2]>0:
    c=-g[1]/(2*g[2])
    if lo<c<hi:points.append(c)
   mn=min(g(a)for a in points)
   if mn<=0:failure=dict(stage='secondary-bound',integer_periods=z['integer_periods'],gap=str(g),minimum=str(mn));break
   gaps.append(dict(index=si,gap=str(g),exact_minimum=str(mn)))
 attempts.append(dict(interval=list(map(str,[lo,hi])),sector_count=len(sectors),raw_box_size=int(rawcount),status='PASS'if failure is None else'REFINE',failure=failure));print(attempts[-1]['status'],float(hi),len(sectors),flush=True)
 if failure is not None:break
 best=dict(interval=list(map(str,[lo,hi])),all_sector_duals=cert,secondary_gaps=gaps)
assert best and QQ(best['interval'][1])>lo
out=dict(schema='Theory431Work2GlobalContinuation-v1',status='PASS',globally_certified_interval=best['interval'],prior_endpoint_is_budget=True,prior_release='13',full85_periods=list(map(str,period)),radius=str(rad),integer_periods=list(n),scaled324=list(map(str,u)),energy=str(E),KKT_interval=old['KKT_interval'],active_bounds=act,multipliers=list(map(str,lm)),certification_attempts=attempts,all_sector_duals=best['all_sector_duals'],all_secondary_gaps=best['secondary_gaps'],next_zero_duals=old['next_zero_duals'],automatic_promotions=0,remaining='Fixed weights and declared one-parameter branch only. Full84 fan, changed weights and original geometric/clock adapters remain. Failed sufficient gap is not a minimizer change.')
(D/'work2-extension-output-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n')
