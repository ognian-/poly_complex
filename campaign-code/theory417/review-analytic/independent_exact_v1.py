"""Independent receiver reconstruction for bounded Theory417 analytic review."""
from sage.all import *
from pathlib import Path
import json, time
D=Path(__file__).resolve().parent
started=time.monotonic(); out={'automatic_promotions':0,'authority':'independent exact/ball reconstruction; advisory'}
B=matrix(QQ,json.load(open('campaign-code/theory415/integral-history/actual-graph-bidomain-v1.json'))['bidomain_matrix'])
assert B==B.T and B*vector(QQ,[1]*81)==0
K=QuadraticField(1609,'z',embedding=AA(1609).sqrt()); z=K.gen()
Q=matrix(K,[[QQ(8)/15,QQ(4)/15],[QQ(6)/25,QQ(9)/25]])
lam=(67+z)/150; v=vector(K,[Q[0,1],lam-Q[0,0]])
weights=vector(K,[9*v[0]**2]*40+[10*v[1]**2]*41); weights/=sum(weights)
def conditional(partition):
 return matrix(K,81,lambda i,j: weights[j]/sum(weights[k] for k in range(81) if partition[k]==partition[i]) if partition[j]==partition[i] else 0)
G=QQ(5)/2*identity_matrix(K,81)-conditional([i>=40 for i in range(81)])-QQ(3)/2*conditional([i%3 for i in range(81)])
assert diagonal_matrix(weights)*G==(diagonal_matrix(weights)*G).T
assert weights*G==0 and G*vector(K,[1]*81)==0
# A good-prime coprimality certificate implies characteristic-zero coprimality:
# monic characteristic polynomials reduce without denominators, and gcd degree
# can only increase after reduction. Common exact nullvectors give the factor x.
prime=1009
while True:
 prime=next_prime(prime); kp=GF(prime)
 if not kp(1609).is_square():continue
 try:
  zp=kp(1609).sqrt(); reduceK=lambda v:sum(kp(c)*zp**j for j,c in enumerate(v.list()))
  Bp=B.change_ring(kp); Gp=matrix(kp,81,[reduceK(v) for v in G.list()])
 except (ZeroDivisionError,TypeError):continue
 gcd=Bp.charpoly().gcd(Gp.charpoly())
 if gcd.degree()==1:break
assert str(gcd)=='x' and Bp.rank()==Gp.rank()==80
out['state_clock']={'characteristic_zero_gcd':'x','proof':'Good-prime monic characteristic polynomial gcd x bounds characteristic-zero gcd; exact nullvectors force x. Modular ranks80 and exact nullvectors force exact ranks80.','prime':int(prime),'sqrt1609_mod_prime':int(zp),'modular_gcd':str(gcd),'ranks':[80,80],'detailed_balance':True}
print('PASS exact spectral obstruction',flush=True)
# Independently evaluate the degree-40 polynomial in Bernstein form, at 192 bits.
R=RealBallField(192); C=12*identity_matrix(R,81)-B.change_ring(R); N=40; a=QQ(1)/10; h=a
powC=[identity_matrix(R,81)]
for k in range(1,N+1): powC.append(powC[-1]*C/k)
# Direct scalar Bernstein weight of t^k after t=a+hs; no matrix power-basis conversion.
minimum=None
for j in range(N+1):
 bj=sum((R(sum(binomial(k,l)*a**(k-l)*h**l*QQ(binomial(j,l))/binomial(N,l) for l in range(min(j,k)+1)))*powC[k] for k in range(N+1)),matrix(R,81))
 v=min(t.lower() for t in bj.list()); minimum=v if minimum is None else min(minimum,v)
normC=max(sum(abs(x) for x in row) for row in (12*identity_matrix(QQ,81)-B).rows())
# Alternative rigorous infinity-norm remainder, avoiding the inherited variational bound.
bound=R(normC)/5; assert bound<42
rem=bound**41/factorial(41)/(1-bound/42)
assert minimum>rem.upper()
out['whole_interval_B81']={'precision':192,'degree':40,'interval':['1/10','1/5'],'bernstein_min_lower':str(QQ(minimum)),'remainder_upper':str(QQ(rem.upper())),'positive_margin':True,'independent_infinity_norm_bound':str(normC)}
print('PASS B81 and spectral obstruction',flush=True)
# Tensor-product ordinary de Rham reconstruction over F3[t^3].
k=GF(3); Dt=matrix(k,3,3,lambda i,j: j if i==j-1 else 0)
def absolute(m):
 n=m if m%3==0 else m-1
 Dx=matrix(k,n,m,lambda i,j:j if i==j-1 else 0)
 d0=Dt.tensor_product(identity_matrix(k,m)).stack(identity_matrix(k,3).tensor_product(Dx))
 d1=(-identity_matrix(k,3).tensor_product(Dx)).augment(Dt.tensor_product(identity_matrix(k,n)))
 assert d1*d0==0
 return d0,d1,[3*m,3*m+3*n,3*n]
