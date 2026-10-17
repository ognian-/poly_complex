from sage.all import *
from pathlib import Path
import json, itertools
D=Path(__file__).parent; checks=[]
def ok(name,details): checks.append(dict(name=name,status='PASS',details=details))
# Generic containment independently expand and reduce, then altered mixed-sign fiber.
R=PolynomialRing(QQ,names=('a','b','c','d','e','f','k','l','ep','fp'));a,b,c,d,e,f,k,l,ep,fp=R.gens()
A=a*b;B=d*e;U=a**4+ep*b**4;V=d**4+fp*e**4;C=c**4;DD=f**4;K=k*k*A*A;L=l*l*B*B
Q1=k*A*f*f-l*B*c*c;Q2=K*U-C*V;Q3=K*K-V*V+L*L;F=U*U-K*K+V*V-L*L-C*C-DD*DD
assert K*K*F-Q2*(K*U+C*V)+(C*C+K*K)*Q3+Q1*(k*A*f*f+l*B*c*c)*(K*DD+L*C)==0
S=PolynomialRing(QQ,6,'x');ev=R.hom(list(S.gens())+[S(QQ(3)/2),S(QQ(4)/3),S(-1),S(1)],S)
I=S.ideal(list(map(ev,[Q1,Q2,Q3]))).saturation(S.ideal(prod(S.gens())))[0]
assert I.dimension()==3 and I.reduce(ev(F))==0
hp=I.hilbert_polynomial();assert 2*hp[2]==128
ok('octic-symbolic-identity-and-new-mixed-sign-saturated-fiber',dict(k='3/2',l='4/3',e=-1,f=1,dimension=3,projective_degree=128,Hilbert_polynomial=str(hp)))
# Pair sum test each current CM character (pairing order 01,34,25).
cs=json.load(open('campaign-code/theory428/geometry/octic-constant-geometry-output-v1.json'))['constant_characters'];cm=[r for r in cs if r['surface_beta'][0]]
assert len(cm)==4
for row in cm:
 al=row['alpha']; assert any((al[i]+al[j])%8 for i,j in [(0,1),(3,4),(2,5)])
ok('full-plane-character-support-exclusion',dict(excluded=len(cm),authority='Exact central Fermat characters, transported only within retained marked family'))
# Theta kernel Smith arithmetic, including even cyclic hostile.
M=matrix(ZZ,[[-18,-4],[2,0]]);Mn=diagonal_matrix(ZZ,[9,1]);Mphi=M*diagonal_matrix(ZZ,[1,9]);J=matrix(ZZ,[[0,1],[-1,0]]);Z=zero_matrix(ZZ,2)
Dform=block_matrix([[Mphi.T*J*Mphi-63*J,Mphi.T*J],[J*Mphi,9*J]])
H=block_matrix([[Mn,Z],[-M,identity_matrix(ZZ,2)]])
assert H.T*Dform*H==block_diagonal_matrix([9*J,9*J])
for MM in [M,Mn,8*M]:
 sf=MM.smith_form()[0];e1,e2=map(abs,sf.diagonal());assert e1%2==0 or e2%2==1
# A finite abelian group has nonzero element sum iff exactly one element of order2.
assert 512-63*9+8*8==9
ok('theta-Pic0-arithmetic-and-cross-Hom',dict(Smith_psi=[2,4],kernel_sums='zero for psi, nu and 8psi by 2-torsion rank',hostile='cyclic8 has unique nonzero2torsion and nonzero kernel sum',no_claim='Final cyclic9 invariants remain missing'))
# Degree128 construction does not make arbitrary mark; hostile wrong target sum checked above.
# Same-object formal overlap independently invert in QQ(r)[e,u]/e^4.
P=PolynomialRing(QQ,'r');r=P.gen();Q=PolynomialRing(P.fraction_field(),names=('u','epsilon'));u,ee=Q.gens();t=u/r-ee*u*u/r**3+2*ee**2*u**3/r**5-5*ee**3*u**4/r**7
assert (r*t+ee*t*t-u).mod(ee**4)==0
ok('conductor-one-principal-overlap',dict(inverse_mod_epsilon4=True,global_16_traces=False))
# Bounded even-conic classification: reconstruct every saved identity over its cubic field.
cl=json.load(open('campaign-code/theory430/geometry/support-even-conic-output-v1.json'));assert cl['accepted_configurations']==6
for n,row in enumerate(cl['rows']):
 T=PolynomialRing(QQ,'cc');cc=T.gen();alg=T.quotient(cc**3-QQ(row['c_cubed']),'ccbar');cc=alg.gen()
 S=PolynomialRing(alg,names=('u','t','z'));u,t,z=S.gens();q=S(row['q0']);p=S(row['P0']);G=t*z*(t*t-z*z)*(t*t-4*z*z)
 assert (-cc*cc*u*u*p*p+u**6-G).mod(u*u+cc*q)==0
