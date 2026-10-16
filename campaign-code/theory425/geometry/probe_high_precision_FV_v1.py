from sage.all import *
from pathlib import Path
import json,time,hashlib
D=Path(__file__).parent;start=time.time()
def compute(g,precision):
 if (g,precision) not in [(2,98),(3,75),(2,5),(3,6)]:raise ValueError('Only the explicitly retained A5/J7 receiver-precision pairs')
 d=2*g+1;N=max(18,3*(precision+1));F=matrix(QQ,2*g);C=matrix(QQ,2*g)
 for i in range(g):C[i,i]=1
 for j in range(1,g+1):C[d-j-1,g+j-1]=QQ(d-2*j)/2
 for i in range(2*g):
  for k in range(N):
   m=3*i+2+d*k;s=2*k+1;r=m%d;l=m//d;a=QQ(r+1)/d
   # Exact cancelled rising-factorial reduction; avoid computing cancelled products.
   if s>=l:
    ratio=prod(a+j for j in range(l))*prod(a-s+QQ(1)/2+l+j for j in range(s-l))/prod(QQ(1)/2+j for j in range(s))
   else:
    ratio=prod(a+j for j in range(l))/prod(a-s+QQ(1)/2+j for j in range(l))*prod(a-s+QQ(1)/2+j for j in range(s))/prod(QQ(1)/2+j for j in range(s))
   F[r,i]+=3**(k+1)*binomial(QQ(-1)/2,k)*ratio
  print('column',g,precision,i,time.time()-start,flush=True)
 Fc=C.inverse()*F*C;assert min(x.valuation(3)for x in Fc.list()if x)>=0
 Z=Zmod(3**precision);M=Fc.change_ring(Z);J=block_matrix([[zero_matrix(Z,g),identity_matrix(Z,g)],[-identity_matrix(Z,g),zero_matrix(Z,g)]]);V=J.inverse()*M.T*J
 assert M.T*J*M==3*J and M*V==V*M==3*identity_matrix(Z,2*g)
 rank3=M.change_ring(GF(3)).rank();assert rank3==g
 return dict(genus=g,receiver=f'Actual y^2=x^{d}-1 over Z3',precision=precision,modulus=str(3**precision),basis=[f'x^{i}dx/y'for i in range(g)]+[f'eta{j}'for j in range(1,g+1)],F=[list(map(str,row))for row in M],V=[list(map(str,row))for row in V],terms=N,tail_lower_bound_at_start=int(N-2*floor(log(4*N+1,3))),cup='-2J',FV_equals_p=True,cup_similitude=True,rank_mod3=int(rank3),integral_elementary_divisor_valuations=[0]*g+[1]*g)
rows=[compute(g,n)for g,n in [(2,98),(3,75)]]
# Changed precision independently uses a shorter series; comparison is verification, not a new family.
for g,n in [(2,5),(3,6)]:
 short=compute(g,n);long=next(r for r in rows if r['genus']==g)
 assert all((int(a)-int(b))%3**n==0 for ra,rb in zip(long['F'],short['F'])for a,b in zip(ra,rb))
hostile=False
try:compute(5,98)
except ValueError:hostile=True
assert hostile
out=dict(schema='Theory425ActualA5J7HighPrecisionFV-v1',status='PASS',rows=rows,source='Kedlaya math/0105031v2 section3, pinned419 PDF; read before this extension',precision_proof='For each k>=1 the two numerator progressions have total length s=2k+1 and unit3-adic steps. Their denominator deficit at3^j is at most2; denominator odd factors are <=4k+1. The original Cech change loses at mostone factor3, so valuation>=k-2floor(log3(4k+1)). For k>=18,3^floor(k/3)>4k+1, proved at18,19,20 and propagated by+3. N=max(18,3(precision+1)) therefore bounds every omitted term, not merely observed stabilization.',smith_proof='FV=3 and integrality force every elementary divisor valuation between0 and1. The exact mod3 rank g forces g units and g factors3.',hostile_wrong_C11_receiver_rejected=hostile,changed_short_precision_checks=True,guard='These are actual target-side operators in the retained integral Cech bases. No actual AS3 six-form operator at98/75, selected normal coefficient, target O-action, pairing-preserving correspondence or original95 comparison is supplied.',remaining='Produce the original six-form AS3 F,V to matching precision, then run the finite normal-coefficient selection and compute the actual comparison kernel/cokernel, saturation and polarized/filtered/marked interfaces.',seconds=time.time()-start,root_adjudicated=False,automatic_promotions=0)
(D/'high-precision-FV-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actual target F,V',time.time()-start,flush=True)
