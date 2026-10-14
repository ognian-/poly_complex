"""Independent product/log derivative enclosure at changed 96-cell budget."""
from pathlib import Path
from sage.all import QQ,RealIntervalField
import json,time
D=Path(__file__).resolve().parent;ROOT=D.parents[2];R=RealIntervalField(180)

def value_second(a,b,i,j):
 u=R(a,b);S=3*(u-R(1)/2)**2+R(1)/4;Sp=6*u-3
 x=i+u**3/S
 xp=3*u**2*(1-u)**2/S**2
 xpp=6*u*(1-u)*(1-2*u)/S**2-6*u**2*(1-u)**2*Sp/S**3
 p=x**j;pp=0 if j==0 else j*x**(j-1)*xp
 ppp=0 if j==0 else j*x**(j-1)*xpp
 if j>=2:ppp+=j*(j-1)*x**(j-2)*xp**2
 n=3*u*(1-u)*p
 np=3*(1-2*u)*p+3*u*(1-u)*pp
 npp=-6*p+6*(1-2*u)*pp+3*u*(1-u)*ppp
 g=S**(-QQ(4)/3);l=-QQ(4)/3*Sp/S;lp=-QQ(4)/3*(6/S-(Sp/S)**2)
 for k in range(5):
  if k in [i,i+1]:continue
  sign=1 if k<i else -1
  d=sign*(x-k);dp=sign*xp;dpp=sign*xpp
  assert d.lower()>0
  g*=d**(-QQ(1)/3);l-=QQ(1)/3*dp/d;lp-=QQ(1)/3*(dpp/d-(dp/d)**2)
 return n*g,g*(npp+2*np*l+n*(lp+l*l))
old=json.loads((ROOT/'campaign-code/theory406/analytic/original-period-detail-output-v1.json').read_text())
rows=[];N=96;start=time.perf_counter()
for i in range(4):
 for j in range(4):
  v=R(0)
  for cell in range(N):
   a,b=QQ(cell)/N,QQ(cell+1)/N;m=(a+b)/2
   center=value_second(m,m,i,j)[0]/N
   error=abs(value_second(a,b,i,j)[1]).upper()/(24*N**3)
   v+=center+R(-error,error)
  for oldrow in old['checks']:
   author=R(*oldrow['matrix'][i][j]);assert v.overlaps(author)
  rows.append({'interval':i,'monomial':j,'independent_enclosure':[str(v.lower()),str(v.upper())],'overlaps_authored_64_and_128':True})
out={'schema':'Theory406IndependentOriginalPeriodEnclosure-v1','cells':N,'integrals':16,'midpoint_calls':16*N,'interval_second_derivative_calls':16*N,'seconds':time.perf_counter()-start,'checks':rows,'method':'Independent explicit x prime/x second and product logarithmic derivatives, not the authored Jet implementation. Midpoint error h^3 sup|f second|/24.','rank_authority':'Independent exact ordered-Vandermonde proof; the interval matrix determinant is not needed.','branch_guard':'Independent intervalwise branches only; no global Pham marking inferred.','automatic_promotions':0}
(D/'independent-period-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS16 independent original endpoint enclosures at96cells and explicit true costs')
