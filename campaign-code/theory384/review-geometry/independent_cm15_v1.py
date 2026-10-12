from sage.all import *
from pathlib import Path
import json,gzip
P=Path(__file__).parent;G=P.parent/'geometry';frozen=json.load(open(G/'cm15-split-phase-v1.json'));chart=json.load(open('campaign-code/theory375/geometry/CM15-numerical-matrix-level-and-phase-guard-v1.json'));switches=json.load(gzip.open('campaign-code/theory374/geometry/CM15-common-arithmetic-Schwartz-v1.json.gz'))['switches'];out=[]
emb=[1,2,4,7,8,11,13,14]
for r in frozen['rows']:
 p=r['prime'];k=GF(p);z=k(r['primitive_fifteenth_root']);assert z.multiplicative_order()==15;R=PolynomialRing(k,'x');x=R.gen();pol=R(cyclotomic_polynomial(15));A=R.quotient(pol);zz=A.gen();ms=[matrix(k,M)for M in r['source_embedding_matrices']]
 for n,a in enumerate(emb):
  H=diagonal_matrix(k,[2,2,3-2*(z**a+z**(-a))]);assert H.det()!=0;assert ms[emb.index(15-a)].transpose()*H*ms[n]==H;assert ms[n].det()==1
 rho=zero_matrix(k,48)
 for i in range(3):
  for j in range(3):
   # CRT Lagrange interpolation differs from producer's Vandermonde inversion.
   f=sum(ms[n][i,j]*prod((x-z**b)/(z**a-z**b)for b in emb if b!=a)for n,a in enumerate(emb))
   f=A(f);M=matrix(k,8,8,lambda a,b:(f*zz**b).lift()[a])
   for w in(0,1):rho[8*(2*i+w):8*(2*i+w+1),8*(2*j+w):8*(2*j+w+1)]=M
 C=matrix(k,[[QQ(v)for v in row]for row in chart['reference_chart']['matrix']]);Q=C*rho*C.inverse();J=block_matrix(k,[[zero_matrix(k,24),identity_matrix(k,24)],[-identity_matrix(k,24),zero_matrix(k,24)]]);assert Q.transpose()*J*Q==J
 checks=[]
 for sw in switches:
  raw=matrix(QQ,[[QQ(v)for v in row]for row in sw['transport_matrix']]);assert all(v.denominator()%p for v in raw.list());S=raw.change_ring(k);T=S.inverse()*Q*S;assert T.transpose()*J*T==J and T.rank()==48;checks.append(sw['switch'])
 out.append(dict(prime=int(p),Hermitian_pairs=8,symplectic_rank=48,switches=checks,CRT_lift_independent=True,local_phase_authority='Unramified split Weil representation with self-dual measure and its canonical integral splitting; matrix residue checks alone do not choose the metaplectic lift.',opposite_lift_phase=-1))
(P/'independent-cm15-v1.json').write_text(json.dumps(dict(status='PASS',rows=out,actual_global_principal_generator_constructed=False,actual_surface_cup_constructed=False,automatic_promotions=0),indent=2)+'\n');print('PASS actual split CM15 CRT reconstruction')
