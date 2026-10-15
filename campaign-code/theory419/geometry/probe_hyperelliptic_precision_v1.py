from sage.all import *
from pathlib import Path
import json,time
D=Path(__file__).parent;start=time.time();raw=json.load(open(D/'hyperelliptic-F-output-v1.json'));R=PolynomialRing(QQ,'x');x=R.gen()
# Independent closed-form reduction coefficient for the same eigenspace.
def rising(a,n):return prod(a+j for j in range(n))
def eigencoeff(d,i,k):
 m=3*i+2+d*k;s=1+2*k;r=m%d;l=m//d;a=QQ(r+1)/d
 assert r!=d-1 and s>=l
 return r,rising(a,l)*rising(a-s+QQ(1)/2+l,s-l)/rising(QQ(1)/2,s)
rows=[]
for rr in raw['rows']:
 g=rr['genus'];d=2*g+1;C=matrix(QQ,rr['Cech_to_affine']);F=matrix(QQ,2*g)
 for i in range(2*g):
  for k in range(18):
   if k==0:
    # s<l possible for i high; use un-cancelled exact ratio, no vanishing denominator since d odd and r+1 not d.
    m=3*i+2;s=1;r=m%d;l=m//d;a=QQ(r+1)/d
    ratio=rising(a,l)/rising(a-s+QQ(1)/2,l)*rising(a-s+QQ(1)/2,s)/rising(QQ(1)/2,s)
   else:r,ratio=eigencoeff(d,i,k)
   F[r,i]+=3**(k+1)*binomial(QQ(-1)/2,k)*ratio
 Fc=C.inverse()*F*C;assert Fc==matrix(QQ,rr['rows'][-1]['exact_F_rational'])
 # At k>=18, binomial is 3-integral. In C^-1 at most one factor3 lost.
 # Each numerator arithmetic progression of lengths l and s-l has at least
 # floor(length/3^j) multiples; denominator odd progression length s has at
 # most ceil(s/3^j), j<=floor(log3(2s-1)). Loss<=2J.
 checks=[]
 for k in range(18,40):
  J=ZZ(4*k+1).exact_log(3);bound=k-2*J
  for i in range(2*g):
   r,ratio=eigencoeff(d,i,k);val=(3**(k+1)*binomial(QQ(-1)/2,k)*ratio).valuation(3)-1
   assert val>=bound
  checks.append(dict(k=k,J=int(J),tail_lower_bound=int(bound)))
 assert all(3**(k//3)>4*k+1 for k in [18,19,20])
 # Increment k by3: left multiplies by3, right increments12; positive at base.
 assert all(3*(4*k+1)>4*(k+3)+1 for k in [18,19,20])
 M=Fc.change_ring(Zmod(81));J=block_matrix([[zero_matrix(ZZ,g),identity_matrix(ZZ,g)],[-identity_matrix(ZZ,g),zero_matrix(ZZ,g)]]).change_ring(Zmod(81));V=J.inverse()*M.transpose()*J
 assert M.transpose()*J*M==3*J and M*V==V*M==3
 rows.append(dict(genus=g,F_mod81=[list(map(int,r))for r in M],V_mod81=[list(map(int,r))for r in V],closed_formula_matches_all18_terms=True,tail_checks=checks,all_tail_terms_divisible_by_3_power_at_least=6,guaranteed_output_precision=4,integral_Cech_basis_guard='Original eta_j=(omega_U,omega_V,y/x^j); affine restriction (d−2j)x^(d−j−1)dx/(2y). One factor3 in C or C inverse is retained.',remaining='Full precision constructor and integral Hermitian target basis/maps, original filtered/PD/Nygaard/physical/solid comparisons remain.'))
(D/'hyperelliptic-precision-output-v1.json').write_text(json.dumps(dict(schema='Theory419HyperellipticPrecision-v1',status='PASS',automatic_promotions=0,rows=rows,tail_proof='For k>=18 set s=2k+1,l=k+floor((3i+2)/d). The cancellation formula gives two numerator progressions of lengths l,s−l and odd denominator progression length s. At each3^j their denominator excess is<=2; J<=floor(log3(4k+1)). Including3^(k+1) and at mostone Cech denominator yields k−2J. 3^floor(k/3)>4k+1 for k18,19,20 and propagates by+3, so J<k/3 and bound>=6. Thus the omitted tail vanishes mod3^6, safely beyond reportedmod81.',authority='Exact rational reductions plus receiver-local proof; relies on standard good-reduction MW/crystalline comparison, not kernel-formal proof.',seconds=time.time()-start),indent=2,default=int)+'\n');print('PASS independent18term formula and rigorous alltail bound, original Cech F/V mod81')
