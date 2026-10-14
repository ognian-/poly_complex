"""Independent numerical corroboration, separate from written/exact authority."""
from pathlib import Path
import json,math
import numpy as np
import scipy.linalg as la
import mpmath as mp
D=Path(__file__).resolve().parent;ROOT=D.parents[2];mp.mp.dps=45
Psi=lambda c:mp.quad(lambda y:mp.exp(-y)*mp.log1p(3*c/(4*y*y))/2,[0,1,mp.inf])
rr=mp.sqrt(1609);h0=mp.mpf(53)/3218*rr+mp.mpf(1)/2;h1=mp.mpf(23)/3218*rr+mp.mpf(1)/2
pi=np.array([float(9*h0*h0 if i<40 else 10*h1*h1)for i in range(81)]);pi/=pi.sum()
groups=[np.array([int(i>=40)for i in range(81)]),np.arange(81)%3]
def expectation(labels):
 return np.array([[pi[j]/sum(pi[labels==labels[i]]) if labels[j]==labels[i]else 0. for j in range(81)]for i in range(81)])
EA,EB=map(expectation,groups);G=2.5*np.eye(81)-EA-1.5*EB
assert np.linalg.norm(EA@EB-EB@EA)>1e-6
ratios=[sum(pi[(groups[0]==a)&(groups[1]==b)])/sum(pi[groups[0]==a])/sum(pi[groups[1]==b])for a in [0,1]for b in range(3)]
r=min(ratios);C=1/min(pi)
E=[]
for n in range(4):
 cell=8//2**n;E.append(np.array([[1/cell if i//cell==j//cell else 0 for j in range(8)]for i in range(8)]))
Ltail=sum(float(Psi(mp.mpf(16)**n))*(E[n]-E[n-1])for n in range(1,4))
f=np.array([[math.exp(0.025*i+math.sin((i+1)*(z+1)))for z in range(8)]for i in range(81)]);f/=np.sum(pi[:,None]*f)/8
ent=float(np.sum(pi[:,None]*f*np.log(f))/8);entropy_checks=[]
for t in [.125,.5,1.25]:
 pt=la.expm(-t*G);st=la.expm(-t*Ltail);ft=pt@f@st.T
 rho=pi@ft;ct=.75*t*t*math.exp(-2.5*t)*r
 assert np.all(ft>=ct*rho[None,:]-1e-12)and np.all(ft<=C*rho[None,:]+1e-12)
 head=float(np.sum(pi[:,None]*(G@ft)*np.log(ft))/8)
 tail=float(np.sum(pi[:,None]*(ft@Ltail.T)*np.log(ft))/8)
 assert tail<ent/t+1e-10
 bound=2.5*(C-ct)*math.log(C/ct)+ent/t
 assert head+tail<bound
 entropy_checks.append({'t':t,'joint_entropy':ent,'head_production':head,'tail_production':tail,'tail_entropy_bound':ent/t,'total_bound':bound,'Doeblin_c':ct})
# Direct defining clock integral checks the strict shifted order independently.
clock=[]
for l,x in [(mp.mpf(1)/3,mp.mpf(2)/5),(mp.mpf(2),mp.mpf(16))]:
 a=Psi(l+x)-Psi(l);b=Psi(x);assert 0<a<b
 clock.append({'lambda':str(l),'x':str(x),'shifted':str(a),'unshifted':str(b)})
# Direct differentiation of original log-cumulants in sheared coordinates.
A=mp.log(mp.mpf(5)/2);B=mp.log(mp.mpf(3)/4)+mp.euler
J=mp.matrix([[mp.diff(lambda z:A+n*B+mp.loggamma(z-n)-mp.loggamma(z)-n*mp.euler,9)if col==2 else mp.diff(lambda z:A+n*B+mp.loggamma(9-n*z)-mp.loggamma(9)-n*mp.euler*z,1)if col==3 else mp.mpf(1 if col==0 else n)for col in range(4)]for n in range(1,5)])
assert abs(mp.det(J)-mp.mpf(1)/1260)<mp.mpf('1e-40')
# Independent high-precision differentiated quadrature on four actual b1/b3 entries.
vel=[mp.mpf(x)for x in ['0','.1','-.1','.2','0']]
rows=json.loads((ROOT/'campaign-code/theory408/analytic/moving-period-output-v1.json').read_text())['checks'];period=[]
def fun(u,l,i,j,a):
 if u==0 or u==1:return mp.mpf(0)
 roots=[k+l*vel[k]for k in range(5)];h=roots[i+1]-roots[i];S=u**6+(1-u)**6;x=roots[i]+h*u**6/S
 out=6*(u*(1-u))**(5+6*a)*S**(-2-2*a)*h**(2*a+1)*((x-2)/2)**j
 for k in range(5):
  if k not in [i,i+1]:out*=abs(x-roots[k])**a
 return out
for b,i,j in [(1,0,0),(1,2,3),(3,1,1),(3,3,2)]:
 a=mp.mpf(b-2)/6;row=next(r for r in rows if (r['b'],r['interval'],r['monomial'])==(b,i,j));vals=[]
 for order in [0,1]:
  value=mp.quad(lambda u:mp.diff(lambda l:fun(u,l,i,j,a),0,order),[0,.25,.5,.75,1]);lo,hi=map(mp.mpf,row['base_value'if order==0 else'base_derivative']);assert lo<value<hi
  vals.append(str(value))
 period.append({'b':b,'interval':i,'monomial':j,'independent_value_and_derivative':vals,'in_author_interval':True})
# Independent clock integral against one supplied log-polynomial interval output.
mellin=json.loads((ROOT/'campaign-code/theory408/analytic/mellin-remainder-output-v1.json').read_text())['checks'];mellin_checks=[]
for r0 in [mellin[0],mellin[-1]]:
 u=mp.mpf(r0['u'])if '/'not in r0['u']else mp.mpf(r0['u'].split('/')[0])/mp.mpf(r0['u'].split('/')[1])
 for test in r0['tests']:
  a,b=test['s'].split('/');s=mp.mpf(a)/mp.mpf(b);val=mp.exp(-u*Psi(s))
  # Sage Arb string's midpoint is only numeric corroboration, not the proof authority.
  from sage.all import RealBallField
  Bfield=RealBallField(200);ball=Bfield(test['value']);lo,hi=ball.endpoints();assert mp.mpf(str(lo))<=val<=mp.mpf(str(hi))
  mellin_checks.append({'u':str(u),'N':r0['N'],'s':str(s),'direct_integral_value':str(val),'inside_Arb_special_function_ball':True})
out={'schema':'Theory408IndependentAnalyticNumerics-v1','automatic_promotions':0,'authority':'Independent numerical corroboration only; written theorem and exact checks retain separate authority.','correlated_finite_hierarchy':entropy_checks,'nonnested_commutator_norm':float(np.linalg.norm(EA@EB-EB@EA)),'clock_order':clock,'numeric_sheared_determinant':str(mp.det(J)),'moving_period_checks':period,'Mellin_direct_clock_checks':mellin_checks,'uniform_Taylor_bound_scope':'Author numeric second derivative bound is on lambda in [0,1/20]; full [-1/10,1/10] guarantees root order and differentiability only.'}
(D/'independent-numeric-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS independent correlated entropy, shifted clock, sheared inverse, 4 period jets, 4 Mellin clock values')
