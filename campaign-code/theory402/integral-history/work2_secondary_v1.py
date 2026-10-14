from sage.all import *
from pathlib import Path
from itertools import product
import json,gzip
D=Path(__file__).parent
s=Path('campaign-code/theory386/integral-history/work2_metric_v1.py').read_text();ns={'__file__':__file__};exec(s[:s.index('out=[]')],ns);A,Ar,rows=[ns[k]for k in ['A','Ar','rows']]
w=vector(QQ,[1+QQ(i%3)/5 for i in range(324)]);B=Ar*matrix.diagonal(w);P=PolynomialRing(QQ,'t');t=P.gen();R=(54800-t)/940000
old=json.load(open('campaign-code/theory400/integral-history/work2-next-wall-v1.json'));ox=vector(P,[P(v)for v in old['full324']]);oldall=json.load(gzip.open('campaign-code/theory395/integral-history/work2-all1170-v1.json.gz','rt'));on=vector(QQ,oldall['all_secondary_results'][oldall['winner_indices'][0]]['integer_periods']);period=A*ox+on
raw=json.load(gzip.open('campaign-code/theory401/integral-history/work2-all2800-v1.json.gz','rt'));win=raw['all_secondary_results'][raw['winner_indices'][0]];n=vector(QQ,win['integer_periods']);act=[tuple(z)for z in win['active_bounds']];free=[i for i in range(324)if i not in dict(act)];BF=B.matrix_from_columns(free);ind=list(BF.transpose().pivots());T=BF.matrix_from_rows(ind);G=T.transpose()*(T*T.transpose()).inverse();rhs=vector(P,[period[i]-n[i]for i in rows])-sum((B.column(i)*sg*R for i,sg in act),vector(P,len(rows)));u=vector(P,324)
for i,v in zip(free,G*vector(P,[rhs[j]for j in ind])):u[i]=v
for i,sg in act:u[i]=sg*R
assert A*vector(P,[u[i]*w[i]for i in range(324)])==period-n
assert vector(QQ,[q(2800)for q in u])==vector(QQ,win['scaled_minimizer'])
from sage.numerical.mip import MixedIntegerLinearProgram
def endpoint(maximize):
 lp=MixedIntegerLinearProgram(maximization=maximize,solver='PPL');v=lp.new_variable(nonnegative=False);tt=v[len(rows)]
 lp.add_constraint(tt>=0);lp.add_constraint(tt<=54800)
 for i in free:
  for sg in[-1,1]:lp.add_constraint((R-sg*u[i])[0]+(R-sg*u[i])[1]*tt>=0)
  lp.add_constraint(sum(B[j,i]*v[j]for j in range(len(rows)))==-2*(u[i][0]+u[i][1]*tt))
 for i,sg in act:lp.add_constraint(sg*(2*(u[i][0]+u[i][1]*tt)+sum(B[j,i]*v[j]for j in range(len(rows))))<=0)
 lp.set_objective(tt);lp.solve();z=lp.get_values(v);return QQ(z[len(rows)]),vector(QQ,[z.get(j,0)for j in range(len(rows))])
lo,l0=endpoint(False);hi,l1=endpoint(True);assert lo<=2800<=hi
lm=vector(P,l0)+(t-lo)/(hi-lo)*vector(P,l1-l0);g=2*u+B.transpose()*lm
assert all(g[i]==0 for i in free);assert all(-sg*g[i](e)>=0 for i,sg in act for e in[lo,hi]);assert all(abs(u[i](e))<=R(e)for i in range(324)for e in[lo,hi]);print('KKT interval',lo,hi,float(lo),float(hi),flush=True)
E=u*u;dp=vector(QQ,[q[1]for q in period]);gaps=[]
for z in raw['all_secondary_results']:
 if z['index']==win['index']:continue
 vv=vector(QQ,z['scaled_minimizer']);ll=vector(QQ,z['equality_multipliers']);gg=2*vv+B.transpose()*ll;mu=[-sg*gg[i]for i,sg in z['active_bounds']];lower=P(QQ(z['energy']))-(t-2800)*(sum(ll[k]*dp[i]for k,i in enumerate(rows))+sum(mu)*R[1]);gap=lower-E;gaps.append(dict(index=z['index'],lower=str(lower),gap=str(gap),endpoint_min=str(min(gap(lo),gap(hi)))))
