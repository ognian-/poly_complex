"""Original C11 Cech crystalline F,V with a requested-precision tail proof."""
from sage.all import *
from pathlib import Path
import json,sys

def compute(genus,precision=8,prime=3,basis='original-cech'):
 if type(genus)is not int or genus not in [5]:raise ValueError('Only actual C11 genus5')
 if type(precision)is not int or not 1<=precision<=32:raise ValueError('Precision1..32 operational bound; mathematical tail applies to every positive precision')
 if type(prime)is not int or prime!=3:raise ValueError('Original coefficient3 receiver only')
 if basis!='original-cech':raise ValueError('Original marking required')
 g=genus;d=2*g+1;N=max(24,3*(precision+1));F=matrix(QQ,2*g);C=matrix(QQ,2*g)
 for i in range(g):C[i,i]=1
 for j in range(1,g+1):C[d-j-1,g+j-1]=QQ(d-2*j)/2
 def rise(a,n):return prod(a+j for j in range(n))
 for i in range(2*g):
  for k in range(N):
   m=3*i+2+d*k;s=2*k+1;r=m%d;l=m//d;a=QQ(r+1)/d
   ratio=rise(a,l)/rise(a-s+QQ(1)/2,l)*rise(a-s+QQ(1)/2,s)/rise(QQ(1)/2,s)
   F[r,i]+=3**(k+1)*binomial(QQ(-1)/2,k)*ratio
 Fc=C.inverse()*F*C;assert min(a.valuation(3)for a in Fc.list())>=0
 Z=Zmod(3**precision);M=Fc.change_ring(Z);J=block_matrix([[zero_matrix(Z,g),identity_matrix(Z,g)],[-identity_matrix(Z,g),zero_matrix(Z,g)]]);V=J.inverse()*M.transpose()*J
 assert M.transpose()*J*M==3*J and M*V==V*M==3
 return dict(schema='Theory424C11OriginalCechFV-v1',status='PASS',genus=g,precision=precision,prime=3,basis=basis,modulus=3**precision,F=[list(map(int,r))for r in M],V=[list(map(int,r))for r in V],terms=N,tail_lower_bound='k-1-2 floor(log_3(4k+1))>k/3-1>=precision for all k>=max(24,3(precision+1))',mathematical_precision='Every positive integer precision; implementation resource cap32',cup='-2J in original integral Cech basis',native_composable=False,automatic_promotions=0,remaining='Actual quotient/Hermitian target maps, coefficientwise marking transport, PD/Nygaard and solid maps')
if __name__=='__main__':
 req=json.loads(Path(sys.argv[1]).read_text());
 if set(req)-{'genus','precision','prime','basis'}:raise ValueError('Unknown receiver field')
 print(json.dumps(compute(**req),indent=2))
