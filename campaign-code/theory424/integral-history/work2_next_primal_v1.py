from sage.all import *
from pathlib import Path
from itertools import product
import json,gzip
from sage.numerical.mip import MixedIntegerLinearProgram
D=Path(__file__).parent;s=Path('campaign-code/theory386/integral-history/work2_metric_v1.py').read_text();ns={'__file__':__file__};exec(s[:s.index('out=[]')],ns);A,Ar,rows=[ns[k]for k in ['A','Ar','rows']];w=vector(QQ,[1+QQ(i%3)/5 for i in range(324)]);B=Ar*diagonal_matrix(w)
old=json.load(open('campaign-code/theory423/integral-history/work2-next-dual-v1.json'));P=PolynomialRing(QQ,'s');s=P.gen();tm=QQ(old['fixed_t']);period=vector(P,[P(f)for f in old['full85_periods']]);R=P(old['radius']);n=vector(ZZ,old['integer_periods']);wall=QQ(old['first_positive_transverse_wall']);act=[tuple(z)for z in old['active_bounds']]+[(18,-1)];free=[i for i in range(324)if i not in dict(act)]
BF=B.matrix_from_columns(free);cc=sum((B.column(i)*sg for i,sg in act),vector(QQ,len(rows)));target=vector(P,[period[i]-n[i]for i in rows]);NK=BF.left_kernel().basis();assert len(NK)==1
q=NK[0];R=(q*target)/(q*cc);R=P(R);assert R(wall)==P(old['radius'])(wall)
yr=q/(q*cc);assert all(sg*(yr*B.column(i))>=0 for i,sg in act);assert sum(abs(yr*B.column(i))for i in range(324))==1
newdual=vector(QQ,85)
for j,i in enumerate(rows):newdual[i]=yr[j]
ind=list(BF.T.pivots());TT=BF.matrix_from_rows(ind);G=TT.T*(TT*TT.T).inverse();rhs=target-cc*R;u=vector(P,324)

for i,v in zip(free,G*vector(P,[rhs[j]for j in ind])):u[i]=v
for i,sg in act:u[i]=sg*R
print('111-radius',str(u[111]-R),flush=True)
assert all(u[i](wall)==P(old['scaled324'][i])(wall)for i in range(324))
def endpoint(maximize):
 lp=MixedIntegerLinearProgram(maximization=maximize,solver='PPL');v=lp.new_variable(nonnegative=False);svar=v[len(rows)];lp.add_constraint(svar>=-1);lp.add_constraint(svar<=1)
 for i in free:
  for sg in [-1,1]:f=R-sg*u[i];lp.add_constraint(f[0]+f[1]*svar>=0)
  lp.add_constraint(sum(B[j,i]*v[j]for j in range(len(rows)))==-2*(u[i][0]+u[i][1]*svar))
 for i,sg in act:lp.add_constraint(sg*(2*(u[i][0]+u[i][1]*svar)+sum(B[j,i]*v[j]for j in range(len(rows))))<=0)
 lp.set_objective(svar);lp.solve();z=lp.get_values(v);return QQ(z[len(rows)]),vector(QQ,[z.get(j,0)for j in range(len(rows))])
lo,l0=endpoint(False);hi,l1=endpoint(True);print('exact transverse KKT',float(lo),float(hi),flush=True);assert lo<=wall and hi>wall and hi<1;lo=wall
lm=vector(P,l0)+(s-lo)/(hi-lo)*vector(P,l1-l0);grad=2*u+B.T*lm
assert A*vector(P,[u[i]*w[i]for i in range(324)])==period-n
assert all(grad[i]==0 for i in free)
# Full original integer-box enumeration on the transverse segment; stop at a global support if earlier.
norms=[sum(abs(A[i,j])*w[j]for j in range(324))for i in range(85)]
boxes=[range(ceil(min((period[i]-norms[i]*R)(lo),(period[i]-norms[i]*R)(hi))),floor(max((period[i]+norms[i]*R)(lo),(period[i]+norms[i]*R)(hi)))+1)for i in range(85)]
sectors=[list(z)for z in product(*boxes)if sum(z[:81])==0];ys=[vector(QQ,z['dual'])for z in old['all_sector_duals']]+[newdual];cert=[];end=hi
for nn in sectors:
 choices=[]
 for y in ys:
  gap=y*(period-vector(ZZ,nn))-R
  if gap(lo)>=0:
   cap=min(hi,-gap[0]/gap[1])if gap[1]<0 else hi
   if cap>lo:choices.append((cap,gap,y))
 assert choices,'missing radius support'
 cap,gap,y=max(choices,key=lambda z:z[0]);assert sum(abs(v)*w[i]for i,v in enumerate(A.T*y))<=1;end=min(end,cap);cert.append({'integer_periods':nn,'dual':list(map(str,y)),'gap':str(gap),'valid_through':str(cap)})
E=u*u;Efirst=P(old['energy']);gaps=[{'index':z['index'],'gap':str(P(z['gap'])+Efirst-E),'endpoint_min':str(min((P(z['gap'])+Efirst-E)(lo),(P(z['gap'])+Efirst-E)(end)))}for z in old['all80_secondary_gaps']]
assert all(QQ(z['endpoint_min'])>0 for z in gaps)
primal=[[i,sg]for i in free for sg in [-1,1]if R-sg*u[i]!=0 and(R-sg*u[i])(hi)==0];duals=[[i,sg]for i,sg in act if grad[i](hi)==0];assert primal or duals
outside=hi+min(hi/100,QQ(1)/1000000);bad=[[i,str(u[i](outside)),str(R(outside))]for i in free if abs(u[i](outside))>R(outside)]
out={'schema':'Theory424OriginalWork218NegativeBranch-v1','fixed_t':str(tm),'full85_periods':list(map(str,period)),'radius':str(R),'radius_changed':R!=P(old['radius']),'new_radius_dual':list(map(str,newdual)),'integer_periods':list(n),'KKT_interval':list(map(str,[lo,hi])),'globally_certified_interval':list(map(str,[lo,end])),'scaled324':list(map(str,u)),'multipliers':list(map(str,lm)),'active_bounds':act,'first_positive_transverse_wall':str(hi),'previous_wall':str(wall),'adjoined_bounds':[[18,-1]],'first_positive_transverse_wall_approx':float(hi),'primal_events':primal,'zero_active_multipliers':duals,'all_sector_duals':cert,'all80_secondary_gaps':gaps,'energy':str(E),'beyond_wall_old_branch_failure':{'parameter':str(outside),'violations':bad},'actual_first_wall_global':end==hi,'proof':'Exact PPL eliminates all equality multipliers, not a chosen dual interpolation. Complete integer boxes and81norm-one supports,80secondary gaps certify global optimum on saved segment. If primal events occur the old formula becomes infeasible beyond wall.','remaining':'Construct a successor active-set branch beyond this transverse wall; general84parameter fan and actual geometric markmatrix remain.','automatic_promotions':0}
(D/'work2-next-dual-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n');print('PASS transverse',float(hi),'global',end==hi,'primal',primal,'beyond',len(bad),'sectors',len(sectors))
