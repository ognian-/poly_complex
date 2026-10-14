"""Certified complex-ball Taylor transport on the original marked root path.
Each local remainder uses a complex-disc Cauchy bound on the matrix ODE.
"""
from sage.all import *
from pathlib import Path
import json,sys
D=Path(__file__).parent;all_connections=json.loads((D/'original-character-connections-v1.json').read_text()); b=int(sys.argv[1]); old=next(x for x in all_connections['characters'] if x['b']==b)
F=CyclotomicField(5);zeta=F.gen();T=PolynomialRing(F,'tau');tau=T.gen();Q=T.fraction_field()
A=matrix(Q,[[sage_eval(v,locals={'tau':Q(tau),'zeta5':zeta}) for v in r] for r in old['matrix']])
# Coordinates in (x-2)^j/2^j keep the original marking while conditioning its basis.
S=matrix(QQ,4,lambda j,k: binomial(j,k)*(-2)**(j-k)/QQ(2)**j if k<=j else 0)
A=S*A*S.inverse()
C=ComplexBallField(1024); I=C.gen(0);zc=(2*C.pi()*I/5).exp();emb=F.hom([zc],C,check=False)
P=PolynomialRing(C,'t');data=[[(P([emb(c) for c in A[i,j].numerator()]),P([emb(c) for c in A[i,j].denominator()])) for j in range(4)] for i in range(4)]
den0=lcm([a.denominator() for a in A.list()]);num0=matrix(T,4,lambda i,j:T(A[i,j]*den0))
common_q=P([emb(c) for c in den0]);common_p=[[P([emb(c) for c in num0[i,j]]) for j in range(4)]for i in range(4)]
RBF=RealBallField(1024);CIF=ComplexIntervalField(1024)
N=352;K=512;h=-QQ(1)/K;r=4*abs(h);PS=PowerSeriesRing(C,'z',default_prec=N);z=PS.gen()
U=identity_matrix(C,4);maxM=RBF(0);errors=[]
for k in range(K):
 t=1+QQ(k)*h
 disk=C(CIF(RealIntervalField(1024)(-r,r),RealIntervalField(1024)(-r,r)))
 bound=[];coefs=[[None]*4 for _ in range(4)]
 for i in range(4):
  rr=RBF(0)
  for j in range(4):
   p,q=data[i][j];pp=PS(p(C(t)+z));qq=PS(q(C(t)+z));den=qq.polynomial()(disk)
   if den.contains_zero():raise ValueError('Disc denominator enclosure contains zero at '+str(k))
   rr+=abs(pp.polynomial()(disk)/den)
   coefs[i][j]=pp/qq
  bound.append(rr.upper())
 M=RBF(max(bound));maxM=max(maxM,M)
 # Coefficients of the local fundamental matrix with Y(0)=Id.
 Bs=[identity_matrix(C,4)]
 qq=common_q(C(t)+z);pq=[[common_p[i][j](C(t)+z) for j in range(4)]for i in range(4)]
 degp=max(p.degree() for row in common_p for p in row);degq=common_q.degree()
 Ps=[matrix(C,4,lambda i,j,k=k:pq[i][j][k]) for k in range(degp+1)]
 for n in range(1,N+1):
  right=sum((Ps[j]*Bs[n-1-j] for j in range(min(n-1,degp)+1)),zero_matrix(C,4))
  right-=sum((qq[j]*(n-j)*Bs[n-j] for j in range(1,min(n-1,degq)+1)),zero_matrix(C,4))
  Bs.append(right/(n*qq[0]))
 V=sum((Bs[n]*C(h)**n for n in range(N+1)),zero_matrix(C,4))
 err=(M*RBF(r)).exp()*RBF(QQ(1)/4)**(N+1)/(1-RBF(QQ(1)/4))
 # Square error box safely contains the complex disc in each entry.
 eb=C(CIF(RealIntervalField(1024)(-err.upper(),err.upper()),RealIntervalField(1024)(-err.upper(),err.upper())))
 V=matrix(C,4,lambda i,j:V[i,j]+eb);U=V*U
 errors.append(str(err))
 if k%64==0:print(k,'M',float(M),'radius',max(float(c.rad()) for c in U.list()),flush=True)
# Convert conditioning back to the literal monomial basis.
U=matrix(C,S.inverse())*U*matrix(C,S)
enc=lambda m:[[str(c) for c in row] for row in m.rows()]
o=dict(schema='Theory406OriginalCharacterCertifiedTransport-v1',automatic_promotions=0,b=b,alpha=old['alpha'],arithmetic='ComplexBallField1024',path='tau:1 to0, original Theory396 branch path',steps=K,Taylor_order=N,disc_to_step_radius_ratio=4,maximum_row_norm_bound=str(maxM),matrix=enc(U),determinant=str(U.det()),determinant_separated_from_zero=not U.det().contains_zero(),max_entry_radius=str(max(c.rad() for c in U.list())),local_remainder_formula='exp(Mr)*(|h|/r)^(N+1)/(1-|h|/r); interval-matrix multiplication accumulates all local and rounding errors',conditioning_matrix=[[str(c) for c in row] for row in S.rows()],direction='P(0)=U P(1), columns period values for same horizontal cycle',original_rational_betti_marking_recovered=False)
(D/('original-character-b'+str(b)+'-transport-v2.json')).write_text(json.dumps(o,indent=2)+'\n');print('PASS rigorous enclosure transport',o['determinant_separated_from_zero'])
