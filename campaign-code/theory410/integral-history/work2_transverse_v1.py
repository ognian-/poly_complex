from sage.all import *
from pathlib import Path
from itertools import product
import json,gzip
from sage.numerical.mip import MixedIntegerLinearProgram
D=Path(__file__).parent;s=Path('campaign-code/theory386/integral-history/work2_metric_v1.py').read_text();ns={'__file__':__file__};exec(s[:s.index('out=[]')],ns);A,Ar,rows=[ns[k]for k in ['A','Ar','rows']];w=vector(QQ,[1+QQ(i%3)/5 for i in range(324)]);B=Ar*diagonal_matrix(w)
old=json.load(open('campaign-code/theory409/integral-history/work2-chamber-v1.json'));R2=PolynomialRing(QQ,names=('t','s'));tt,ss=R2.gens();P=PolynomialRing(QQ,'s');s=P.gen();tm=sum(map(QQ,old['box']['t']))/2
sub=lambda f:P(R2(f)(tm,s));period=vector(P,[sub(f)for f in old['full85_periods']]);R=sub(old['radius']);u=vector(P,[sub(f)for f in old['scaled324']]);n=vector(ZZ,old['actual_integer_periods']);act=[tuple(z)for z in old['active_bounds']];free=[i for i in range(324)if i not in dict(act)]
def endpoint(maximize):
 lp=MixedIntegerLinearProgram(maximization=maximize,solver='PPL');v=lp.new_variable(nonnegative=False);svar=v[len(rows)];lp.add_constraint(svar>=-1);lp.add_constraint(svar<=1)
 for i in free:
  for sg in [-1,1]:f=R-sg*u[i];lp.add_constraint(f[0]+f[1]*svar>=0)
  lp.add_constraint(sum(B[j,i]*v[j]for j in range(len(rows)))==-2*(u[i][0]+u[i][1]*svar))
 for i,sg in act:lp.add_constraint(sg*(2*(u[i][0]+u[i][1]*svar)+sum(B[j,i]*v[j]for j in range(len(rows))))<=0)
 lp.set_objective(svar);lp.solve();z=lp.get_values(v);return QQ(z[len(rows)]),vector(QQ,[z.get(j,0)for j in range(len(rows))])
lo,l0=endpoint(False);hi,l1=endpoint(True);print('exact transverse KKT',float(lo),float(hi),flush=True);assert lo<0<hi and hi<1
lm=vector(P,l0)+(s-lo)/(hi-lo)*vector(P,l1-l0);grad=2*u+B.T*lm
assert A*vector(P,[u[i]*w[i]for i in range(324)])==period-n
assert all(grad[i]==0 for i in free)
# Full original integer-box enumeration on the transverse segment; stop at a global support if earlier.
norms=[sum(abs(A[i,j])*w[j]for j in range(324))for i in range(85)]
boxes=[range(ceil(min((period[i]-norms[i]*R)(0),(period[i]-norms[i]*R)(hi))),floor(max((period[i]+norms[i]*R)(0),(period[i]+norms[i]*R)(hi)))+1)for i in range(85)]
sectors=[list(z)for z in product(*boxes)if sum(z[:81])==0];ys=[vector(QQ,z['dual'])for z in old['all_sector_duals']];cert=[];end=hi
for nn in sectors:
 choices=[]
 for y in ys:
  gap=y*(period-vector(ZZ,nn))-R
  if gap(0)>=0:
   cap=min(hi,-gap[0]/gap[1])if gap[1]<0 else hi
   if cap>0:choices.append((cap,gap,y))
 assert choices,'missing radius support'
 cap,gap,y=max(choices,key=lambda z:z[0]);assert sum(abs(v)*w[i]for i,v in enumerate(A.T*y))<=1;end=min(end,cap);cert.append({'integer_periods':nn,'dual':list(map(str,y)),'gap':str(gap),'valid_through':str(cap)})
E=u*u;gaps=[{'index':z['index'],'gap':str(sub(z['gap'])),'endpoint_min':str(min(sub(z['gap'])(0),sub(z['gap'])(end)))}for z in old['all80_secondary_gaps']]
assert all(QQ(z['endpoint_min'])>0 for z in gaps)
primal=[[i,sg]for i in free for sg in [-1,1]if(R-sg*u[i])(hi)==0];duals=[[i,sg]for i,sg in act if grad[i](hi)==0];assert primal or duals
outside=hi+min(hi/100,QQ(1)/1000000);bad=[[i,str(u[i](outside)),str(R(outside))]for i in free if abs(u[i](outside))>R(outside)]
out={'schema':'Theory410OriginalWork2TransverseWall-v1','fixed_t':str(tm),'full85_periods':list(map(str,period)),'radius':str(R),'integer_periods':list(n),'KKT_interval':list(map(str,[lo,hi])),'globally_certified_interval':list(map(str,[0,end])),'scaled324':list(map(str,u)),'multipliers':list(map(str,lm)),'active_bounds':act,'first_positive_transverse_wall':str(hi),'first_positive_transverse_wall_approx':float(hi),'primal_events':primal,'zero_active_multipliers':duals,'all_sector_duals':cert,'all80_secondary_gaps':gaps,'energy':str(E),'beyond_wall_old_branch_failure':{'parameter':str(outside),'violations':bad},'actual_first_wall_global':end==hi,'proof':'Exact PPL eliminates all equality multipliers, not a chosen dual interpolation. Complete integer boxes and81norm-one supports,80secondary gaps certify global optimum on saved segment. If primal events occur the old formula becomes infeasible beyond wall.','remaining':'Construct a successor active-set branch beyond this transverse wall; general84parameter fan and actual geometric markmatrix remain.','automatic_promotions':0}
(D/'work2-transverse-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n');print('PASS transverse',float(hi),'global',end==hi,'primal',primal,'beyond',len(bad),'sectors',len(sectors))
