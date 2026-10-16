"""Finite-prefix interval decisions for integer-shape Gamma GEM, global error budget.
Public: run-python.sh this.py request.json. Supplied bit prefixes define a cylinder;
external iid measure is an explicit premise. No physical iid producer is inferred.
"""
from sage.all import *
from pathlib import Path
import json,sys
D=Path(__file__).parent;R=RealBallField(160)
def gamma_cdf(a,x):return 1-(-x).exp()*sum(x**k/factorial(k)for k in range(a))
def quantile(a,p,tol):
 if not 0<p<1:raise ValueError('prefix touching unit interval boundary requires refinement')
 lo=QQ(0);hi=QQ(1);calls=0
 while gamma_cdf(a,R(hi)).lower()<=p:hi*=2;calls+=1
 if hi>10**6:raise ValueError('quantile work budget')
 while hi-lo>tol:
  mid=(lo+hi)/2;f=gamma_cdf(a,R(mid));calls+=1
  if f.upper()<p:lo=mid
  elif f.lower()>p:hi=mid
  else:raise ValueError('quantile comparison precision refusal')
 return lo,hi,calls
def prefix(z):
 if type(z)is not list or len(z)!=2 or any(type(q)is not int for q in z):raise ValueError('prefix must be exact[numerator,bits]')
 k,b=z
 if not 1<=b<=256 or not 0<k<2**b-1:raise ValueError('strict interior dyadic prefix required')
 return QQ(k)/2**b,QQ(k+1)/2**b,b

def schedule(alpha,j,delta):
 q=QQ(1)/4;h=QQ(1)/2**j;dj=delta/(j*(j+1));c=R(1+q).gamma()*alpha/q*R(QQ(3)/4)**q*R(1-2*q).gamma();ratio=QQ(alpha)/(alpha+q);n=0
 while (c*R(ratio)**n/R(h)**q).upper()>dj:
  n+=1
  if n>10000:raise ValueError('term work budget exhausted')
 return n,h,dj,c*R(ratio)**n/R(h)**q

def evaluate(z):
 if type(z)is not dict or set(z)!={'schema','receiver','alpha','selection_shape','attempt','global_error','prefixes'}or z['schema']!='Theory422GEMIntervalRequest-v1'or z['receiver']!='original-Gamma-GEM-external-iid':raise ValueError('exact receiver and schema required')
 alpha,a,j=[z[k]for k in ['alpha','selection_shape','attempt']]
 if any(type(v)is not int for v in [alpha,a,j])or not(1<=alpha<=4 and 1<=a<=4 and 1<=j<=32):raise ValueError('integer alpha,selection1..4 and attempt1..32 required')
 delta=QQ(z['global_error'])
 if not QQ(1)/10**9<=delta<=QQ(1)/10:raise ValueError('global error out of range')
 n,h,dj,tail=schedule(alpha,j,delta);M=2*n+2
 if len(z['prefixes'])!=M:raise ValueError('exact scheduled stream count '+str(M)+' required')
 ps=[prefix(q)for q in z['prefixes']];bits=max(q[2]for q in ps);tol=QQ(1)/2**(bits+8)
 gl,_,c1=quantile(alpha,ps[0][0],tol);_,gh,c2=quantile(alpha,ps[0][1],tol)
 ql,_,c3=quantile(a,ps[1][0],tol);_,qh,c4=quantile(a,ps[1][1],tol)
 rem=R(1);partial=R(0)
 for i in range(n):
  vl,vh,_=ps[2+2*i];yl,yh,_=ps[3+2*i]
  # R(center,radius): use midpoint radius, not endpoint plus width.
  Uv=R((vl+vh)/2,(vh-vl)/2);Uy=R((yl+yh)/2,(yh-yl)/2)
  V=1-(1-Uv)**(QQ(1)/alpha);X=R(QQ(3)/4)/(-Uy.log())**2
  partial+=rem*V*X;rem*=1-V
 Z=R((gl+gh)/2,(gh-gl)/2)*partial
 if Z.lower()>qh:decision='ACCEPT'
 elif Z.upper()+h<ql:decision='REJECT'
 else:decision='REFINE'
 K=M+bits-1;N=K*(K+1)//2;S=N*N+6*N+2+K*(K+1)*(K-1)//3+2*K
 return dict(schema='Theory422GEMIntervalOutput-v1',status='PASS',decision=decision,alpha=alpha,u=2*alpha,selection_shape=a,attempt=j,GEM_terms=n,streams=M,max_bits=bits,finite_Z_interval=[str(QQ(Z.lower())),str(QQ(Z.upper()))],Gamma_threshold_interval=[str(ql),str(qh)],tail_threshold=str(h),tail_probability_upper=str(QQ(tail.upper())),attempt_error_budget=str(dj),global_error_budget=str(delta),sum_all_attempt_budgets=str(delta),quantile_comparisons=c1+c2+c3+c4,recorder_cost=dict(phases=K,input_bits=N,source_steps=S,recorder_steps_upper=S*S+(13+2*K)*S),guard='Fixed original law and fixed deterministic schedule n_j,h_j,delta_j before data. For iid tape, any erroneous REJECT implies one of the unconditional tail events; union probability<=global_error. Arithmetic enclosures deterministic; ACCEPT exact. REFINE is no decision. This is not a posterior guarantee and provides no physical iid clock.',automatic_promotions=0,native_composable=False)