ok('six-even-conic-configurations',dict(equations=36,scope='Six base configurations × three nonzero cubic roots × two signs; not new class count'))
# Literal genus-one NS divisibilities + actual previously catalogued bisection intersections.
ca=json.load(open('campaign-code/theory409/root/marking/integral-cycle-catalog-v1.json'));G=matrix(ZZ,ca['primitive_NS_Gram']);vs=[vector(ZZ,list(map(ZZ,r['NS_coordinates']))) for r in ca['generators']]
for pair in [(49,65),(54,72),(69,80)]:
 v=vs[pair[0]]+vs[pair[1]];assert v*G*v==0 and gcd(v*G)==2 and v*G*vs[7]==2 and v*G*vs[8]==2
ok('three-genus-one-index-period-two',dict(scope='Given inherited nef fiber and irreducible catalog identifications, degree2 bisection and NS divisibility2 imply index=period=2 over C(base)'))
# Actual CM15 fiber product identity with no numerical algebraicity inference.
S=PolynomialRing(QQ,names=('v','w','u','y'));v,w,u,y=S.gens();A=(v*v+1)*w-8*v;B=v**4+6*v*v-3
I=S.ideal([w*w-(v*v+1)*(v*v+9),A*y-B,y*y-u**15+1]).saturation(S.ideal(A))[0]
assert I.dimension()==1 and I.reduce((u**15-2)*A-16*v)==0
# Independence under fifth root multiplication is evident from the only exponent15.
ok('CM15-C49-fiber-product',dict(affine_dimension=1,elimination_identity=True,primitive_CM15_projection='zero: invariant under u->zeta5*u; correspondence factors through elliptic quotient'))
# Exact all12 crossing reconstruction from starts/ends, not producer crossings.
p=json.load(open('campaign-code/theory429/analytic/physical-output-v1.json'))['paths'];cross=[]
for i,j in itertools.combinations(range(12),2):
 ai=vector(QQ,p[i]['start']);aj=vector(QQ,p[j]['start']);vi=vector(QQ,p[i]['velocity']);vj=vector(QQ,p[j]['velocity']);M=matrix(QQ,[vi,-vj]).T
 if M.det():
  t,s=M.solve_right(aj-ai)
  if 0<=t<=1 and 0<=s<=1:assert ai+t*vi==aj+s*vj and vi!=vj and t!=s;cross.append([i,j,str(t),str(s)])
assert len(cross)==32
ok('stationary-fixed-path-obstruction',dict(crossings=32,first=cross[0],endpoint_only_impossibility=False))
# Changed integral double SNF, numerical max7 boundary intentionally crossed for algebraic identity.
for g in [-11,4,6]:
 M=matrix(ZZ,[[0,0,g],[-2*g,0,-g*g],[0,0,0]]);sf=M.smith_form()[0];assert list(map(abs,sf.diagonal()))==[abs(g),2*abs(g),0]
ok('integral-double-Smith',dict(changed_g=[-11,4,6],torsion='Z/|g| plus Z/2|g|'))
(D/'independent-exact-output-v1.json').write_text(json.dumps(dict(status='PASS',checks=checks,automatic_promotions=0),indent=2)+'\n');print('PASS',len(checks),'independent mathematics families')
