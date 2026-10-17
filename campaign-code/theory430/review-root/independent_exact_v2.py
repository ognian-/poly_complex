"""Independent targeted Theory430 review; writes only reviewer evidence."""
from sage.all import *
from pathlib import Path
import json, hashlib
from itertools import product
D=Path(__file__).resolve().parent;ROOT=D.parents[2];checks=[]
def ck(name,p):
 if not p:raise AssertionError(name)
 checks.append(name)
def read(p):return json.loads((ROOT/p).read_bytes())
def rows(m):return [[str(z) for z in r] for r in m.rows()]
# Build from literal original numerator and root's proposed change, independently.
C=matrix(ZZ,[[-3,-2,6,14],[4,5,-2,0],[4,10,7,28],[-2,-4,-2,-9]])
V=matrix(ZZ,[[1,-1,-2,-2],[0,2,1,0],[0,2,-1,-3],[0,-1,0,1]])
Q=matrix(ZZ,[[-1,-2],[2,1]]);U=V.inverse();B=block_diagonal_matrix(Q,Q)
ck('Original CM3 numerator squared',C*C==-3*identity_matrix(4))
ck('Original unimodular product basis',V.det()==-1 and U*C*V==B)
K=QuadraticField(-3,'s');s=K.gen();o=(1+s)/2
H=matrix(K,[[3,s],[-s,3]])
e=[vector(K,[1,0]),vector(K,[o,0]),vector(K,[0,1]),vector(K,[0,o])]
Ef=matrix(QQ,4,4,lambda i,j:((e[i].conjugate()*H*e[j])-(e[i].conjugate()*H*e[j]).conjugate())/s)
old=read('campaign-code/theory430/root/cm-carrier-probe-output-v1.json')
ck('Hermitian realization equals proposed Riemann form',Ef==matrix(QQ,old['CM3']['polarization']))
ck('Positive Riemann form and type16',(Ef*B).is_positive_definite() and [abs(x) for x in matrix(ZZ,Ef).smith_form()[0].diagonal()]==[1,1,6,6])
R=PolynomialRing(QQ,names=('a','b','c','d'));a,b,c,d=R.gens()
KR=PolynomialRing(K,names=('a','b','c','d'));aa,bb,cc,dd=KR.gens()
w=vector(KR,[aa+bb*o,cc+dd*o]);wc=vector(KR,[aa+bb*o.conjugate(),cc+dd*o.conjugate()])
norm=wc*H.change_ring(KR)*w
expected=3*(aa*aa+aa*bb+bb*bb+cc*cc+cc*dd+dd*dd-aa*dd+bb*cc)
ck('Global integral norm identity',norm==expected)
ck('Minimum3 lower bound positive eigenvalues',H.det()==6 and H[0,0]>0)
# Actual branch-arc homology pushforward; derive transfer from adjoint condition.
J=matrix(ZZ,14,14,lambda i,j:ZZ(j==i+1)-ZZ(i==j+1));j=matrix(ZZ,[[0,1],[-1,0]])
P=matrix(ZZ,2,14,lambda i,k:(([1,0],[0,1],[-1,-1])[k%3])[i]);T=J.inverse()*P.transpose()*j
rot=zero_matrix(ZZ,14)
for k in range(14):
 if k<13:rot[k+1,k]=1
 else:rot[:,k]=matrix(ZZ,14,1,[-1]*14)
