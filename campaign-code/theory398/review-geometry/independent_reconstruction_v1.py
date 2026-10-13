from sage.all import *
from pathlib import Path
from itertools import product, combinations
import json,hashlib
RDIR=Path(__file__).parent
GDIR=Path('campaign-code/theory398/geometry')
checks=[]
def ck(name,condition,detail=None):
 assert condition,name
 checks.append({'name':name,'passed':True,'detail':detail})
# Curve tower: use quotient function fields and a cubic Weierstrass model,
# independently of the producer's binary-quartic invariant code.
Q=PolynomialRing(QQ,'t');t=Q.gen();P=t*(t*t-1)*(t*t-4)
K=FunctionField(QQ,'t');tt=K.gen();R=PolynomialRing(K,'w');w=R.gen();C3=K.extension(w**3-K(P),'w');ww=C3.gen()
b=ww/tt;eta=tt**2-4/tt**2
ck('C3 quotient equation',eta**2==b**6+10*b**3+9)
ck('degree two inverse t square',tt**2==(b**3+5+eta)/2)
# Differentiate b=w/t directly inside the extension.
dbdt=(K(P.derivative())/(3*ww**2))/tt-ww/tt**2
ck('C3 differential identity',C3(1)/ww==QQ(3)/2*b*dbdt/eta)
Kr=FunctionField(QQ,'r');r=Kr.gen();S=PolynomialRing(Kr,'s');s=S.gen();B=Kr.extension(s*s-(r**6+QQ(10)/3*r**3+1),'s');ss=B.gen()
T=r+1/r;Z=ss*(r+1)/r**2
ck('B elliptic quotient',Z**2==(T+2)*(T**3-3*T+QQ(10)/3))
ck('quotient differential',(1-1/r**2)/Z==(r-1)/ss)
ck('trace under inversion',-1/ss+r/ss==(r-1)/ss)
u=polygen(QQ,'u');quartic=(u+2)*(u**3-3*u+QQ(10)/3)
cubic=Q((t**4*quartic(-2+1/t)).numerator())
# expression has denominator one after cancellation
cubic=Q((t**4*quartic(-2+1/t)))
a0,a1,a2,a3=cubic.list();E=EllipticCurve([0,a2,0,a1*a3,a0*a3*a3])
ck('independent Weierstrass j',E.j_invariant()==-QQ(3472875)/4,{'cubic':str(cubic),'Weierstrass':str(E),'j':str(E.j_invariant())})
ck('nonCM algebraic integer obstruction',E.j_invariant().denominator()>1)
# Holomorphic forms t^a dt/z^k: infinity order 5k-6a-7 >=0.
ck('C6 holomorphic dimensions',[sum(5*k-6*a-7>=0 for a in range(10)) for k in range(1,6)]==[0,1,2,3,4])
ck('C6 genus Riemann Hurwitz',(6*(-2)+6*(6-1)+2)//2==10)
ck('C3 genus Riemann Hurwitz',(3*(-2)+6*(3-1)+2)//2==4)
# Independent Cantor composition in the literal F9 presentation.
F3=GF(3);zz=polygen(F3,'zz');F9=GF(9,'i',modulus=zz**2+2*zz+2);ii=F9.gen();R9=PolynomialRing(F9,'x');x=R9.gen();f=x**11-1
zero=(R9(1),R9(0))
def reduce_div(a,b):
 a=a.monic();b%=a
 while a.degree()>5:
  aa=(f-b*b)//a
  assert aa*a==f-b*b
  a=aa.monic();b=(-b)%a
 return a,b

def add(D,E):
 a,b=D;c,d=E
 e,e1,e2=a.xgcd(c);h,h1,h2=e.xgcd(b+d)
 aa=(a*c)//(h*h)
 numer=h1*e1*a*d+h1*e2*c*b+h2*(b*d+f)
 assert numer%h==0
 return reduce_div(aa,(numer//h)%aa)
def mul(n,D):
 out=zero
 while n:
  if n&1:out=add(out,D)
  D=add(D,D);n>>=1
 return out
pt=(x-2*ii,R9(ii));target=(x**4+2*x**3+2*x**2+1,(2*ii+2)*(x*x+x+1))
ck('literal F9 point',ii**2==(2*ii)**11-1)
ck('target Mumford valid',(target[1]**2-f)%target[0]==0)
ck('11792 point independently composed',mul(11792,pt)==target)
ck('order five independently composed',target!=zero and mul(5,target)==zero)
conjugate=tuple(R9([v**3 for v in h.list()])for h in target)
ck('Galois minus point',conjugate==(target[0],-target[1]))
ck('theta four detector nonzero',mul(4,target)!=zero)
# Lang trace: use quotient algebra multiplication rather than companion-matrix API.
R=PolynomialRing(QQ,'frob');z=R.gen();A=R.quotient(z**10+24*z**5+243,'F');F=A.gen();hh=4-F-3/F
mat=lambda a:matrix(QQ,10,10,lambda i,j:(a*F**j).lift()[i])
ck('Lang degree quotient algebra',(1-F).norm()==268)
ck('Lang theta and D pairings',(mat(hh).trace()/2,mat(hh*hh).trace()/2)==(20,110))
ck('nontranslate determinant',matrix(QQ,[[5,20],[20,110]]).det()==150)
# CM isogeny pairing by Laurent coefficient sums and cyclotomic trace.
C11=CyclotomicField(11);z=C11.gen();hs=[2-z**k-z**(-k)for k in range(1,6)]
Gram=matrix(QQ,5,lambda i,j:(hs[i]*hs[j]).trace()/2)
ck('CM five curve Gram',Gram==11*identity_matrix(5)+22*ones_matrix(5),{'determinant':int(Gram.det())})
# CM19 exact old local polynomial; new proof tests its number-field premises.
old=json.loads(Path('campaign-code/theory397/geometry/cm19-nonharmonic-v1.json').read_text());C19=CyclotomicField(19,'zeta19')
t19=C19(old['character_trace_F']);d19=C19(old['degree2_character_determinant']);disc=t19*t19-4*d19
ck('CM19 nonsquare independently recomputed',not disc.is_square())
ck('CM19 t squared over d nonintegral',(t19*t19/d19).denominator()==191 and not (t19*t19/d19).is_integral())
# Surface exceptional support pairing independent complement formulation.
cm=json.loads(Path('campaign-code/theory371/geometry/CM15-complete-exceptional-lattice-v1.json').read_text())
exc=[set(a)for o in cm['exceptional_support_orbits']for a in o['supports']]
pairs=[{k,15-k}for k in range(1,8)];pair4=[p|q for p,q in combinations(pairs,2)]
ck('all CM15 exceptional supports not divisor complements',all(e!=p for e in exc for p in pair4),{'support_checks':len(exc)*len(pair4)})
# Characteristic-three actual generic point group law.
K=FunctionField(F3,'x');xx=K.gen();Ry=PolynomialRing(K,'y');y=Ry.gen();L=K.extension(y*y-(xx**3-xx),'y');yy=L.gen()
def eadd(P,Q):
 if P is None:return Q
 if Q is None:return P
 x1,y1=P;x2,y2=Q
 if x1==x2:
  if y1==-y2:return None
  slope=(3*x1*x1-1)/(2*y1)
 else:slope=(y2-y1)/(x2-x1)
 x3=slope*slope-x1-x2
 return x3,-y1+slope*(x1-x3)
P=(L(xx),yy);aP=(L(xx+1),yy);two=eadd(aP,aP);ans=eadd((P[0],-P[1]),(two[0],-two[1]))
ck('generic char3 Frobenius equals minus1 minus2a',ans==(xx**3,yy**3))
# Quaternion norm, then graph intersection reconstructed from norm differences.
vecs=[vector(QQ,[1,0,0,0]),vector(QQ,[0,1,0,0]),vector(QQ,[-QQ(1)/2,0,-QQ(1)/2,0]),vector(QQ,[0,-QQ(1)/2,0,-QQ(1)/2])]
norm=lambda v:v[0]**2+v[1]**2+3*v[2]**2+3*v[3]**2
N=matrix(QQ,4,lambda i,j:norm(vecs[i]+vecs[j])-norm(vecs[i])-norm(vecs[j]))
NG=matrix(ZZ,6,6);NG[0,1]=NG[1,0]=1
for k in range(4):
 NG[0,k+2]=NG[k+2,0]=norm(vecs[k]);NG[1,k+2]=NG[k+2,1]=1
for i in range(4):
 for j in range(4):NG[i+2,j+2]=norm(vecs[i]-vecs[j])
ck('quaternion order trace determinant',N.det()==9)
ck('full graph NS determinant',NG.det()==-9)
# Global branch words: independently form Magnus coefficients of supplied exact words.
data=json.loads((GDIR/'global-nearby-and-moment-v1.json').read_text())
for row in data['global_branch_gluing']['rows']:
 linear=vector(ZZ,4);quad=zero_matrix(ZZ,4)
 for letter,sheet,sgn in row['surface_word']:
  j=(0 if letter=='a'else 2)+sheet;e=vector(ZZ,4);e[j]=sgn
  quad+=matrix(ZZ,4,4,lambda i,k:linear[i]*e[k]);
  if sgn==-1:quad[j,j]+=1
  linear+=e
 ck('global surface Magnus '+str(row['handle_monodromies']),linear==0 and quad==matrix(row['integral_cup']) and quad.det()==1)
# Fourier density guard and conductor ring exact symbolic control.
rr=QQ(-1)/4;FG=matrix(QQ,5,lambda i,j:rr**abs(i-j))
ck('uniform Fourier determinant',FG.det()==(QQ(15)/16)**4 and FG!=identity_matrix(5))
R=PolynomialRing(QQ,'h,m');h,m=R.gens();I=R.ideal(h*(h-m))
ck('conductor Poincare square',I.reduce((2*h-m)**2-m*m)==0)
ck('conductor projection formula',I.reduce(h*(2*h-m)-h*h)==0)
# Root actual adjoint operators: reconstruct each column using 2x2 conjugation.
root=json.loads(Path('campaign-code/theory398/root/chow-adjoint-span-v1.json').read_text());k=GF(5)
basis=[matrix(k,[[1,0],[0,-1]]),matrix(k,[[0,1],[0,0]]),matrix(k,[[0,0],[1,0]])]
acts={}
for row in root['group_actions']:
 g=matrix(k,2,row['g']);cols=[]
 for B in basis:
  C=g*B*g.inverse();cols.append(vector(k,[C[0,0],C[0,1],C[1,0]]))
 M=matrix(cols).transpose();ck('adjoint row '+str(row['g']),M==matrix(k,row['matrix']))
 acts[tuple(map(int,g.list()))]=M
n=0
for g,Ag in acts.items():
 for h,Ah in acts.items():
  gh=matrix(k,2,g)*matrix(k,2,h)
  assert Ag*Ah==acts[tuple(map(int,gh.list()))];n+=1
ck('all root adjoint products',n==14400,{'products':n})
# Integer lifts fail globally: ensure the guarded span restriction is material.
M=matrix(ZZ,acts[(1,1,0,1)]);ck('integer lift hostile',M**5!=identity_matrix(ZZ,3) and (M**5-identity_matrix(ZZ,3)).change_ring(k)==0)
for i,j,k0,l in product(range(3),repeat=4):
 Eij=zero_matrix(ZZ,3);Eij[i,j]=1;Ekl=zero_matrix(ZZ,3);Ekl[k0,l]=1;want=zero_matrix(ZZ,3)
 if j==k0:want[i,l]=1
 assert Eij*Ekl==want
ck('matrix units coefficient shadow',True,{'identities':81,'geometric_proof':'Proper push along wrong-axis constant maps kills dimension-one cycles; see review derivation.'})
# Independent exterior-algebra implementation for the compact higher Picard cube.
EA=ExteriorAlgebra(QQ,12,'e');e=EA.gens();c1=EA(0);c2=EA(0)
for mask in range(8):
 ids=[i for i in range(3) if mask>>i&1];sign=(-1)**(3-len(ids));theta=EA(0)
 for a,b in [(0,1),(2,3)]:
  theta+=sum((e[4*i+a] for i in ids),EA(0))*sum((e[4*i+b] for i in ids),EA(0))
 c1+=sign*theta;c2+=sign*theta*theta/2
ck('higher Picard cube via Sage exterior algebra',c1==0 and c2.monomial_coefficients()[next(iter((e[0]*e[1]*e[6]*e[11]).monomial_coefficients()))]==1)
# Genus-two p-rank check by nilpotent Hasse-Witt matrix.
f5=polygen(GF(3),'v')**5-1
HW=matrix(GF(3),2,lambda i,j:f5[3*(i+1)-(j+1)])
ck('J5 p-rank zero',HW!=0 and HW*HW==0)
# Independent linear coefficient elimination for all planes through the literal line.
polydata=json.loads(Path('theory329-scroll-receiver.json').read_text());PR=PolynomialRing(QQ,'x',6);xc=PR.gens();FC=PR(polydata['integral_cubic'])
AR=PolynomialRing(QQ,'a,b,c,d,s,t,u');a,b,c,d,s,t,u=AR.gens();restricted=FC(u*a,u*b,u*c,s,t,u*d)
linear=[]
for ex in [(2,0,1),(1,1,1),(0,2,1)]:
 linear.append(sum((co*prod(AR.gens()[j]**m[j] for j in range(4))for m,co in restricted.dict().items() if tuple(m[4:])==ex),AR(0)))
Lin=matrix(QQ,[[q.monomial_coefficient(v)for v in [a,b,c,d]]for q in linear]);ker=Lin.right_kernel()
ck('cubic plane linear kernel',ker.dimension()==1 and ker.basis()[0]==vector(QQ,[1,2,1,0]))
res=restricted.subs({b:2*a,c:a,d:0})
ck('cubic plane residual',res==9*a*a*s*u*u-3*a*a*t*u*u-9*a**3*u**3)
ck('cubic characteristic-three hostile',all(ZZ(v)%3==0 for v in res.coefficients()) and res!=0)
# Literal arithmetic-to-cycle character: recompute from all rational generators.
gens=json.loads(Path('campaign-code/theory397/integral-history/s-integer22-matrices-v1.json').read_text())['coordinates']
Mgens=[matrix(QQ,[[QQ(v) for v in row] for row in g['matrix']]) for g in gens]
char=matrix(GF(5),3,22)
for j,G in enumerate(Mgens):
 D=(G-identity_matrix(QQ,2))/5
 char[:,j]=matrix(GF(5),3,1,[D[0,0],D[0,1],D[1,0]])
ck('root arithmetic character actual generators',char==matrix(GF(5),root['original_arithmetic_character']) and char.rank()==3)
rels=json.loads(Path('campaign-code/theory397/integral-history/s-integer-original31-relators-v1.json').read_text())
for row in rels['relators']:
 total=vector(GF(5),3);real=identity_matrix(QQ,2)
 for letter in row['amalgam_relator']:
  total+=(1 if letter>0 else -1)*char.column(abs(letter)-1)
  real*=Mgens[abs(letter)-1]**(1 if letter>0 else -1)
 assert total==0 and real==identity_matrix(QQ,2)
ck('all31 actual words and character relations',len(rels['relators'])==31)
out={'schema':'Theory398GeometryIndependentReconstruction-v1','automatic_promotions':0,'producer_scripts_imported':False,'checks':checks,'count':len(checks),'passed':True,'authority':'Exact independent algebraic calculations; geometric Hodge, Chow and source applications require the accompanying written review.'}
RDIR.joinpath('independent-reconstruction-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS',len(checks),'checks including 14400 adjoint products and independent Cantor arithmetic')
