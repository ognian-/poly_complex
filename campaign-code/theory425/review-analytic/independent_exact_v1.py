"""Independent changed-receiver checks; no author modules execute or mutate."""
from sage.all import *
import sympy as sp
import json, gzip, hashlib, time
from pathlib import Path
D=Path(__file__).parent
A=D.parent/'analytic'
out={'schema':'Theory425IndependentAnalyticExact-v1','automatic_promotions':0}
started=time.monotonic()

# Rebuild the differential curl from velocity and force, not author's helper.
r,y=sp.symbols('r y',positive=True)
B=sp.Function('B')(r); C=sp.Function('C')(r); ee=sp.exp(r*r/2)
stream=ee*y**3+B*y+C
u=sp.diff(stream,y)/r; v=-sp.diff(stream,r)/r
Rx=r*(u*sp.diff(u,r)+v*sp.diff(u,y))-sp.diff(r*sp.diff(u,r),r)-r*sp.diff(u,y,2)
Ry=r*(u*sp.diff(v,r)+v*sp.diff(v,y))-sp.diff(r*sp.diff(v,r),r)-r*sp.diff(v,y,2)-(r-1)
curl=sp.expand(sp.diff(Ry,r)-sp.diff(Rx,y))
q3=sp.factor(curl.coeff(y,3));q1=sp.factor(curl.coeff(y,1))
assert sp.simplify(sp.diff(q3,sp.diff(B,r,3)) + 3*ee/r)==0
F3=sp.solve(q3,sp.diff(B,r,3))[0]
F4=sp.diff(F3,r).subs(sp.diff(B,r,3),F3)
b0,b1,b2,e=sp.symbols('b0 b1 b2 e')
sub={B:b0,sp.diff(B,r):b1,sp.diff(B,r,2):b2,ee:e}
F=sp.factor(F3.subs(sub))
P=sp.factor(q1.subs(sp.diff(B,r,4),F4).subs(sp.diff(B,r,3),F3).subs(sub))
derived=[]
for j in range(4):
 derived.append(sp.factor(P.subs(r,1)))
 P=sp.factor(sp.diff(P,r)+b1*sp.diff(P,b0)+b2*sp.diff(P,b1)+F*sp.diff(P,b2)+r*e*sp.diff(P,e))
PR=PolynomialRing(QQ,('b0','b1','b2','e'));a,b,c,z=PR.gens()
inputs=[PR(str(p).replace('**','^')) for p in derived]
packet=json.loads(gzip.decompress((A/'physical-membership-output-v1.json.gz').read_bytes()))
assert inputs==list(map(PR,packet['input_polynomials']))
mult=list(map(PR,packet['multipliers']));H=PR(packet['eliminant'])
assert sum(p*v for p,v in zip(inputs,mult))==H
RB=RealBallField(320);hv=H(0,0,0,(RB(1)/2).exp());assert hv.lower()>0
out['physical']={'independent_curl_and_four_derivatives_match':True,'exact_membership_identity':True,'eliminant_degree':int(H.degree(z)),'H_exp_half':str(hv),'q3_divisor':'-3 exp(r^2/2)/r','ODE_extension_guard':'linear third-order analytic coefficients on connected (0,infinity)'}
print('physical PASS',str(hv),flush=True)

# Construct selected density jet by direct coefficient convolution before Laplace transform.
PS=PowerSeriesRing(QQ,'x',default_prec=7);x=PS.gen()
def rise(q,n):return prod(q+j for j in range(n))
selected=json.loads((A/'selected-real-shape-output-v1.json').read_bytes())['new_noninteger_rows']
gamma=[]
for row in selected:
 alpha=QQ(row['alpha']);shape=QQ(row['selection_shape']);beta=QQ(3)/4
 unselected=sum(alpha*(-1)**n*factorial(2*n)/(n*beta**n)*x**n for n in range(1,7)).exp()
 density=PS([unselected[n]/rise(alpha,n) for n in range(7)])
 selection=PS([(-1)**j*shape/(factorial(j)*(shape+j)) for j in range(7)])
 h=PS([(density*selection)[n]*rise(alpha+shape,n) for n in range(7)])
 logjet=-h.log();mom=[alpha+shape]+[(-1)**(n+1)*n*logjet[n] for n in range(1,5)]
 assert list(map(str,mom))==row['effective_moments']
 lo,hi=map(QQ,row['forced_k_interval']);bracket=RB((lo+hi)/2,(hi-lo)/2)
 ratio2=mom[2]*mom[0]/mom[1]**2
 r2=lambda k:RB(5*k).gamma()*RB(k).gamma()/RB(3*k).gamma()**2
 assert r2(lo).upper()<ratio2<r2(hi).lower()
 gap=(5*bracket+2*bracket).gamma()*bracket.gamma()**2/(3*bracket).gamma()**3-mom[3]*mom[0]**2/mom[1]**3
 assert not gap.contains_zero()
 gamma.append({'alpha':str(alpha),'a':str(shape),'moments_match':True,'R2_bracket_certified':True,'third_ratio_gap':str(gap)})
