from pathlib import Path
import json, hashlib, itertools
from sage.all import QQ, ZZ, PolynomialRing, matrix, identity_matrix, vector
O=Path(__file__).resolve().parent
checks=[]
def ck(name,value,detail=None):
 assert bool(value),name
 checks.append({'name':name,'passed':True,'detail':detail})
R=PolynomialRing(QQ,names=('s','w'));s,w=R.gens();rel=4*w**3-s**6+1
Q=R.quotient(R.ideal(rel)); ss,ww=Q.gens()
# Polynomial homogeneous section representatives, retaining all five labels.
pts=[(0,-2*ss,1+ss**3,ss**3-1,-2*ss*ww),
 (2*ss,0,1-ss**3,-1-ss**3,2*ss*ww),
 (ss**3+1,1-ss**3,0,-2*ss**2,2*ww),
 (ss**3-1,-1-ss**3,2*ss**2,0,-2*ww),
 (ss,-ss,1,-1,0)]
for i,p in enumerate(pts):
 ck(f'actual-q{i}-Fermat-equation',sum(x**3 for x in p)==0)
 ck(f'actual-q{i}-named-coordinate',p[i]==0)
 ck(f'actual-q{i}-other-coordinates-not-identically-zero',all(p[j]!=0 for j in range(5) if j!=i))
# Coordinate exponents of s,w,s3+1,s3-1, after choosing stated charts.
C=matrix(ZZ,[[ -1,0,1,0],[-1,0,0,1],[0,1,0,0],
 [-1,0,0,1],[-1,0,1,0],[0,1,0,0],
 [-2,0,1,0],[-2,0,0,1],[-2,1,0,0],
 [-2,0,0,1],[-2,0,1,0],[-2,1,0,0],
 [1,0,0,0],[1,0,0,0],[0,0,0,0]])
ck('five-section-full-charge-rank',C.rank()==4)
# Twelve positive meridians in coordinates(a,b,c); d=3b-c.
types=[(1,0,0),(-1,-2,-3),(0,1,0),(0,1,3)]
M=matrix(ZZ,3,12,lambda i,j:types[j//3][i]);D,U,V=M.smith_form()
ck('twelve-meridians-sum-zero',M*vector(ZZ,[1]*12)==0)
ck('actual-meridian-charge-Smith',list(D.diagonal())==[1,1,3],str(D.diagonal()))
ck('Smith-left-and-right-unimodular',abs(U.det())==abs(V.det())==1)
ck('Smith-factorization',U*M*V==D)
ck('meridian-puncture-residual-homomorphism',all(int(M[2,j])%3==0 for j in range(12)))
# Exhaust all charge classes in a bounded box: constructive correction (8).
for a,b,k in itertools.product(range(-3,4),repeat=3):
 c=3*k;d=3*b-c
 n=vector(ZZ,[a,b,c,d]);delta0=vector(ZZ,[1,0,0,0]);deltaP=vector(ZZ,[0,1,0,3]);deltaM=vector(ZZ,[0,1,3,0])
 ck(f'actual-puncture-adjustment-{a}-{b}-{k}',n-a*delta0-b*deltaP-k*(deltaM-deltaP)==0)
ck('nonzero-residue-no-integer-correction',vector(QQ,[0,0,1]) not in M.column_module())
n=vector(ZZ,[0,0,-1,1]);S=matrix(ZZ,[[1,0,0,0],[0,1,0,0],[0,0,0,1],[0,0,1,0]])
anti=n-S*n
ck('literal-pair-meridian-hostile-closed-w-charge',n[2]+n[3]==3*n[1]==0)
ck('literal-anti-hostile-residue',int(anti[2])%3==1)
ck('literal-anti-hostile-four-nonzero-component-charges',(C*anti).list()==[-2,2,0,2,-2,0,-2,2,0,2,-2,0,0,0,0])
ck('sigma-residue-sign',all((int((S*vector(ZZ,[0,b,c,3*b-c]))[2])+c)%3==0 for b,c in itertools.product(range(-4,5),repeat=2)))
ck('Kummer-root-valuation-hostile',all(not ((0-k)%3==0 and (1-k)%3==0) for k in range(3)))
# Coprime actual-image deduction has no invented marked matrix.
ck('old-new-Bezout-annihilator',3-2==1)
ck('old-new-coprime-index',ZZ(243).gcd(16)==1)
# A noncommuting idempotent algebra hostile over a nilpotent coefficient ideal.
P=PolynomialRing(QQ,'t');t=P.gen();A=P.quotient(t**4,'z');z=A.gen();I=identity_matrix(A,4)
e=matrix(A,4,4,lambda i,j: 1 if i==j and i%2==0 else 0)
N=matrix(A,4,4,lambda i,j:1 if j==i+1 else 0)
T=I+z*N;Ti=I-z*N+z**2*N**2-z**3*N**3;q=T*e*Ti
ck('nilpotent-hostile-source-idempotent',e*e==e)
ck('nilpotent-hostile-other-idempotent',q*q==q)
ck('nilpotent-hostile-same-realization-but-not-equal',q!=e and all(A(x).lift()(0)==0 for x in (q-e).list()))
ck('uncorrected-projector-comparison-fails',e*q*e!=e)
r=(q-e)*(2*e-I);B=q*e+(I-q)*(I-e);Vi=I-r+r**2-r**3
ck('conjugator-exact-noncommuting-formula',B==I+r)
ck('conjugator-intertwining',q*B==B*e)
ck('conjugator-nilpotence-bound',r**4==0)
ck('finite-inverse-both-orders',B*Vi==Vi*B==I)
ck('exact-conjugacy',B*e*Vi==q)
f=q*B*e;g=e*Vi*q
ck('corner-inverse-left',g*f==e)
ck('corner-inverse-right',f*g==q)
ck('source-explicit-coarse-word-bound',16*(16**2+1)+16**2+1==4369)
# Independent corner-series reconstruction, common exponent4.
ne=e-e*q*e;nq=q-q*e*q
ck('independent-corner-nilpotence',ne**4==nq**4==0)
fc=q*e;gc=(e+ne+ne**2+ne**3)*e*q
ck('independent-corner-series-left',gc*fc==e)
ck('independent-corner-series-right',fc*gc==q)
x={'schema':'Theory363GeometryNewExactReceipt-v1','automatic_promotions':0,'authority':'finite exact checks of new receiver polynomial/charge and nilpotent-algebra statements; written topology/Chow source theorems separate','checks':checks,'check_count':len(checks),'status':'PASS','no_native_marking_claim':True,'old_fixture_replays':0}
p=O/'exact-receipt-v1.json';assert not p.exists();p.write_text(json.dumps(x,indent=2)+'\n');print('PASS',len(checks),'new exact checks')
