"""Original infinite-mean clock: retained infinite perpetuity and certified truncation."""
from sage.all import QQ, RealBallField, matrix, prod
from pathlib import Path
import json
D=Path(__file__).resolve().parent; R=RealBallField(180)
p=QQ(1)/4;b=QQ(3)/4
Kp=R(b)**p*R(1+p).gamma()*R(1-2*p).gamma()
rows=[]
for u,eps,delta in [(QQ(5),QQ(1)/10,QQ(1)/100),(QQ(7)/3,QQ(1)/100,QQ(1)/1000),(QQ(2),QQ(1)/1000,QQ(1)/100)]:
 m=u/2;r=m/(m+p);N=0
 def bound(N):return Kp*R(r)**(N+1)/(1-r)/R(eps)**p
 while not bound(N)<delta:N+=1
 assert bound(N)<delta and (N==0 or not bound(N-1)<delta)
 rows.append({'u':str(u),'m':str(m),'fractional_power':str(p),'epsilon':str(eps),'failure_probability':str(delta),'terms':N,'tail_probability_upper':str(bound(N).upper()),'retained_independent_uniform_streams':3*N,'unread_future_retained':True})
# Independent exact kernel-minor surprise: source Cauchy/total positivity mechanism.
c=[QQ(1)/4,QQ(1)/2,QQ(1),QQ(2)];y=[QQ(1),QQ(2),QQ(3),QQ(4)];a=[z*z/b for z in y]
M=matrix(QQ,[[ci/(ci+aj) for aj in a] for ci in c])
formula=prod(c)*prod(c[j]-c[i] for i in range(4) for j in range(i+1,4))*prod(a[j]-a[i] for i in range(4) for j in range(i+1,4))/prod(ci+aj for ci in c for aj in a)
assert M.det()==formula>0
H=matrix(QQ,M);H[1]=H[0];assert H.det()==0
out={'schema':'Theory409OriginalGammaPerpetuity-v1','automatic_promotions':0,'law':'X_u=sum_i (product_j<=i U_j^(2/u))*(3/4)*(-log V_i)/(-log W_i)^2; all U,V,W independent uniform(0,1)','Laplace_transform':'exp[-(u/2) E log(1+(3/4)s/Y^2)], Y exponential(1), the literal original clock','fractional_jump_moment':str(Kp),'truncation_checks':rows,'hostile_controls':[{'request':'use p=1 fractional moment','status':'REJECT','reason':'E Y^(-2) diverges; original law has infinite mean'},{'request':'discard/resample future streams after truncation','status':'REJECT','reason':'future carries the retained residual law and initialized history'}],'total_positive_kernel':{'c':list(map(str,c)),'y':list(map(str,y)),'determinant':str(formula),'duplicate_observer_determinant':'0','boundary':'Strict total positivity of the scalar resolvent kernel does not prove a four-parameter Jacobian determinant or global inverse; log-k/r score columns require the separate actual computation.'},'native_composable':False,'residual':'Actual retained probability-space construction and finite-error term count; log, real powers and law-limit semantics are not yet compiled into the original native seven rules. Incomplete-Gamma-selected law is not substituted.'}
(D/'gamma-perpetuity-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS original Gamma perpetuity finite-error counts',*[r['terms'] for r in rows],'and exact Cauchy kernel hostile')
