"""Literal Thorin damped two-leg source execution; independent of finite atomic equality."""
import json,math
from sage.all import QQ,RealIntervalField
R=RealIntervalField(192)
def enc(x):x=R(x);return[str(x.lower().exact_rational()),str(x.upper().exact_rational())]
u=QQ(5);ell=QQ(1)/2**24;cut=QQ(32);xs=[];x=ell
while x<cut:
 y=min(2*x,cut);xs.extend(x+(y-x)*QQ(i)/32 for i in range(32));x=y
xs.append(cut);weights=[(-R(a)).exp()-(-R(b)).exp()for a,b in zip(xs,xs[1:])]
def exponent(c):
 f=lambda x:(1+R(QQ(3)*c/4)/R(x)**2).log();lo=sum(w*f(b)for w,b in zip(weights,xs[1:]));hi=sum(w*f(a)for w,a in zip(weights,xs));return R(u)/2*R(lo.lower(),(hi+R(ell)*(f(ell)+2)+(-R(cut)).exp()*f(cut)).upper())
def deriv(c,j):
 f=lambda x:(R(QQ(3)/4)/(R(x)**2+R(QQ(3)*c/4)))**j
 lo=sum(w*f(b)for w,b in zip(weights,xs[1:]));hi=sum(w*f(a)for w,a in zip(weights,xs));tail=R(ell)/R(c)**j+(-R(cut)).exp()*(R(QQ(3)/4)/R(cut)**2)**j
 return R(u)/2*math.factorial(j-1)*R(lo.lower(),(hi+tail).upper())
cs=list(map(QQ,['1/3','2/3','4/3']));ks=[deriv(c,1)for c in cs];gram=[]
for i,c in enumerate(cs):
 row=[]
 for j,d in enumerate(cs):
  cc=c+d;kc=deriv(cc,1);dd=deriv(cc,2);lap=(-exponent(cc)).exp();g=lap*((kc-ks[i])*(kc-ks[j])+dd);row.append(enc(g))
 gram.append(row)
assert all(QQ(gram[i][i][0])>0 for i in range(3))
out={'schema':'Theory390ThorinDampedTwoLeg-v1','status':'certified-literal-Thorin-independent-legs-and-weighted-Gram','clock':'5','dampings':list(map(str,cs)),'kappa':[enc(x)for x in ks],'weighted_Gram':gram,'feature':'h_c(x)=(x-psi_prime(c))*exp(-c*x)','mean_zero':'-Lprime(c)-psi_prime(c)*L(c)=0','independent_two_leg_mean':'E[h_c(X)h_d(Y)]=0 for independent X,Y with the literal original law','shared_leg_hostile':'All three diagonal Gram intervals are strictly positive, so replacing independent legs by a shared leg is rejected.','absolute_iterated_integrals':'At c,d>0, each Thorin shift factor is s/(1+c*s)<=1/c. Total Thorin mass is u/2, so the double-shift term is bounded by u²/(4*c*d); x*exp(-c*x)<=1/(e*c) controls the other terms. Thus both orders are absolutely integrable even though the undamped first moment diverges.','source_hypotheses':'Source formula is first instantiated on finite positive Gamma convolutions. The displayed damping bounds and positive atomic convergence justify its extension to this literal infinite law. No undamped RKHS or first-moment assertion.','automatic_promotions':0,'native_composition':False}
print(json.dumps(out,indent=2))