# Integer boxes and exact duals constrain global radius; split at the historical sector switch.
wall=QQ(967600)/347;gl=max(lo,wall);gh=hi;norms=[sum(abs(A[i,j])*w[j]for j in range(324))for i in range(85)]
boxes=[list(range(ceil(min((period[i]-norms[i]*R)(gl),(period[i]-norms[i]*R)(gh))),floor(max((period[i]+norms[i]*R)(gl),(period[i]+norms[i]*R)(gh)))+1))for i in range(85)];sectors=[list(z)for z in product(*boxes)if sum(z[:81])==0]
ys=[vector(QQ,z['dual'])for z in json.load(gzip.open('campaign-code/theory401/integral-history/work2-primary-2800-v1.json.gz','rt'))['solved_sectors']];ys +=[vector(QQ,y)for y in json.load(gzip.open('campaign-code/theory393/integral-history/work2-global-interval-v1.json.gz','rt'))['dual_vectors']];cert=[];uncovered=[]
for nn in sectors:
 found=False
 for y in ys:
  gap=y*(period-vector(QQ,nn))-R
  if min(gap(gl),gap(gh))>=0:cert.append({'integer_periods':nn,'dual':list(map(str,y)),'gap':str(gap),'endpoint_min':str(min(gap(gl),gap(gh)))});found=True;break
 if not found:uncovered.append(nn)
print('global dual cover',len(cert),'of',len(sectors),'all secondary gap positive',all(QQ(z['endpoint_min'])>0 for z in gaps),flush=True)
# Fully marked ordered profiles in the original weighted cochain metric.
U=vector(P,[q for q in u]);V=vector(P,[ox[i]/w[i]for i in range(324)]);Gram=matrix(P,[[U*U,U*V],[U*V,V*V]]);cm=matrix(P,[[0,1,1,1],[1,0,U*U,V*V],[1,U*U,0,(U-V)*(U-V)],[1,V*V,(U-V)*(U-V),0]]);assert cm.det()==-4*Gram.det()
wall_data={'parameter':str(wall),'branch_KKT_at_wall':bool(lo<=wall<=hi),'old_energy':str((V*V)(wall)),'new_branch_energy':str(E(wall)),'difference_new_minus_old':str((E-V*V)(wall)),'original_85marks':list(map(str,[q(wall)for q in period]))}
out={'schema':'Theory402Work2NewSecondaryBranch-v1','actual_receiver':'original85by324 weighted Work2','integer_periods':list(n),'active_bounds':act,'exact_KKT_interval':[str(lo),str(hi)],'global_primary_interval_tested':[str(gl),str(gh)],'all_boxes':boxes,'complete_sector_count':len(sectors),'dual_cover':cert,'uncovered_sectors':uncovered,'all80_supporting_secondary_gaps':gaps,'all80_gaps_positive_whole_interval':all(QQ(z['endpoint_min'])>0 for z in gaps),'full324_original_minimizer':list(map(str,[q*w[i]for i,q in enumerate(u)])),'scaled_minimizer':list(map(str,u)),'radius':str(R),'energy':str(E),'full85_periods':list(map(str,period)),'endpoint_multipliers':[list(map(str,l0)),list(map(str,l1))],'endpoint_new_primal_events':[[i,sg]for i in free for sg in[-1,1]if (R-sg*u[i])(hi)==0],'endpoint_zero_active_multipliers':[[i,sg]for i,sg in act if g[i](hi)==0],'ordered_Gram':[[str(q)for q in row]for row in Gram.rows()],'Cayley_Menger':str(cm.det()),'wall_comparison':wall_data,'guards':['Original weighted metric retained; root changed Markov metric is separate.','Fixed-sector global secondary follows KKT and strict convexity. All-sector conclusion requires complete dual cover and positive energy gaps, reported explicitly.','No original smooth metric/state/clock or generic84phase optimization inferred.'],'automatic_promotions':0}
(D/'work2-secondary-branch-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n');print('DONE',flush=True)
