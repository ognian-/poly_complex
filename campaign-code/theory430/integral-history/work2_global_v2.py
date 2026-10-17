from sage.all import *
from pathlib import Path
from itertools import product
from sage.numerical.mip import MixedIntegerLinearProgram
import json
import os,sys
from itertools import combinations
D=Path(__file__).resolve().parent;os.chdir(D.parents[2])
src=Path('campaign-code/theory386/integral-history/work2_metric_v1.py').read_text();ns={'__file__':__file__};exec(src[:src.index('out=[]')],ns)
A,Ar,rows=[ns[k]for k in ['A','Ar','rows']];w=vector(QQ,[1+QQ(i%3)/5 for i in range(324)]);B=Ar*diagonal_matrix(w)
old=json.load(open(sys.argv[1])); primary=json.load(open('campaign-code/theory424/integral-history/work2-next-dual-v1.json'));P=PolynomialRing(QQ,'s');s=P.gen();period=vector(P,[P(f)for f in old['full85_periods']]);R=P(old['radius']);n=vector(ZZ,old['integer_periods']);wall=QQ(old['globally_certified_interval'][1]);target=vector(P,[period[i]-n[i]for i in rows]);oldact=[tuple(z)for z in old['active_bounds']];y=vector(QQ,primary['new_radius_dual']);print('radius supports',[(i,str(w[i]*(A.T*y)[i]))for i in [3,18]],flush=True)
trials=[];selected=None
events=[i for i,sg in old["next_zero_duals"]]
assert old["globally_certified_interval"][1]==old["KKT_interval"][1] and not old["next_primal_events"], "new primary or primal event needs a changed constructor"
for rem in [list(c)for k in range(1,len(events)+1)for c in combinations(events,k)]:
 act=[(i,sg)for i,sg in oldact if i not in rem];free=[i for i in range(324)if i not in dict(act)];BF=B.matrix_from_columns(free);cc=sum((B.column(i)*sg for i,sg in act),vector(QQ,len(rows)));rhs=target-cc*R;ind=list(BF.T.pivots());TT=BF.matrix_from_rows(ind);G=TT.T*(TT*TT.T).inverse();u=vector(P,324)
 for i,v in zip(free,G*vector(P,[rhs[j]for j in ind])):u[i]=v
 for i,sg in act:u[i]=sg*R
 consistent=B*u==target;continuous=all(u[i](wall)==P(old['scaled324'][i])(wall)for i in range(324));row=dict(released_constraints=rem,free_rank=BF.rank(),affine_consistent=consistent,continuous_at_wall=continuous)
 if not consistent or not continuous:trials.append(row);print(row,flush=True);continue
 def endpoint(maximize):
  lp=MixedIntegerLinearProgram(maximization=maximize,solver='PPL');v=lp.new_variable(nonnegative=False);sv=v[len(rows)];lp.add_constraint(sv>=wall);lp.add_constraint(sv<=1)
  for i in free:
   for sg in [-1,1]:f=R-sg*u[i];lp.add_constraint(f[0]+f[1]*sv>=0)
   lp.add_constraint(sum(B[j,i]*v[j]for j in range(len(rows)))==-2*(u[i][0]+u[i][1]*sv))
  for i,sg in act:lp.add_constraint(sg*(2*(u[i][0]+u[i][1]*sv)+sum(B[j,i]*v[j]for j in range(len(rows))))<=0)
  lp.set_objective(sv);lp.solve();z=lp.get_values(v);return QQ(z[len(rows)]),vector(QQ,[z.get(j,0)for j in range(len(rows))])
 try:lo,l0=endpoint(False);hi,l1=endpoint(True);row.update(interval=list(map(str,[lo,hi])),strict_continuation=hi>wall)
 except Exception as ex:row.update(error=str(ex),strict_continuation=False)
 trials.append(row);print('trial',rem,row.get('strict_continuation'),float(hi)if'hi'in locals()else None,flush=True)
 if row['strict_continuation']:
  selected=(act,free,u,lo,l0,hi,l1);break