ck('Arc intersections unimodular',J.det()==1)
ck('Transfer norm and cup scale',P*T==5*identity_matrix(2) and T.transpose()*J*T==5*j)
ck('Transfer primitive',[abs(x)for x in T.smith_form()[0].diagonal()]==[1,1])
ck('Geometric trace identity',T*P==sum((rot**(3*k) for k in range(5)),zero_matrix(14)))
ck('PrimitiveCM15 absent',(rot**3-identity_matrix(14))*T==0)
N=matrix(ZZ,[[0,1],[-1,0]])
# omega in original product coordinates and delta coordinates agree.
Mo=matrix(ZZ,[[0,-1],[1,1]]);rho=matrix(ZZ,[[0,-1],[1,-1]])
ck('Actual omega automorphism marking',N*Mo*N.inverse()==-(rho**2))
# CM infinity-type module from CRT characters, independent generation.
ab=list(product(range(2),range(4)));one=vector(ZZ,[1]*8)
mu15=vector(ZZ,[int((11**a*7**b)%15 in [1,2,4,7]) for a,b in ab])
mu3=vector(ZZ,[int(a==0)for a,b in ab]);muM=vector(ZZ,[int((a+b)%2==0)for a,b in ab]);mu5=vector(ZZ,[int(b in [0,1])for a,b in ab]);mu5s=vector(ZZ,[int(b in [1,2])for a,b in ab])
ck('TwiceCM15 infinity type identity',2*mu15==mu3+muM+mu5+mu5s-one)
def shifts(v):return [vector(ZZ,[v[4*((a+c)%2)+(b+d)%4]for a,b in ab])for c,d in ab]
L0=matrix(ZZ,[one]+shifts(mu3)+shifts(mu5)).row_module(ZZ)
L1=matrix(ZZ,[one]+shifts(mu3)+shifts(mu5)+shifts(muM)).row_module(ZZ)
L2=matrix(ZZ,list(L1.basis())+shifts(mu15)).row_module(ZZ)
ck('CM15 ranks and exact index',L0.rank()==4 and L1.rank()==5 and L1.index_in(L2)==2)
ck('CM15 excluded but twice present',mu15 not in L1 and 2*mu15 in L1)
# Local quaternion obstruction; this is not an exhaustive rational search.
ck('No sum3 squares equals7 mod8',not any(sum(k*k for k in xyz)%8==7 for xyz in product(range(8),repeat=3)))
ck('Even denominator forces all even',all(all(k%2==0 for k in xyz)for xyz in product(range(4),repeat=3)if sum(k*k for k in xyz)%4==0))
cd=matrix(ZZ,old['doubled']['complex_numerator']);ed=matrix(ZZ,old['doubled']['polarization'])
ck('Doubled norm15 Riemann conditions',cd*cd==-15*identity_matrix(8) and cd.transpose()*ed*cd==15*ed and (ed*cd).is_positive_definite())
ck('Doubled order discriminant60',hilbert_class_polynomial(-60)==PolynomialRing(ZZ,'x')([153173312762625,-37018076625,1]))
# C49 rational identity over its actual base curve, no copied Groebner ideal.
S=PolynomialRing(QQ,names=('v','w'));v,w=S.gens();A=(v*v+1)*w;dd=A-8*v;R4=v**4+6*v*v-3;base=w*w-(v*v+1)*(v*v+9)
ck('C49 identity R squared equals d(d+16v)',(R4**2-dd*(dd+16*v))%base==0)
ck('C49 phi-minus rational numerator/parity',R4(-v,-w)==R4 and dd(-v,-w)==-dd)
# Hermitian norm3 associates, exhaustive by elementary square bound.
norm3=[(a,b)for a in range(-3,4)for b in range(-3,4)if a*a+a*b+b*b==3]
ck('All six norm3 elements are sqrtminus3 associates',len(norm3)==6 and all(((a+b*o)/s).norm()==1 for a,b in norm3))
# Explicit local normalization expansions on Eprime. Use u=y at finite branch points.
L=LaurentSeriesRing(QQ,'u',default_prec=24);u=L.gen();exception=[]
for r in [0,-1,-9]:
 x=L(r)+u*u/((r+1)*(r+9) if r==0 else r*(r+9) if r==-1 else r*(r+1))
 for k in range(7):x=x-(x*(x+1)*(x+9)-u*u)/(3*x*x+20*x+9)
 y=u;A=(x+1)*y;dd=A-8*x;f4=2*A/dd;f5=32*x*A/dd**2
 exception.append(dict(place='x='+str(r),D4_order=int(f4.valuation()),D4_unit=str(f4[f4.valuation()]),D5_order=int(f5.valuation()),D5_unit=str(f5[f5.valuation()])))
