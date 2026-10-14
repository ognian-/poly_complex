"""Moving-root derivatives of actual b1/b3 upper-bank endpoint periods."""
from sage.all import QQ,RealIntervalField
from pathlib import Path
import json,time
D=Path(__file__).resolve().parent;ROOT=D.parents[2];R=RealIntervalField(160)
src=(ROOT/'campaign-code/theory406/analytic/original_period_detail_v1.py').read_text();env={'R':R,'QQ':QQ};exec(src[src.index('class Jet:'):src.index('def integrand')],env);Jet=env['Jet']
v=list(map(QQ,['0','1/10','-1/10','1/5','0']))
def integrand(u0,u1,i,j,alpha,la0,la1):
 u=R(u0,u1);w=1-u;S=u**6+w**6;S=R(max(S.lower(),R(QQ(1)/32).lower()),S.upper());t=u**6/S
 la=Jet(R(la0,la1),1);roots=[Jet(k)+v[k]*la for k in range(5)];h=roots[i+1]-roots[i]
 x=roots[i]+h*t
 out=Jet(6*u**(5+6*alpha)*w**(5+6*alpha)*S**(-2-2*alpha))*h**(2*alpha+1)*((x-2)*(QQ(1)/2))**j
 for k in range(5):
  if k not in [i,i+1]:out*=((x-roots[k])if k<i else(roots[k]-x))**alpha
 return out
def integral(i,j,alpha,lo,hi,N):
 ans=[R(0),R(0),R(0)]
 for n in range(N):
  q=integrand(QQ(n)/N,QQ(n+1)/N,i,j,alpha,lo,hi)
  for k,z in enumerate([q.v,q.d,q.dd]):ans[k]+=z/N
 return ans
rows=[];start=time.perf_counter();N=256
for b in [1,3]:
 alpha=QQ(b-2)/6
 for i in range(4):
  for j in range(4):
   base=integral(i,j,alpha,0,0,N)
   changed=integral(i,j,alpha,QQ(1)/20,QQ(1)/20,N)
   tube=integral(i,j,alpha,0,QQ(1)/20,N)
   remainder=(R(abs(tube[2]).upper())*R(QQ(1)/20)**2/2).upper()
   predicted=base[0]+R(QQ(1)/20)*base[1]+R(-remainder,remainder)
   assert predicted.overlaps(changed[0])
   rows.append({'b':b,'interval':i,'monomial':j,'base_value':[str(base[0].lower()),str(base[0].upper())],'base_derivative':[str(base[1].lower()),str(base[1].upper())],'changed_lambda':'1/20','changed_value':[str(changed[0].lower()),str(changed[0].upper())],'uniform_second_derivative_bound':str(abs(tube[2]).upper()),'Taylor_remainder_bound':str(remainder),'Taylor_and_direct_enclosures_overlap':True})
out={'schema':'Theory408MovingOriginalPeriods-v1','automatic_promotions':0,'root_velocities':list(map(str,v)),'lambda_domain':['-1/10','1/10'],'minimum_adjacent_gap':'97/100','checks':rows,'interval_AD_calls':32*3*N,'wall_seconds':time.perf_counter()-start,
'formula':'r_k=k+lambda*v_k, h=r_(i+1)-r_i, x=r_i+h*u^6/S, S=u^6+(1-u)^6. The exact regularized integrand is6[u(1-u)]^(5+6alpha) S^(-2-2alpha) h^(2alpha+1) ((x-2)/2)^j product_(k!=i,i+1)|x-r_k|^alpha.',
'branch':'Roots remain ordered with gap>=97/100 on the declared parameter interval. The same upper-bank branch has phase exp(i*pi*alpha*(4-i)); no branch crossing or change of sheet occurs.',
'derivative_authority':'Interval automatic differentiation is in the actual moving parameter lambda after endpoint regularization; integral cell enclosure bounds value, first and second parameter derivatives. Uniform domination follows the positive nonadjacent gap and integer endpoint powers4 or6. The Taylor theorem has a certified second-derivative remainder. Direct/linear enclosure overlap is a consistency check, not by itself an equality theorem.',
'guards':['The32 derivative families are genuine geometric endpoint periods; binary Haar projections do not supply their Betti markings.','The full134 fixed marking is completed input. These are analytic family derivatives, not integral parallel transport or a relative cycle construction.','Octic periods, common conic complex/4177 embedding and actual geometric cochain/deRham maps remain separate.'],'native_composable':False}
(D/'moving-period-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS32 moving-root derivative/Taylor families',time.perf_counter()-start)