assert selected,'No continuing chamber found'
act,free,u,lo,l0,hi,l1=selected;lm=vector(P,l0)+(s-lo)/(hi-lo)*vector(P,l1-l0);grad=2*u+B.T*lm
assert A*vector(P,[u[i]*w[i]for i in range(324)])==period-n
assert all(grad[i]==0 for i in free)
assert all(sg*grad[i](lo)<=0 and sg*grad[i](hi)<=0 for i,sg in act)
# All sectors and original secondary gaps, enlarged only to actual new KKT endpoint.
cert_hi=min(hi,QQ(57)/100)
norms=[sum(abs(A[i,j])*w[j]for j in range(324))for i in range(85)]
boxes=[range(ceil(min((period[i]-norms[i]*R)(lo),(period[i]-norms[i]*R)(cert_hi))),floor(max((period[i]+norms[i]*R)(lo),(period[i]+norms[i]*R)(cert_hi)))+1)for i in range(85)]
sectors=[list(z)for z in product(*boxes)if sum(z[:81])==0];ys=[vector(QQ,z['dual'])for z in old['all_sector_duals']]+[y];cert=[];end=cert_hi
for nn in sectors:
 choices=[]
 for yy in ys:
  gap=yy*(period-vector(ZZ,nn))-R
  if gap(lo)>=0:
   cap=min(cert_hi,-gap[0]/gap[1])if gap[1]<0 else cert_hi
   if cap>lo:choices.append((cap,gap,yy))
 if not choices:
  lp=MixedIntegerLinearProgram(maximization=True,solver='PPL');vv=lp.new_variable(nonnegative=False);tt=lp.new_variable(nonnegative=True)
  for ci in range(324):
   expr=sum(B[j,ci]*vv[j]for j in range(len(rows)));lp.add_constraint(tt[ci]>=expr);lp.add_constraint(tt[ci]>=-expr)
  lp.add_constraint(sum(tt[ci]for ci in range(324))<=1)
  tlo=vector(QQ,[(period[i]-nn[i])(lo)for i in rows]);thi=vector(QQ,[(period[i]-nn[i])(cert_hi)for i in rows]);mid=(lo+hi)/2
  lp.add_constraint(sum(tlo[j]*vv[j]for j in range(len(rows)))>=R(lo));lp.set_objective(sum(thi[j]*vv[j]for j in range(len(rows))));lp.solve();zz=lp.get_values(vv);yy=vector(QQ,85)
  for j,i in enumerate(rows):yy[i]=QQ(zz.get(j,0))
  gap=yy*(period-vector(ZZ,nn))-R
  if gap(lo)>=0:
   cap=min(cert_hi,-gap[0]/gap[1])if gap[1]<0 else cert_hi
   if cap>lo:choices.append((cap,gap,yy));ys.append(yy);print('NEW sector dual',list(nn[-4:]),'gap',gap,'through',float(cap),flush=True)
  if not choices:
   print('ACTUAL new sector primary obstruction',list(nn),'gap',gap,flush=True)
   raise AssertionError('new exact dual cannot support old primary branch')
 cap,gap,yy=max(choices,key=lambda z:z[0]);assert sum(abs(v)*w[i]for i,v in enumerate(A.T*yy))<=1;end=min(end,cap);cert.append(dict(integer_periods=nn,dual=list(map(str,yy)),gap=str(gap),valid_through=str(cap)))
E=u*u;gaps=[];GG=(B*B.T).inverse()
for si,z in enumerate(cert):
 if z['integer_periods']==list(n):continue
 rr=vector(P,[period[i]-z['integer_periods'][i]for i in rows]);g=rr*GG*rr-E;points=[lo,end]
 if g.degree()==2 and g[2]>0:
  c=-g[1]/(2*g[2])
  if lo<c<end:points.append(c)
 mn=min(g(v)for v in points);assert mn>0;gaps.append(dict(index=si,gap=str(g),exact_minimum=str(mn),radius_independent=True))
primal=[[i,sg]for i in free for sg in [-1,1]if R-sg*u[i]!=0 and(R-sg*u[i])(hi)==0];duals=[[i,sg]for i,sg in act if grad[i](hi)==0]
out=dict(schema='Theory430OriginalWork2NextContinuation-v1',status='PASS',radius=str(R),full85_periods=list(map(str,period)),integer_periods=list(n),scaled324=list(map(str,u)),active_bounds=act,multipliers=list(map(str,lm)),release_trials=trials,KKT_interval=list(map(str,[lo,hi])),globally_certified_interval=list(map(str,[lo,end])),interval_approx=[float(lo),float(end)],all_sector_duals=cert,all80_secondary_gaps=gaps,energy=str(E),next_primal_events=primal,next_zero_duals=duals,radius_support_3_18=[str(w[i]*(A.T*y)[i])for i in [3,18]],automatic_promotions=0,root_adjudicated=False,certificate_budget_endpoint=str(cert_hi),remaining='Full84 parameter fan, changed weights and original geometric/cochain/cup/Cayley-Menger comparisons remain; only named branch is certified.')
Path(sys.argv[2]).write_text(json.dumps(out,indent=2,default=int)+'\n');print('PASS',out['interval_approx'],'sectors',len(sectors),'gaps',len(gaps),'primal',primal,'duals',duals,flush=True)