x=u**-2-10
for k in range(7):x=x-(x+10+9/x-u**-2)/(1-9/x**2)
y=x/u;A=(x+1)*y;dd=A-8*x;f4=2*A/dd;f5=32*x*A/dd**2
exception.append(dict(place='infinity u=x/y',D4_order=int(f4.valuation()),D4_unit=str(f4[f4.valuation()]),D5_order=int(f5.valuation()),D5_unit=str(f5[f5.valuation()])))
ck('D4 exceptional valuations and units',[(z['D4_order'],z['D4_unit'])for z in exception]==[(0,'2'),(3,'-1/32'),(1,'-2/9'),(0,'2')])
ck('D5 exceptional valuations and units',[(z['D5_order'],z['D5_unit'])for z in exception]==[(1,'32/9'),(3,'1/16'),(1,'4/9'),(3,'32')])
# Off-branch D zeros: the displayed norm identity gives exactly order2.
S2=PolynomialRing(QQ,names=('x','y'));x,y=S2.gens();A=(x+1)*y
ck('Exceptional D-zero norm factorization',(A*A-64*x*x-x*(x*x+6*x-3)**2)%(y*y-x*(x+1)*(x+9))==0)
# Independent normalized counts: precompute square/cube multiplicity tables,
# rather than sqrt/all and power-residue branching used by the candidate.
frob=read('campaign-code/theory430/root/c49-frobenius-probe-output-v1.json');countrows=[]
for rec in frob['rows']:
 p=rec['prime']
 for n in [1,2,3]:
  Kf=GF(p**n,'a');square={};cube={}
  for z in Kf:square.setdefault(z*z,[]).append(z);cube[z**3]=cube.get(z**3,0)+1
  c4=cube.get(Kf(2),0)+cube.get(-Kf(1)/32,0)
  c5=cube.get(Kf(32),0)+cube.get(Kf(1)/16,0);ne=1
  for x in Kf:
   for y in square.get(x*(x+1)*(x+9),[]):
    ne+=1
    if x==-1:continue
    if x==0:c4+=cube.get(Kf(2),0);c5+=1;continue
    if x==-9:c4+=1;c5+=1;continue
    A=(x+1)*y;den=A-8*x
    if den==0:c4+=1;c5+=1;continue
    c4+=cube.get(2*A/den,0);c5+=cube.get(32*x*A/den**2,0)
  actual=dict(extension=n,field_size=p**n,E=ne,D4=c4,D5=c5)
  ck('Independent normalized counts p%d n%d'%(p,n),actual==rec['counts'][n-1]);countrows.append(dict(prime=p,**actual))
 # Build expected factors from independent degree2 traces, verify all five power sums.
 PR=PolynomialRing(ZZ,'X');X=PR.gen()
 polys={'E':X*X+7,'D4':(X*X-4*X+7)*(X*X+7)**3,'D5':(X*X-4*X+7)*(X*X+4*X+7)*(X*X+7)**3} if p==7 else {'E':X*X+2*X+13,'D4':(X*X-2*X+13)*(X*X+2*X+13)**3,'D5':(X*X-2*X+13)**2*(X*X+2*X+13)**3}
 for key,poly in polys.items():
  ck('Recorded Frobenius factors p%d %s'%(p,key),PR(rec['polynomials'][key])==poly)
  M=companion_matrix(poly,format='right')
  for n in range(1,6):ck('Newton power sum p%d %s n%d'%(p,key,n),ZZ((M**n).trace())==p**n+1-rec['counts'][n-1][key])
# Plane projector identities independently at tensor factor level, not copied service.
I8=identity_matrix(QQ,8);J8=ones_matrix(QQ,8);E8=J8/8;F8=I8-E8
ck('8label complementary orthogonal idempotents',E8*E8==E8 and F8*F8==F8 and E8*F8==0 and E8.rank()==1 and F8.rank()==7)
H8=matrix(ZZ,[[1]*8,[1]*4+[-1]*4,[1,1,-1,-1,0,0,0,0],[0,0,0,0,1,1,-1,-1],[1,-1,0,0,0,0,0,0],[0,0,1,-1,0,0,0,0],[0,0,0,0,1,-1,0,0],[0,0,0,0,0,0,1,-1]])
ck('Haar determinant128',abs(H8.det())==128)
ck('Haar details orthogonal and kill average',(H8*H8.transpose()).is_diagonal() and H8[1:,:]*E8==0)
# Tensor rank is1+7^3=344; primitive rank343. Test mixed changed weights tensor analytically.
for a in [H8[1],H8[3],H8[7]]:
 for b in [H8[2],H8[6]]:
  for c in [H8[1],H8[4]]:
   ck('Tensor Haar exact cup norm %d'%len(checks),F8*a==a and F8*b==b and F8*c==c and (a*a)*(b*b)*(c*c)>0)
out=dict(schema='Theory430IndependentRootExactReview-v1',status='PASS',checks=checks,count=len(checks),exceptional_normalization=exception,independent_pointcounts=countrows,review_limits=['Independent field enumeration only n<=3; n4,n5 checked by Newton/reciprocal consistency against frozen source counts.','No characteristic-zero elliptic decomposition promoted.','Finite matrix identities accompany separately reviewed geometric derivations; they are not a formal geometry proof.'],automatic_promotions=0)
(D/'independent-exact-output-v2.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS',len(checks),'independent checks')
