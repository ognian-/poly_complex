from pathlib import Path
import json,gzip
from sage.all import matrix,vector,QQ,PolynomialRing
D=Path(__file__).parent;O=Path('campaign-code/theory393/integral-history');P=PolynomialRing(QQ,'t');t=P.gen()
r=json.load(gzip.open(D/'work2-strict-continuation-v1.json.gz','rt'));old=json.load(gzip.open(O/'work2-pivot-samples-v1.json.gz','rt'))['points'][-1];w=[QQ(1)+QQ(i%3)/5 for i in range(324)]
s=Path('campaign-code/theory386/integral-history/work2_metric_v1.py').read_text();ns={'__file__':__file__};exec(s[:s.index('out=[]')],ns);A,Ar,rows=[ns[k]for k in ['A','Ar','rows']];B=Ar*matrix.diagonal(w)
z=r['branches'][r['secondary_unique_winner']];end=QQ(z['right']);u=vector(P,[P(x)for x in z['u']]);E=P(z['energy']);rad=(54800-t)/980000
r355=json.load(gzip.open(O/'work2-primary-wall-355-v1.json.gz','rt'));r356=json.load(gzip.open(O/'work2-primary-wall-356-v1.json.gz','rt'));pa=vector(QQ,r355['periods']);dp=vector(QQ,r356['periods'])-pa;period=vector(P,pa)+(t-355)*vector(P,dp)
comparisons=[]
for i,b in enumerate(old['sector_metrics']):
 if i==z['index']:continue
 u0=vector(QQ,b['scaled_minimizer']);lm=vector(QQ,b['equality_multipliers']);g=2*u0+B.transpose()*lm;mus=[-sg*g[j]for j,sg in b['active_bounds']];assert all(a>=0 for a in mus)
 lower=P(QQ(b['energy']))-(t-1157)*(sum(lm[k]*dp[j]for k,j in enumerate(rows))+sum(mus)*rad[1]);q=lower-E
 vals=[q(1157),q(end)];assert min(vals)>0
 comparisons.append(dict(index=i,fixed_KKT_dual_energy_lower_bound=str(lower),winner_gap_endpoint_min=str(min(vals))))
# Original six duals strictly exclude every one of the162 non-right sectors over the new interval.
glob=json.load(gzip.open(O/'work2-global-interval-v1.json.gz','rt'));ys=[vector(QQ,y)for y in glob['dual_vectors']];excluded=[]
rights={tuple(b['integer_periods'])for b in old['sector_metrics']}
for rec in glob['all_sector_lower_bound_cover']:
 n=rec['integer_periods'];lo,hi=QQ(1157),end
 for y in ys:
  q=sum((period[i]-n[i])*y[i]for i in range(85))-rad;a,b=q[0],q[1]
  if b>0:hi=min(hi,-a/b)
  elif b<0:lo=max(lo,-a/b)
  elif a>0:lo,hi=QQ(1),QQ(0);break
 if tuple(n)not in rights:assert lo>hi;excluded.append(n)
# Bound every prospective radius<=1/18 competitor by the original boxes on extended interval.
from math import ceil,floor
norms=[sum(abs(A[i,j])*w[j]for j in range(324))for i in range(85)]
for i,box in enumerate(glob['integer_boxes']):
 new=list(range(ceil(min(period[i](355),period[i](end))-norms[i]/18),floor(max(period[i](355),period[i](end))+norms[i]/18)+1));assert new==box
assert A*vector(P,[u[i]*w[i]for i in range(324)])==vector(P,[period[i]-z['integer_periods'][i]for i in range(85)])
# New active cell42 hits its lower bound. Solve the next fixed face with42 active, to right of the event.
act=tuple([tuple(v)for v in z['active_bounds']]+[(42,-1)]);free=[i for i in range(324)if i not in{j for j,sg in act}];BF=B.matrix_from_columns(free);ind=list(BF.transpose().pivots());T=BF.matrix_from_rows(ind);inv=(T*T.transpose()).inverse();bp=vector(P,[period[i]-z['integer_periods'][i]for i in rows]);rhs=bp-sum((B.column(i)*sg*rad for i,sg in act),vector(P,B.nrows()));uf=T.transpose()*inv*vector(P,[rhs[i]for i in ind]);un=vector(P,324)
for i,sg in act:un[i]=sg*rad
for i,v in zip(free,uf):un[i]=v
assert vector(QQ,[p(end)for p in un])==vector(QQ,[p(end)for p in u]); next_residual=B*un-bp
# Equality multiplier nullspace may need separate LP; the primitive boundary and primal next-face branch are exact.
next_events=[]
for i in free:
 for sg in[-1,1]:
  q=rad-sg*un[i];assert q(end)>=0
  if q[1]<0 and -q[0]/q[1]>end:next_events.append((-q[0]/q[1],i,sg))
next_bound=min(x[0]for x in next_events)
out=dict(schema='Theory394Work2WinnerEvent-v1',tests=[1,55],global_secondary_winner_index=z['index'],global_interval=['1157',str(end)],first_winner_face_event={'coordinate':42,'bound':-1,'parameter':str(end)},proof='Original integer boxes remain identical through event; six duals exclude every162 other primary sector. Winner exactKKT attainsprimaryradius. Fixed feasible KKTdual energy lower bounds strictly dominate winnerenergy in all80 other sectors throughout (quadraticconcave gap hasendpointminimum). Thereforeglobalunique secondarywinner ontheentireinterval.',all80_energy_certificates=comparisons,all162_primary_exclusions=excluded,winner_full324_unscaled=[str(u[i]*w[i])for i in range(324)],next_face_primal=list(map(str,un)),next_face_primal_right=str(next_bound),next_face_KKT_status='Candidate next face does not satisfy all equality rows beyond event; release/pivot required before any nextface optimum.',next_face_equality_residual=list(map(str,next_residual)),next_face_valid=not bool(next_residual),degenerate_certificate_guard='Some inherited nonwinner equality-multiplier choices lose sign immediatelyat1157 although noactualprimalfaceeventis established. Their artifactright1157is acertificateboundary, not amathematicalchamberwall.',full95_guard='Actual85periods and full324orderedcoordinates retained;95geometricmapsremain separate.',automatic_promotions=0)
(D/'work2-winner-event-v1.json.gz').write_bytes(gzip.compress(json.dumps(out,sort_keys=True).encode(),mtime=0));print('true winner event',end,'next primal',next_bound)
