"""Guarded original Cech Frobenius for y²=x^5−1 and y²=x^7−1 at3."""
from sage.all import *
from pathlib import Path
import json,sys

def compute(genus,precision=4,prime=3,basis='original-cech'):
 if type(genus) is not int or genus not in [2,3]:raise ValueError('Only actual A5/J7 genera2,3 are admitted')
 if type(precision) is not int or not 1<=precision<=4:raise ValueError('Proved output precision is1..4')
 if type(prime) is not int or prime!=3:raise ValueError('The exact tail and original marking contract is at prime3')
 if basis!='original-cech':raise ValueError('A different marking requires an explicit comparison')
 d=2*genus+1;F=matrix(QQ,2*genus);C=matrix(QQ,2*genus)
 for i in range(genus):C[i,i]=1
 for j in range(1,genus+1):C[d-j-1,genus+j-1]=QQ(d-2*j)/2
 def rise(a,n):return prod(a+j for j in range(n))
 for i in range(2*genus):
  for k in range(18):
   m=3*i+2+d*k;s=2*k+1;r=m%d;l=m//d;a=QQ(r+1)/d
   ratio=rise(a,l)/rise(a-s+QQ(1)/2,l)*rise(a-s+QQ(1)/2,s)/rise(QQ(1)/2,s)
   F[r,i]+=3**(k+1)*binomial(QQ(-1)/2,k)*ratio
 F=C.inverse()*F*C;Z=Zmod(3**precision);M=F.change_ring(Z);g=genus
 J=block_matrix([[zero_matrix(ZZ,g),identity_matrix(ZZ,g)],[-identity_matrix(ZZ,g),zero_matrix(ZZ,g)]]).change_ring(Z);V=J.inverse()*M.transpose()*J
 assert M.transpose()*J*M==3*J and M*V==V*M==3
 return dict(schema='Theory419OriginalCechFV-v1',status='PASS',genus=g,prime=3,precision=precision,modulus=3**precision,basis=[f'x^{i}dx/y'for i in range(g)]+[f'eta{j}'for j in range(1,g+1)],F=[list(map(int,row))for row in M],V=[list(map(int,row))for row in V],cup='−2J on original integral Cech basis; scalar−2 cancels in adjunction',omitted_tail_valuation_at_least=6,terms=18,source='Kedlaya math/0105031v2 section3 Frobenius lift and exact pole reduction; receiver-local precision proof in hyperelliptic-precision-output-v1.json',automatic_promotions=0,native_composable=False,remaining=['Actual Hermitian target embedding and map matrix','Full Z3 operator or arbitrary precision beyond4','Original filtered, PD/Nygaard, state and solid comparison maps'])
if __name__=='__main__':
 req=json.loads(Path(sys.argv[1]).read_text()) if len(sys.argv)>1 else dict(genus=2,precision=4)
 if set(req)-{'genus','precision','prime','basis'}:raise ValueError('Unknown receiver field')
 print(json.dumps(compute(**req),indent=2))
