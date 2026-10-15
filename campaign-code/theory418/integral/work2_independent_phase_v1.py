from sage.all import *
from pathlib import Path
from itertools import product
from sage.numerical.mip import MixedIntegerLinearProgram
import json
D=Path(__file__).parent;src=Path('campaign-code/theory386/integral-history/work2_metric_v1.py').read_text();ns={'__file__':__file__};exec(src[:src.index('out=[]')],ns);A,Ar,rows=[ns[k]for k in ['A','Ar','rows']];w=vector(QQ,[1+QQ(i%3)/5 for i in range(324)]);B=Ar*diagonal_matrix(w)
old=json.load(open(D/'work2-next-dual-v1.json'));S=PolynomialRing(QQ,'s');mid=sum(map(QQ,old['KKT_interval']))/2;P=PolynomialRing(QQ,'q');q=P.gen();period=vector(P,[S(f)(mid)for f in old['full85_periods']]);period[81]+=q;R=P(S(old['radius'])(mid));n=vector(ZZ,old['integer_periods']);act=[tuple(z)for z in old['active_bounds']];free=[i for i in range(324)if i not in dict(act)]
BF=B.matrix_from_columns(free);ind=list(BF.T.pivots());T=BF.matrix_from_rows(ind);H=T.T*(T*T.T).inverse();rhs=vector(P,[period[i]-n[i]for i in rows])-sum((B.column(i)*sg*R for i,sg in act),vector(P,len(rows)));u=vector(P,324)
for i,v in zip(free,H*vector(P,[rhs[j]for j in ind])):u[i]=v
for i,sg in act:u[i]=sg*R
assert A*diagonal_matrix(w)*u==period-n
assert vector(QQ,[f(0)for f in u])==vector(QQ,[S(f)(mid)for f in old['scaled324']])
def endpoint(maxi):
 lp=MixedIntegerLinearProgram(maximization=maxi,solver='PPL');v=lp.new_variable(nonnegative=False);qq=v[len(rows)];lp.add_constraint(qq>=-QQ(1)/10);lp.add_constraint(qq<=QQ(1)/10)
 for i in free:
  for sg in [-1,1]:f=R-sg*u[i];lp.add_constraint(f[0]+f[1]*qq>=0)
  lp.add_constraint(sum(B[j,i]*v[j]for j in range(len(rows)))==-2*(u[i][0]+u[i][1]*qq))
 for i,sg in act:lp.add_constraint(sg*(2*(u[i][0]+u[i][1]*qq)+sum(B[j,i]*v[j]for j in range(len(rows))))<=0)
 lp.set_objective(qq);lp.solve();a=lp.get_values(v);return QQ(a[len(rows)]),vector(QQ,[a.get(j,0)for j in range(len(rows))])
lo,l0=endpoint(False);hi,l1=endpoint(True);assert lo<0<hi
# Freeze a rational inner interval, certifying every original sector and all lower energy bounds there.
rad=min(-lo,hi,QQ(1)/1000)/2;lo2,hi2=-rad,rad;lm=vector(P,l0)+(q-lo)/(hi-lo)*vector(P,l1-l0);grad=2*u+B.T*lm;assert all(grad[i]==0 for i in free)
for x in [lo,hi]:assert all(sg*grad[i](x)<=0 for i,sg in act)
norms=[sum(abs(A[i,j])*w[j]for j in range(324))for i in range(85)];boxes=[range(ceil(min((period[i]-norms[i]*R)(lo2),(period[i]-norms[i]*R)(hi2))),floor(max((period[i]+norms[i]*R)(lo2),(period[i]+norms[i]*R)(hi2)))+1)for i in range(85)];sectors=[list(z)for z in product(*boxes)if sum(z[:81])==0]
ys=[vector(QQ,z['dual'])for z in old['all_sector_duals']];cert=[];Ki=(B*B.T).inverse();energy=u*u;gaps=[]
for nn in sectors:
 good=[]
 for y in ys:
  gap=y*(period-vector(ZZ,nn))-R
  if min(gap(lo2),gap(hi2))>=0:good.append((gap,y))
 assert good
 gap,y=good[0];assert sum(abs(v)*w[i]for i,v in enumerate(A.T*y))<=1;cert.append({'integer_periods':nn,'dual':list(map(str,y)),'gap':str(gap)})
 if vector(ZZ,nn)!=n:
  bb=vector(P,[period[j]-nn[j]for j in rows]);g=bb*Ki*bb-energy;vals=[g(lo2),g(hi2)]
  if g[2]>0 and lo2<=-g[1]/(2*g[2])<=hi2:vals.append(g(-g[1]/(2*g[2])))
  assert min(vals)>0;gaps.append({'integer_periods':nn,'gap':str(g),'exact_interval_minimum':str(min(vals))})
assert len(sectors)==81 and len(gaps)==80
out=dict(schema='Theory418OriginalIndependentCompactPhase-v1',status='PASS',automatic_promotions=0,base_line_s=str(mid),changed_original_period_index=81,phase='period81=1/9+q; everyotheroriginalperiod retained at pinnedmidpoint',full85_periods=list(map(str,period)),KKT_interval=list(map(str,[lo,hi])),all_sector_certified_interval=list(map(str,[lo2,hi2])),original_scaled324=list(map(str,u)),equality_multipliers=list(map(str,lm)),active_bounds=act,radius=str(R),energy=str(energy),all81_radius_supports=cert,all80_secondary_gaps=gaps,independent_from_previous_residue_phase=True,remaining='Full84parameter phase fan and changed primaryweights remain. This is an actual independent compact-period line with allsector verification, not merely another sample on oldline.')
(D/'work2-independent-phase-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n');print('PASS independent compactphase',float(lo),float(hi),'certified',float(lo2),float(hi2),flush=True)