if __name__=='__main__':
 if len(sys.argv)>1:
  try:print(json.dumps(evaluate(json.load(open(sys.argv[1]))),indent=2))
  except(ValueError,TypeError,KeyError)as e:print(json.dumps(dict(status='REJECT-REQUEST',reason=str(e))));sys.exit(2)
 else:
  rows=[];requests=[]
  for alpha,a,j,selector,mark in [(1,1,1,QQ(1)/16,QQ(7)/8),(2,2,2,QQ(15)/16,QQ(1)/16),(3,2,3,QQ(1)/2,QQ(1)/2)]:
   n,*_=schedule(alpha,j,QQ(1)/1000);b=32;streams=[[int(QQ(1)/2*2**b),b],[int(selector*2**b),b]]
   for i in range(n):streams.extend([[int(QQ(1)/2*2**b),b],[int(mark*2**b),b]])
   req=dict(schema='Theory422GEMIntervalRequest-v1',receiver='original-Gamma-GEM-external-iid',alpha=alpha,selection_shape=a,attempt=j,global_error='1/1000',prefixes=streams);requests.append(req);rows.append(evaluate(req))
  refreq=dict(requests[2]);rr=rows[2];lo,hi=map(QQ,rr['finite_Z_interval']);pv=gamma_cdf(refreq['selection_shape'],R((lo+hi)/2+QQ(rr['tail_threshold'])/2));refreq['prefixes']=[list(p)for p in refreq['prefixes']];refreq['prefixes'][1]=[int(pv.mid()*2**32),32];refrow=evaluate(refreq);assert refrow['decision']=='REFINE';rows.append(refrow)
  hostile=[]
  for ch in [dict(receiver='deterministic-physical-tape'),dict(alpha=True),dict(prefixes=[]),dict(global_error='0')]:
   try:evaluate(dict(requests[0],**ch))
   except ValueError as e:hostile.append(str(e))
  assert len(hostile)==4 and rows[0]['decision']=='ACCEPT'and rows[1]['decision']=='REJECT'
  # A narrower, unseparated finite prefix must be retained as REFINE when it occurs.
  (D/'gem-interval-request-v1.json').write_text(json.dumps(requests[1],indent=2)+'\n')
  (D/'gem-interval-output-v1.json').write_text(json.dumps(dict(schema='Theory422GEMIntervalChecks-v1',status='PASS',rows=rows,hostiles=hostile,automatic_promotions=0),indent=2)+'\n');print('PASS',[(r['decision'],r['GEM_terms'],r['recorder_cost']['source_steps'])for r in rows])
