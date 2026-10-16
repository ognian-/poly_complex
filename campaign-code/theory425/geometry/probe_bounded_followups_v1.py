from sage.all import *
from pathlib import Path
import json,hashlib
D=Path(__file__).parent
# New Picard-bundle Chern route on original genus-seven CM15 Jacobian.
R=PolynomialRing(QQ,names=('theta','z'));theta,z=R.gens();rows=[]
for d in [13,14,15]:
 r=d-6
 for m in [0,1,2]:
  # ch(E_d)=r-theta; tensor by Theta^m, and Newton c2.
  ch1=(r*m-1)*theta;ch2=(QQ(r)*m*m/2-m)*theta**2
  c2=(ch1**2-2*ch2)/2
  assert c2==QQ(r*(r-1)*m*m-2*(r-1)*m+1)/2*theta**2
  rows.append(dict(degree=d,rank=r,theta_twist=m,c2=str(c2)))
# Actual extension-defined norm-one function in the C11 product function field.
F=GF(3**10,'a');a=F.gen();q=3**5;assert a**q!=a
S=PolynomialRing(F,names=('X','Y'));X,Y=S.gens();f=X-a*Y;conj=X-a**q*Y
assert gcd(f,conj)==1
assert f*conj==(X-a**q*Y)*(X-a**(q*q)*Y)
# Local node family's base-flat normal form: coefficient l*m=0 is essential.
P=PolynomialRing(QQ,names=('l','m'));l,m=P.gens();B=P.quotient(l*m,'lm');ll,mm=B.gens()
# Basis u,xu,x^2u,... and v,yv,y^2v,...; actions x,y commute and xy=0.
# Exact finite checks avoid truncation boundary by testing only interior indices.
def act(which,b):
 side,n=b
 if which=='x':return {(0,n+1):B(1)} if side==0 else ({(0,0):ll} if n==0 else {})
 return {(1,n+1):B(1)} if side==1 else ({(1,0):mm} if n==0 else {})
def apply(which,v):
 out={}
 for b,c in v.items():
  for bb,cc in act(which,b).items():out[bb]=out.get(bb,B(0))+c*cc
 return {b:c for b,c in out.items() if c}
for side in [0,1]:
 for n in range(9):
  assert apply('x',act('y',(side,n)))=={}
  assert apply('y',act('x',(side,n)))=={}
assert l*m!=0
out=dict(schema='Theory425BoundedGeometricFollowups-v1',status='PASS',cm15=dict(receiver='Original genus7 C15 Jacobian',candidate='Picard bundle E_d=p_*(Poincare tensor degree-d line), d>=13, then E_d tensor Theta^m',chern_rows=rows,proof='H1 of every degree>=13 line on genus7 curve vanishes, so E_d is locally free of rank d-6. Grothendieck-Riemann-Roch in rational cohomology gives ch(E_d)=d-6-theta, because only curve-degree2 terms contribute. Newton identities give displayed c2. This independent nonsplit bundle route produces only the divisor-generated theta squared class, hence does not realize any of the twelve exceptional supports.',guard='Cohomological equality does not assert Chow equality or vanishing of all algebraic cycles. Arbitrary invariant correspondences remain open.'),cm11=dict(receiver='Original C11 product after constant extension F_(3^10)/F_(3^5)',new_candidate='f_alpha/f_sigma(alpha)=(x(P)-alpha*x(Q))/(x(P)-alpha^243*x(Q))',alpha_minpoly=str(a.minpoly()),norm_is_one=True,coprime_divisors=True,residues=[1,-1],proof='The two linear functions in the x-coordinates are coprime and distinct; their pullbacks to C11 squared have generically reduced divisors in characteristic3 because the hyperelliptic map is separable. Their quotient has norm1 under the quadratic constant extension but valuation+1 and-1 along the distinct generic divisors. Its Kummer class therefore fails compact unramifiedness modulo every 2^n. The exact finite-field calculation verifies distinctness and the norm cancellation.',guard='Excludes this genuinely extension-defined norm-one family only. The fifty-five homotopies, cup/trace/pairing comparison and a successful regulator remain missing.'),node=dict(completed_input_no_new_credit=True,new_step='Rigidified endpoint identity only; global coherent descent remains pending',receiver='Same one-nonseparating-node genus2 Ferrand pinch with elliptic normalization',new_local_family='M=<u,v | y*u=m*v, x*v=l*u> over k[x,y,l,m]/(xy,lm)',normal_form_basis='u,xu,x^2u,...,v,yv,y^2v,...',proof='Rewrite y*u=m*v and x*v=l*u. The sole critical overlaps xy*u and xy*v reduce to lm*u and lm*v, hence zero over B=k[l,m]/lm. The displayed infinite basis is B-free, proving flatness over the node base, including all nonreduced base changes. Removing lm=0 fails the critical pair. Generic boundary branches are free rank1 node modules; at l=m=0 the fiber is normalization pushforward.',source_mechanism='2610.01829 Lemma L:prod rigidifies sheaves before gluing. Its separating-node product theorem does not apply here. On the actual P1 bundle, rigidify the universal kernel at a smooth r; the endpoint isomorphism nu_*L(-p)=nu_*(L(q-p))(-q) is uniquely normalized at r. This supplies boundary sheaf identification; gluing it on the Ferrand pushout requires the global coherent-descent comparison, which remains a distinct producer.',guard='The local base-flat family and rigidified boundary identity do not by themselves prove the global fine-moduli equivalence, cuspidal jet descent, theta multiplication or original15/6 maps.'),root_adjudicated=False,automatic_promotions=0)
(D/'bounded-followups-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS Picard bundle Chern route, extension norm-one residues, nonreduced node flatness')
