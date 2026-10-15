"""Whole-interval positivity on the original B81 via Bernstein enclosure."""
from sage.all import *
from pathlib import Path
import json,time
D=Path(__file__).parent;start=time.monotonic();R=RealBallField(160)
B=matrix(QQ,json.load(open('campaign-code/theory415/integral-history/actual-graph-bidomain-v1.json'))['bidomain_matrix']);I=identity_matrix(R,81);C=12*I-B.change_ring(R);N=40
powers=[I]
for k in range(1,N+1):powers.append(powers[-1]*C/k)
# For p(t)=sum C^k t^k/k!, convert every matrix entry simultaneously to Bernstein.
def patch(a,b):
 h=b-a
 aa=[sum((R(binomial(k,j))*R(a)**(k-j)*R(h)**j*powers[k]for k in range(j,N+1)),matrix(R,81))for j in range(N+1)]
 bb=[sum((R(QQ(binomial(j,k))/binomial(N,k))*aa[k]for k in range(j+1)),matrix(R,81))for j in range(N+1)]
 low=min(v.lower()for M in bb for v in M.list()); rem=R(12*b)**(N+1)/factorial(N+1)/(1-R(12*b)/(N+2))
 ok=low>rem.upper()
 return {'interval':[str(a),str(b)],'bernstein_min_lower':str(QQ(low)),'unscaled_remainder_upper':str(QQ(rem.upper())),'heat_entry_lower':str(QQ(((-12*R(b)).exp()*(R(low)-rem)).lower())),'pass':bool(ok)}
rows=[];queue=[(QQ(1)/10,QQ(1)/5)]
while queue:
 a,b=queue.pop();r=patch(a,b)
 if r['pass']:rows.append(r);print('PASS patch',a,b,flush=True)
 elif b-a>QQ(1)/10000:queue.extend([(a,(a+b)/2),((a+b)/2,b)])
 else:raise AssertionError('bounded interval certificate failed')
assert all(r['pass']for r in rows)
out={'schema':'Theory417ActualB81ContinuousPositivity-v1','status':'PASS','receiver':'Exact original noncommuting 81vertex B and coordinate cone; uniform stationary state.','polynomial_degree':N,'patches':sorted(rows,key=lambda r:QQ(r['interval'][0])),'conclusion':'exp(-tB) is strictly entrywise positive for every real t>=1/10.','proof':'Bernstein convex-hull bound certifies all entries on [1/10,1/5]. For t>=1/10 choose integer n>=0 and s in[1/10,1/5) with t=n/10+s; exp(-tB)=exp(-B/10)^n exp(-sB) is strictly positive.','negative_inherited':'At1/20 one actual entry is negative; used as fixed input, not replay credit.','nonclaims':['sharp onset time','coordinate Markov generator at t0','instantaneous entropy production','state-preserving identity map to unequal40/41PFpi','original physical clock'], 'automatic_promotions':0,'native_composable':False,'runtime_seconds':time.monotonic()-start}
(D/'bidomain-continuous-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS all real t>=1/10',time.monotonic()-start)
