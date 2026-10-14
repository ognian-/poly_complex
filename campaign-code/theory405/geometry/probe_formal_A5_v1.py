from sage.all import *
from pathlib import Path
import json,time
P=Path(__file__).parent;start=time.time();n=12
R=PowerSeriesRing(QQ,'r',default_prec=n+2);r=R.gen()
# Actual local coordinate y at (1,0), and t=-x^2/y at infinity.
z=r*r
for k in range(8):z=(r*r*(1-z**5)).add_bigoh(n+2)
x=(1+r*r)**(QQ(1)/5)
a=(x.derivative()/r).integral();b=(x*x.derivative()/r).integral()
c=(r*z.derivative()).integral();d=(r*z.derivative()/z).integral()
assert a[1]==QQ(2)/5 and b[1]==QQ(2)/5 and c[1]==0 and d[1]==2
N=10;S=PowerSeriesRing(QQ,names=('y','t'),default_prec=N);y,t=S.gens()
def subst(poly,arg):return sum(poly[k]*arg**k for k in range(N))
L=[subst(a,y)+subst(c,t),subst(b,y)+subst(d,t)]
J=matrix(QQ,[[QQ(2)/5,0],[QQ(2)/5,2]]);Ji=J.inverse()
# Normalize log with unit linear part; compositional inverse solved by order-raising fixedpoint.
log=list(Ji*vector(L));higher=[log[0]-y,log[1]-t];target=[3*log[0],3*log[1]];v=target[:]
for i in range(N):v=[(target[k]-higher[k](*v)).add_bigoh(N)for k in range(2)]
assert all((log[k](*v)-target[k]).is_zero()for k in range(2))
polys=[f.polynomial()for f in v]
assert all(QQ(c).denominator()%3!=0 for f in polys for c in f.coefficients())
T=PolynomialRing(GF(3),names=('y','t'));red=[T(f)for f in polys]
# The first nonzero Frobenius factor has rank1; retain cubic and ninthterms.
assert any(f for f in red)
# Changed valid scalar [2] is checked in the same actual formal chart.
tar2=[2*log[0],2*log[1]];v2=tar2[:]
for i in range(N):v2=[(tar2[k]-higher[k](*v2)).add_bigoh(N)for k in range(2)]
assert all((log[k](*v2)-tar2[k]).is_zero()for k in range(2))
# Coefficient3 denominators in logarithm cannot simply be reduced termwise.
log_bad=[str(q)for ell in log for q in ell.polynomial().coefficients()if QQ(q).denominator()%3==0]
assert log_bad
out={'schema':'Theory405ActualA5FormalCoordinates-v1','status':'PASS','receiver':'Actual J(y^2=x^5-1)/Z3 translated Abel chart near ((1,0),infinity)','local_parameters':['y at x=(1+y²)^(1/5)','t=-x²/y at infinity; z=1/x solves z=t²(1-z^5)'],'log_forms':['dx/y','x dx/y'],'linear_log_matrix':[[str(a)for a in row]for row in J.rows()],'local_integrals':[str(f)for f in [a,b,c,d]],'normalized_log':list(map(str,log)),'multiplication3_mod_degree10':list(map(str,polys)),'multiplication3_reduction_mod3':list(map(str,red)),'multiplication2_checked':True,'all_3multiplication_coefficients_integral_at3':True,'log_termwise_mod3_hostile_denominators':log_bad,'precision_guard':'Total degree<10 only; formal chart is etale since detJ=4/5 a3unit. Exact integral wholeformalgroup exists geometrically, but coefficients beyonddegree9 not computed.','state_or_full95_map':False,'automatic_promotions':0,'seconds':time.time()-start}
(P/'A5-formal-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actual A5 formalchart [3]',list(map(str,red)),flush=True)
