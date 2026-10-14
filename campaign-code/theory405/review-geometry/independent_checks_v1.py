from sage.all import *
from pathlib import Path
from itertools import combinations
import json, hashlib
P=Path(__file__).parent
out={'schema':'Theory405FreshGeometryIndependentChecks-v1','automatic_promotions':0,'method':'Independent implementations using frozen producer data; no producer scripts imported or outputs rewritten.','checks':{}}
# Group law is implemented directly, independently of producer's Sage elliptic addition.
K=GF(3**6,'q'); gen=K.multiplicative_generator(); ii=gen**182; cc=gen**13
M12=matrix(K,[[cc,cc,0],[-cc**27,cc**27,0],[0,0,1]])
M23=matrix(K,[[1,0,0],[0,cc,cc],[0,-cc**27,cc**27]])
Ms={'M':M12*M23,'N':M12*M23*M12}
def add(P,Q):
 if P is None:return Q
 if Q is None:return P
 x,y=P;u,v=Q
 if x==u and y+v==0:return None
 slope=(3*x*x-1)/(2*y) if P==Q else (v-y)/(u-x)
 a=slope*slope-x-u;b=-y+slope*(x-a)
 assert b*b==a*a*a-a
 return a,b
def mul(n,P):
 if n<0:return mul(-n,None if P is None else(P[0],-P[1]))
 R=None
 while n:
  if n&1:R=add(R,P)
  P=add(P,P);n//=2
 return R
def total(seq):
 r=None
 for x in seq:r=add(r,x)
 return r
def quotient(v):
 x,y,z=v; assert x**28+y**28+z**28==0
 if z==0:return (2*(x/y)**14/ii,K(0))
 U=(x/z)**14/ii;V=(y/z)**7
 assert U*U==V**4+1
 if V==0:return None if U==1 else (K(0),K(0))
 X=2*(U+1)/V**2;Y=4*(U+1)/V**3
 assert Y*Y==X**3-X
 return X,Y
roots=[x for x in K if x**28==-1];a_roots=sorted(set(x**4 for x in roots),key=str)
assert len(roots)==28 and len(a_roots)==7
acts={}
for nm,A in Ms.items():
 assert matrix(K,3,lambda r,c:A[c,r]**27)*A==identity_matrix(K,3)
 origin=mul(2,total(quotient(A*vector(K,[x,1,0]))for x in roots))
 vals=[]
 for a in a_roots:
  fib=[x for x in roots if x**4==a];assert len(fib)==4
  val=add(mul(14,total(quotient(A*vector(K,[x,0,1])) for x in fib)),mul(-1,origin))
  assert mul(2,val) is None;vals.append(val)
 assert total(vals) is None
 acts[nm]=vals
assert all(x is None for x in acts['M']) and any(x is not None for x in acts['N'])
G=matrix(QQ,[[9,-3],[-3,60]])
cosets=[]
for a,b in [(1,0),(0,1),(1,1)]:
 v=vector(QQ,[a/QQ(2),b/QQ(2)]);norm=v*G*v
 cosets.append({'a':a,'b':b,'norm':str(norm),'obstruction':'nonintegral norm' if norm.denominator()!=1 else 'N has nonzero geometric 2-torsion action'})
assert [x['norm']for x in cosets]==['9/4','15','63/4']
out['checks']['hermitian']={'status':'PASS','manual_addition':True,'field_modulus':str(K.modulus()),'M_zero_images':7,'N_nonzero_images':sum(x is not None for x in acts['N']),'half_basis_Gram':[list(map(str,r))for r in G.rows()],'two_saturation_cosets':cosets,'determinant':int(G.det()),'integral_pairing_alone_used':False}
# Direct local differential expansions and homogeneous correction, unlike producer's implicit z iteration.
R=PolynomialRing(QQ,names=('y','t'));y,t=R.gens();N=10
trunc=lambda f:R({e:c for e,c in R(f).dict().items()if sum(e)<N})
a=sum(QQ(2)/5*binomial(-QQ(4)/5,k)*y**(2*k+1)/(2*k+1)for k in range(5))
b=sum(QQ(2)/5*binomial(-QQ(3)/5,k)*y**(2*k+1)/(2*k+1)for k in range(5))
log=[QQ(5)/2*a+QQ(5)/3*t**3,(b-a)/2+t-t**3/3]
vv=[3*y,3*t];target=[3*f for f in log]
for degree in range(2,N):
 err=[trunc(log[i](*vv)-target[i])for i in range(2)]
 for i in range(2):vv[i]-=R({e:c for e,c in err[i].dict().items()if sum(e)==degree})
