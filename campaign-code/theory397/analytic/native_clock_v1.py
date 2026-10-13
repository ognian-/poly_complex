from pathlib import Path
from fractions import Fraction as Q
import gzip,json,hashlib,itertools
import sympy as s
D=Path(__file__).parent;p=Path('campaign-code/theory397/integral-history/two-independent-selectors-v1.json.gz');data=json.load(gzip.open(p,'rt'))
hist={};observed={}
for r in data['rows']:
 lo,hi=map(Q,r['h_interval']);assert (hi-lo)/2==Q(r['conditional_mass'])==Q(1,2916)
 assert r['native']['full_inverse'] and r['native']['status']=='accepted'
 g=tuple(r['graphs']);bits=tuple(r['bits']);hist.setdefault(g,{})[bits]=hist.setdefault(g,{}).get(bits,Q(0))+Q(r['conditional_given_graphs'])
 A=1+bits[0];B=1+bits[1];C=1+bits[0]+bits[1];z=(Q(A,B),Q(A,C));observed[z]=observed.get(z,Q(0))+Q(r['conditional_mass'])
expect={(1,1):Q(16,81),(1,0):Q(20,81),(0,1):Q(20,81),(0,0):Q(25,81)};assert len(hist)==36 and all(v==expect for v in hist.values())
mx=sum(x*p for (x,y),p in observed.items());my=sum(y*p for(x,y),p in observed.items());xy=sum(x*y*p for(x,y),p in observed.items());cov=xy-mx*my;assert cov!=0
# Levy-Ciesielski covariance at changed exact dyadic clock observations.
times=[Q(1,16),Q(3,16),Q(5,8),Q(13,16),Q(1)]
def tent(x):return max(Q(0),1-abs(2*x-1))
def covariance(t,u):
 return t*u+sum(Q(1,2**(n+2))*tent(2**n*t-k)*tent(2**n*u-k) for n in range(4)for k in range(2**n))
cv=[[covariance(t,u)for u in times]for t in times];assert all(cv[i][j]==min(t,u)for i,t in enumerate(times)for j,u in enumerate(times))
x,y=s.symbols('x y');a=s.Rational(1,4);b=s.Rational(3,4);psi=(x-a)**2*(b-x)**2*s.sin(2*s.pi*y);curl=-s.diff(psi,x,2)-s.diff(psi,y,2);at=s.simplify(curl.subs({x:s.Rational(1,2),y:s.Rational(1,4)}));assert at!=0
out={'schema':'Theory397NativeJointLawAndMeasurableClock-v1','tests':[8,11,30,49,65],'producer_pin':{'path':str(p),'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size},'actual_native_rows_checked':len(data['rows']),'graphs_checked':len(hist),'joint_given_graphs':{str(k):str(v)for k,v in expect.items()},'shared_numerator':{'variables':'A=1+B1,B=1+B2,C=1+B1+B2; outputsA/B,A/C','joint':[{'outputs':list(map(str,k)),'mass':str(v)}for k,v in observed.items()],'covariance':str(cov),'not_independent':True},'growing_memory':data['growing_storage'],'measurable_postanchor_map':'Retain original diffuse Rprime=81R-floor81R after actual two selectors. Split its binary digits by a bijectionN→N×N into independent uniforms; inverse normal CDF gives independentGaussian coefficients. Levy-Ciesielski series defines BrownianB on[0,1], concatenate independent blocks for[0,infinity). Then Y_s=log(a)+s+sqrt2B_s, killedatfirstlog3, is the actual lower anchoredpostclocklaw.','dyadic_covariance_checks':{'times':list(map(str,times)),'matrix':[[str(z)for z in row]for row in cv]},'stopping_clock':'S=inf{s:Y_s=log3}, Eexp(-qS)=(a/3)^((-1+sqrt(1+4q))/2). Lamperti time tau(s)=integral_0^s exp(2Y_u)du recovers the post-anchor radial diffusion law; no originaldeterministicphysicalforceorbit is identified.','measurable_map_guard':'Uses the external retained diffuse Rprime, not finite native output. Supplies post-anchor law and its stopping mark only; pre-anchor entrance history, original physical semiconjugacy and native continuum execution remain missing.','nonautonomous_force_attempt':{'domain':'[1/4,3/4]xR/Z, density1+x, originalshearV plus chi(t)*(psi_y,-psi_x)/(1+x), chi0=0,chi_prime0=1','streamfunction':str(psi),'density_divergence':'0 exactly','boundary_normal_flow':'0 exactly','same_force_pressure_obstruction':'At0 allvelocity/spatialderivativesmatcholdsolution; new acceleration force difference has curl -Delta psi. Apressurecorrectionhaszerocurl, so unchangedprescribedforce cannot supportthiskick.','curl_at_center':str(at)},'automatic_promotions':0,'native_composition':False,'native_execution_credit_owner':'integral-history'}
(D/'native-clock-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('actualnative',len(data['rows']),'sharedcovariance',cov,'Brownian covariance25','forcecurl',at)