da,ea,na=absolute(10); db,eb,nb=absolute(27)
M0=matrix(k,81,30)
for i in range(3):
 for j in range(9): M0[i*27+3*j,i*10+j]=1
M1=block_matrix(k,[[M0,zero_matrix(k,81,27)],[zero_matrix(k,81,30),zero_matrix(k,81,27)]])
M2=zero_matrix(k,81,27)
assert db*M0==M1*da and eb*M1==M2*ea
H=[]; induced=[]
for dims,ds in [(na,[da,ea]),(nb,[db,eb])]: H.append([dims[0]-ds[0].rank(),dims[1]-ds[0].rank()-ds[1].rank(),dims[2]-ds[1].rank()])
for deg,(M,diff) in enumerate([(M0,da),(M1,ea),(M2,zero_matrix(k,0,27))]):
 Z=diff.right_kernel().basis_matrix().T
 boundary=zero_matrix(k,nb[deg],0) if deg==0 else [db,eb][deg-1]
 induced.append(int(boundary.augment(M*Z).rank()-boundary.rank()))
assert H==[[4,7,3],[9,18,9]] and induced==[3,3,0]
out['absolute_W1']={'cohomology':H,'induced_ranks':induced,'dt_omission_counterexample':'d(t)=dt maps nontrivially','coefficient_ring':'F3[t^3], constant matrices'}
# Actual cover substitution, including the target equation (not just w^2).
Kc=NumberField(polygen(QQ)**3-3,'c'); c=Kc.gen(); S=PolynomialRing(Kc,'u'); u=S.gen(); F=S.fraction_field()
U=F(c*u/(u+c)**2); w=F((u-c)/(u+c))
assert (u**3+1)*(u**3+9)/(u+c)**6==QQ(4)/3*U**3+9*U**2-6*U+1
assert w*w==1-4*U and c*(1+w)/(1-w)==u
J=matrix(ZZ,[[0,1],[-1,0]]); cup=block_diagonal_matrix(J,J)
T=identity_matrix(ZZ,2).stack(identity_matrix(ZZ,2)); A=identity_matrix(ZZ,2).stack(-identity_matrix(ZZ,2)); H=T.augment(A)
assert T.T*cup*T==2*J and A.T*cup*A==2*J and T.T*cup*A==0
assert abs(H.det())==4 and list(H.smith_form()[0].diagonal())==[1,1,2,2]
out['actual_cover']={'target_equation_verified':True,'square_root_identity':True,'cup':'2J on each eigensublattice','smith':[1,1,2,2],'requires_actual_cover_character_slit':True}
# Observer constant reconstructed from moments of |log y|.
poly=PolynomialRing(QQ,'l'); l=poly.gen(); envelope=((l+1)**2+2)*(1+3*l)
small=24*sum(envelope[n]*factorial(n)/(QQ(3)/2)**(n+1) for n in range(4)); large=48*(2+4)
assert small+large==QQ(5744)/9 and small+large<640
q=16*16623*640*QQ(1)/250000000; assert q<1
out['observer']={'small':str(small),'large':str(large),'Hessian':str(small+large),'contraction':str(q),'radius':'1/250000000'}
# Independent all-forward compression recurrence, with changed n=5,17,64.
K2=QuadraticField(2,'r'); r=K2.gen(); labels=[(0,0,1),(0,1,0),(0,1,1),(1,0,0),(1,0,1),(1,1,0),(1,1,1)]
G1=matrix(K2,7)
for i,b in enumerate(labels):
 if b[0]: G1[i,3]=QQ(1)/2
 else: G1[i,i]=G1[i,labels.index((1,b[1],b[2]))]=1/r
for n in [5,17,64]:
 Gn=matrix(K2,7)
 for i,b in enumerate(labels):
  if b[0]: Gn[i,3]=K2(2)**(-n)
  else:
   Gn[i,i]=Gn[i,labels.index((1,b[1],b[2]))]=r**(-n)
   Gn[i,3]=K2(2)**(-n)*sum(r**v for v in range(1,n))
 assert Gn==G1**n
loss=identity_matrix(K2,7)-G1.T*G1; assert loss**2==loss and loss.rank()==3
out['projective']={'changed_powers':[5,17,64],'inverse_defect_rank':3,'all_n_authority':'written valuation-stratum reconstruction'}
out['runtime_seconds']=time.monotonic()-started; out['status']='PASS'
(D/'independent-exact-receipt-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n')
print('PASS all independent exact constructions',out['runtime_seconds'])