assert all(trunc(log[i](*vv)-target[i])==0 for i in range(2))
assert all(c.denominator()%3 for v in vv for c in v.coefficients())
R3=PolynomialRing(GF(3),names=('y','t'));Y,T=R3.gens();red=list(map(R3,vv))
assert red==[Y**3-T**3-Y**9-T**9,Y**3-T**3+T**9]
producer=json.load(open('campaign-code/theory405/geometry/A5-formal-output-v1.json'))
assert vv==[R(s)for s in producer['multiplication3_mod_degree10']]
out['checks']['formal_A5']={'status':'PASS','method':'Direct binomial differential integrals and degreewise homogeneous correction','exact_matches_producer':True,'reduction':list(map(str,red)),'precision_total_degree_lt':10}
# Every saved Grassmann chart certificate is recomposed from the literal cubic.
src=json.load(open('theory329-scroll-receiver.json'));F0=PolynomialRing(QQ,6,'x')(src['integral_cubic']);saved=json.load(open('campaign-code/theory405/geometry/cubic-plane-output-v1.json'))
assert {tuple(r['pivot'])for r in saved['rows']}==set(combinations(range(5),3))
for row in saved['rows']:
 A=PolynomialRing(QQ,6,'a');S=PolynomialRing(A,3,'s');coords=[S(s)for s in row['coordinates']]
 actual=F0(*coords).coefficients();claimed=[A(s)for s in row['coefficient_equations']]
 assert actual==claimed
 cert=[A(s)for s in row['unit_certificate']];assert sum(f*g for f,g in zip(actual,cert))==1
out['checks']['cubic_all_hyperplane_planes']={'status':'PASS','chart_count':10,'actual_cubic_restricted_each_chart':True,'exact_unit_certificates':10,'outside_hyperplane_not_tested':True}
# Kernel type directly from integer SNF of (F-I), not equality of cardinalities alone.
src=json.load(open('campaign-code/theory405/geometry/CM11-AJ-output-v1.json'));rec=[]
for row in src['rows']:
 mod=row['modulus'];A=matrix(ZZ,row['Frobenius_matrix'])-identity_matrix(ZZ,10);D=A.smith_form()[0]
 inv=[int(gcd(D[i,i],mod))for i in range(10)];nontriv=[x for x in inv if x>1];assert nontriv==[2,2]
 rec.append({'modulus':mod,'kernel_invariants':nontriv})
out['checks']['CM11_fixed_kernel']={'status':'PASS','rows':rec,'scope':'Finite Z/4 and Z/8 coefficient target only, not a Chow detector value.'}
# Independent special-fibre isomorphism and graph intersection matrix.
T=PolynomialRing(QQ,'r');r=T.gen();x=r+QQ(2)/3
assert 3*(-QQ(9)/2*x**3+9*x*x-6*x+1)==-QQ(27)/2*r**3-1
AG=matrix(ZZ,[[0,1,1,1],[1,0,1,1],[1,1,0,3],[1,1,3,0]]);V=matrix(ZZ,[[-1,-1,1,0],[-1,-1,0,1]]);new=12*V*AG*V.transpose();assert new==matrix(ZZ,[[-24,12],[12,-24]])
out['checks']['special84']={'status':'PASS','new_divisor_Gram':[list(map(int,row))for row in new.rows()],'determinant':int(new.det()),'Hodge_count':2+20*4+2,'recursive_cycle_recipe_only':True}
# Generic elimination divisibility follows in quotient by the two source equations.
R=PolynomialRing(QQ,names=('a','d','b','e','g','l','q','x','lam','p'));a,d,b,e,g,l,q,x,lam,p=R.gens()
J=R.ideal([a-d-g*l,b-e-g*q,b*b-a**3-p,e*e-d**3-p]);numer=(lam*(x+a)*(x+d)+(x+a)*q-b*l)**2-l*l*(p-x**3)
assert J.reduce(numer(x=-a))==0 and J.reduce(numer(x=-d))==0
# Since a-d is generically nonzero, both linear factors divide over the coefficient fraction field.
out['checks']['pencil_universal_identity']={'status':'PASS','two_root_elimination_residuals_zero':True,'requires_distinct_conics_and_linear_gcd':True,'global_fibre_saturation_not_asserted':True}
P.joinpath('independent-checks-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({'status':'PASS','checks':list(out['checks'])}))
