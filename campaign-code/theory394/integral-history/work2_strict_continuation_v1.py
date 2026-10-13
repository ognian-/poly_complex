from pathlib import Path
from fractions import Fraction
from itertools import product
import gzip,json,time
from sage.all import matrix,vector,QQ,PolynomialRing
D=Path(__file__).parent;OLD=Path('campaign-code/theory393/integral-history')
read=lambda n:json.load(gzip.open(OLD/n,'rt'))
s=Path('campaign-code/theory386/integral-history/work2_metric_v1.py').read_text();ns={'__file__':str(D/'driver.py')};exec(s[:s.index('out=[]')],ns)
A,Ar,rows=[ns[k]for k in ['A','Ar','rows']];weights=[QQ(1)+QQ(i%3)/5 for i in range(324)];B=Ar*matrix.diagonal(weights)
r=read('work2-global-interval-v1.json.gz');r355=read('work2-primary-wall-355-v1.json.gz');r356=read('work2-primary-wall-356-v1.json.gz');samples=read('work2-pivot-samples-v1.json.gz');last=samples['points'][-1]
P=PolynomialRing(QQ,'t');t=P.gen();pa=vector(QQ,r355['periods']);dp=vector(QQ,r356['periods'])-pa;period=vector(P,pa)+(t-355)*vector(P,dp);ys=[vector(QQ,y)for y in r['dual_vectors']];wall=QQ(3200)/9
out=[]
for lo,hi,rad,label in [(QQ(355),wall,P(r['radii']['left']),'left'),(wall,QQ(1157),P(r['radii']['right']),'right')]:
 kept=[];excluded=[];isolated=[]
 for nrec in r['all_sector_lower_bound_cover']:
  n=nrec['integer_periods'];lower,upper=lo,hi;slacks=[]
  for y in ys:
   p=sum((period[i]-n[i])*y[i]for i in range(85))-rad;a,b=p[0],p[1];slacks.append(str(p))
   if b>0:upper=min(upper,-a/b)
   elif b<0:lower=max(lower,-a/b)
   elif a>0:lower,upper=QQ(1),QQ(0);break
  entry=dict(integer_periods=n,possible_tie_interval=[str(lower),str(upper)],dual_slacks=slacks)
  if lower<upper and lower<hi and upper>lo:kept.append(entry)
  elif lower==upper and lo<lower<hi:isolated.append(entry)
  else:excluded.append(entry)
 assert not isolated
 expected={tuple(x['integer_periods'])for x in (r355 if label=='left'else r356)['solved_sectors']if QQ(x['radius'])==QQ((r355 if label=='left'else r356)['feasible_radius'])}
 assert {tuple(x['integer_periods'])for x in kept}==expected
 out.append(dict(segment=[str(lo),str(hi)],open_segment=True,minimizing_count=len(kept),strictly_excluded_count=len(excluded),minimizers=kept,exclusions=excluded))
print('strict classification',[(x['minimizing_count'],x['strictly_excluded_count'])for x in out],flush=True)
# All 81 exact active-set branches starting from t=1157. Keep weighted coordinates u=x/w.
R=P(r['radii']['right']);dR=R[1];cache={};branches=[];global_bound=None
for index,z in enumerate(last['sector_metrics']):
 n=z['integer_periods'];u0=vector(QQ,z['scaled_minimizer']);lv0=vector(QQ,z['equality_multipliers']);act=tuple(tuple(v)for v in z['active_bounds']);free=[i for i in range(324)if i not in {i for i,sg in act}]
 if act not in cache:
  BF=B.matrix_from_columns(free);ind=list(BF.transpose().pivots());T=BF.matrix_from_rows(ind);inv=(T*T.transpose()).inverse();cache[act]=(free,ind,T,inv)
 free,ind,T,inv=cache[act];db=vector(QQ,[dp[i]for i in rows])-sum((B.column(i)*sg*dR for i,sg in act),vector(QQ,B.nrows()));dr=vector(QQ,[db[i]for i in ind]);du=vector(QQ,324);dlam=vector(QQ,len(lv0));uf=T.transpose()*inv*dr;lm=-2*inv*dr
 for i,sg in act:du[i]=sg*dR
 for i,v in zip(free,uf):du[i]=v
 for i,v in zip(ind,lm):dlam[i]=v
 u=vector(P,u0)+(t-1157)*vector(P,du);lv=vector(P,lv0)+(t-1157)*vector(P,dlam);grad=2*u+B.transpose()*lv
 assert B*u==vector(P,[period[i]-n[i]for i in rows]);assert all(grad[i]==0 for i in free)
 constraints=[]
 for i in free:
  for sg in [-1,1]:constraints.append((R-sg*u[i],['inactive-bound',i,sg]))
 for i,sg in act:constraints.append((-sg*grad[i],['active-multiplier',i,sg]))
 events=[]
 for q,tag in constraints:
  assert q(1157)>=0
  if q[1]<0:
   root=-q[0]/q[1]
   assert root>=1157
   if root>1157:events.append((root,tag))
   else:events.append((root,tag))
 end=min(x[0]for x in events)if events else None
 if end is not None:global_bound=end if global_bound is None else min(global_bound,end)
 branches.append(dict(index=index,integer_periods=n,u=list(map(str,u)),equality_multipliers=list(map(str,lv)),active_bounds=act,energy=str(u*u),right=str(end),events=[tag for q,tag in events if q==end],all85_verified=A*vector(P,[u[i]*weights[i]for i in range(324)])==vector(P,[period[i]-n[i]for i in range(85)])))
print('all81 next event',global_bound,'cache',len(cache),flush=True)
energies=[P(z['energy'])for z in branches];best=last['best_indices'];assert len(best)==1;win=best[0];cross=[]
for i,e in enumerate(energies):
 if i==win:continue
 q=e-energies[win]
 assert q(1157)>=0
 # Prove positivity throughout [1157, global_bound] by endpoints and convex vertex.
 vals=[q(1157),q(global_bound)]
 if q[2]>0:
  c=-q[1]/(2*q[2])
  if 1157<c<global_bound:vals.append(q(c))
 assert min(vals)>0
 cross.append(dict(sector=i,difference=str(q),minimum_at_tested_extrema=str(min(vals))))
res=dict(schema='Theory394Work2StrictContinuation-v1',tests=[1,55],anisotropic_weights='w_j=1+(j mod3)/5; u_j=x_j/w_j; radius=max abs(u)',strict_sector_classification=out,wall_count=186,secondary_start='1157',all81_common_right=str(global_bound),event_sectors=[b['index']for b in branches if QQ(b['right'])==global_bound],branches=branches,secondary_unique_winner=win,energy_exclusion=cross,next_event_scope='Earliest event among all81 secondary active branches; primary completeness past1157 requires separate new integer boxes/duals.',full95_guard='No unsupplied original geometric attachment is inferred.',automatic_promotions=0)
(D/'work2-strict-continuation-v1.json.gz').write_bytes(gzip.compress(json.dumps(res,sort_keys=True).encode(),mtime=0))