out['selection']=gamma
out['source_entire_counterexample']={'residue_formula':'1/(Gamma(a+1)Gamma(-a))=-sin(pi*a)/pi','half_integer_residues':['-1/pi','1/pi','-1/pi'],'scope':'displayed all-positive-a entire claim only'}
print('selection PASS',len(gamma),flush=True)

# Fresh changed c=t^4+2t+1, representatives with d-dependence, and indices up to 12.
FP=PolynomialRing(GF(3),('t','d'));t,d=FP.gens()
def red(f):return FP({mon:co for mon,co in FP(f).dict().items() if mon[1]<27})
choice=t**4+2*t+1
def dp(f,n):
 f=red(f)
 assert all(m[1]>=9 for m in f.dict())
 if n==0:return FP(1)
 if n==1:return f
 if n==2:return red(2*f*f)
 if n==3:
  coeff=FP({(m[0],m[1]-9):co for m,co in f.dict().items()})
  return red(coeff**3*choice*d**18)
 return FP(0)
xs=[(t**3+d**2+2*d**8)*d**9,(1+d+t*d**17)*d**9,t*d**18+d**26]
checks=0
for f in xs:
 for g in xs:
  for n in range(13):
   assert dp(red(f+g),n)==red(sum(dp(f,i)*dp(g,n-i) for i in range(n+1)));checks+=1
 for m in range(1,13):
  for n in range(1,13):
   assert red(dp(f,m)*dp(f,n))==red(binomial(m+n,m)*dp(f,m+n));checks+=1
   cf=factorial(m*n)//(factorial(m)*factorial(n)**m)
   assert dp(dp(f,n),m)==red(cf*dp(f,m*n));checks+=1
 for s in [t+d,1+t*d+d**18]:
  for n in range(13):
   assert dp(red(s*f),n)==red(s**n*dp(f,n));checks+=1
out['PD']={'new_choice':str(choice),'checks':checks,'all_index_argument':'J^3=0; gamma2,gamma3 land in J^2 and higher nontrivial iteration vanishes','V_injectivity_claim':False}

# Quantum partial trace check retaining genuine off-diagonal head matrices.
def partial_tail(M):return matrix(QQ,2,lambda i,j:sum(M[2*i+k,2*j+k] for k in range(2)))
DD=diagonal_matrix(QQ,[2,1]);XX=matrix(QQ,[[0,1],[1,0]]);VV=DD.tensor_product(XX)
def dissip(V,M):return V*M*V-(V*V*M+M*V*V)/2
count=0
for i in range(4):
 for j in range(4):
  M=matrix(QQ,4);M[i,j]=1
  assert partial_tail(dissip(VV,M))==dissip(DD,partial_tail(M));count+=1
E01=matrix(QQ,[[0,1],[0,0]])
assert dissip(DD,E01)==-E01/2
out['entropy']={'all_16_matrix_units_partial_trace_identity':count,'omitted_tail_action_on_E01':'-2^(-n-1) E01','analytic_AC_reason':'analytic eigenvalue zero of finite order gives integrable logarithmic derivative','monotone_production_reason':'same E_n chain rule + same semigroup DPI on every finite pair','common_null_set':'countable union over finite levels and pairs; set all versions to zero there','unbounded_trace_identification':False}
weight=QQ(4)/7;schur=(1/weight+3*weight)/4
assert weight<1 and schur==QQ(97)/112 and schur<1
out['AF']={'root_schur_row':str(weight),'nonroot_schur_row':str(schur),'full_norm_from_invariant_GNS':'1','source_guard':'amenability implies equality of full and reduced crossed products'}
out['wall_seconds']=time.monotonic()-started
(D/'independent-exact-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('ALL EXACT PASS',out['wall_seconds'],flush=True)
